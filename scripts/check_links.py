#!/usr/bin/env python3
"""Validate GitHub-style local links and optionally probe external resources."""

import argparse
import json
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone, date
from functools import cache
from html.parser import HTMLParser
from pathlib import Path
import subprocess
from unicodedata import category
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

from markdown_it import MarkdownIt
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN = MarkdownIt("commonmark").enable(["table", "strikethrough"])


def heading_id(text, used):
    """Build the GFM heading fragment and reserve it within this document."""
    base = "".join("-" if char == " " else char for char in text.lower()
                   if char in " -" or category(char) in {"Nd", "Pc"} or category(char)[0] in "LM")
    candidate = base
    suffix = 0
    while candidate in used:
        suffix += 1
        candidate = f"{base}-{suffix}"
    return candidate


class HtmlReferences(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.anchors = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        for key in ("id", "name") if tag == "a" else ("id",):
            if attributes.get(key):
                self.anchors.add(attributes[key])
        attribute = {"a": "href", "img": "src"}.get(tag)
        if attribute and attributes.get(attribute):
            self.links.append(attributes[attribute])


@cache
def parse_markdown(path):
    return parse_markdown_text(path.read_text(encoding="utf-8"))


def parse_markdown_text(text):
    html = HtmlReferences()
    tokens = MARKDOWN.parse(text)
    anchors = set()
    links = []
    for index, token in enumerate(tokens):
        if token.type == "html_block":
            html.feed(token.content)
        if token.type != "inline":
            continue
        if index > 0 and tokens[index - 1].type == "heading_open":
            text = "".join(child.content if child.type in ("text", "code_inline", "image")
                           else " " if child.type in ("softbreak", "hardbreak") else ""
                           for child in token.children)
            anchors.add(heading_id(text, anchors))
        for child in token.children:
            if child.type == "html_inline":
                html.feed(child.content)
            attribute = {"link_open": "href", "image": "src"}.get(child.type)
            if attribute and child.attrGet(attribute):
                links.append(child.attrGet(attribute))
    return [*links, *html.links], anchors | html.anchors


@cache
def read_pdf(path):
    return PdfReader(path)


def pdf_external_links(path):
    for number, page in enumerate(read_pdf(path).pages, 1):
        for reference in page.get("/Annots", []):
            action = reference.get_object().get("/A")
            if action and action.get("/S") == "/URI":
                uri = action.get("/URI")
                if isinstance(uri, str) and urlsplit(uri).scheme in ("http", "https"):
                    yield uri, f"{path.relative_to(ROOT)} p. {number}"


def local_error(page, reference, tracked):
    url = urlsplit(reference)
    if url.scheme or url.netloc:
        return None
    location = unquote(url.path)
    if location.startswith("/"):
        target = (ROOT / location.lstrip("/")).resolve()
    else:
        target = (page.parent / location).resolve() if location else page
    if target not in tracked:
        if not target.is_dir() or not any(path.is_relative_to(target) for path in tracked):
            return "missing tracked path"
        target = target / "README.md"

    fragment = unquote(url.fragment)
    if not fragment:
        return None
    suffix = target.suffix.lower()
    if suffix == ".md" and (target not in tracked or fragment not in parse_markdown(target)[1]):
        return "missing Markdown heading or anchor"
    if suffix == ".pdf" and fragment.startswith("page="):
        number = fragment.removeprefix("page=")
        if not number.isascii() or not number.isdecimal() or not 1 <= int(number) <= len(read_pdf(target).pages):
            return "PDF page out of range"
    if suffix == ".pdf" and fragment.startswith("nameddest="):
        name = fragment.removeprefix("nameddest=")
        if not name or name not in read_pdf(target).named_destinations:
            return "missing PDF named destination"
    return None


def probe(url):
    request = Request(url, headers={"User-Agent": "competitive-learning link check"})
    failures = []
    for _ in range(2):
        try:
            with urlopen(request, timeout=12) as response:
                return "ok", str(response.status)
        except HTTPError as error:
            code = error.code
            error.close()
            failures.append((code in (404, 410), f"HTTP {code}"))
        except (URLError, TimeoutError, OSError) as error:
            failures.append((False, str(error)))
    classification = "missing" if all(missing for missing, _ in failures) else "review"
    return classification, "; ".join(dict.fromkeys(detail for _, detail in failures))


def confirmed_review(url, detail, reviews, today):
    entry = reviews.get(url)
    if entry and entry["probe"] == detail:
        age = (today - date.fromisoformat(entry["date"])).days
        if 0 <= age <= 90:
            return entry
    return None


def check_external(locations):
    review_file = ROOT / "scripts" / "external-link-reviews.json"
    reviews = json.loads(review_file.read_text(encoding="utf-8"))
    today = datetime.now(timezone.utc).date()
    missing, new_reviews, confirmed_reviews = [], [], []
    with ThreadPoolExecutor(max_workers=8) as pool:
        for url, (result, detail) in zip(locations, pool.map(probe, locations)):
            if result == "ok":
                continue
            message = f"{url} ({detail}) [{', '.join(sorted(locations[url]))}]"
            if result == "missing":
                missing.append(message)
            elif entry := confirmed_review(url, detail, reviews, today):
                confirmed_reviews.append(f"{message}. Reviewed {entry['date']}. {entry['learner_route']}")
            else:
                new_reviews.append(message)
    for label, entries in (("MISSING", missing), ("NEEDS REVIEW", new_reviews),
                           ("REVIEWED", confirmed_reviews)):
        for entry in entries:
            print(f"{label}: {entry}", flush=True)
    print(f"External URLs checked: {len(locations)}. Missing: {len(missing)}. "
          f"Needs review: {len(new_reviews)}. Previously reviewed: {len(confirmed_reviews)}.")
    return bool(missing)


def check_public_paths(revision, tracked):
    listing = subprocess.check_output(
        ["git", "ls-tree", "-r", "-z", "--name-only", revision], cwd=ROOT, text=True,
    )
    original = [path for path in listing.split("\0") if path]
    errors = []
    count = 0
    for relative in original:
        current = ROOT / relative
        if current not in tracked or not current.is_file():
            errors.append(f"Missing previously published path: {relative}")
        elif current.suffix.lower() == ".md":
            previous = subprocess.check_output(
                ["git", "show", f"{revision}:{relative}"], cwd=ROOT, encoding="utf-8",
            )
            anchors = parse_markdown_text(previous)[1]
            count += len(anchors)
            for anchor in sorted(anchors - parse_markdown(current)[1]):
                errors.append(f"Missing previously published anchor: {relative}#{anchor}")
    if not errors:
        print(f"Preserved {len(original)} published paths and {count} Markdown anchors.")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--external", action="store_true", help="probe HTTP links in Markdown and PDFs")
    parser.add_argument("--preserve-from", metavar="REVISION",
                        help="require all paths and Markdown anchors present in a published revision")
    args = parser.parse_args()
    listing = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode()
    tracked = {ROOT / path for path in listing.split("\0") if path}
    errors = check_public_paths(args.preserve_from, tracked) if args.preserve_from else []
    external = defaultdict(set)
    checked = 0
    for page in sorted(tracked):
        if page.suffix.lower() == ".md":
            for reference in parse_markdown(page)[0]:
                url = urlsplit(reference)
                if url.scheme in ("http", "https") or url.netloc:
                    external["https:" + reference if reference.startswith("//") else reference].add(
                        str(page.relative_to(ROOT)))
                elif not url.scheme:
                    checked += 1
                    if error := local_error(page, reference, tracked):
                        errors.append(f"{page.relative_to(ROOT)}: {reference}: {error}")
        elif args.external and page.suffix.lower() == ".pdf":
            for url, location in pdf_external_links(page):
                external[url].add(location)

    if errors:
        print("\n".join(errors))
        return 1
    print(f"Passed {checked} local Markdown links (including heading and PDF page references).", flush=True)
    return int(args.external and check_external(external))


if __name__ == "__main__":
    raise SystemExit(main())
