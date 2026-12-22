"""Read a saved guide into the parts its web page needs."""
import json
import re

from .analysis import SECTIONS
from .citations import read_date, split_guide

ITEM = re.compile(r"(?:[-•]|\d{1,2}[.)])\s+")
NUMBER = re.compile(r"(?:^|(?<=\s))(\d{1,2})[.)]\s+")
SUBHEADING = re.compile(r"\*\*[^*]+\*\*:?")
SENTENCE_GAP = re.compile(r"\s+(?=[\"“*]*[A-Z])")
SENTENCE_END = re.compile(r"(?<!e\.g)(?<!i\.e)(?<!vs)(?<!No)[.?!][\"”*)]*(?:\[\^\d+\])?$")
PREAMBLE = re.compile(r"(?:These are impressions[^.]*\.|(?:Observed|Recurring|Reusable)\b[^:.]*[:.])\s*(?:\([a1]\)\s*)?")
ITEM_GAP = re.compile(r"[,;] |(?<=\]) ")
PROHIBITION = re.compile(r"(?:Do not|Don['’]t|Never|Avoid)\b")


def whole(text):
    """Whether text ends outside any quotation, emphasis or parentheses."""
    return text.count('"') % 2 == text.count("*") % 2 == 0 and text.count("(") == text.count(")")


def sentences(text):
    """Split prose into sentences, but never inside a quotation, emphasis or parentheses."""
    parts = []
    start = 0
    for gap in SENTENCE_GAP.finditer(text):
        before = text[start:gap.start()]
        if SENTENCE_END.search(before) and whole(before):
            parts.append(before)
            start = gap.end()
    return [*parts, text[start:]]


def paragraphs(text, length=320):
    """Break a long run of prose into shorter paragraphs."""
    found = [""]
    for sentence in sentences(text):
        if len(found[-1]) > length and len(sentence) > 60:
            found.append("")
        found[-1] = (found[-1] + " " + sentence).strip()
    return found


def rules(text):
    """Split a rules section into its rules. Guides write these as lists or as prose."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if len(lines) == 1 and NUMBER.match(lines[0]):
        steps = []
        for match in NUMBER.finditer(lines[0]):
            if int(match[1]) == len(steps) + 1:
                steps.append(match)
        ends = [match.start() for match in steps[1:]] + [len(lines[0])]
        return [lines[0][match.end():end].strip() for match, end in zip(steps, ends)]
    if any(map(ITEM.match, lines)):
        found = []
        for line in lines:
            if ITEM.match(line):
                found.append(ITEM.sub("", line, count=1))
            elif found:
                found[-1] += " " + line
            elif not line.endswith(":"):   # a line that only introduces the list adds nothing
                found.append(line)
        return found
    found = []
    for sentence in sentences(" ".join(lines)):
        # In a list of prohibitions, any other sentence explains the one before it.
        if found and PROHIBITION.match(found[0]) and not PROHIBITION.match(sentence):
            found[-1] += " " + sentence
        else:
            found.append(sentence)
    return found


def blocks(text):
    """Split a section into ("p" or "h4", text) and ("ul" or "ol", items) blocks."""
    found = []
    for line in text.splitlines():
        nested = line.startswith("  ")
        line = line.strip()
        marker = ITEM.match(line)
        if marker:
            kind = "ol" if marker[0][0].isdigit() else "ul"
            if not found or found[-1][0] not in ("ul", "ol") or (found[-1][0] != kind and not nested):
                found.append((kind, []))
            found[-1][1].append(line[marker.end():])
        elif SUBHEADING.fullmatch(line):
            found.append(("h4", line.strip("*:")))
        elif line:
            found += [("p", part) for part in paragraphs(line)]
    return found


def gist(text, least=60, most=200):
    """Shorten a section to a sentence or two that say something about the voice."""
    found = ""
    for kind, content in blocks(text):
        for part in [] if kind == "h4" else [content] if kind == "p" else content:
            for sentence in sentences(PREAMBLE.sub("", part.replace("**", ""))):
                if not sentence or sentence.endswith(":"):
                    continue
                found = f"{found} {sentence[0].upper()}{sentence[1:]}".strip()
                if len(found) < least:
                    continue
                # Shorten a long list between items, so no quotation loses its citation.
                ends = [gap.start() for gap in ITEM_GAP.finditer(found) if whole(found[:gap.start()])]
                if len(found) > most and ends and ends[0] < most:
                    found = found[:max(end for end in ends if end < most)] + "…"
                return found
    return found


def read_guide(path):
    """Load a profile.md and the sources.json beside it."""
    meta, body = split_guide(path.read_text())
    record = json.loads(path.with_name("sources.json").read_text())
    chapters = {}
    for part in re.split(r"^## ", body, flags=re.M)[1:]:
        heading, _, text = part.partition("\n")
        chapters[heading.split(" · ")[0]] = text.strip()
    excerpts = re.findall(r"^> ([^\n]+)\n\nSource: (\S+)\n\nWhat to notice: (.+?)(?=\n\n> |\Z)",
                          chapters.get("Illustrative excerpts", ""), re.M | re.S)
    examples = re.findall(r"^Brief: (.+?)\n\n> (.+?)\n\nWhy it fits: (.+?)(?=\n\nBrief: |\Z)",
                          chapters.get("Worked examples", ""), re.M | re.S)
    return {
        "industry": None, "type": None, "traits": [], "levels": {},
        **meta,
        "slug": path.parent.name,
        "file": f"profile-{path.parent.name}.html",
        "model": record["model"],
        "urls": record["urls"],
        "read": read_date(record["generated_at"]),
        "body": body.strip(),
        "sections": {key: chapters.get(heading, "") for key, heading in SECTIONS.items()},
        "excerpts": excerpts,
        "examples": examples,
    }
