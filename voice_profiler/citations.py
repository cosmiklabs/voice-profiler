"""Attach citations to quotations, and refuse guides that quote without one.

Double quotation marks are reserved for a brand's exact words. Each quotation is followed by
a footnote marker, [^n], for the nth source page. The guide's timestamp dates every citation.
"""
from datetime import datetime, timezone
import json
import re

from .labels import label_problems

MAX_QUOTE = 40    # words in one quotation
MAX_SHARE = .25   # quoted words as a share of the guide
COPIED_RUN = 8    # consecutive source words that count as copying when they are not quoted
RECORD_FIELDS = {"generated_at", "model", "urls"}

QUOTE = re.compile(r'["“]([^"“”]+)["”](?:\[\^(\d+)\])?')
SINGLE = re.compile(r"(?<!\w)['‘](?=\w)([^'‘’\"]*(?:\w['’]\w[^'‘’\"]*)*)['’](?!\w)")
ITALIC = re.compile(r"(?<![\w*])\*([^\s*][^*\n]*)\*(?![\w*])")
MARKER = re.compile(r"\[\^\d+\]")
GAP = re.compile(r"…|\.\.\.|\[[^\]]*\]")   # an omission or an editor's insertion
PLAIN = str.maketrans({"‘": "'", "’": "'", "–": "-",
                       **dict.fromkeys("⁰¹²³⁴⁵⁶⁷⁸⁹", " ")})   # superscript note numbers
WORD = re.compile(r"[^\W_]+(?:'[^\W_]+)*")


def words(text):
    return WORD.findall(text.translate(PLAIN).lower())


def appears(quote, page):
    """Whether each part of a quotation appears, word for word and in order, in a page's words."""
    parts = [part for part in map(words, GAP.split(quote)) if part]
    position = 0
    for part in parts:
        start = next((i for i in range(position, len(page) - len(part) + 1)
                      if page[i:i + len(part)] == part), None)
        if start is None:
            return False
        position = start + len(part)
    return bool(parts)


def cite(text, pages):
    """Mark each quotation with the page it came from. Unmatched quotations stay unmarked."""
    sources = [words(page) for page in pages.values()]

    def source(quote):
        return next((n for n, page in enumerate(sources, 1) if appears(quote, page)), None)

    def mark(match):
        number = source(match[1])
        return match[0] + (f"[^{number}]" if number else "")

    def promote(match):
        return f'"{match[1]}"' if source(match[1]) else match[0]

    def paragraph(text):
        # Single-quoted source text is still a quotation, unless it sits inside another one.
        parts = re.split(r'(["“][^"“”]+["”])', text)
        parts[::2] = [SINGLE.sub(promote, part) for part in parts[::2]]
        return QUOTE.sub(mark, "".join(parts))

    return "".join(map(paragraph, re.split(r"(\n\s*\n)", MARKER.sub("", text))))


def read_date(stamp):
    date = datetime.fromisoformat(stamp).astimezone(timezone.utc)
    return f"{date.day} {date:%B %Y}"


def sources_section(record):
    """The end of every guide: when the pages were read, and what each footnote number means."""
    notes = "\n".join(f"[^{n}]: {url}" for n, url in enumerate(record["urls"], 1))
    return f"## Sources\n\nAll quotations are from these pages, read on {read_date(record['generated_at'])}.\n\n{notes}\n"


def split_guide(text):
    front, body = text.removeprefix("---\n").split("\n---\n", 1)
    meta = {key: json.loads(value) for key, value in (line.split(": ", 1) for line in front.splitlines())}
    return meta, body


def problems(text, record, pages=None):
    """List every reason a guide may not be saved or published.

    Pass the source pages when this machine has them. Without them the format is still checked,
    but not whether a quotation is accurate or whether unquoted text was copied.
    """
    if set(record) != RECORD_FIELDS:
        return ["sources.json must hold only " + ", ".join(sorted(RECORD_FIELDS))]
    try:
        meta, body = split_guide(text)
        ending = sources_section(record)
    except (TypeError, ValueError):
        return ["the front matter or the timestamp cannot be read"]
    found = label_problems(meta)
    urls = record["urls"]
    if meta.get("generated_at") != record["generated_at"]:
        found.append("the guide and sources.json have different timestamps")
    if not body.endswith("\n\n" + ending):
        found.append("the guide does not end with the sources and date from sources.json")
    body = body.removesuffix(ending)
    if pages is not None and list(pages) != urls:
        found.append("the saved page text does not match the URLs in sources.json")
        pages = None
    flat = [words(page) for page in pages.values()] if pages else []
    copied = set()
    for tokens in flat:
        copied.update(tuple(tokens[i:i + COPIED_RUN]) for i in range(len(tokens) - COPIED_RUN + 1))

    quoted = 0

    def verify(quote, number):
        nonlocal quoted
        length = len(quote.split())
        quoted += length
        label = f'"{quote[:80]}"'
        if length > MAX_QUOTE:
            found.append(f"{label} is longer than {MAX_QUOTE} words")
        if not number or not 1 <= int(number) <= len(urls):
            found.append(f"{label} has no valid citation")
        elif flat and not appears(quote, flat[int(number) - 1]):
            found.append(f"{label} is not on source page {number}")

    section = ""
    blocks = re.split(r"\n\s*\n", body.strip())
    for value in (meta.get("brand", ""), meta.get("summary", "")):
        blocks.insert(0, value)
    for block, following in zip(blocks, [*blocks[1:], ""]):
        if re.fullmatch(r"Source: https?://\S+", block):
            continue
        if block.startswith("## "):
            section = block[3:]
        if block.startswith(">") and not section.startswith("Worked examples"):
            url = following.removeprefix("Source: ")
            verify(block.lstrip("> "), urls.index(url) + 1 if url in urls else None)
            continue
        for quote, number in QUOTE.findall(block):
            verify(quote, number)
        rest = QUOTE.sub(" | ", block)
        if re.search(r'["“”]', rest):
            found.append(f"unpaired quotation mark in: {block[:80]}")
        for phrase in SINGLE.findall(rest):
            if any(appears(phrase, page) for page in flat):
                found.append(f"'{phrase[:80]}' is quoted from a source without a citation")
        for phrase in ITALIC.findall(rest):
            if len(words(phrase)) > 2 and any(appears(phrase, page) for page in flat):
                found.append(f"*{phrase[:80]}* is source text in italics; quote it instead")
        for passage in rest.split("|"):
            tokens = words(passage)
            end = 0
            for i in range(len(tokens) - COPIED_RUN + 1):
                if i >= end and tuple(tokens[i:i + COPIED_RUN]) in copied:
                    end = i + COPIED_RUN
                    found.append("copied from a source without quotation marks: " + " ".join(tokens[i:end]))
    total = len(body.split())
    if quoted > MAX_SHARE * total:
        found.append(f"quotations are {quoted / total:.0%} of the guide; the limit is {MAX_SHARE:.0%}")
    return list(dict.fromkeys(found))   # the summary appears twice in a guide


def source_text_path(root, slug):
    return root / ".local" / "source-text" / f"{slug}.json"


def source_text(root, slug, generated_at):
    """Return the page text read for this guide, if this machine kept it."""
    path = source_text_path(root, slug)
    if not path.exists():
        return None
    data = json.loads(path.read_text())
    return data["pages"] if data.get("generated_at") == generated_at else None


def check(root, local=None):
    """Check every guide under root. Return the problems, guide count and count compared with page text."""
    found = []
    guides = sorted((root / "profiles").glob("*/"))
    compared = 0
    for directory in guides:
        slug = directory.name
        try:
            text = (directory / "profile.md").read_text()
            record = json.loads((directory / "sources.json").read_text())
            pages = source_text(local or root, slug, record.get("generated_at"))
        except (OSError, ValueError) as error:
            found.append(f"{slug}: {error}")
            continue
        compared += pages is not None
        found += [f"{slug}: {problem}" for problem in problems(text, record, pages)]
    return found, len(guides), compared
