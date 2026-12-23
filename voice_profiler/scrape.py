import re
import sys
import time
from urllib.parse import urljoin, urlsplit, urldefrag

import requests
from bs4 import BeautifulSoup, NavigableString
from protego import Protego

AGENT = "VoiceProfiler"
PROJECT_URL = "https://github.com/cosmiklabs/voice-profiler"
LIMIT = 6_000_000
PAGE_LIMIT = 10_000   # characters of readable text kept from one page
# Pages worth reading for a brand's voice, and ones on the same paths that aren't.
FOLLOW = re.compile(r"about|story|mission|innovation|purpose|values|heritage|who-we-are|what-we-do|our-company|why-")
SKIP = re.compile(r"legal|privacy|terms|cookie|patent|leader|board|governance|investor|career|jobs|contact|location"
                  r"|locale|office|supplier|accessibility|sitemap|login|\.pdf$")
BLOCKS = ["h1", "h2", "h3", "h4", "p", "li", "blockquote"]


def origin(url):
    parts = urlsplit(url)
    if parts.scheme not in {"https", "http"} or not parts.hostname or parts.username or parts.password:
        raise ValueError(f"Expected a public HTTP(S) URL: {url}")
    return f"{parts.scheme}://{parts.netloc}"


def outline(body):
    """Reduce a page to one line per heading, paragraph or list item, so Claude can scan it."""
    blocks = {}
    for string in body.find_all(string=True):
        block = string.find_parent(BLOCKS)
        if block and string.strip() and type(string) is NavigableString:
            blocks.setdefault(id(block), (block.name, []))[1].append(string)
    lines = []
    for name, strings in blocks.values():
        prefix = "#" * int(name[1]) + " " if name[0] == "h" else "- " if name == "li" else ""
        lines.append(prefix + " ".join(" ".join(strings).split()))
    text = "\n".join(dict.fromkeys(lines)) or " ".join(body.get_text(" ").split())
    # Quotation marks mean quotation in a guide, so 7" becomes 7″.
    text = re.sub(r'(?<=[\d¼½¾⅛⅜⅝⅞])"', "″", text)
    if len(text) > PAGE_LIMIT:
        text = text[:PAGE_LIMIT].rsplit("\n", 1)[0]
    return text


class Crawler:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers["User-Agent"] = f"{AGENT}/0.1 (+{PROJECT_URL})"
        self.policies = {}
        self.next_request = {}

    def request(self, url, delay):
        host = urlsplit(url).hostname
        time.sleep(max(0, self.next_request.get(host, 0) - time.monotonic()))
        self.next_request[host] = time.monotonic() + max(1, delay)
        return self.session.get(url, timeout=(6, 15), allow_redirects=False, stream=True)

    @staticmethod
    def content(response):
        data = bytearray()
        for chunk in response.iter_content(32768):
            data.extend(chunk)
            if len(data) > LIMIT:
                raise ValueError("response exceeds size limit")
        return bytes(data)

    def policy(self, base):
        if base not in self.policies:
            self.policies[base] = None
            url = base + "/robots.txt"
            for _ in range(6):
                with self.request(url, 1) as response:
                    if response.is_redirect:
                        url = urljoin(url, response.headers["Location"])
                        origin(url)
                        continue
                    if response.status_code in {404, 410}:
                        rules = ""
                    else:
                        response.raise_for_status()
                        rules = self.content(response).decode("utf-8-sig", "replace")
                    self.policies[base] = Protego.parse(rules)
                    break
        policy = self.policies[base]
        if policy is None:
            raise ValueError(f"could not verify robots policy for {base}")
        return policy

    def page(self, url):
        for _ in range(6):
            policy = self.policy(origin(url))
            if not policy.can_fetch(url, AGENT):
                raise ValueError("blocked by robots.txt")
            delay = policy.crawl_delay(AGENT) or 1
            rate = policy.request_rate(AGENT)
            if rate and rate.requests:
                delay = max(delay, rate.seconds / rate.requests)
            with self.request(url, delay) as response:
                if response.is_redirect:
                    url = urljoin(url, response.headers["Location"])
                    continue
                if response.status_code == 429:
                    raise RuntimeError(f"rate limited by {origin(url)}; try again later")
                response.raise_for_status()
                if "html" not in response.headers.get("Content-Type", "").lower():
                    raise ValueError("expected HTML")
                soup = BeautifulSoup(self.content(response), "html.parser")
                break
        else:
            raise ValueError("too many redirects")
        links = []
        for a in soup.select("a[href]"):
            target = urldefrag(urljoin(url, a["href"]))[0]
            path = urlsplit(target).path.lower()
            if urlsplit(target).netloc == urlsplit(url).netloc and FOLLOW.search(path) and not SKIP.search(path):
                links.append(target)
        links.sort(key=len)   # /about before /about/some-programme
        language = (soup.html or {}).get("lang") or "en"
        for element in soup.select('script,style,template,nav,footer,header,form,noscript,svg,[hidden],[role="navigation"],[role="contentinfo"],[aria-label*="cookie" i]'):
            element.decompose()
        return url, outline(soup.select_one("main, [role=main], article") or soup.body or soup), links, language


def collect(urls, discover):
    crawler = Crawler()
    pages = {}
    queue = list(dict.fromkeys(urls))
    visited = set()
    while queue and (not discover or len(visited) < 8 and len(pages) < 4):
        url = queue.pop(0)
        if url in visited:
            continue
        visited.add(url)
        print(f"Reading {url}", file=sys.stderr)
        try:
            final, content, links, language = crawler.page(url)
            visited.add(final)
            if discover and not language.lower().startswith("en"):
                print(f"Skipping page in another language: {language}", file=sys.stderr)
                continue
            if discover:
                queue.extend(links)
            if content in pages.values():
                print("Skipping page with the same text as another", file=sys.stderr)
            elif len(content) >= 100:
                pages[final] = content
            else:
                print("Skipping page with too little readable text", file=sys.stderr)
        except (ValueError, requests.RequestException) as error:
            print(f"Skipping {url}: {error}", file=sys.stderr)
    if sum(map(len, pages.values())) < 300:
        raise ValueError("Too little readable copy. Supply official editorial or product pages with --urls.")
    return pages
