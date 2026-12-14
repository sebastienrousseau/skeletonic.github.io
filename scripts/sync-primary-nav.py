#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Give every rendered page the same primary navigation, with local links when available."""

import re
import sys
from html import escape, unescape
from pathlib import Path
from urllib.parse import urlsplit

NAV = re.compile(r'(<nav\b[^>]*\bid="navMenu"[^>]*>)(.*?)(</nav>)', re.DOTALL)
LEADING_LINKS = re.compile(r'\s*(?:<a\b[^>]*>.*?</a>\s*)*', re.DOTALL)
COMPONENT_DEMO = re.compile(r'<h3[^>]*\bid="buttons"')
REPOSITORY = "https://github.com/sebastienrousseau/skeletonic-stylus"
ENGLISH_START = ("/getting-started/", "Get started")
ENGLISH_COMPONENTS = ("/components/", "Components")


def metadata(path: Path, key: str) -> str:
    frontmatter = path.read_text(encoding="utf-8").split("\n---\n", 1)[0]
    match = re.search(rf"^{key}:\s*(.*?)\s*$", frontmatter, re.MULTILINE)
    if not match:
        raise ValueError(f"{path} is missing {key}")
    return unescape(match[1].strip('"'))


def localized_links(content: Path) -> dict[str, tuple[tuple[str, str], tuple[str, str]]]:
    result = {}
    for homepage in sorted(content.glob("*/index.md")):
        locale = homepage.parent.name
        start = (metadata(homepage, "nav_1_url"), metadata(homepage, "nav_1_label"))
        candidates = [
            page for page in homepage.parent.glob("*.md")
            if page != homepage and COMPONENT_DEMO.search(page.read_text(encoding="utf-8"))
        ]
        if len(candidates) > 1:
            raise ValueError(f"Multiple component guides for {locale}")
        components = ENGLISH_COMPONENTS
        if candidates:
            page = candidates[0]
            components = (urlsplit(metadata(page, "permalink")).path, metadata(page, "title"))
        result[locale] = (start, components)
    return result


def sync(site: Path, content: Path) -> int:
    locales = localized_links(content)
    count = 0
    for page in site.rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        match = NAV.search(html)
        if not match:
            continue
        parts = page.relative_to(site).parts
        current = "/" + "/".join(parts)
        if current.endswith("/index.html"):
            current = current.removesuffix("index.html")
        start, components = locales.get(parts[0], (ENGLISH_START, ENGLISH_COMPONENTS))
        destinations = (start, components, ("/examples/", "Examples"), ("/templates/", "Templates"))
        links = []
        for href, label in destinations:
            target = site / href.lstrip("/")
            if target.is_dir():
                target /= "index.html"
            if not target.is_file():
                raise ValueError(f"{page} links to missing navigation destination {href}")
            active = ' aria-current="page"' if current == href else ""
            language = ' hreflang="en"' if parts[0] in locales and href in (
                ENGLISH_COMPONENTS[0], "/examples/", "/templates/"
            ) else ""
            links.append(f'<a href="{escape(href, quote=True)}"{active}{language}>{escape(label)}</a>')
        links.append(f'<a class="nav-cta" href="{REPOSITORY}">GitHub</a>')
        remainder = LEADING_LINKS.sub("", match[2], count=1)
        nav = f"{match[1]} {' '.join(links)} {remainder}{match[3]}"
        updated = html[:match.start()] + nav + html[match.end():]
        if updated != html:
            page.write_text(updated, encoding="utf-8")
        count += 1
    return count


if __name__ == "__main__":
    pages = sync(Path(sys.argv[1]), Path(__file__).resolve().parents[1] / "content")
    if not pages:
        sys.exit("No rendered page navigation found")
    print(f"Primary navigation verified on {pages} pages")
