import json
import re
from html import escape
from pathlib import Path
from urllib.parse import quote, urlencode, urlsplit

from .analysis import SECTIONS
from .citations import check
from .guide import blocks, gist, read_guide, rules
from .labels import INDUSTRIES, LEVELS, TRAITS, TYPES

# Change these if you publish your own library.
CONTACT = "hello@cosmiklabs.org"
REPOSITORY = "https://github.com/cosmiklabs/voice-profiler"

DISCLAIMER = Path(__file__).resolve().parents[1] / "DISCLAIMER.md"
ASSETS = Path(__file__).with_name("assets")
TOPICS = {
    "tone": "Tone",
    "audience": "Audience",
    "context": "Where it appears",
    "patterns": "Copy patterns",
    "rhythm": "Sentence rhythm",
    "person": "Person and pronouns",
    "vocabulary": "Vocabulary",
    "syntax": "Fragments and questions",
    "benefits": "Benefits and features",
    "specificity": "Concrete and abstract",
}
SORTS = {"name": "Name", **{level: f"Most {level}" for level in LEVELS}, "plain": "Least promotional",
         "sources": "Most sources"}

ICONS = {
    "search": '<circle cx="7" cy="7" r="4.75"/><path d="m10.5 10.5 3.75 3.75"/>',
    "grid": '<path d="M2 2h5v5H2zM9 2h5v5H9zM2 9h5v5H2zM9 9h5v5H9z"/>',
    "list": '<path d="M2 3.5h12M2 8h12M2 12.5h12"/>',
    "filter": '<path d="M1.5 4h13M4 8h8M6.5 12h3"/>',
    "copy": '<path d="M5.5 5.5h8v8h-8z"/><path d="M10.5 5.5v-3h-8v8h3"/>',
    "theme": '<circle cx="8" cy="8" r="5.75"/><path d="M8 2.25v11.5a5.75 5.75 0 0 0 0-11.5z" fill="currentColor"/>',
    "do": '<path d="m3 8.5 3.25 3.25L13 5"/>',
    "dont": '<path d="m4 4 8 8M12 4l-8 8"/>',
    "back": '<path d="M13.5 8h-11M7 3.5 2.5 8 7 12.5"/>',
}


def icon(name):
    return f'<svg class="icon" viewBox="0 0 16 16" aria-hidden="true">{ICONS[name]}</svg>'


def inline(text, urls=(), date=""):
    """Render emphasis, links and code, and turn each citation marker into a link to its source."""
    def cite(match):
        number = int(match[1])
        url = escape(urls[number - 1])
        label = f"Source {number}: {url}, read {date}"
        return f'<sup><a href="{url}" title="{label}" aria-label="{label}">{number}</a></sup>'

    rendered = []
    for i, part in enumerate(re.split(r"`([^`\n]+)`", text)):
        part = escape(part)
        if i % 2:
            rendered.append(f"<code>{part}</code>")
            continue
        part = re.sub(r"\[([^\]\n]+)\]\(((?:https://|mailto:)[^)\s]+)\)", r'<a href="\2">\1</a>', part)
        part = re.sub(r"\*\*(\S[^\n]*?)\*\*", r"<strong>\1</strong>", part)
        rendered.append(re.sub(r"(?<![\w*])\*([^\s*][^*\n]*)\*(?![\w*])", r"<em>\1</em>", part))
    return re.sub(r"\[\^(\d+)\]", cite, "".join(rendered))


def source_link(url, text=None):
    if text is None:
        text = urlsplit(url).netloc.removeprefix("www.") + urlsplit(url).path.rstrip("/")
    return f'<a href="{escape(url)}">{escape(text)}</a>'


def cited(guide, text):
    return inline(text, guide["urls"], guide["read"])


def prose(guide, text):
    rendered = []
    for kind, content in blocks(text):
        if isinstance(content, list):
            content = "".join(f"<li>{cited(guide, item)}</li>" for item in content)
        else:
            content = cited(guide, content)
        rendered.append(f"<{kind}>{content}</{kind}>")
    return "".join(rendered)


def plural(count, noun):
    return f"{count} {noun}" + ("" if count == 1 else "s")


def href(guide):
    return "./" + quote(guide["file"])


def name_style(guide):
    """Set a brand's name by its levels: promotional is heavier, playful and warm are wider."""
    levels = guide["levels"]
    if not levels:
        return ""
    weight = 300 + 120 * levels["promotional"]
    width = 75 + 50 * (levels["playful"] + levels["warm"] - 2) / 8
    return f' style="--weight:{weight};--width:{width:.0f}%"'


def hue(guide):
    """The colour of a guide's strongest quality. How promotional it is shows in the type instead."""
    levels = guide["levels"]
    return max(LEVELS[:3], key=levels.get) if levels else "unrated"


def meters(guide):
    rows = "".join(
        f'<div class="{level}"><dt>{level.capitalize()}</dt>'
        f'<dd><span class="meter" style="--level:{guide["levels"][level]}" aria-hidden="true"></span>'
        f'<span class="number">{guide["levels"][level]}<span class="hidden"> out of 5</span></span></dd></div>'
        for level in LEVELS if guide["levels"])
    return f'<dl class="meters">{rows}</dl>' if rows else ""


def tags(guide, linked=False):
    labels = [("industry", guide["industry"]), ("type", guide["type"]), *(("trait", t) for t in guide["traits"])]
    return "".join(
        f'<li><a href="./index.html?{escape(urlencode({key: value}))}">{escape(value)}</a></li>' if linked
        else f"<li>{escape(value)}</li>"
        for key, value in labels if value and (linked or key == "trait"))


def copy_button(label, text, style=""):
    return (f'<div class="copier"><button type="button" class="button {style}" data-copy>{icon("copy")}{label}</button>'
            f'<textarea hidden readonly aria-label="Text to copy">{escape(text)}</textarea></div>')


FOOTER = ('<footer><p>voice-profiler is not affiliated with or endorsed by any brand shown. '
          'Brand names and trademarks belong to their owners. Each guide is generated by AI from public pages '
          'on the date shown, and may be inaccurate or out of date. Quotations link to their sources. '
          'To ask for a correction or removal, email '
          f'<a href="mailto:{CONTACT}">{CONTACT}</a>.</p>'
          f'<p class="links"><a href="{REPOSITORY}">Source code</a>'
          '<a href="./disclaimer.html">Disclaimer</a></p></footer>')

FINDER = (f'<dialog id="finder" aria-label="Find a guide"><div class="field">{icon("search")}'
          '<input type="search" aria-label="Search every guide" placeholder="Search brands, traits or phrases" '
          'autocomplete="off" spellcheck="false"><button type="button" class="quiet" data-close>Close</button></div>'
          '<p class="hidden" role="status"></p><ul></ul></dialog>')


def layout(title, content, library=False):
    # The library has its own search box. Other pages open one from the header.
    find = "" if library else (f'<button type="button" class="find" data-find>{icon("search")}'
                               '<span>Find a guide</span><kbd>/</kbd></button>')
    # Applied before the first paint, so a saved theme never flashes.
    start = ("document.documentElement.classList.add('js');"
             "try{document.documentElement.dataset.theme=localStorage.getItem('theme')||''}catch{}")
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{escape(title)} · voice-profiler</title>'
            '<meta name="description" content="AI-generated guides to how brands write, '
            'with short, cited quotations from their public pages.">'
            '<link rel="icon" href="./icon.svg" type="image/svg+xml">'
            '<link rel="preload" href="./mona-sans.woff2" as="font" type="font/woff2" crossorigin>'
            f'<link rel="stylesheet" href="./library.css"><script>{start}</script>'
            '<script src="./site.js" defer></script></head>'
            '<body><a class="skip" href="#main">Skip to content</a>'
            '<header class="top"><a class="wordmark" href="./index.html">voice-profiler</a>'
            f'<div class="tools">{find}<button type="button" class="square" data-theme-toggle '
            f'aria-label="Switch between light and dark">{icon("theme")}</button></div></header>'
            f'<main id="main">{content}</main>{FOOTER}'
            f'{"" if library else FINDER}<div id="toast" role="status"></div></body></html>')


def options(kind, name, values, guides):
    """Filter choices for the labels in use, each with the number of guides it would show."""
    used = [value for value in values if any(value == g.get(name) or value in g["traits"] for g in guides)]
    return "".join(f'<label><input type="{kind}" name="{name}" value="{escape(value)}">'
                   f'<span>{escape(value)}</span><output></output></label>' for value in used)


def library_page(guides):
    if not guides:
        return layout("Library", '<div class="intro"><h1>Voice library</h1><p>No guides yet. Write your first one '
                                 'with <code>voice-profiler generate nike</code>.</p></div>', library=True)
    cards = []
    for guide in guides:
        sample = ""
        if guide["excerpts"]:
            text, url, _ = guide["excerpts"][0]
            sample = (f'<figure><blockquote>{escape(text)}</blockquote>'
                      f'<figcaption>{source_link(url)}, read {guide["read"]}</figcaption></figure>')
        kind = " · ".join(filter(None, (guide["industry"], guide["type"])))
        cards.append(
            f'<li class="card {hue(guide)}" data-slug="{escape(guide["slug"])}">'
            f'<p class="kind">{escape(kind)}</p>'
            f'<h2 class="voice"{name_style(guide)}><a href="{href(guide)}">{escape(guide["brand"])}</a></h2>'
            f'{sample}<p class="match" hidden></p>'
            f'<ul class="traits">{tags(guide)}</ul>{meters(guide)}</li>')
    sorts = "".join(f'<option value="{key}">{label}</option>' for key, label in SORTS.items())
    content = (
        '<div class="intro"><h1>Voice library</h1>'
        f'<p>How {plural(len(guides), "brand voice")} work on the page, with every quote linked to its source.</p></div>'
        '<form id="library" role="search" aria-label="Guides">'
        f'<div class="bar"><div class="field">{icon("search")}'
        '<input type="search" name="q" aria-label="Search every guide" '
        'placeholder="Search brands, traits or phrases" autocomplete="off" spellcheck="false"><kbd>/</kbd></div>'
        f'<button type="button" class="button outline" id="show-filters" aria-expanded="false" '
        f'aria-controls="filters">{icon("filter")}<span>Filters</span></button>'
        f'<label class="sort"><span>Sort by</span><select name="sort">{sorts}</select></label>'
        '<fieldset class="switch" id="view"><legend class="hidden">View</legend>'
        f'<label title="Cards"><input type="radio" name="view" value="" checked>{icon("grid")}'
        '<span class="hidden">Cards</span></label>'
        f'<label title="List"><input type="radio" name="view" value="list">{icon("list")}'
        '<span class="hidden">List</span></label></fieldset></div>'
        '<div class="filters" id="filters">'
        '<fieldset class="choices"><legend>Written for</legend>'
        '<label><input type="radio" name="type" value="" checked><span>Everything</span><output></output></label>'
        f'{options("radio", "type", TYPES, guides)}</fieldset>'
        f'<fieldset class="choices"><legend>Industry</legend>{options("checkbox", "industry", INDUSTRIES, guides)}</fieldset>'
        f'<fieldset class="chips"><legend>Traits</legend>{options("checkbox", "trait", TRAITS, guides)}</fieldset>'
        '</div></form>'
        '<section class="results" aria-label="Guides" tabindex="-1"><div class="summary"><p id="count" role="status">'
        f'{plural(len(guides), "guide")}</p><div id="active"></div></div>'
        f'<ul class="cards">{"".join(cards)}</ul>'
        '<nav class="pager" aria-label="Pages" hidden></nav>'
        '<div class="empty" hidden><h2>No guides match</h2><p>Try a shorter search, or remove a filter.</p>'
        '<button type="button" class="button" data-clear>Clear search and filters</button></div>'
        '<p class="key">Each name is set by its levels. More promotional voices are heavier, and more playful or warm '
        'ones are wider. A card’s color shows which is strongest: '
        '<span class="playful">playful</span>, <span class="warm">warm</span> or '
        '<span class="technical">technical</span>. '
        'Levels are an AI reading of a few pages, not a measurement.</p></section>')
    return layout("Library", f'<div class="library">{content}</div>', library=True)


def model_name(model):
    """Turn claude-opus-5-6 into Opus 5.6, and opus into Opus."""
    family, *version = model.removeprefix("claude-").split("-")
    return " ".join([family.capitalize(), ".".join(version)]).strip()


def similar(guide, guides, count=3):
    """The guides with the closest levels, then the most traits in common."""
    def distance(other):
        gap = sum(abs(guide["levels"][level] - other["levels"][level]) for level in LEVELS)
        return gap - len(set(guide["traits"]) & set(other["traits"]))

    rated = [other for other in guides if other is not guide and other["levels"]]
    return sorted(rated, key=distance)[:count] if guide["levels"] else []


def rule_list(guide, kind, items):
    return f'<ul class="rules {kind}">' + "".join(
        f"<li>{icon(kind)}<span>{cited(guide, item)}</span></li>" for item in items) + "</ul>"


def profile_page(guide, guides):
    brand = escape(guide["brand"])
    sections = guide["sections"]
    dos = rules(sections["rules"])
    donts = rules(sections["constraints"])
    pages = plural(len(guide["urls"]), "source page")

    lead = ""
    if guide["excerpts"]:
        text, url, note = guide["excerpts"][0]
        lead = (f'<figure class="lead"><blockquote>{escape(text)}</blockquote>'
                f'<figcaption>{source_link(url)}, read {guide["read"]}</figcaption>'
                f'<p>{cited(guide, note)}</p></figure>')
    close = "".join(f'<li class="{hue(other)}"><a href="{href(other)}"><span class="voice"{name_style(other)}>'
                    f'{escape(other["brand"])}</span><span>{escape(", ".join(other["traits"]))}</span></a></li>'
                    for other in similar(guide, guides))
    topics = "".join(f'<li><h3><a href="#{key}">{label}</a></h3>'
                     f'<p>{cited(guide, gist(sections[key]))}</p></li>'
                     for key, label in TOPICS.items() if sections[key])
    overview = (
        lead
        + '<div class="heading"><h2>Start here</h2><a href="#rules">See every rule</a></div>'
        + f'<div class="pair">{rule_list(guide, "do", dos[:3])}{rule_list(guide, "dont", donts[:3])}</div>'
        + f'<h2>How the voice works</h2><ul class="topics">{topics}</ul>'
        + (f'<h2>Closest voices</h2><ul class="close">{close}</ul>' if close else ""))

    checklist = "\n".join(["Do:", *("- " + rule for rule in dos), "", "Don’t:", *("- " + rule for rule in donts), "",
                           f"Quotations are from these pages, read on {guide['read']}:",
                           *(f"[^{n}]: {url}" for n, url in enumerate(guide["urls"], 1))])
    rule_page = (
        f'<div class="heading"><h2>Rules for writing this way</h2>{copy_button("Copy rules", checklist, "outline")}</div>'
        '<div class="pair">'
        f'<section><h3>Do</h3>{rule_list(guide, "do", dos)}</section>'
        f'<section><h3>Don’t</h3>{rule_list(guide, "dont", donts)}</section></div>')

    voice = ('<div class="reader"><nav class="topic-list" data-tabs aria-label="Parts of the voice">'
             + "".join(f'<a href="#{key}">{label}</a>' for key, label in TOPICS.items())
             + '</nav><div>'
             + "".join(f'<section id="{key}" class="prose"><h2>{SECTIONS[key]}</h2>{prose(guide, sections[key])}</section>'
                       for key in TOPICS) + '</div></div>')

    quotes = "".join(f'<figure><blockquote>{escape(text)}</blockquote>'
                     f'<figcaption>Source: {source_link(url)}, read {guide["read"]}</figcaption>'
                     f'<p>{cited(guide, note)}</p></figure>' for text, url, note in guide["excerpts"])
    briefs = "".join(
        f'<li><div class="brief"><h3>Brief</h3><p>{cited(guide, brief)}</p></div>'
        f'<div class="copy"><h3>Copy</h3><p>{cited(guide, copy)}</p></div>'
        f'<div class="why"><h3>Why it fits</h3><p>{cited(guide, why)}</p></div></li>'
        for brief, copy, why in guide["examples"])
    example_page = (f'<h2>From the source pages</h2><div class="quotes">{quotes}</div>'
                    f'<h2>Written for this guide</h2><p class="note">Original examples for made-up briefs. '
                    f'{brand} did not write them.</p><ol class="briefs">{briefs}</ol>')

    source_page = (
        '<div class="split"><section><h2>Source pages</h2>'
        f'<p>Every quotation is from these pages, read on {guide["read"]}.</p>'
        '<ol class="source-list">' + "".join(f"<li>{source_link(url, url)}</li>" for url in guide["urls"]) + '</ol></section>'
        f'<section class="prose"><h2>Limits of this guide</h2>{prose(guide, sections["caveats"])}</section></div>')

    panels = {"overview": ("Overview", overview), "rules": ("Rules", rule_page), "voice": ("Voice", voice),
              "examples": ("Examples", example_page), "sources": ("Sources and limits", source_page)}
    here = guides.index(guide)
    steps = "".join(f'<a rel="{rel}" href="{href(other)}"><span>{label}</span>{escape(other["brand"])}</a>'
                    for rel, label, other in (("prev", "Previous", guides[here - 1]),
                                              ("next", "Next", guides[(here + 1) % len(guides)]))
                    if other is not guide)
    content = (
        f'<article class="profile {hue(guide)}">'
        f'<div class="hero" style="view-transition-name:guide-{escape(guide["slug"])}">'
        f'<a class="back" href="./index.html">{icon("back")}Library</a>'
        f'<h1 class="voice"{name_style(guide)}>{brand}</h1>'
        f'<div class="about"><p class="lede">{cited(guide, guide["summary"])}</p>'
        f'<ul class="tags">{tags(guide, linked=True)}</ul></div>'
        f'<div class="side">{meters(guide)}{copy_button("Copy guide", guide["body"])}</div>'
        f'<p class="provenance">AI-generated with Claude {escape(model_name(guide["model"]))} from '
        f'<a href="#sources">{pages}</a>, read on '
        f'<time datetime="{escape(guide["generated_at"])}">{guide["read"]}</time>. '
        f'Each quotation links to its source. Not reviewed or endorsed by {brand}.</p></div>'
        '<nav class="tabs" data-tabs aria-label="Guide sections">'
        + "".join(f'<a href="#{key}">{label}</a>' for key, (label, _) in panels.items()) + '</nav>'
        + "".join(f'<section class="panel" id="{key}">{panel}</section>' for key, (_, panel) in panels.items())
        + f'</article><nav class="steps" aria-label="Other guides">{steps}</nav>')
    return layout(guide["brand"], content)


def disclaimer_page():
    rendered = []
    for block in DISCLAIMER.read_text().strip().split("\n\n"):
        if block.startswith("# "):
            rendered.append(f"<h1>{escape(block[2:])}</h1>")
        else:
            rendered.append(f"<p>{inline(block)}</p>")
    return layout("Disclaimer", '<div class="page prose">' + "".join(rendered) + "</div>")


def search_data(guides):
    """What search needs, as two scripts so that it also works from a local file.

    The first is small and runs the filters. The second holds the text of every guide.
    """
    keys = ("slug", "brand", "industry", "type", "traits", "levels", "urls", "read")
    headings = {heading: key for key, heading in SECTIONS.items()}
    data = {"headings": headings, "labels": {**TOPICS, "rules": "Rules", "constraints": "Rules", "caveats": "Limits"},
            "guides": [{**{key: guide[key] for key in keys}, "href": href(guide)} for guide in guides]}
    text = {guide["slug"]: guide["body"] for guide in guides}
    return ("window.LIBRARY = " + json.dumps(data, ensure_ascii=False) + ";\n",
            "window.LIBRARY.text = " + json.dumps(text, ensure_ascii=False) + ";\n")


def build(root):
    found = check(root)[0]
    if found:
        raise ValueError("The site was not built, because of citation problems:\n"
                         + "\n".join("- " + problem for problem in found))
    guides = [read_guide(path) for path in (root / "profiles").glob("*/profile.md")]
    guides.sort(key=lambda guide: guide["brand"].lower())
    out = root / "dist"
    out.mkdir(exist_ok=True)
    for asset in ASSETS.iterdir():
        (out / asset.name).write_bytes(asset.read_bytes())
    for name, script in zip(("guides.js", "text.js"), search_data(guides)):
        (out / name).write_text(script)
    for guide in guides:
        (out / guide["file"]).write_text(profile_page(guide, guides))
    (out / "index.html").write_text(library_page(guides))
    (out / "disclaimer.html").write_text(disclaimer_page())
    for old in out.glob("profile-*.html"):
        if old.name not in {guide["file"] for guide in guides}:
            old.unlink()
    return out / "index.html"
