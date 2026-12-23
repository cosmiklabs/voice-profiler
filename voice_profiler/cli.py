import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import threading
import unicodedata

from .analysis import UsageLimit, write_guide
from .citations import check, source_text_path
from .scrape import collect
from .site import build

ROOT = Path(__file__).resolve().parents[1]
SEEDS = {"nike": ["https://about.nike.com/en", "https://www.nike.com/"]}

MINIMUM = 1200   # characters of page text a brand needs in a batch


def slugify(brand):
    label = unicodedata.normalize("NFKD", brand).encode("ascii", "ignore").decode()
    slug = re.sub("[^a-z0-9]+", "-", label.lower().replace("'", "")).strip("-")
    if not slug:
        raise ValueError("Supply a brand name containing letters or digits.")
    return slug


def pending_path(slug):
    return source_text_path(ROOT, slug).with_suffix(".pending.json")


def read_pages(slug, urls, discover, minimum=0):
    """Save the page text in .local, on this machine only. The old text stays until the guide is replaced."""
    pages = collect(urls, discover=discover)
    if sum(map(len, pages.values())) < minimum:
        raise ValueError("Too little readable copy for a useful guide.")
    pending = pending_path(slug)
    pending.parent.mkdir(parents=True, exist_ok=True)
    pending.write_text(json.dumps({"generated_at": datetime.now(timezone.utc).isoformat(), "pages": pages},
                                  indent=2, ensure_ascii=False) + "\n")


def write_profile(brand, slug, model, effort):
    """Write a guide from the page text that read_pages saved."""
    directory = ROOT / "profiles" / slug
    profile = directory / "profile.md"
    pending = pending_path(slug)
    saved = json.loads(pending.read_text())
    pages = saved["pages"]
    record = {"generated_at": saved["generated_at"], "model": model, "urls": list(pages)}
    print(f"Analyzing {len(pages)} page(s) for {brand} with Claude ({model})…", file=sys.stderr)
    text, found = write_guide(brand, pages, record, ROOT / "prompts/create-profile.md", effort)
    if found:
        draft = ROOT / ".local" / "rejected" / f"{slug}.md"
        draft.parent.mkdir(parents=True, exist_ok=True)
        draft.write_text(text)
        raise ValueError("Claude's guide broke the citation rules, so it was not saved to profiles/. "
                         f"The draft is in {draft}.\n" + "\n".join("- " + problem for problem in found))
    with TemporaryDirectory(dir=directory.parent) as tmp:
        stage = Path(tmp) / slug
        stage.mkdir()
        (stage / "profile.md").write_text(text)
        (stage / "sources.json").write_text(json.dumps(record, indent=2) + "\n")
        if directory.exists():
            # Preserve other files the owner may keep alongside the generated pair.
            for name in ("profile.md", "sources.json"):
                old = directory / name
                if old.exists():
                    shutil.copy2(old, Path(tmp) / name)
            (stage / "sources.json").replace(directory / "sources.json")
            try:
                (stage / "profile.md").replace(profile)
            except OSError:
                backup = Path(tmp) / "sources.json"
                if backup.exists():
                    backup.replace(directory / "sources.json")
                else:
                    (directory / "sources.json").unlink()
                raise
        else:
            stage.rename(directory)
    pending.replace(source_text_path(ROOT, slug))


def generate(args):
    slug = slugify(args.brand)
    profile = ROOT / "profiles" / slug / "profile.md"
    if profile.exists() and not args.force:
        print("Using saved profile. Pass --force to regenerate.", file=sys.stderr)
    else:
        if args.urls and len(args.urls) > 12:
            raise ValueError("Supply at most 12 URLs per profile.")
        urls = args.urls or SEEDS.get(slug, ["https://www." + slug.replace("-", "") + ".com/"])
        read_pages(slug, urls, discover=not args.urls)
        write_profile(args.brand, slug, args.model, args.effort)
    if not args.no_build:
        print(f"Site: {build(ROOT)}", file=sys.stderr)
    print(profile)


def read_list(path):
    """Read lines of 'Brand | URL URL' into {slug: (brand, urls)}."""
    brands = {}
    for line in path.read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            brand, _, urls = line.partition("|")
            slug = slugify(brand)
            if slug in brands or not urls.split():
                raise ValueError(f"{brand.strip()} is listed twice or has no URL.")
            brands[slug] = brand.strip(), urls.split()
    return brands


def batch(args):
    """Write a guide for each listed brand that has none. It can be stopped and run again."""
    brands = read_list(args.file)
    todo = [slug for slug in brands if not (ROOT / "profiles" / slug / "profile.md").exists()]
    failed = {}
    limit = threading.Event()

    def attempt(slug, work, *values):
        if limit.is_set():
            return
        try:
            work(*values)
            print(f"Done: {brands[slug][0]}", file=sys.stderr)
        except UsageLimit as error:
            limit.set()
            print(error, file=sys.stderr)
        except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as error:
            failed[slug] = str(error)
            print(f"Failed: {brands[slug][0]}: {error}", file=sys.stderr)

    # The crawler pauses between requests to one site, but many shops share a host that limits all of them together.
    with ThreadPoolExecutor(4) as pool:
        for slug in todo:
            if not pending_path(slug).exists():
                pool.submit(attempt, slug, read_pages, slug, brands[slug][1], True, MINIMUM)
    if args.read_only:
        print(f"{len(todo) - len(failed)} brands read, {len(failed)} failed.")
        return
    with ThreadPoolExecutor(args.jobs) as pool:
        for slug in todo:
            if slug not in failed:
                pool.submit(attempt, slug, write_profile, brands[slug][0], slug, args.model, args.effort)
    print(f"Site: {build(ROOT)}", file=sys.stderr)
    left = [slug for slug in todo if not (ROOT / "profiles" / slug / "profile.md").exists()]
    print(f"{len(todo) - len(left)} guides written, {len(left)} left.")


def check_guides(root):
    found, guides, compared = check(root, ROOT)
    if found:
        raise ValueError(f"{len(found)} citation problem(s)\n" + "\n".join("- " + problem for problem in found))
    print(f"{guides} guides passed. Quotations compared with saved page text in {compared}.")


def main():
    parser = argparse.ArgumentParser(prog="voice-profiler", description="Build evidence-based brand voice guides.")
    commands = parser.add_subparsers(dest="command", required=True)
    gen = commands.add_parser("generate", help="Generate a profile or return its cached path")
    gen.add_argument("brand")
    gen.add_argument("--urls", nargs="+", help="Use only these source pages")
    gen.add_argument("--force", action="store_true", help="Refresh an existing profile")
    gen.add_argument("--no-build", action="store_true", help="Skip the static site update")
    many = commands.add_parser("batch", help="Generate a profile for every listed brand that has none")
    many.add_argument("file", nargs="?", type=Path, default=ROOT / "brands.txt",
                      help="Lines of 'Brand | URL URL' (default: brands.txt)")
    many.add_argument("--jobs", type=int, default=6, help="Guides to write at once (default: 6)")
    many.add_argument("--read-only", action="store_true", help="Save the page text without writing guides")
    for command in (gen, many):
        command.add_argument("--model", default="opus", help="Claude Code model name or alias (default: opus)")
        command.add_argument("--effort", default="high", choices=("low", "medium", "high", "xhigh", "max"),
                             help="How much effort Claude spends (default: high)")
    commands.add_parser("build", help="Rebuild dist/ from saved profiles")
    checker = commands.add_parser("check", help="Check that every quotation has a citation")
    checker.add_argument("root", nargs="?", type=Path, default=ROOT, help="Repository copy to check (default: this one)")
    args = parser.parse_args()
    try:
        with (ROOT / ".voice-profiler.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if args.command == "build":
                print(build(ROOT))
            elif args.command == "check":
                check_guides(args.root)
            elif args.command == "batch":
                batch(args)
            else:
                generate(args)
    except FileNotFoundError as error:
        parser.exit(1, f"Missing {error.filename}. Install Claude Code and run 'claude auth login' if needed.\n")
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"voice-profiler: {error}\n")
