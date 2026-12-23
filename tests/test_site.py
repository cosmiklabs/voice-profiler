import json
from pathlib import Path
import tempfile
import unittest

from bs4 import BeautifulSoup

from voice_profiler.analysis import markdown
from voice_profiler.guide import blocks, gist, rules
from voice_profiler.site import build
from tests.test_citations import LABELS, PAGES, RECORD, URL, draft


class BuildTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.profile = self.root / "profiles" / "example-studio"
        self.profile.mkdir(parents=True)
        self.draft = draft(tone='It says "small tools" and avoids *<b>seamless</b>*.')
        (self.profile / "profile.md").write_text(markdown(self.draft, RECORD, PAGES))
        (self.profile / "sources.json").write_text(json.dumps(RECORD))

    def test_quotations_link_to_a_dated_source(self):
        build(self.root)
        html = (self.root / "dist" / "profile-example-studio.html").read_text()
        self.assertIn(f'&quot;small tools&quot;<sup><a href="{URL}" title="Source 1: {URL}, read 20 December 2026"', html)
        self.assertIn(f'<figcaption>Source: <a href="{URL}">example.com/about</a>, read 20 December 2026', html)
        self.assertIn("<em>&lt;b&gt;seamless&lt;/b&gt;</em>", html)
        self.assertIn("Not reviewed or endorsed by Example Studio.", html)
        card = (self.root / "dist" / "index.html").read_text()
        self.assertIn(f'<figcaption><a href="{URL}">example.com/about</a>, read 20 December 2026', card)

    def test_a_guide_with_an_uncited_quotation_is_not_published(self):
        path = self.profile / "profile.md"
        path.write_text(path.read_text().replace('tools"[^1]', 'tools"'))
        with self.assertRaisesRegex(ValueError, "example-studio: .*no valid citation"):
            build(self.root)
        self.assertFalse((self.root / "dist").exists())

    def test_every_page_carries_the_disclaimer(self):
        build(self.root)
        pages = list((self.root / "dist").glob("*.html"))
        self.assertEqual(len(pages), 3)
        for path in pages:
            html = path.read_text()
            self.assertIn("not affiliated with or endorsed by any brand shown", html, path.name)
            self.assertIn('href="./disclaimer.html"', html, path.name)
            self.assertIn("mailto:hello@cosmiklabs.org", html, path.name)

    def test_labels_become_filters_and_links(self):
        build(self.root)
        library = (self.root / "dist" / "index.html").read_text()
        self.assertIn('<input type="checkbox" name="industry" value="Retail">', library)
        self.assertNotIn('value="Software"', library)
        self.assertIn('class="card warm"', library)
        html = (self.root / "dist" / "profile-example-studio.html").read_text()
        self.assertIn('href="./index.html?trait=Plain-spoken"', html)

    def test_a_guide_without_labels_is_still_published(self):
        unlabelled = {key: value for key, value in self.draft.items() if key not in LABELS}
        (self.profile / "profile.md").write_text(markdown(unlabelled, RECORD, PAGES))
        build(self.root)
        self.assertIn('class="card unrated"', (self.root / "dist" / "index.html").read_text())

    def test_every_tab_has_a_panel(self):
        build(self.root)
        page = BeautifulSoup((self.root / "dist" / "profile-example-studio.html").read_text(), "html.parser")
        links = page.select("[data-tabs] a")
        self.assertEqual(len(links), 15)
        for link in links:
            self.assertEqual(len(page.select(link["href"])), 1, link)

    def test_search_data_holds_each_guide(self):
        build(self.root)
        script = (self.root / "dist" / "guides.js").read_text()
        data = json.loads(script.removeprefix("window.LIBRARY = ").rstrip(";\n"))
        self.assertEqual([guide["slug"] for guide in data["guides"]], ["example-studio"])
        text = (self.root / "dist" / "text.js").read_text().removeprefix("window.LIBRARY.text = ").rstrip(";\n")
        self.assertIn('"small tools"[^1]', json.loads(text)["example-studio"])


class ReadingTest(unittest.TestCase):
    def test_rules_are_found_in_lists_and_in_prose(self):
        expected = ["Keep it short.", "Name the part."]
        self.assertEqual(rules("Follow these:\n\n- Keep it short.\n- Name the part."), expected)
        self.assertEqual(rules("1. Keep it short. 2. Name the part."), expected)
        self.assertEqual(rules("Keep it short. Name the part."), expected)
        self.assertEqual(rules("Do not shout. It reads as panic. Do not joke."),
                         ["Do not shout. It reads as panic.", "Do not joke."])

    def test_sections_keep_their_headings_and_lists(self):
        self.assertEqual(blocks("**Tutorials**\n- One\n- Two\n\nThen prose."),
                         [("h4", "Tutorials"), ("ul", ["One", "Two"]), ("p", "Then prose.")])

    def test_a_summary_skips_the_preamble_and_keeps_quotations_whole(self):
        self.assertEqual(gist("Reusable structures:\n- A short headline, then one sentence that names the part and the tool."),
                         "A short headline, then one sentence that names the part and the tool.")
        words = ", ".join(['"small, sharp tools"[^1]'] * 20)
        short = gist(f"Observed, recurring: {words}.")
        self.assertLessEqual(len(short), 201)
        self.assertTrue(short.endswith('"small, sharp tools"[^1]…'), short)


if __name__ == "__main__":
    unittest.main()
