import json
from pathlib import Path
import unittest

from voice_profiler.analysis import SECTIONS, markdown
from voice_profiler.citations import cite, problems

URL = "https://example.com/about"
SHOP = "https://example.com/shop"
PAGES = {
    URL: "# About\nWe make small tools for careful people.\n"
         "- Every tool ships with a manual you can read in five minutes , not fifty.",
    SHOP: "Drivers are checked every year² and it's free.",
}
RECORD = {"generated_at": "2026-12-20T03:25:49+00:00", "model": "opus", "urls": [URL, SHOP]}


LABELS = {"industry": "Retail", "type": "Marketing", "traits": ["Warm", "Plain-spoken"],
          "levels": {"playful": 2, "warm": 4, "technical": 1, "promotional": 3}}


def draft(**changes):
    return {
        "brand": "Example Studio",
        **LABELS,
        "summary": "Plain, warm and brief.",
        **{key: f"This part of the guide describes {key} at some length, in words of its own." for key in SECTIONS},
        "excerpts": [{"text": "small tools for careful people", "url": URL, "reading": "Short and specific."}],
        "worked_examples": [{"brief": "Announce a repair.", "copy": "Good as new.", "rationale": "It is brief."}],
        **changes,
    }


class CitationTest(unittest.TestCase):
    def check(self, *expected, record=RECORD, pages=PAGES, edit=lambda text: text, **changes):
        found = problems(edit(markdown(draft(**changes), RECORD, PAGES)), record, pages)
        self.assertEqual(len(found), len(expected), found)
        for problem, part in zip(found, expected):
            self.assertIn(part, problem)

    def test_quotations_get_the_page_they_came_from(self):
        self.assertEqual(cite('It says "small tools" and "it’s free".', PAGES),
                         'It says "small tools"[^1] and "it’s free"[^2].')
        self.assertEqual(cite("It says 'careful people'.", PAGES), 'It says "careful people"[^1].')
        self.assertEqual(cite('"Every tool… in five minutes, not fifty"', PAGES),
                         '"Every tool… in five minutes, not fifty"[^1]')
        self.assertEqual(cite('"checked every year and"', PAGES), '"checked every year and"[^2]')

    def test_invented_citations_are_dropped(self):
        self.assertEqual(cite('"never said this"[^1]', PAGES), '"never said this"')

    def test_a_cited_guide_passes(self):
        self.check(tone='It is direct: "small tools for careful people." Avoid *seamless*.')

    def test_a_quotation_that_is_not_in_the_source_is_refused(self):
        self.check("no valid citation", tone='It says "tools for everyone".')
        self.check("no valid citation", summary='It says "tools for everyone".')

    def test_a_citation_of_the_wrong_or_an_unknown_page_is_refused(self):
        tone = 'It says "small tools".'
        self.check("not on source page 2", tone=tone, edit=lambda text: text.replace('tools"[^1]', 'tools"[^2]'))
        self.check("no valid citation", tone=tone, edit=lambda text: text.replace('tools"[^1]', 'tools"[^9]'))
        self.check("no valid citation", tone=tone, pages=None, edit=lambda text: text.replace('tools"[^1]', 'tools"'))

    def test_an_excerpt_without_its_source_is_refused(self):
        self.check("no valid citation", edit=lambda text: text.replace(f"Source: {URL}", "Source: https://other.example"))

    def test_source_text_without_quotation_marks_is_refused(self):
        copied = "Every tool ships with a manual you can read in five minutes."
        self.check("without quotation marks", tone=copied)
        self.check("without quotation marks", worked_examples=[{"brief": "A.", "copy": copied, "rationale": "B."}])
        self.check("without quotation marks", tone="Source: " + copied)
        self.check("in italics", tone="It says *small tools for careful people*.")

    def test_an_unpaired_quotation_mark_is_refused(self):
        self.check("unpaired", tone='A 7" blade.')

    def test_the_date_and_sources_must_match_the_record(self):
        self.check("different timestamps", "sources and date", "does not match",
                   record={**RECORD, "generated_at": "2026-11-20T03:25:49+00:00", "urls": [URL]})
        self.check("sources and date", edit=lambda text: text.replace("read on 20 December", "read on 21 December"))
        self.check("must hold only", record={**RECORD, "processed_text": "copied"})

    def test_labels_must_come_from_the_known_lists(self):
        self.check("industry", industry="Bakery")
        self.check("levels", levels={**LABELS["levels"], "warm": 6})

    def test_quotations_must_stay_a_small_part_of_the_guide(self):
        self.check("of the guide", tone=' and '.join(['"We make small tools for careful people"'] * 20))


class SavedGuidesTest(unittest.TestCase):
    def test_source_records_hold_no_page_text(self):
        records = sorted(Path(__file__).resolve().parents[1].glob("profiles/*/sources.json"))
        self.assertTrue(records)
        for record in records:
            self.assertEqual(set(json.loads(record.read_text())), {"generated_at", "model", "urls"}, record)


if __name__ == "__main__":
    unittest.main()
