#!/usr/bin/env python3
"""Check PDF structure, reading order, figure alternatives, and stable PDF URLs."""

import argparse
from collections import defaultdict
from html.parser import HTMLParser
from io import BytesIO
from pathlib import Path
import subprocess
from unicodedata import normalize

from pypdf import PdfReader
from pypdf._cmap import get_encoding
from pypdf.generic import ArrayObject, ByteStringObject, TextStringObject

from build_slides import ROOT, read_deck, render_slides, slide_sources


class ExpectedOrder(HTMLParser):
    """Collect author text and figure alternatives in the HTML reading order."""

    def __init__(self, html):
        super().__init__()
        self.items = []
        self.figures = 0
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            description = dict(attrs).get("alt", "").strip()
            if not description:
                raise ValueError("Instructional images need a meaningful alt description")
            self.items.append(alt_marker(description))
            self.figures += 1

    def handle_data(self, data):
        self.items.append(data)


def alt_marker(text):
    # Noncharacters delimit alternative text in comparisons, not in the PDFs.
    return "\ufff9" + text + "\ufffb"


def compact(text):
    return "".join(normalize("NFKC", text.replace("\u00ad", "")).split())


def page_marked_text(page):
    """Read text-showing operators while retaining their marked-content IDs."""
    font_maps = {
        name: get_encoding(ref.get_object())
        for name, ref in page["/Resources"].get("/Font", {}).items()
    }
    marked = []
    output = defaultdict(list)
    current_font = None
    for operands, operator in page.get_contents().operations:
        if operator == b"BDC":
            properties = operands[1]
            marked.append(properties.get("/MCID") if hasattr(properties, "get") else None)
        elif operator == b"BMC":
            marked.append(None)
        elif operator == b"EMC":
            marked.pop()
        elif operator == b"Tf":
            current_font = operands[0]
        elif operator in (b"Tj", b"TJ", b"'", b'"') and marked:
            mcid = next((ref for ref in reversed(marked) if ref is not None), None)
            if mcid is None:
                continue
            encoding, mapping = font_maps[current_font]
            chunks = operands[0] if operator == b"TJ" else [operands[-1]]
            for chunk in chunks:
                if isinstance(chunk, TextStringObject):
                    content = chunk.original_bytes
                elif isinstance(chunk, ByteStringObject):
                    content = bytes(chunk)
                else:
                    continue  # Numeric TJ spacing adjustment.
                if not isinstance(encoding, str):
                    raise ValueError(f"Unexpected font encoding in tagged export: {current_font}")
                decoded = content.decode(encoding, errors="surrogatepass")
                output[mcid].append("".join(mapping.get(char, char) for char in decoded))
    return {mcid: "".join(chunks) for mcid, chunks in output.items()}


def pdf_reading_order(pdf):
    """Resolve each marked-content reference in structure-tree order."""
    page_indices = {page.indirect_reference.idnum: index for index, page in enumerate(pdf.pages)}
    marked = [page_marked_text(page) for page in pdf.pages]
    contents = [[] for page in pdf.pages]
    figure_counts = [0] * len(contents)
    headings = [[] for page in pdf.pages]
    order = []

    def visit(item, page=None):
        item = item.get_object()
        if isinstance(item, ArrayObject):
            for child in item:
                visit(child, page)
        elif isinstance(item, int):
            text = marked[page].get(item, "")
            if text.strip():
                contents[page].append(text)
                order.append(page)
        else:
            if "/Pg" in item:
                page = page_indices[item.raw_get("/Pg").idnum]
            role = item.get("/S")
            kind = item.get("/Type")
            if role == "/Figure":
                description = str(item.get("/Alt", "")).strip()
                if not description:
                    raise ValueError(f"page {page + 1}: figure tag is missing /Alt")
                contents[page].append(alt_marker(description))
                figure_counts[page] += 1
                order.append(page)
            elif kind == "/MCR":
                visit(item["/MCID"], page)
            elif role != "/Lbl":  # The renderer inserts list bullets and numbers.
                if role in ("/H1", "/H2"):
                    headings[page].append(role)
                if "/K" in item:
                    visit(item["/K"], page)

    visit(pdf.root_object["/StructTreeRoot"]["/K"])
    if order != sorted(order):
        raise ValueError("Structure-tree reading order moves backward across slide pages")
    return contents, figure_counts, headings


def destinations(pdf):
    return {name: pdf.get_destination_page_number(value) + 1
            for name, value in pdf.named_destinations.items()}


def external_links(page):
    urls = set()
    for reference in page.get("/Annots", []):
        action = reference.get_object().get("/A")
        if action and action.get("/S") == "/URI":
            urls.add(str(action["/URI"]))
    return urls


def verify(source, directory, baseline):
    manifest, metadata, pages = read_deck(source)
    pdf = PdfReader(directory / manifest["pdf"])
    root = pdf.root_object
    if not root.get("/Lang") or not root["/MarkInfo"].get("/Marked"):
        raise ValueError("Missing document language or tagging marker")
    if len(pdf.pages) != metadata["pages"]:
        raise ValueError(f"Expected {metadata['pages']} PDF pages, got {len(pdf.pages)}")
    if any(page.get("/Tabs") != "/S" for page in pdf.pages):
        raise ValueError("Each slide must use structure-tree tab order")
    anchors = destinations(pdf)
    if any(anchors.get(name) != number for name, number in metadata.get("destinations", {}).items()):
        raise ValueError("An existing named PDF destination moved or disappeared")

    previous = None
    if baseline:
        original = subprocess.check_output(
            ["git", "show", f"{baseline}:{manifest['pdf']}"], cwd=ROOT,
        )
        previous = PdfReader(BytesIO(original))
        if len(previous.pages) != len(pdf.pages):
            raise ValueError("Public PDF page count changed")
        if any(anchors.get(name) != number for name, number in destinations(previous).items()):
            raise ValueError("An existing named PDF destination moved or disappeared")

    contents, figures, headings = pdf_reading_order(pdf)
    for index, html in enumerate(render_slides(source, pages)):
        expected = ExpectedOrder(html)
        rendered = compact("".join(contents[index]))
        author_text = compact("".join(expected.items))
        if rendered != author_text:
            offset = next((i for i, (a, b) in enumerate(zip(rendered, author_text)) if a != b),
                          min(len(rendered), len(author_text)))
            raise ValueError(f"slide {index + 1}: reading order or text differs near character {offset}: "
                             f"PDF {rendered[offset:offset + 70]!r}, source {author_text[offset:offset + 70]!r}")
        if figures[index] != expected.figures or headings[index] != ["/H1" if index == 0 else "/H2"]:
            raise ValueError(f"slide {index + 1}: expected one heading and {expected.figures} labeled figures")
        if anchors.get(f"slide-{index + 1}") != index + 1:
            raise ValueError(f"slide {index + 1}: heading bookmark moved")
        pdf_page = pdf.pages[index]
        size = (float(pdf_page.mediabox.width), float(pdf_page.mediabox.height))
        if any(abs(actual - metadata[f"{axis}_pt"]) > 0.01
               for actual, axis in zip(size, ("width", "height"))):
            raise ValueError(f"slide {index + 1}: page dimensions changed")
        if previous and (missing := external_links(previous.pages[index]) - external_links(pdf_page)):
            raise ValueError(f"slide {index + 1}: missing published links {sorted(missing)}")
    print(f"{manifest['pdf']}: verified reading order on {len(pages)} slides and alt text on {sum(figures)} figures.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=ROOT)
    parser.add_argument("--preserve-from", metavar="REVISION", help="compare PDF destinations and page links")
    args = parser.parse_args()
    for deck in slide_sources():
        try:
            verify(deck, args.directory, args.preserve_from)
        except ValueError as error:
            raise SystemExit(f"{deck.relative_to(ROOT)}: {error}") from error
