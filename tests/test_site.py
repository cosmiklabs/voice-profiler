import json
from pathlib import Path
import tempfile
import unittest

from voice_profiler.analysis import markdown
from voice_profiler.site import build
from tests.test_citations import PAGES, RECORD, URL, draft


class BuildTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.profile = self.root / "profiles" / "example-studio"
        self.profile.mkdir(parents=True)
        text = markdown(draft(tone='It says "small tools" and avoids *<b>seamless</b>*.'), RECORD, PAGES)
        (self.profile / "profile.md").write_text(text)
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


if __name__ == "__main__":
    unittest.main()
