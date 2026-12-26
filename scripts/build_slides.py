#!/usr/bin/env python3
"""Build the public tagged PDFs from the editable Markdown and figure sources."""

import argparse
from collections import defaultdict
from html import escape
import json
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
from pydyf import Array, String
from weasyprint import HTML
from weasyprint.urls import URLFetcher

ROOT = Path(__file__).resolve().parents[1]
COLLECTIONS = (ROOT / "courses", ROOT / "training-camps")
STYLES = Path(__file__).with_name("slides.css")
SLIDE_BREAK = re.compile(r"(?m)^<!-- slide -->[ \t]*$")
SNIPPET = re.compile(r"(?m)^<!-- snippet (\{[^\n]+\}) -->$")
MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable("table")


def slide_sources():
    return sorted(source for collection in COLLECTIONS for source in collection.rglob("deck.md"))


def read_deck(source):
    collection = source.parent
    metadata = json.loads((collection / "accessibility.json").read_text(encoding="utf-8"))
    manifest = json.loads((collection / "slides.json").read_text(encoding="utf-8"))
    pages = [page.strip() for page in SLIDE_BREAK.split(source.read_text(encoding="utf-8"))]
    if len(pages) != metadata["pages"]:
        raise ValueError(f"{source}: expected {metadata['pages']} slides, found {len(pages)}")
    return manifest, metadata, pages


def example_snippet(match, collection):
    example = json.loads(match.group(1))
    lines = (collection / "examples" / example["example"]).read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(example["start"]))
    stop = next((i for i in range(start + 1, len(lines))
                 if lines[i].startswith(example.get("stop", "\0"))), len(lines))
    return "```cpp\n" + "\n".join(lines[start:stop]).rstrip() + "\n```"


def render_slides(source, pages):
    slides = []
    for number, page in enumerate(pages, 1):
        markdown = SNIPPET.sub(lambda match: example_snippet(match, source.parent), page)
        tokens = MARKDOWN.parse(markdown)
        if not tokens or tokens[0].type != "heading_open" or tokens[0].tag != "h1":
            raise ValueError(f"{source} slide {number}: start the slide with one Markdown title")
        if sum(token.type == "heading_open" and token.tag == "h1" for token in tokens) != 1:
            raise ValueError(f"{source} slide {number}: each slide must have exactly one title")
        if number > 1:
            tokens[0].tag = tokens[2].tag = "h2"
        body = MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})
        body = body.replace("<th>", '<th scope="col">').replace("<th style", '<th scope="col" style')
        slides.append(body)
    return slides


def build_html(source, manifest, metadata, pages, rendered):
    destinations = defaultdict(list)
    for name, number in metadata.get("destinations", {}).items():
        if not 1 <= number <= len(pages):
            raise ValueError(f"{source}: destination {name} points beyond the last slide")
        destinations[number].append(f'<span id="{escape(name, quote=True)}"></span>')

    sections = []
    for number, slide in enumerate(rendered, 1):
        aliases = "".join(destinations[number])
        sections.append(f'<section id="slide-{number}">{aliases}{slide}</section>')
    zoom = metadata["width_pt"] / 720
    size = f"@page {{ size: 720pt {metadata['height_pt'] / zoom:.8f}pt; }}"
    accent = "#8e3d13" if manifest["label"].startswith("SHP") else "#125f51"
    title = pages[0].splitlines()[0].removeprefix("# ")
    return (
        '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
        f'<title>{escape(title)}</title><meta name="author" content="Christian Yongwhan Lim">'
        f'<style>{STYLES.read_text(encoding="utf-8")}\n{size}\n:root {{ --accent: {accent}; }}</style>'
        '</head><body>\n' + "\n".join(sections) + "\n</body></html>\n"
    ), zoom


class DeckAssets(URLFetcher):
    """Only fetch local figures from the current collection."""

    def __init__(self, directory):
        super().__init__(allowed_protocols=("file",))
        self.directory = directory.resolve()

    def fetch(self, url, headers=None):
        parsed = urlsplit(url)
        path = Path(unquote(parsed.path)).resolve()
        if parsed.scheme != "file" or parsed.netloc or not path.is_relative_to(self.directory):
            raise ValueError(f"Slide asset must be local to its collection: {url}")
        return super().fetch(url, headers)


def stabilize_table_headers(_document, pdf):
    """Keep tagged table associations while replacing WeasyPrint's memory addresses."""
    headers = {}
    attributes = []
    for obj in pdf.objects:
        if not isinstance(obj, dict):
            continue
        if obj.get("S") == "/TH" and "ID" in obj:
            stable = String(f"table-header-{obj.number}")
            headers[obj["ID"].string] = stable
            obj["ID"] = stable
        attr = obj.get("A")
        if isinstance(attr, dict) and "Headers" in attr:
            attributes.append(attr)
    for attr in attributes:
        attr["Headers"] = Array(headers[identifier.string] for identifier in attr["Headers"])


def build(source, output_directory):
    manifest, metadata, pages = read_deck(source)
    rendered = render_slides(source, pages)
    html, zoom = build_html(source, manifest, metadata, pages, rendered)
    collection = source.parent
    document = HTML(
        string=html, base_url=collection.as_uri() + "/", url_fetcher=DeckAssets(collection),
    ).render()
    if len(document.pages) != len(pages):
        slide_starts = {anchor: index for index, pdf_page in enumerate(document.pages, 1)
                        for anchor in pdf_page.anchors if anchor.startswith("slide-")}
        problems = [f"{anchor} starts at PDF page {page}" for anchor, page in slide_starts.items()
                    if int(anchor.removeprefix("slide-")) != page]
        raise ValueError(f"{source}: expected {len(pages)} PDF pages, got {len(document.pages)}. "
                         + "; ".join(problems[:5]))
    target = output_directory / manifest["pdf"]
    output = document.write_pdf(zoom=zoom, pdf_variant="pdf/ua-1", finisher=stabilize_table_headers)
    with NamedTemporaryFile(dir=output_directory, suffix=".pdf", delete=False) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(output)
            stream.close()
            temporary.chmod(0o644)
            temporary.replace(target)
        finally:
            temporary.unlink(missing_ok=True)
    print(f"Built {target.name}: {len(pages)} tagged slides.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for source in slide_sources():
        build(source, args.output_dir)
