#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Complete the JSON-LD graph the theme prints on every page.

The layouts come from the scaffold theme and must match it, so the
structured data they lack is added to the built HTML, as
locale-switcher.py does for the language selector:

- a homepage (``layout: index``) names the project as an Organization,
  with its logo, repository and maintainer, and publishes the WebSite;
- a guide (``schema_type: "TechArticle"`` in its front matter) is an
  Article with its headline, author, publisher and machine-readable
  dates: ``datePublished`` from its front matter and ``dateModified``
  from the last commit that changed its source. The node is typed
  Article, not TechArticle: audits such as Ahrefs only accept Article,
  NewsArticle or BlogPosting;
- a page of template cards lists each template's demo in an ItemList.

Pages carrying ``noindex`` are left as they are. The rewrite is
idempotent: the nodes it adds are replaced, never duplicated.

Usage: enrich-jsonld.py <output-dir>
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from html import unescape
from pathlib import Path

ORIGIN = "https://skeletonic.com"
REPO = Path(__file__).resolve().parents[1]
CONTENT = REPO / "content"
LOGO = "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.svg"
# The homepage banner, on cloudcdn.pro like every image: an Article needs one.
BANNER = "https://cloudcdn.pro/skeletonic/v1/banner/skeletonic.webp"
ORGANIZATION = {
    "@type": "Organization",
    "@id": f"{ORIGIN}/#organization",
    "name": "Skeletonic",
    "url": f"{ORIGIN}/",
    "logo": {"@type": "ImageObject", "url": LOGO},
    "sameAs": [
        "https://github.com/sebastienrousseau/skeletonic-stylus",
        "https://www.npmjs.com/package/@sebastienrousseau/skeletonic-stylus",
    ],
    "founder": {"@type": "Person", "name": "Sebastien Rousseau", "url": "https://sebastienrousseau.com/"},
}
# TechArticle stays listed so pages enriched before the change are rewritten.
ADDED_TYPES = ("Organization", "Article", "TechArticle", "ItemList")
JSON_LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.DOTALL)
ROBOTS = re.compile(r'<meta name="robots" content="([^"]*)">')
FIELD = re.compile(r'^(\w+):\s*"?(.*?)"?\s*$', re.MULTILINE)
CARD = re.compile(
    r'<a class="template-image" href="([^"]+)">.*?<h3>([^<]+)</h3>', re.DOTALL
)


def front_matter(source: Path) -> dict[str, str]:
    text = source.read_text(encoding="utf-8")
    block = text.split("---", 2)[1] if text.startswith("---") else ""
    return {key: value for key, value in FIELD.findall(block)}


def last_modified(source: Path, fallback: str) -> str:
    """The commit date of the last change to ``source``, else ``fallback``."""
    result = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", str(source)],
        capture_output=True,
        text=True,
        cwd=REPO,
        check=False,
    )
    return result.stdout.strip() or fallback


def output_page(site: Path, permalink: str) -> Path | None:
    if not permalink.startswith(ORIGIN + "/"):
        return None
    page = site / permalink[len(ORIGIN) + 1 :] / "index.html"
    return page if page.is_file() else None


def article(meta: dict[str, str], url: str, modified: str) -> dict:
    published = meta.get("date") or modified
    return {
        "@type": "Article",
        "@id": f"{url}#article",
        "headline": meta.get("title", "").split(" | ")[0],
        "description": meta.get("description", ""),
        "inLanguage": meta.get("language", "en-GB"),
        "image": BANNER,
        "datePublished": published,
        "dateModified": max(modified, published),
        "author": {"@type": "Person", "name": meta.get("author", "Sebastien Rousseau"), "url": "https://sebastienrousseau.com/"},
        "publisher": {"@id": ORGANIZATION["@id"]},
        "mainEntityOfPage": {"@id": f"{url}#webpage"},
        "isPartOf": {"@id": f"{ORIGIN}/#website"},
    }


def item_list(html: str, url: str, name: str) -> dict | None:
    items: dict[str, str] = {}
    for href, title in CARD.findall(html):
        items.setdefault(href, unescape(title).strip())
    if not items:
        return None
    return {
        "@type": "ItemList",
        "@id": f"{url}#templates",
        "name": name,
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": title, "url": href}
            for i, (href, title) in enumerate(items.items(), start=1)
        ],
    }


def nodes_for(meta: dict[str, str], html: str, url: str, modified: str) -> list[dict]:
    nodes = []
    if meta.get("layout") == "index" or meta.get("schema_type") == "TechArticle":
        nodes.append(ORGANIZATION)
    if meta.get("schema_type") == "TechArticle":
        nodes.append(article(meta, url, modified))
    listing = item_list(html, url, meta.get("title", "").split(" | ")[0])
    if listing:
        nodes.append(listing)
    return nodes


def rewrite(html: str, nodes: list[dict]) -> str:
    found = JSON_LD.search(html)
    if not found:
        raise ValueError("no JSON-LD block to complete")
    data = json.loads(found.group(2))
    graph = [n for n in data["@graph"] if n.get("@type") not in ADDED_TYPES]
    graph.extend(nodes)
    data["@graph"] = graph
    body = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return html[: found.start(2)] + body + html[found.end(2) :]


def enrich(site: Path, content: Path = CONTENT) -> int:
    count = 0
    for source in sorted(content.rglob("*.md")):
        meta = front_matter(source)
        page = output_page(site, meta.get("permalink", ""))
        if page is None:
            continue
        html = page.read_text(encoding="utf-8")
        robots = ROBOTS.search(html)
        if robots and "noindex" in robots.group(1):
            continue
        nodes = nodes_for(meta, html, meta["permalink"], last_modified(source, meta.get("date", "")))
        if nodes:
            page.write_text(rewrite(html, nodes), encoding="utf-8")
            count += 1
    return count


def main(argv: list[str]) -> None:
    if len(argv) != 2:
        sys.exit("Usage: enrich-jsonld.py <output-dir>")
    pages = enrich(Path(argv[1]))
    if not pages:
        sys.exit("enrich-jsonld: no page took structured data")
    print(f"enrich-jsonld: completed structured data on {pages} pages")


if __name__ == "__main__":
    main(sys.argv)
