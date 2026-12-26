"""Regression coverage for local fragments and archive link checks."""

from datetime import date
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from pypdf import PdfWriter
from pypdf.annotations import Link

from check_links import check_public_paths, confirmed_review, local_error, parse_markdown, parse_markdown_text, pdf_external_links, probe


class LocalLinksTest(unittest.TestCase):
    def setUp(self):
        self.directory = TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name).resolve()
        self.page = self.root / "README.md"
        self.page.write_text(
            '# Using `C++`\n\n# Using `C++`\n\n'
            '[lesson][label]\n\n[label]: lesson%20notes/#section\n\n'
            '<a id="custom"></a>\n\n'
            '```md\n[ignore](missing.md)\n```\n',
            encoding="utf-8",
        )
        lesson = self.root / "lesson notes"
        lesson.mkdir()
        self.lesson = lesson / "README.md"
        self.lesson.write_text("## Section\n", encoding="utf-8")
        self.deck = self.root / "deck.pdf"
        writer = PdfWriter()
        writer.add_blank_page(width=100, height=100)
        writer.add_named_destination("Slide 1", 0)
        writer.add_annotation(0, Link(rect=(0, 0, 20, 20), url="https://example.com/"))
        writer.write(self.deck)
        self.tracked = {self.page, self.lesson, self.deck}
        context = patch("check_links.ROOT", self.root)
        context.start()
        self.addCleanup(context.stop)

    def test_github_style_heading_and_explicit_anchor(self):
        self.assertIsNone(local_error(self.page, "#using-c", self.tracked))
        self.assertIsNone(local_error(self.page, "#using-c-1", self.tracked))
        self.assertIsNone(local_error(self.page, "#custom", self.tracked))
        self.assertEqual(local_error(self.page, "#old", self.tracked), "missing Markdown heading or anchor")

    def test_github_style_unicode_and_existing_suffixes(self):
        text = "# Résumé · C++ 2–4 🧪\n# 안녕 世界\n# Item\n# Item-1\n# Item\n"
        _, anchors = parse_markdown_text(text)
        self.assertEqual(anchors, {"résumé--c-24-", "안녕-世界", "item", "item-1", "item-2"})

    def test_reference_style_link_and_encoded_directory(self):
        links, _ = parse_markdown(self.page)
        self.assertEqual(links, ["lesson%20notes/#section"])
        self.assertIsNone(local_error(self.page, links[0], self.tracked))
        self.assertIsNotNone(local_error(self.page, "lesson%20notes/#typo", self.tracked))
        self.assertEqual(local_error(self.page, "../other.md", self.tracked), "missing tracked path")

    def test_published_file_and_bookmark_cannot_disappear(self):
        subprocess.run(["git", "init", "--quiet"], cwd=self.root, check=True)
        subprocess.run(["git", "add", "."], cwd=self.root, check=True)
        published = subprocess.check_output(["git", "write-tree"], cwd=self.root, text=True).strip()

        self.lesson.write_text("## New title\n", encoding="utf-8")
        self.assertEqual(
            check_public_paths(published, self.tracked - {self.deck}),
            [
                "Missing previously published path: deck.pdf",
                "Missing previously published anchor: lesson notes/README.md#section",
            ],
        )

    def test_pdf_page_fragment_and_external_annotation_extraction(self):
        self.assertIsNone(local_error(self.page, "deck.pdf#page=1", self.tracked))
        self.assertEqual(local_error(self.page, "deck.pdf#page=2", self.tracked), "PDF page out of range")
        self.assertIsNone(local_error(self.page, "deck.pdf#nameddest=Slide%201", self.tracked))
        self.assertEqual(local_error(self.page, "deck.pdf#nameddest=missing", self.tracked),
                         "missing PDF named destination")
        self.assertEqual(local_error(self.page, "deck.pdf#nameddest=", self.tracked),
                         "missing PDF named destination")
        self.assertEqual(list(pdf_external_links(self.deck)), [("https://example.com/", "deck.pdf p. 1")])


class ExternalLinksTest(unittest.TestCase):
    def test_403_is_review_and_404_is_missing_after_two_attempts(self):
        url = "https://example.com/"
        for status, expected in [(403, "review"), (404, "missing")]:
            with self.subTest(status=status), patch(
                "check_links.urlopen", side_effect=HTTPError(url, status, "test", None, None)
            ) as opener:
                self.assertEqual(probe(url), (expected, f"HTTP {status}"))
                self.assertEqual(opener.call_count, 2)

    def test_known_external_review_requires_current_date_and_matching_probe(self):
        url = "https://example.com/"
        entry = {"date": "2026-01-01", "probe": "HTTP 403", "learner_route": "Use the notes."}
        reviews = {url: entry}
        self.assertEqual(confirmed_review(url, "HTTP 403", reviews, date(2026, 1, 3)), entry)
        self.assertIsNone(confirmed_review(url, "HTTP 500", reviews, date(2026, 1, 3)))
        self.assertIsNone(confirmed_review(url, "HTTP 403", reviews, date(2026, 4, 2)))
        self.assertIsNone(confirmed_review(url, "HTTP 403", reviews, date(2025, 12, 31)))
        self.assertIsNone(confirmed_review("https://example.org", "HTTP 403", reviews, date(2026, 1, 3)))

    def test_inconsistent_missing_result_is_reviewed(self):
        url = "https://example.com/"
        with patch("check_links.urlopen", side_effect=[
            HTTPError(url, code, "test", None, None) for code in (403, 404)
        ]):
            self.assertEqual(probe(url), ("review", "HTTP 403; HTTP 404"))
