import json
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
        pages = {c: (DOCS / "demo" / c / "index.html").read_text() for c in self.cards}
        self.maps = [c for c in self.cards if '"map": true' in pages[c]]
        self.rules = [c for c in self.cards if c not in self.maps]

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
        self.assertEqual(self.html.count('class="n b"'), len(self.rules))
        self.assertIn("import lines, not components", self.html)

    def test_header_count_matches_the_cards(self):
        shown = re.search(r"<b>(\d+)</b> real projects", self.html)
        self.assertIsNotNone(shown)
        self.assertEqual(int(shown.group(1)), len(self.cards))
        h1 = re.search(r"<h1>(\d+) well-known codebases", self.html)
        self.assertIsNotNone(h1, "the h1 should open with a numeral")
        self.assertEqual(int(h1.group(1)), len(self.cards))

    def test_gallery_counts_match_the_built_pages(self):
        for slug in self.rules:
            with self.subTest(slug=slug):
                row = re.search(rf'<td class="proj"><a href="demo/{slug}/index\.html">.*?class="n b">(\d+)<', self.html, re.S)
                title = re.search(r"<title>.*?: (\d+) imports that break", (DOCS / "demo" / slug / "index.html").read_text())
                self.assertEqual(row.group(1), title.group(1))


    def test_every_rule_page_quotes_the_projects_rule(self):
        site = {p["dir"]: p for p in json.loads((DOCS / "site.json").read_text())}
        for slug in self.rules:
            with self.subTest(slug=slug):
                cfg = json.loads((ROOT / "examples" / site[slug]["example"] / "layers.json").read_text())
                self.assertTrue(cfg.get("rule"), "no quoted rule: draw it as a map")
                self.assertRegex(cfg.get("source", ""), r"/(blob|tree)/[0-9a-f]{7,40}/")

    def test_maps_judge_nothing(self):
        self.assertTrue(self.maps)
        for slug in self.maps:
            with self.subTest(slug=slug):
                card = re.search(rf'<a href="demo/{slug}/index\.html" class="shot">.*?</a>', self.html).group(0)
                row = re.search(rf'<td class="proj"><a href="demo/{slug}/.*?</tr>', self.html).group(0)
                self.assertNotRegex(card + row, r'(?i)break|<em>|class="n b"')
                page = (DOCS / "demo" / slug / "index.html").read_text()
                self.assertIn(": how its parts import each other | code-strata</title>", page)
                self.assertIn('"viol": 0', page)

    def test_one_list_ordered_by_stars_and_every_page_says_what_it_is(self):
        site = {p["dir"]: p for p in json.loads((DOCS / "site.json").read_text())}
        order = re.findall(r'<td class="proj"><a href="demo/([a-z0-9-]+)/', self.html)
        self.assertEqual(sorted(order), self.cards)
        self.assertEqual(order, sorted(order, key=lambda d: -site[d]["stars"]))
        for slug in order:
            with self.subTest(slug=slug):
                meta = re.search(r"M = (\{.*\});\n", (DOCS / "demo" / slug / "index.html").read_text()).group(1)
                self.assertTrue(json.loads(meta)["about"].startswith(site[slug]["about"]))
                self.assertIn("(read 20", json.loads(meta)["about"])


class CheckYourOwnRepo(unittest.TestCase):
    LINES = ["/plugin marketplace add rivusglobal/code-strata", "/plugin install code-strata@rivusglobal",
             "Use the code-strata skill to check the layers of this repo. Show me the layers.json before you build."]

    def test_demo_pages_and_gallery_give_the_readme_lines(self):
        readme = (ROOT / "README.md").read_text()
        pages = [GALLERY, DOCS / "sample" / "index.html", *DOCS.glob("demo/*/index.html")]
        for line in self.LINES:
            self.assertIn(line, readme)
            for page in pages:
                with self.subTest(page=page, line=line):
                    self.assertIn(line, page.read_text())

    def test_cli_built_pages_do_not_carry_it(self):
        for page in ROOT.glob("examples/*/strata.html"):
            with self.subTest(page=page):
                self.assertNotIn(self.LINES[0], page.read_text())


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
