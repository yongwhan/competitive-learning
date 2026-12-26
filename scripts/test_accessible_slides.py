"""Exercise the tagged structure reader with actual PDF/UA exports."""

from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pypdf import PdfReader
from weasyprint import HTML

from build_slides import stabilize_table_headers
from check_accessible_slides import ExpectedOrder, compact, pdf_reading_order


class AccessibleSlidesTest(unittest.TestCase):
    def test_pdf_tags_preserve_actual_text_and_figure_position(self):
        with TemporaryDirectory() as directory:
            asset = Path(directory) / "figure.svg"
            asset.write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" width="80" height="30">'
                '<rect width="60" height="20" fill="#333"/></svg>',
                encoding="utf-8",
            )
            fragment = (
                '<h1>Sample Ω</h1><p>Before <em>diagram</em>.</p>'
                '<p><img src="figure.svg" alt="A dark rectangle."></p>'
                '<ol><li>After the diagram.</li><li>Second item.</li></ol>'
            )
            html = f'<!doctype html><html lang="en"><title>Test</title><body>{fragment}</body></html>'
            pdf = PdfReader(BytesIO(HTML(string=html, base_url=directory).write_pdf(pdf_variant="pdf/ua-1")))
        text, figures, headings = pdf_reading_order(pdf)
        expected = ExpectedOrder(fragment)
        self.assertEqual(compact("".join(text[0])), compact("".join(expected.items)))
        self.assertEqual(figures, [1])
        self.assertEqual(headings, [["/H1"]])

    def test_table_header_associations_are_reproducible(self):
        html = ('<!doctype html><html lang="en"><title>Table</title>'
                '<h1>Example</h1><table><thead><tr><th scope="col">Label</th></tr></thead>'
                '<tbody><tr><td>Value</td></tr></tbody></table></html>')
        first, second = [
            HTML(string=html).write_pdf(pdf_variant="pdf/ua-1", finisher=stabilize_table_headers)
            for _ in range(2)
        ]
        self.assertEqual(first, second)

    def test_source_figure_without_alt_text_fails(self):
        with self.assertRaisesRegex(ValueError, "alt description"):
            ExpectedOrder('<img src="figure.svg" alt="">')
