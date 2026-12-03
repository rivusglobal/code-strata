import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
GALLERY = DOCS / "index.html"


class GalleryCoversEveryExample(unittest.TestCase):
    """The gallery drifted once: Diffusers merged but never got a card.

    Every example with layers.json (the sample aside) must have a card, a
    built page and a ring still, and the header count and stats must agree.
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

    def test_every_card_has_a_page_and_a_still(self):
        for slug in self.cards:
            with self.subTest(slug=slug):
                self.assertTrue((DOCS / "demo" / slug / "index.html").is_file())
                self.assertTrue((DOCS / "demo" / slug / "ring.webp").is_file())

    def test_pages_mark_breaks_in_red(self):
        page = (DOCS / "demo" / "ray" / "index.html").read_text()
        self.assertIn("--red:#FF6B6B", page)
        self.assertIn("import lines that break the layer rule, from", page)
        self.assertIn("Each break is one import line", page)

    def test_gallery_marks_breaks_in_red(self):
        self.assertIn(".count b { color: #FF6B6B;", self.html)
        self.assertEqual(self.html.count('class="improvable">one line each'), len(self.cards))
        self.assertIn("import lines, not components", self.html)

    def test_header_count_matches_the_cards(self):
        shown = re.search(r"<b>(\d+)</b>real projects", self.html)
        self.assertIsNotNone(shown)
        self.assertEqual(int(shown.group(1)), len(self.cards))
        h1 = re.search(r"<h1>(\d+) real codebases,", self.html)
        self.assertIsNotNone(h1, "the h1 should open with a numeral")
        self.assertEqual(int(h1.group(1)), len(self.cards))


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

    def test_big_graphs_open_on_the_breaks_only(self):
        for name in ("radial", "layers"):
            tpl = (ROOT / "code_strata" / "templates" / f"{name}_template.html").read_text()
            self.assertIn("if (G.edges.length > 300) mode(true);", tpl)
            self.assertIn('id="more"', tpl)


if __name__ == "__main__":
    unittest.main()
