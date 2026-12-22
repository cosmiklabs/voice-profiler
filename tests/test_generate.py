import json
from pathlib import Path
import tempfile
import unittest
from argparse import Namespace
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from unittest.mock import patch

from bs4 import BeautifulSoup

from voice_profiler import cli
from voice_profiler.citations import check, source_text_path
from voice_profiler.scrape import outline
from tests.test_citations import PAGES, URL, draft

EXCERPTS = [{"text": text, "url": URL, "reading": "Short."}
            for text in ("small tools", "careful people", "in five minutes")]
EXAMPLES = [{"brief": "Announce a repair.", "copy": "Good as new.", "rationale": "It is brief."}] * 2
GOOD = draft(tone='It says "small tools".', excerpts=EXCERPTS, worked_examples=EXAMPLES)
BAD = {**GOOD, "tone": 'It says "tools for everyone".'}


class GenerateTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root / "profiles").mkdir()
        (self.root / "prompts").mkdir()
        (self.root / "prompts" / "create-profile.md").write_text("Write a guide.")
        self.guide = self.root / "profiles" / "example-studio" / "profile.md"

    def generate(self, *drafts):
        """Run the command with canned pages and replies. Return the input Claude was sent each time."""
        replies = iter(drafts)
        sent = []

        def claude(args, cwd, prompt=None):
            if args[0] == "auth":
                return {"loggedIn": True, "authMethod": "claude.ai", "apiProvider": "firstParty",
                        "subscriptionType": "max"}
            sent.append(json.loads(prompt.split("\n", 1)[1]))
            return {"structured_output": next(replies)}

        args = Namespace(brand="Example Studio", urls=[URL], force=True, model="opus", no_build=True)
        with patch.object(cli, "ROOT", self.root), patch.object(cli, "collect", return_value=PAGES), \
                patch("voice_profiler.analysis.claude", claude), \
                redirect_stdout(StringIO()), redirect_stderr(StringIO()):
            cli.generate(args)
        return sent

    def test_a_guide_is_saved_with_citations_and_its_page_text_stays_local(self):
        self.assertEqual(len(self.generate(GOOD)), 1)
        self.assertIn('"small tools"[^1]', self.guide.read_text())
        self.assertEqual(check(self.root), ([], 1, 1))
        self.assertEqual({path.name for path in self.guide.parent.iterdir()}, {"profile.md", "sources.json"})

    def test_claude_can_correct_a_rejected_draft_once(self):
        first, second = self.generate(BAD, GOOD)
        self.assertNotIn("problems_to_fix", first)
        self.assertIn("no valid citation", second["problems_to_fix"][0])
        self.assertEqual(check(self.root)[0], [])

    def test_a_new_guide_must_have_labels(self):
        with self.assertRaisesRegex(ValueError, "labels"):
            self.generate({key: value for key, value in GOOD.items() if key != "levels"})
        self.assertFalse(self.guide.exists())

    def test_a_guide_that_still_breaks_the_rules_is_never_saved(self):
        self.generate(GOOD)
        saved = self.guide.read_text(), source_text_path(self.root, "example-studio").read_text()
        with self.assertRaisesRegex(ValueError, "no valid citation"):
            self.generate(BAD, BAD)
        self.assertEqual(saved, (self.guide.read_text(), source_text_path(self.root, "example-studio").read_text()))
        self.assertTrue((self.root / ".local" / "rejected" / "example-studio.md").exists())


class OutlineTest(unittest.TestCase):
    def test_structure_is_kept_and_nested_text_is_not_repeated(self):
        page = BeautifulSoup('<main><h2>Our <em>tools</em></h2><!-- note --><ul><li><p>A 7" blade</p></li>'
                             "<li>Light<ul><li>Very</li></ul></li></ul></main>", "html.parser")
        self.assertEqual(outline(page), "## Our tools\nA 7″ blade\n- Light\n- Very")

    def test_a_long_page_is_cut_at_the_end_of_a_line(self):
        page = BeautifulSoup("".join(f"<p>Paragraph number {n} of this page.</p>" for n in range(1000)), "html.parser")
        text = outline(page)
        self.assertLessEqual(len(text), 10_000)
        self.assertTrue(text.endswith("of this page."))


if __name__ == "__main__":
    unittest.main()
