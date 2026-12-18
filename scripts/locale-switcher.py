#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Add the language selector and reciprocal hreflang links to every rendered page.

The layouts come from the scaffold theme and must match it, so the selector
is added to the built HTML, as sync-primary-nav.py does for the navigation.
Pages that share a ``translation_key`` in their front matter are the same
page in different languages: the selector links each language to that page,
or to the language's homepage when the page has no translation, and the head
lists every translation with hreflang. The selector is a <details> disclosure,
so it needs no script. The rewrite is idempotent.

Only the locales locale-indexing.json lists as indexed join hreflang
clusters: the others are noindex (prune-output.py), so a page of theirs
lists no alternates and no indexed page lists them.
"""

import json
import re
import sys
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

# (code shown on the button, hreflang, flag, native name)
LANGUAGES = {
    "en": ("EN", "en-GB", "🇬🇧", "English"),
    "fr": ("FR", "fr", "🇫🇷", "Français"),
    "de": ("DE", "de", "🇩🇪", "Deutsch"),
    "es": ("ES", "es", "🇪🇸", "Español"),
    "ja": ("JA", "ja", "🇯🇵", "日本語"),
}
# (group label, button label) in each language
LABELS = {
    "en": ("Language", "Change language"),
    "fr": ("Langue", "Changer de langue"),
    "de": ("Sprache", "Sprache ändern"),
    "es": ("Idioma", "Cambiar de idioma"),
    "ja": ("言語", "言語を変更"),
}
ORIGIN = "https://skeletonic.com"
SELECTOR = re.compile(r'<details class="lang-switcher">.*?</details>\s*', re.DOTALL)
ALTERNATES = re.compile(r'<link rel="alternate" href="[^"]*" hreflang="[^"]*" />\s*')
THEME_TOGGLE = '<button class="theme-toggle"'
# The Worker serves this file for every unknown URL: it links each language
# to its homepage and lists no translations.
ERROR_PAGE = "/404.html"
POLICY = Path(__file__).resolve().parents[1] / "locale-indexing.json"


def indexed_locales(policy: Path = POLICY) -> frozenset[str]:
    return frozenset(json.loads(policy.read_text(encoding="utf-8"))["indexed"])


def front_matter(page: Path) -> dict[str, str]:
    head = page.read_text(encoding="utf-8").split("\n---\n", 1)[0]
    return {k: v.strip().strip('"') for k, v in re.findall(r"^(\w+):\s*(.*)$", head, re.MULTILINE)}


def language_of(value: str) -> str:
    code = value.split("-", 1)[0].lower()
    if code not in LANGUAGES:
        raise ValueError(f"unknown language {value}")
    return code


def rendered(site: Path, path: str) -> bool:
    return (site / path.lstrip("/") / "index.html").is_file()


def translations(site: Path, content: Path) -> tuple[dict[str, dict[str, str]], dict[str, str]]:
    """Map each rendered page path to its translations, and to its language."""
    groups: dict[str, dict[str, str]] = {}
    language: dict[str, str] = {}
    for page in sorted(content.rglob("*.md")):
        meta = front_matter(page)
        if "permalink" not in meta or "language" not in meta:
            continue
        path = urlsplit(meta["permalink"]).path
        if not rendered(site, path):
            continue
        code = language_of(meta["language"])
        language[path] = code
        key = meta.get("translation_key", path)
        groups.setdefault(key, {})[code] = path
    by_path = {path: group for group in groups.values() for path in group.values()}
    return by_path, language


def selector(current: str, links: dict[str, str]) -> str:
    group, change = LABELS[current]
    button = LANGUAGES[current][0]
    items = []
    for code, (_, hreflang, flag, name) in LANGUAGES.items():
        state = ' aria-current="true"' if code == current else ""
        items.append(
            f'<a href="{escape(links[code], quote=True)}" lang="{hreflang}"{state}>'
            f'<span aria-hidden="true">{flag}</span> {name}</a>'
        )
    return (
        f'<details class="lang-switcher"><summary aria-label="{button}, {change}">'
        f'<span aria-hidden="true">🌐</span> {button}</summary>'
        f'<div class="lang-menu" role="group" aria-label="{group}">{"".join(items)}</div></details> '
    )


def alternates(group: dict[str, str], indexed: frozenset[str]) -> str:
    links = [
        f'<link rel="alternate" href="{ORIGIN}{group[code]}" hreflang="{LANGUAGES[code][1]}" />'
        for code in LANGUAGES
        if code in group and code in indexed
    ]
    if "en" in group:
        links.append(f'<link rel="alternate" href="{ORIGIN}{group["en"]}" hreflang="x-default" />')
    return " ".join(links) + " "


def page_path(site: Path, page: Path) -> str:
    path = "/" + page.relative_to(site).as_posix()
    return path.removesuffix("index.html")


def rewrite(html: str, current: str, group: dict[str, str], indexed: frozenset[str]) -> str:
    links = {code: group.get(code, "/" if code == "en" else f"/{code}/") for code in LANGUAGES}
    html = SELECTOR.sub("", html)
    if THEME_TOGGLE not in html:
        raise ValueError("no theme toggle to place the language selector before")
    html = html.replace(THEME_TOGGLE, selector(current, links) + THEME_TOGGLE, 1)
    if group:
        html = ALTERNATES.sub("", html)
        if current in indexed:
            html = html.replace("</title>", "</title>" + alternates(group, indexed), 1)
    return html


def sync(site: Path, content: Path, indexed: frozenset[str]) -> int:
    by_path, language = translations(site, content)
    count = 0
    for page in sorted(site.rglob("*.html")):
        path = page_path(site, page)
        if path == ERROR_PAGE:
            current, group = "en", {}
        elif path in language:
            current, group = language[path], by_path[path]
        else:
            continue
        html = page.read_text(encoding="utf-8")
        updated = rewrite(html, current, group, indexed)
        if updated != html:
            page.write_text(updated, encoding="utf-8")
        count += 1
    return count


def main(argv: list[str]) -> None:
    pages = sync(Path(argv[1]), Path(__file__).resolve().parents[1] / "content", indexed_locales())
    if not pages:
        sys.exit("No rendered page took the language selector")
    print(f"Language selector added to {pages} pages")


if __name__ == "__main__":
    main(sys.argv)
