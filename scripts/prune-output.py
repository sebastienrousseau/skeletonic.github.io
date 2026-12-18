#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Reduce the built site to what the host should serve.

- ssg writes sitemap.xml, rss.xml, news-sitemap.xml, robots.txt and
  manifest.json into every page directory as well as the root; pages
  link only the root copies, so the nested ones are removed. The news
  sitemap (the site has no news articles), the CNAME only GitHub Pages
  read, and ssg's build caches are removed everywhere.
- The 404 page is published only as the root 404.html, marked noindex,
  which Workers static assets serve with status 404 for a missing path.
  The per-locale /<lang>/404/ copies would answer 200 (soft 404s), so
  they are removed, and every 404 item is dropped from the feeds.
- The form thank-you pages and the offline pages (content with `layout:
  thanks` or `layout: offline`) are marked noindex and left out of the
  sitemap.
- Every page of a locale that locale-indexing.json does not list as
  indexed is marked noindex, so it is left out of the sitemap too.
- sitemap.xml is written here, one <loc> per page by its canonical URL:
  the one ssg 0.0.77 writes is assembled while pages are still being
  written and comes out empty on most builds.
- security.txt (RFC 9116) is published at /security.txt and
  /.well-known/security.txt from the copy at the repository root.

Idempotent: running it twice gives the same tree.

Usage: prune-output.py <output-dir> <base-url>
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

NESTED_COPIES = (
    "sitemap.xml",
    "rss.xml",
    "news-sitemap.xml",
    "robots.txt",
    "manifest.json",
)
DROPPED_FILES = ("news-sitemap.xml", "CNAME", "_headers", ".ssg-plugin-cache.json")
DROPPED_DIRS = (".ssg", ".ssg-cache", ".meta")
NOT_FOUND = "404"
ROBOTS_META = re.compile(r'<meta name="robots" content="[^"]*">')
CANONICAL = re.compile(r'<link rel="canonical" href="([^"]+)"')
REPO = Path(__file__).resolve().parent.parent
SECURITY_TXT = REPO / "security.txt"
NOINDEX = '<meta name="robots" content="noindex, follow">'
LOCALE_INDEXING = REPO / "locale-indexing.json"
NOINDEX_LAYOUT = re.compile(r"^layout:\s*(?:thanks|offline)\s*$", re.MULTILINE)
PERMALINK = re.compile(r"^permalink:\s*(\S+)\s*$", re.MULTILINE)


def force_noindex(text: str, page: Path) -> str:
    """One `noindex, follow` robots meta in place of every robots meta.

    The 404 and thanks layouts print their own noindex meta and ssg adds
    its default one beside it, so a page can carry two.
    """
    count = len(ROBOTS_META.findall(text))
    if count < 1:
        sys.exit(f"prune-output: no robots meta in {page}")
    first = ROBOTS_META.search(text)
    head, tail = text[: first.start()], text[first.end() :]
    return head + NOINDEX + ROBOTS_META.sub("", tail)


def unindexed_locales(out: Path, policy: Path = LOCALE_INDEXING) -> list[str]:
    """Locale directories of the output that locale-indexing.json does not index."""
    indexed = json.loads(policy.read_text(encoding="utf-8"))["indexed"]
    if "en" not in indexed:
        sys.exit("prune-output: locale-indexing.json must index en")
    return sorted(
        d.name for d in out.iterdir()
        if d.is_dir() and (d / "index.html").is_file() and len(d.name) == 2 and d.name not in indexed
    )


def mark_locales_noindex(out: Path, policy: Path = LOCALE_INDEXING) -> int:
    count = 0
    for locale in unindexed_locales(out, policy):
        for page in (out / locale).rglob("index.html"):
            text = page.read_text(encoding="utf-8")
            page.write_text(force_noindex(text, page), encoding="utf-8")
            count += 1
    return count


def drop_generated_extras(out: Path) -> int:
    removed = 0
    for page in out.rglob("index.html"):
        if page.parent == out:
            continue
        for name in NESTED_COPIES:
            copy = page.parent / name
            if copy.is_file():
                copy.unlink()
                removed += 1
    for name in DROPPED_FILES:
        (out / name).unlink(missing_ok=True)
    for name in DROPPED_DIRS:
        shutil.rmtree(out / name, ignore_errors=True)
    return removed


def publish_not_found(out: Path) -> None:
    source = out / NOT_FOUND / "index.html"
    page = out / "404.html"
    if source.is_file():
        text = force_noindex(source.read_text(encoding="utf-8"), source)
        page.write_text(text, encoding="utf-8")
    if not page.is_file():
        sys.exit("prune-output: no 404 page was built")
    for copy in out.glob(f"**/{NOT_FOUND}/index.html"):
        shutil.rmtree(copy.parent)


def _thanks_pages(out: Path, base_url: str) -> list[Path]:
    pages = []
    for source in sorted((REPO / "content").rglob("*.md")):
        text = source.read_text(encoding="utf-8")
        link = PERMALINK.search(text)
        if (
            NOINDEX_LAYOUT.search(text)
            and link
            and link.group(1).startswith(base_url + "/")
        ):
            pages.append(out / link.group(1)[len(base_url) + 1 :] / "index.html")
    return pages


def mark_thanks_noindex(out: Path, base_url: str) -> int:
    pages = _thanks_pages(out, base_url)
    for page in pages:
        text = force_noindex(page.read_text(encoding="utf-8"), page)
        page.write_text(text, encoding="utf-8")
    return len(pages)


def _is_not_found(url: str) -> bool:
    return url.rstrip("/").endswith("/" + NOT_FOUND)


def _prune_xml_feed(path: Path, tag: str, link: str) -> None:
    def keep(match: re.Match[str]) -> str:
        found = re.search(link, match.group(0))
        return "" if found and _is_not_found(found.group(1)) else match.group(0)

    text = re.sub(
        rf"\s*<{tag}>.*?</{tag}>",
        keep,
        path.read_text(encoding="utf-8"),
        flags=re.DOTALL,
    )
    path.write_text(text, encoding="utf-8")


def prune_feeds(out: Path) -> None:
    for name, tag, link in (
        ("rss.xml", "item", r"<link>([^<]+)</link>"),
        ("atom.xml", "entry", r'<link href="([^"]+)"'),
    ):
        if (out / name).is_file():
            _prune_xml_feed(out / name, tag, link)
    feed_path = out / "feed.json"
    if feed_path.is_file():
        feed = json.loads(feed_path.read_text(encoding="utf-8"))
        feed["items"] = [
            i for i in feed.get("items", []) if not _is_not_found(i.get("url", ""))
        ]
        feed_path.write_text(
            json.dumps(feed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )


CANONICAL_GUIDE = re.compile(r"^canonical_guide:\s*(\S+)\s*$", re.MULTILINE)
HREFLANG = re.compile(r'<link rel="alternate"[^>]*\bhreflang="[^"]+"[^>]*>')


def canonicalize_english_guides(out: Path, base_url: str) -> int:
    count = 0
    for source in (REPO / "content").glob("*/*.md"):
        frontmatter = source.read_text(encoding="utf-8").split("\n---\n", 1)[0]
        target = CANONICAL_GUIDE.search(frontmatter)
        if not target:
            continue
        permalink = PERMALINK.search(frontmatter)
        if not permalink or not permalink.group(1).startswith(base_url + "/"):
            sys.exit(f"prune-output: invalid permalink in {source}")
        canonical_url = target.group(1)
        if canonical_url != f"{base_url}/{source.stem}/" or not (out / source.stem / "index.html").is_file():
            sys.exit(f"prune-output: {source} must name its published English guide")
        route = permalink.group(1).removeprefix(base_url + "/")
        page = out / route / "index.html"
        original = page.read_text(encoding="utf-8")
        updated, replacements = CANONICAL.subn(f'<link rel="canonical" href="{canonical_url}"', original)
        if replacements != 1:
            sys.exit(f"prune-output: expected one canonical link in {page}")
        page.write_text(HREFLANG.sub("", updated), encoding="utf-8")
        count += 1
    return count


def _canonical_urls(out: Path, base_url: str) -> list[str]:
    urls = set()
    for page in out.rglob("index.html"):
        text = page.read_text(encoding="utf-8")
        if "noindex" in "".join(ROBOTS_META.findall(text)):
            continue
        found = CANONICAL.search(text)
        if not found or not found.group(1).startswith(base_url + "/"):
            sys.exit(f"prune-output: {page} has no canonical URL on {base_url}")
        urls.add(found.group(1))
    return sorted(urls)


def write_sitemap(out: Path, base_url: str) -> int:
    urls = _canonical_urls(out, base_url)
    entries = "".join(
        f"  <url><loc>{u}</loc></url>\n" for u in urls
    )
    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{entries}</urlset>\n",
        encoding="utf-8",
    )
    return len(urls)


def publish_security_txt(out: Path) -> None:
    (out / ".well-known").mkdir(exist_ok=True)
    for target in (out / "security.txt", out / ".well-known" / "security.txt"):
        shutil.copyfile(SECURITY_TXT, target)


def main(argv: list[str]) -> None:
    if len(argv) != 3:
        sys.exit(__doc__.strip().splitlines()[-1])
    out, base_url = Path(argv[1]), argv[2].rstrip("/")
    removed = drop_generated_extras(out)
    publish_not_found(out)
    prune_feeds(out)
    thanks = mark_thanks_noindex(out, base_url)
    unindexed = mark_locales_noindex(out)
    english_copies = canonicalize_english_guides(out, base_url)
    pages = write_sitemap(out, base_url)
    publish_security_txt(out)
    print(
        f"prune-output: removed {removed} nested copies; 404.html only; "
        f"{thanks} thank-you and offline pages noindex; {unindexed} unindexed-locale pages noindex; {english_copies} English copies canonicalized; {pages} pages in sitemap.xml"
    )


if __name__ == "__main__":
    main(sys.argv)
