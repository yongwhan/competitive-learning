#!/usr/bin/env python3
"""Rebuild corrected PDF pages in place from the archived originals."""

from html import escape
from io import BytesIO
import json
from pathlib import Path
import subprocess
from tempfile import NamedTemporaryFile

from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parents[1]
COLLECTIONS = (ROOT / "courses", ROOT / "training-camps")
ORIGINAL = "f8cb56bc258a587640076c062b550e5005bc562d"


def example_lines(block, examples):
    source = (examples / block["example"]).read_text(encoding="utf-8")
    lines = source.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(block["start"]))
    stop = next((i for i in range(start + 1, len(lines))
                 if lines[i].startswith(block.get("stop", "\0"))), len(lines))
    return "\n".join(lines[start:stop]).rstrip().splitlines()


def render(page, description, number, total, label, examples):
    """Draw a page with the original edition's aspect ratio and color palette."""
    width, height = float(page.mediabox.width), float(page.mediabox.height)
    scale = width / 720
    margin = 32 * scale
    canvas = Canvas(buffer := BytesIO(), pagesize=(width, height), invariant=True)
    ink = HexColor("#202b33")
    accent = HexColor("#b64d05" if label.startswith("SHP") else "#116658")
    canvas.setFillColor(HexColor("#eff6f4"))
    canvas.rect(0, 0, width, 34 * scale, stroke=0, fill=1)
    canvas.setFillColor(accent)
    canvas.setFont("Helvetica-Bold", 11 * scale)
    canvas.drawString(margin, 13 * scale, label)
    canvas.drawRightString(width - margin, 13 * scale, f"{number} / {total}")

    y = height - 26 * scale
    available = width - 2 * margin

    def paragraph(text, font, size, color, link=None):
        nonlocal y
        body = escape(text)
        if link:
            body = f'<link href="{escape(link, quote=True)}"><u>{body}</u></link>'
        style = ParagraphStyle(
            "slide", fontName=font, fontSize=size * scale,
            leading=(size + 5) * scale, textColor=color,
        )
        flow = Paragraph(body, style)
        _, used = flow.wrap(available, y)
        flow.drawOn(canvas, margin, y - used)
        y -= used + 9 * scale

    paragraph(description["title"], "Helvetica-Bold", 30, accent)
    for block in description["blocks"]:
        if isinstance(block, str):
            paragraph(block, "Helvetica", 18, ink)
        elif "text" in block:
            paragraph(block["text"], "Helvetica-Bold", 15, accent, block.get("url"))
        else:
            lines = example_lines(block, examples) if "example" in block else block["code"].splitlines()
            size = block.get("font_size", 14)
            font = size * scale
            leading = (size + 3) * scale
            if any(stringWidth(line, "Courier", font) > available - 26 * scale for line in lines):
                raise ValueError(f"Code exceeds slide width: {description['title']}")
            used = (len(lines) + 1) * leading
            canvas.setFillColor(HexColor("#eef2f6"))
            canvas.roundRect(margin, y - used, available, used, 6 * scale, stroke=0, fill=1)
            canvas.setFillColor(ink)
            canvas.setFont("Courier", font)
            for i, line in enumerate(lines, 1):
                canvas.drawString(margin + 13 * scale, y - i * leading, line)
            y -= used + 9 * scale

    if y < 38 * scale:
        raise ValueError(f"Content exceeds slide height: {description['title']}")
    canvas.showPage()
    canvas.save()
    return PdfReader(buffer).pages[0]


def build(source):
    document = json.loads(source.read_text(encoding="utf-8"))
    filename = document["pdf"]
    if not document["pages"]:
        if not (ROOT / filename).is_file():
            raise FileNotFoundError(f"Missing archived slide deck: {filename}")
        print(f"Using archived PDF as published: {filename}.")
        return

    examples = source.parent / "examples"
    original = subprocess.run(
        ["git", "show", f"{ORIGINAL}:{filename}"], cwd=ROOT,
        capture_output=True, check=True,
    )
    writer = PdfWriter(clone_from=BytesIO(original.stdout))
    for number, description in document["pages"].items():
        index = int(number) - 1
        page = writer.pages[index]
        replacement = render(
            page, description, index + 1, len(writer.pages), document["label"], examples,
        )
        del page[NameObject("/Contents")]
        if description.get("drop_links"):
            page.pop(NameObject("/Annots"), None)
        page.merge_page(replacement)

    with NamedTemporaryFile(dir=ROOT, suffix=".pdf", delete=False) as handle:
        temporary = Path(handle.name)
        try:
            writer.write(handle)
            temporary.chmod(0o644)
            temporary.replace(ROOT / filename)
        finally:
            temporary.unlink(missing_ok=True)
    print(f"Rebuilt {filename} ({len(document['pages'])} corrected pages).")


if __name__ == "__main__":
    for source in sorted(path for collection in COLLECTIONS for path in collection.rglob("slides.json")):
        build(source)
