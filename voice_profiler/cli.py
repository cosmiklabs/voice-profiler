import argparse
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unicodedata

from .analysis import write_guide
from .citations import check, source_text_path
from .scrape import collect
from .site import build

ROOT = Path(__file__).resolve().parents[1]
SEEDS = {"nike": ["https://about.nike.com/en", "https://www.nike.com/"]}


def generate(args):
    label = unicodedata.normalize("NFKD", args.brand).encode("ascii", "ignore").decode()
    slug = re.sub("[^a-z0-9]+", "-", label.lower()).strip("-")
    if not slug:
        raise ValueError("Supply a brand name containing letters or digits.")
    directory = ROOT / "profiles" / slug
    profile = directory / "profile.md"
    if profile.exists() and not args.force:
        print("Using saved profile. Pass --force to regenerate.", file=sys.stderr)
    else:
        if args.urls and len(args.urls) > 12:
            raise ValueError("Supply at most 12 URLs per profile.")
        urls = args.urls or SEEDS.get(slug, ["https://www." + slug.replace("-", "") + ".com/"])
        pages = collect(urls, discover=not args.urls)
        # The page text stays in .local, on this machine only. The old text stays until the guide is replaced.
        record = {"generated_at": datetime.now(timezone.utc).isoformat(), "model": args.model, "urls": list(pages)}
        page_text = source_text_path(ROOT, slug)
        pending = page_text.with_suffix(".pending.json")
        pending.parent.mkdir(parents=True, exist_ok=True)
        pending.write_text(json.dumps({"generated_at": record["generated_at"], "pages": pages},
                                      indent=2, ensure_ascii=False) + "\n")
        print(f"Analyzing {len(pages)} page(s) with Claude ({args.model})…", file=sys.stderr)
        text, found = write_guide(args.brand, pages, record, ROOT / "prompts/create-profile.md")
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
        pending.replace(page_text)
    if not args.no_build:
        print(f"Site: {build(ROOT)}", file=sys.stderr)
    print(profile)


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
    gen.add_argument("--model", default="opus", help="Claude Code model alias (default: opus)")
    gen.add_argument("--no-build", action="store_true", help="Skip the static site update")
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
            else:
                generate(args)
    except FileNotFoundError as error:
        parser.exit(1, f"Missing {error.filename}. Install Claude Code and run 'claude auth login' if needed.\n")
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"voice-profiler: {error}\n")
