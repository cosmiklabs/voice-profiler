import json
import math
import re
from html import escape
from pathlib import Path
from urllib.parse import quote, urlsplit

from .citations import check, read_date, split_guide

# Change these if you publish your own library.
CONTACT = "hello@cosmiklabs.org"
REPOSITORY = "https://github.com/cosmiklabs/voice-profiler"
DISCLAIMER = Path(__file__).resolve().parents[1] / "DISCLAIMER.md"

SEARCH_CONTROLS = """
<section class="search" aria-label="Profile search" hidden>

  <div class="search-box">
    <span class="lens" aria-hidden="true"></span>
    <input id="query" type="search" aria-label="Search profiles" placeholder="Search by brand, tone, or phrase" autocomplete="off">
    <button type="button" id="clear" hidden>Clear</button>
  </div>

</section>"""

SEARCH = r"""
<script>
const search = document.querySelector('.search');
const query = document.querySelector('#query');
const clear = document.querySelector('#clear');
const count = document.querySelector('#count');
// Blank out citation markers, keeping every other character in place.
const normalize = value => value.replace(/\[\^\d+\]/g, mark => ' '.repeat(mark.length)).normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase();
const profiles = Array.from(document.querySelectorAll('article'), card => {
  const preview = card.querySelector('.match');
  const passages = JSON.parse(card.dataset.passages);
  const sources = JSON.parse(card.dataset.sources);
  const summary = normalize(card.querySelector('h3').textContent + ' ' + card.querySelector('.summary').textContent);
  return {card, preview, passages, sources, summary, text: summary + ' ' + normalize(passages.join(' '))};
});

function showMatch({card, preview, sources}, passage, detail) {
  const found = normalize(passage).indexOf(detail);
  let start = Math.max(0, found - 55);
  let end = start + Math.max(160, detail.length + 55);
  // Never cut a quotation off from its citation.
  for (const match of passage.matchAll(/["“][^"“”]+["”]\[\^\d+\]/g)) {
    const close = match.index + match[0].length;
    if (match.index < start && start < close) start = match.index;
    if (match.index < end && end < close) end = close;
  }
  preview.replaceChildren(start ? '…' : '');
  passage.slice(start, end).trim().split(/\[\^(\d+)\]/).forEach((part, i) => {
    if (i % 2 === 0) return preview.append(part);
    const link = document.createElement('a');
    link.href = sources[part - 1];
    link.textContent = part;
    link.title = link.ariaLabel = `Source ${part}: ${link.href}, read ${card.dataset.read}`;
    const mark = document.createElement('sup');
    mark.append(link);
    preview.append(mark);
  });
  if (end < passage.length) preview.append('…');
  preview.hidden = false;
}

function filterProfiles() {
  const terms = normalize(query.value).trim().split(/\s+/).filter(Boolean);
  let visible = 0;
  for (const profile of profiles) {
    const matches = terms.every(term => profile.text.includes(term));
    profile.card.hidden = !matches;
    profile.preview.hidden = true;
    if (!matches) continue;
    visible++;
    const detail = terms.find(term => !profile.summary.includes(term));
    if (detail) {
      const passage = profile.passages.find(line => normalize(line).includes(detail));
      if (passage) showMatch(profile, passage, detail);
    }
  }
  clear.hidden = !query.value;
  count.textContent = visible === 0 ? 'No matching profiles. Try another word or clear your search.'
    : visible + (visible === 1 ? ' profile' : ' profiles') + (terms.length ? ' found' : '');
}
query.addEventListener('input', filterProfiles);
clear.addEventListener('click', () => {
  query.value = '';
  filterProfiles();
  query.focus();
});
search.hidden = false;
filterProfiles();
</script>"""
COPY = """
<script>
for (const action of document.querySelectorAll('.copy-action')) {
  const button = action.querySelector('button');
  const field = action.querySelector('textarea');
  const status = action.querySelector('[role=status]');
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(field.value);
    } catch {
      field.hidden = false;
      field.select();
      let copied = false;
      try { copied = document.execCommand('copy'); } catch {}
      if (!copied) {
        status.textContent = 'Copy the selected profile below.';
        return;
      }
      field.hidden = true;
      button.focus();
    }
    status.textContent = 'Profile copied';
  });
}
</script>"""


def copy_action(brand, body):
    return (f'<div class="copy-action"><button type="button" '
            f'aria-label="Copy profile for {escape(brand)}">Copy profile</button>'
            '<span class="copy-status" role="status"></span>'
            '<textarea aria-label="Voice profile" readonly hidden>' + escape(body.strip()) + '</textarea></div>')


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


FOOTER = ('<footer><div class="bar"><p>voice-profiler is not affiliated with or endorsed by any brand shown. '
          'Brand names and trademarks belong to their owners. Each guide is generated by AI from public pages '
          'on the date shown, and may be inaccurate or out of date. Quotations link to their sources. To ask for a correction or removal, email '
          f'<a href="mailto:{CONTACT}">{CONTACT}</a>.</p>'
          f'<p><a href="{REPOSITORY}">Source code</a> · '
          '<a href="./disclaimer.html">Disclaimer</a></p></div></footer>')


def layout(title, content, home):
    library_link = f'<a class="crumb" href="{home}">Library</a>' if title != "Library" else ""
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{escape(title)} · voice-profiler</title>'
            '<meta name="description" content="AI-generated guides to how brands write, '
            'with short, cited quotations from their public pages.">'
            '<link rel="stylesheet" href="./library.css"></head>'
            f'<body><header><div class="bar"><a class="wordmark" href="{home}">'
            '<span class="wave" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span>'
            f'voice-profiler</a>{library_link}</div></header><main>{content}</main>{FOOTER}</body></html>')


def disclaimer_page():
    blocks = []
    for block in DISCLAIMER.read_text().strip().split("\n\n"):
        if block.startswith("# "):
            blocks.append(f"<h1>{escape(block[2:])}</h1>")
        else:
            blocks.append(f"<p>{inline(block)}</p>")
    return layout("Disclaimer", '<div class="guide">' + "".join(blocks) + "</div>", "./index.html")


def build(root):
    found = check(root)[0]
    if found:
        raise ValueError("The site was not built, because of citation problems:\n"
                         + "\n".join("- " + problem for problem in found))
    out = root / "dist"
    out.mkdir(exist_ok=True)
    (out / "library.css").write_bytes(Path(__file__).with_name("library.css").read_bytes())
    cards = []
    generated = set()
    for path in sorted((root / "profiles").glob("*/profile.md")):
        slug = path.parent.name
        meta, body = split_guide(path.read_text())
        record = json.loads(path.with_name("sources.json").read_text())
        urls = record["urls"]
        date = read_date(record["generated_at"])
        brand = escape(meta["brand"])
        action = copy_action(meta["brand"], body)
        pages = f"{len(urls)} source page" + ("" if len(urls) == 1 else "s")
        provenance = (f'<p class="provenance">AI-generated with Claude ({escape(record["model"])}) from '
                      f'<a href="#sources">{pages}</a>, read on '
                      f'<time datetime="{escape(record["generated_at"])}">{date}</time>. '
                      f'Each quotation links to its source. Not reviewed or endorsed by {brand}.</p>')
        blocks = []
        contents = []
        passages = []
        sample = ""
        paragraphs = re.split(r"\n\s*\n", body.strip())
        for block, following in zip(paragraphs, [*paragraphs[1:], ""]):
            url = following.removeprefix("Source: ")
            if block.startswith("# "):
                blocks.append(f"<h1>{escape(block[2:])}</h1>" + action + provenance)
            elif block.startswith("## "):
                heading = escape(block[3:])
                section_id = "sources" if heading == "Sources" else f"section-{len(contents) + 1}"
                contents.append(f'<a href="#{section_id}">{heading}</a>')
                blocks.append(f'<h2 id="{section_id}">{heading}</h2>')
            elif block.startswith("[^1]: "):
                blocks.append("<ol>" + "".join(f"<li>{source_link(url, url)}</li>" for url in urls) + "</ol>")
            elif block.startswith("> ") and url in urls:
                excerpt = f"<blockquote>{escape(block[2:])}</blockquote>"
                blocks.append(f"<figure>{excerpt}<figcaption>Source: {source_link(url)}, "
                              f"read {date}</figcaption></figure>")
                sample = sample or (f'<figure class="sample">{excerpt}<figcaption>{source_link(url)}, '
                                    f"read {date}</figcaption></figure>")
                passages.append(f'“{block[2:]}”[^{urls.index(url) + 1}]')
            elif block.startswith("Source: "):
                continue
            else:
                tag = "blockquote" if block.startswith("> ") else "p"
                blocks.append(f'<{tag}>{inline(block.removeprefix("> "), urls, date)}</{tag}>')
                if block != meta["summary"]:
                    passages.append(re.sub(r"\*+(\S[^*\n]*)\*+", r"\1", block.removeprefix("> ")))
        file = "profile-" + slug + ".html"
        generated.add(file)
        guide = '<div class="reader"><div class="guide">' + "".join(blocks) + '</div>'
        navigation = '<nav class="contents" aria-label="On this page"><strong>On this page</strong>'
        (out / file).write_text(layout(meta["brand"], guide + navigation + "".join(contents)
                                      + '</nav></div>' + COPY, "./index.html"))
        index = escape(json.dumps(passages, ensure_ascii=False))
        href = "./" + quote(file)
        initials = "".join(word[0] for word in meta["brand"].split()[:2]).upper()
        monogram = f'<span class="monogram t{len(cards) % 6}" aria-hidden="true">{escape(initials)}</span>'
        cards.append(f'<article class="card" data-passages="{index}" data-read="{date}" '
                     f'data-sources="{escape(json.dumps(urls))}"><div class="card-head">{monogram}'
                     f'<h3><a href="{href}">{brand}</a></h3></div>{sample}'
                     f'<p class="summary">{inline(meta["summary"], urls, date)}</p><p class="match" hidden></p>'
                     f'<div class="card-foot"><a class="open" href="{href}">Open profile <span aria-hidden="true">↗</span></a>'
                     f'{action}</div></article>')
    # A static waveform keeps the artwork sharp at every viewport, including offline.
    bars = []
    for i in range(86):
        x = i / 85
        envelope = math.sin(math.pi * x) ** .65
        height = 4 + envelope * (12 + 68 * (.5 + .5 * math.sin(10*x - 1)) ** 1.4)
        offset = envelope * (18 * math.sin(8*x) + 7 * math.sin(17*x))
        bars.append(f'<i style="--h:{height:.1f}%;--dy:{offset:.1f}px"></i>')
    art = '<div class="signal" aria-hidden="true">' + "".join(bars) + '</div>'
    intro = ('<section class="intro">' + art + '<div class="hero-copy"><h1>Voice library</h1>'
             '<p>Explore how brands write, with guides grounded in their public pages.</p>'
             + (SEARCH_CONTROLS if cards else '') + '</div></section>')
    library = ('<div class="catalog-head"><h2>All profiles</h2><p id="count" role="status"></p></div>'
               + '<div class="grid">' + "".join(cards) + '</div>' + SEARCH + COPY if cards
               else '<p>No profiles yet. Generate your first profile with <code>voice-profiler generate nike</code>.</p>')
    (out / "index.html").write_text(layout("Library", intro + library, "./index.html"))
    (out / "disclaimer.html").write_text(disclaimer_page())
    for old in out.glob("profile-*.html"):
        if old.name != "index.html" and old.name not in generated:
            old.unlink()
    return out / "index.html"
