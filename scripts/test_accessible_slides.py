"""Exercise the tagged structure reader with actual PDF/UA exports."""

from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pypdf import PdfReader
from pypdf.generic import ArrayObject
from weasyprint import HTML

from build_slides import DeckAssets, render_slides, stabilize_table_headers, tag_code_listings
from check_accessible_slides import ExpectedOrder, compact, pdf_reading_order


class AccessibleSlidesTest(unittest.TestCase):
    def test_pdf_tags_preserve_actual_text_and_figure_position(self):
        with TemporaryDirectory() as directory:
            figures = Path(directory) / "figures"
            figures.mkdir()
            asset = figures / "figure.svg"
            asset.write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" width="80" height="30">'
                '<rect width="60" height="20" fill="#333"/></svg>',
                encoding="utf-8",
            )
            fragment = (
                '<h1>Sample Ω</h1><p>Before <em>diagram</em>.</p>'
                '<p><img src="figures/figure.svg" alt="A dark rectangle."></p>'
                '<ol><li>After the diagram.</li><li>Second item.</li></ol>'
            )
            html = f'<!doctype html><html lang="en"><title>Test</title><body>{fragment}</body></html>'
            document = HTML(string=html, base_url=Path(directory).as_uri() + "/",
                            url_fetcher=DeckAssets(Path(directory)))
            pdf = PdfReader(BytesIO(document.write_pdf(pdf_variant="pdf/ua-1")))
        text, figures, headings = pdf_reading_order(pdf)
        expected = ExpectedOrder(fragment)
        self.assertEqual(compact("".join(text[0])), compact("".join(expected.items)))
        self.assertEqual(figures, [1])
        self.assertEqual(headings, [["/H1"]])

    def test_deck_fetcher_requires_a_local_svg_figure(self):
        with TemporaryDirectory() as directory:
            collection = Path(directory)
            figures = collection / "figures"
            figures.mkdir()
            wrong_format = figures / "figure.svg"
            wrong_format.write_text("<document/>", encoding="utf-8")
            invalid_xml = figures / "invalid.svg"
            invalid_xml.write_text("Not XML", encoding="utf-8")
            fetcher = DeckAssets(collection)
            for path in (collection / "other.svg", figures / "notes.txt"):
                with self.assertRaisesRegex(ValueError, "current collection"):
                    fetcher.fetch(path.as_uri())
            for path in (wrong_format, invalid_xml):
                with self.assertRaisesRegex(ValueError, "valid SVG"):
                    fetcher.fetch(path.as_uri())

    def test_table_header_associations_are_reproducible(self):
        html = ('<!doctype html><html lang="en"><title>Table</title>'
                '<h1>Example</h1><table><thead><tr><th scope="col">Label</th></tr></thead>'
                '<tbody><tr><td>Value</td></tr></tbody></table></html>')
        first, second = [
            HTML(string=html).write_pdf(pdf_variant="pdf/ua-1", finisher=stabilize_table_headers)
            for _ in range(2)
        ]
        self.assertEqual(first, second)

    def test_labeled_listings_and_row_headers_export_to_pdf(self):
        page = """# Sample

<!-- row headers -->

| Problem | Rating |
| --- | ---: |
| A | 800 |

```cpp
return 0;
```

```
sample output
```
"""
        fragment, = render_slides(Path("deck.md"), [page])
        html = f'<!doctype html><html lang="en"><title>Sample</title><body>{fragment}</body></html>'

        def finish_tags(document, pdf):
            stabilize_table_headers(document, pdf)
            tag_code_listings(pdf, 1)

        pdf = PdfReader(BytesIO(HTML(string=html).write_pdf(pdf_variant="pdf/ua-1", finisher=finish_tags)))

        def elements(item):
            item = item.get_object()
            if isinstance(item, ArrayObject):
                for child in item:
                    yield from elements(child)
            elif isinstance(item, dict):
                yield item
                if "/K" in item:
                    yield from elements(item["/K"])

        tags = list(elements(pdf.root_object["/StructTreeRoot"]["/K"]))
        self.assertEqual(sum(tag.get("/S") == "/Code" for tag in tags), 1)
        headers = [tag["/ID"] for tag in tags if tag.get("/S") == "/TH"]
        cell, = (tag for tag in tags if tag.get("/S") == "/TD")
        self.assertEqual(cell["/A"]["/Headers"], [headers[2], headers[1]])
        text, _, _ = pdf_reading_order(pdf)
        self.assertIn("return0;sampleoutput", compact("".join(text[0])))

    def test_source_figure_without_alt_text_fails(self):
        with self.assertRaisesRegex(ValueError, "alt description"):
            ExpectedOrder('<img src="figure.svg" alt="">')
