#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Tell IndexNow (Bing, Yandex, Seznam, Naver) which pages a deploy changed.

Runs after the production deploy. The pages to submit are the sitemap
URLs whose source changed between two commits: a changed content file
submits its own page, and a change to anything else that shapes every
page (the theme, the scripts, the static assets, the site config)
submits the whole sitemap. Only sitemap URLs are sent, so noindex pages
never are. The key is the 32-character name of the key file in static/,
which the build publishes at the site root, as the protocol requires.

Usage: indexnow.py <output-dir> <base-commit> <head-commit> [--dry-run]
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ORIGIN = "https://skeletonic.com"
ENDPOINT = "https://api.indexnow.org/indexnow"
REPO = Path(__file__).resolve().parents[1]
KEY_FILE = re.compile(r"^[0-9a-f]{32}\.txt$")
LOC = re.compile(r"<loc>([^<]+)</loc>")
PERMALINK = re.compile(r"^permalink:\s*(\S+)\s*$", re.MULTILINE)
# Paths whose change can alter every rendered page.
SITE_WIDE = ("_layouts/", "scripts/", "static/", "ssg.toml", "Makefile", "locale-indexing.json")
NO_BASE = re.compile(r"^0*$")


def key(static: Path = REPO / "static") -> str:
    names = sorted(p.name for p in static.iterdir() if KEY_FILE.match(p.name))
    if len(names) != 1:
        sys.exit(f"indexnow: expected one key file in {static}, found {len(names)}")
    return names[0].removesuffix(".txt")


def changed_files(base: str, head: str) -> list[str] | None:
    """Paths changed between the commits; None when every page counts."""
    if NO_BASE.match(base):
        return None
    result = subprocess.run(
        ["git", "diff", "--name-only", f"{base}..{head}"],
        capture_output=True, text=True, cwd=REPO, check=False,
    )
    if result.returncode != 0:
        return None
    return result.stdout.split()


def urls_to_submit(site: Path, files: list[str] | None, repo: Path = REPO) -> list[str]:
    sitemap = LOC.findall((site / "sitemap.xml").read_text(encoding="utf-8"))
    if files is None or any(f.startswith(SITE_WIDE) for f in files):
        return sitemap
    changed = set()
    for name in files:
        source = repo / name
        if name.startswith("content/") and name.endswith(".md") and source.is_file():
            found = PERMALINK.search(source.read_text(encoding="utf-8"))
            if found:
                changed.add(found.group(1))
    return [url for url in sitemap if url in changed]


def payload(urls: list[str], token: str) -> bytes:
    host = ORIGIN.removeprefix("https://")
    return json.dumps({
        "host": host,
        "key": token,
        "keyLocation": f"{ORIGIN}/{token}.txt",
        "urlList": urls,
    }).encode()


def submit(body: bytes, opener=urllib.request.urlopen) -> int:
    request = urllib.request.Request(
        ENDPOINT, data=body, method="POST",
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    with opener(request, timeout=30) as response:
        return response.status


def main(argv: list[str], opener=urllib.request.urlopen) -> None:
    if len(argv) not in (4, 5) or (len(argv) == 5 and argv[4] != "--dry-run"):
        sys.exit(__doc__.strip().splitlines()[-1])
    site, base, head = Path(argv[1]), argv[2], argv[3]
    urls = urls_to_submit(site, changed_files(base, head))
    if not urls:
        print("indexnow: no indexable page changed")
        return
    body = payload(urls, key())
    if len(argv) == 5:
        print(f"indexnow: would submit {len(urls)} URLs")
        return
    status = submit(body, opener)
    print(f"indexnow: submitted {len(urls)} URLs, HTTP {status}")


if __name__ == "__main__":
    main(sys.argv)
