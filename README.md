# voice-profiler

Turn a brand's public web pages into a practical guide to how it writes, then search, filter, compare and copy the guides on a static site.

**[Browse the library →](https://cosmiklabs.github.io/voice-profiler/)**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="screenshots/library-dark.png">
  <img alt="The voice library: a search box, sorting and filters beside cards for 1Password, 37signals, Adobe and other brands. Each card has a short cited quote and four levels, such as playful and technical" src="screenshots/library-light.png">
</picture>

Each guide covers the audience, sentence rhythm, vocabulary, tone, and rules for writing in that style. Every quote links to its source page and shows the date it was read. Each guide also has worked examples written for illustration. Paste one into a prompt when you want a writing assistant to work in a particular register.

> [!NOTE]
> voice-profiler is not affiliated with or endorsed by any brand in the library. The guides are AI-generated from public pages and can be wrong. See the [disclaimer](DISCLAIMER.md) for details, including how to ask for a correction or removal.

## How it works

1. **Read.** It fetches a few public pages from a brand's website. The crawler follows `robots.txt`, waits between requests to the same site and limits page size. It reads server-rendered HTML only.
2. **Analyze.** It sends the page text to Claude through the [Claude Code](https://code.claude.com/docs/en/setup) CLI, using your own Claude subscription. Claude writes the guide in its own words and quotes only where the exact wording matters.
3. **Cite and check.** It adds the source page to each quote, then checks the whole guide. A guide that breaks the rules below goes back to Claude once. If it still breaks them, it is not saved to `profiles/`.
4. **Publish.** It builds a static HTML library in `dist/` that works offline.

## Labels

Each guide has labels at the top of `profile.md`, which the library uses to filter and sort: an industry, a type (marketing, or docs and support), two or three traits, and levels from 1 to 5 for playful, warm, technical and promotional. Claude picks them from the lists in `voice_profiler/labels.py`. They are judgments about a small sample, not measurements, so change any that look wrong.

The page text stays in `.local/`, which Git ignores, until you refresh that guide or delete it. Only the guide, source URLs, date and model name are meant to be shared.

## Citation rules

Double quotation marks are only for a brand's exact words, and each quote is followed by a marker such as `[^1]` for its source page. The date on the guide applies to every quote in it. *Italics* mark sample phrases that are not quotes.

A guide is refused if:

- a quote has no citation, or cites a page that was not read;
- a quote does not match the page it cites, word for word (punctuation and capitals may differ);
- eight or more source words in a row appear without quotation marks;
- a quote is longer than 40 words, or quotes make up more than a quarter of the guide;
- its date or source list differs from `sources.json`.

These checks run before a guide is saved, before each site build, on each commit and in GitHub Actions. Comparing a guide with the page text needs the copy in `.local/`, so that part runs only on the computer that made the guide. Elsewhere, the checks cover citations, dates, length and format. They can't catch every short phrase copied without quotation marks, so read a new guide before you commit it.

## Install

You need macOS or Linux, Python 3.10 or later, and Claude Code signed in to a Claude subscription. The library can be built and browsed without Claude.

```sh
git clone https://github.com/cosmiklabs/voice-profiler.git
cd voice-profiler
make setup
claude auth login   # only needed to generate guides
```

## Use

```sh
make serve                       # build the library and serve it at http://localhost:8000
make generate BRAND="Nike"       # write a guide, or reuse the saved one
make refresh BRAND="Nike"        # read the pages again and rewrite the guide
make generate BRAND="Example Studio" URLS="https://example.com/about https://example.com/work"
```

Or call the CLI directly:

```sh
.venv/bin/voice-profiler generate "Example Studio" --urls https://example.com/about
.venv/bin/voice-profiler build
```

Without `--urls`, it starts at `https://www.<brand>.com` and follows a few "about" and "story" pages on the same site. Check that this is the right company, or pass its official pages yourself. Pass `--model` to choose a Claude model (default: `opus`) and `--effort` to choose how much work it puts in (default: `high`). Each new guide counts toward your Claude usage limits, and a corrected draft counts twice.

To write guides for many brands, list them in `brands.txt`, one `Brand | URL URL` per line:

```sh
.venv/bin/voice-profiler batch --read-only   # read the pages first, without using Claude
.venv/bin/voice-profiler batch               # write a guide for each brand that has none
```

You can stop `batch` and run it again: it reuses the pages it has read and skips finished guides. It stops when you reach your Claude usage limit, so it does not run on into paid extra usage. Pass `--jobs` to choose how many guides it writes at once (default: 6). Brands whose sites refuse crawlers or need JavaScript are reported and left out.

`generate` prints the path of the guide to standard output and progress to standard error, so you can use it in scripts.

## Files

| Path | Contents |
| --- | --- |
| `profiles/<brand>/profile.md` | The voice guide |
| `profiles/<brand>/sources.json` | Source URLs, date and model |
| `brands.txt` | Brands and starting pages for `batch` |
| `prompts/create-profile.md` | Instructions given to Claude |
| `voice_profiler/` | Crawler, Claude call, citation checks and site builder |
| `voice_profiler/assets/` | The site's stylesheet, script, icon and font |
| `.local/` | Page text and rejected drafts, on your machine only |
| `dist/` | The built site, not committed |

## Develop

```sh
make test     # run the tests
make check    # check the citations in every saved guide
make build    # rebuild dist/ from the saved profiles
```

`make setup` also turns on a Git hook for this repository that checks the guides you commit.

Pushes to `main` run the tests and citation checks, then build and publish the library to GitHub Pages. If you publish your own library, change `CONTACT` and `REPOSITORY` at the top of `voice_profiler/site.py`, and `PROJECT_URL` in `voice_profiler/scrape.py`.

Bug reports and small fixes are welcome. Please keep copied page text out of issues and pull requests.

## License

Our code and writing are under the [MIT License](LICENSE.md), copyright 2026 COSMIK LABS, LLC. The Mona Sans font is under the [SIL Open Font License](voice_profiler/assets/mona-sans-license.txt). Neither license covers the brands' quoted text, names or trademarks, which belong to their owners.
