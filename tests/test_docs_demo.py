import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
GALLERY = DOCS / "index.html"


class GalleryCoversEveryExample(unittest.TestCase):
    """The gallery drifted once: Diffusers merged but never got a card.

    Every example with layers.json (the sample aside) must have a row and a
    built page, and the header count must agree.
    """

    def setUp(self):
        self.html = GALLERY.read_text()
        self.examples = sorted(
            p.parent.name
            for p in (ROOT / "examples").glob("*/layers.json")
            if p.parent.name != "sample"
        )
        self.cards = sorted(set(re.findall(r'href="demo/([a-z0-9-]+)/index\.html"', self.html)))

    def test_every_example_has_a_card(self):
        self.assertEqual(
            len(self.cards),
            len(self.examples),
            f"{len(self.examples)} examples but {len(self.cards)} gallery cards: "
            f"{sorted(set(self.examples) - set(self.cards))}",
        )

    def test_every_card_has_a_page(self):
        for slug in self.cards:
            with self.subTest(slug=slug):
                self.assertTrue((DOCS / "demo" / slug / "index.html").is_file())

    def test_pages_mark_breaks_in_red(self):
        page = (DOCS / "demo" / "ray" / "index.html").read_text()
        self.assertIn("--break:#b42318", page)
        self.assertIn("Import lines that break the layer rule", page)
        self.assertIn("Each break is one import line", page)

    def test_gallery_marks_breaks_in_red(self):
        self.assertIn("--break:#b42318", self.html)
        self.assertEqual(self.html.count('class="n b"'), len(self.cards))
        self.assertIn("import lines, not components", self.html)

    def test_header_count_matches_the_cards(self):
        shown = re.search(r"<b>(\d+)</b> real projects", self.html)
        self.assertIsNotNone(shown)
        self.assertEqual(int(shown.group(1)), len(self.cards))
        h1 = re.search(r"<h1>(\d+) real codebases", self.html)
        self.assertIsNotNone(h1, "the h1 should open with a numeral")
        self.assertEqual(int(h1.group(1)), len(self.cards))

    def test_gallery_counts_match_the_built_pages(self):
        for slug in self.cards:
            with self.subTest(slug=slug):
                row = re.search(rf'href="demo/{slug}/index\.html">.*?class="n b"><span[^>]*></span>(\d+)<', self.html, re.S)
                title = re.search(r"<title>.*?: (\d+) imports that break", (DOCS / "demo" / slug / "index.html").read_text())
                self.assertEqual(row.group(1), title.group(1))


class ReadmeImagesRender(unittest.TestCase):
    """GitHub README images broke twice: relative and raw URLs both hit raw.githubusercontent.com."""

    PAGES = "https://rivusglobal.github.io/code-strata/img/"

    def test_every_image_is_a_light_pages_file(self):
        readme = (ROOT / "README.md").read_text()
        urls = re.findall(r'(?:src|srcset)="([^"]+)"', readme)
        self.assertTrue(urls)
        for url in urls:
            with self.subTest(url=url):
                self.assertTrue(url.startswith(self.PAGES), url)
                f = DOCS / "img" / url[len(self.PAGES):]
                self.assertTrue(f.is_file())
                self.assertLess(f.stat().st_size, 150_000)

    def test_lists_open_collapsed_after_ten(self):
        tpl = (ROOT / "code_strata" / "templates" / "page.html").read_text()
        self.assertIn("shown = 10", tpl)
        self.assertIn('id="more"', tpl)


if __name__ == "__main__":
    unittest.main()
