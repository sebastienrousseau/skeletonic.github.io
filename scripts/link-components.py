#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Give each page the Skeletonic UI add-on with only the components it uses.

Pages link /css/skeletonic-ui-base.min.css: the configuration, grid,
elements and utilities of the UI add-on, without its components. This
replaces that link with one stylesheet: the base, then every component with
a rule that could match the page, from the vendored
css/components/<name>.min.css files in bundle order. It is written once per
set as /css/ui/<hash>.min.css, named by its content, so pages that use the
same components share one cached file.

One file, as the whole bundle was. A link per component made the components
pages two dozen requests heavier than the bundle; a base link plus a
components link was one more render-blocking request, which Lighthouse
counted as a round trip before the largest paint.

"Could match" is a necessary condition, never a sufficient one, so a
component the page needs is never left out. Each selector is first reduced
as skeletonic-stylus does for its own reference pages: arguments in
parentheses, attribute selectors, pseudo-classes and pseudo-elements, and
.is-* state classes are dropped. A selector left with only *, html or body
links nothing. The rule could match when every remaining compound names a
tag, classes and an id the page has. The page has the tags, classes and ids
in its markup, the elements the HTML parser always adds, and every word in
the scripts it runs, since a script may add a class or build an element.

The base is read from the folder above the components folder.

Usage: python3 scripts/link-components.py public static/css/components
"""

import hashlib
import html.parser
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
POLICY = ROOT / "skeletonic-ui.json"
BASE = '<link rel="stylesheet" href="/css/skeletonic-ui-base.min.css">'
LINK = '<link rel="stylesheet" href="/css/ui/{}.min.css">'
LINKED = re.compile(r'<link rel="stylesheet" href="/css/ui/[0-9a-f]{16}\.min\.css">')
WORD = re.compile(r"[A-Za-z][\w-]*")
COMPOUND = re.compile(r"^(?P<tag>[A-Za-z][\w-]*|\*)?(?P<rest>(?:[.#][\w-]+)*)$")
IMPLIED = {"html", "head", "body"}


def components():
    """Component names in bundle order, from skeletonic-ui.json."""
    return json.loads(POLICY.read_text(encoding="utf-8"))["components"]


def split_top(text, separator=","):
    """Split text at separators outside parentheses and brackets."""
    parts, depth, start = [], 0, 0
    for index, char in enumerate(text):
        if char in "([":
            depth += 1
        elif char in ")]":
            depth -= 1
        elif char == separator and depth == 0:
            parts.append(text[start:index])
            start = index + 1
    parts.append(text[start:])
    return [part.strip() for part in parts if part.strip()]


def open_block(stack, prelude, found):
    """Enter a block; keep its selectors if it is a style rule."""
    stack.append(prelude.strip())
    keyframes = any(re.match(r"@[\w-]*keyframes", head) for head in stack)
    if not stack[-1].startswith("@") and not keyframes:
        found.extend(split_top(stack[-1]))


def selectors(css):
    """Every style rule's selectors, outside @keyframes."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
    found, stack, prelude, quote = [], [], "", ""
    for char in css:
        if quote or char in "\"'":
            quote = "" if char == quote else quote or char
        elif char in "{};":
            if char == "{":
                open_block(stack, prelude, found)
            elif char == "}" and stack:
                stack.pop()
            prelude = ""
            continue
        prelude += char
    return found


def reduce(selector):
    """The selector's compounds after reduction, or None if none is specific."""
    reduced = selector
    while re.search(r"\([^()]*\)", reduced):
        reduced = re.sub(r"\([^()]*\)", "", reduced)
    reduced = re.sub(r"\[[^\]]*\]", "", reduced)
    reduced = re.sub(r"::?[\w-]+", "", reduced)
    reduced = re.sub(r"\.is-[\w-]+", "", reduced)
    compounds = [c for c in re.split(r"\s*[>+~]\s*|\s+", reduced.strip()) if c]
    return compounds if any(c not in ("*", "html", "body") for c in compounds) else None


def requirement(compound):
    """(tag, classes, ids) a compound needs; tag is None for any."""
    match = COMPOUND.match(compound)
    if match is None:
        raise ValueError(f"link-components: cannot read selector compound {compound!r}")
    tag = match["tag"] if match["tag"] not in (None, "*") else None
    names = re.findall(r"([.#])([\w-]+)", match["rest"])
    classes = frozenset(name for kind, name in names if kind == ".")
    ids = frozenset(name for kind, name in names if kind == "#")
    return tag and tag.lower(), classes, ids


def plan(css_dir):
    """[(name, [[requirement, ...] per selector])] in bundle order."""
    result = []
    for name in components():
        rules = []
        for selector in selectors((css_dir / f"{name}.min.css").read_text(encoding="utf-8")):
            compounds = reduce(selector)
            if compounds:
                rules.append([requirement(c) for c in compounds])
        result.append((name, rules))
    return result


class Facts(html.parser.HTMLParser):
    """The tags, classes, ids and script words of one page."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags, self.classes, self.ids = set(IMPLIED), set(), set()
        self.sources, self.in_script = [], False

    def handle_starttag(self, tag, attrs):
        self.tags.add(tag)
        if tag == "table":
            self.tags.add("tbody")
        values = dict(attrs)
        self.classes.update((values.get("class") or "").split())
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "script":
            self.in_script = True
            if (values.get("src") or "").startswith("/"):
                self.sources.append(values["src"])

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_script = False

    def handle_data(self, data):
        if self.in_script:
            self.words(data)

    def words(self, text):
        found = WORD.findall(text)
        self.tags.update(word.lower() for word in found)
        self.classes.update(found)
        self.ids.update(found)


def facts(text, site):
    """Parse a page and fold in the words of the local scripts it loads."""
    page = Facts()
    page.feed(text)
    for source in page.sources:
        script = site / source.split("?")[0].lstrip("/")
        if script.is_file():
            page.words(script.read_text(encoding="utf-8", errors="replace"))
    return page


def satisfied(page, tag, classes, ids):
    return (tag is None or tag in page.tags) and classes <= page.classes and ids <= page.ids


def used(page, components_plan):
    """Names of the components with a rule that could match the page."""
    return [
        name
        for name, rules in components_plan
        if any(all(satisfied(page, *need) for need in rule) for rule in rules)
    ]


def stylesheet(site, css_dir, names):
    """Write the base joined with names' components; return its link tag."""
    files = [css_dir.parent / "skeletonic-ui-base.min.css"] + [css_dir / f"{name}.min.css" for name in names]
    css = "".join(path.read_text(encoding="utf-8") for path in files)
    digest = hashlib.sha256(css.encode("utf-8")).hexdigest()[:16]
    target = site / "css" / "ui" / f"{digest}.min.css"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(css, encoding="utf-8")
    return LINK.format(digest)


def link(site, css_dir):
    """Link every page's components; return (pages, components linked)."""
    components_plan = plan(css_dir)
    pages = linked = 0
    for path in sorted(site.rglob("*.html")):
        # A link from an earlier run is worked out again, not kept.
        text = LINKED.sub(BASE, path.read_text(encoding="utf-8"))
        if text.count(BASE) != 1:
            continue
        names = used(facts(text, site), components_plan)
        path.write_text(text.replace(BASE, stylesheet(site, css_dir, names)), encoding="utf-8")
        pages += 1
        linked += len(names)
    return pages, linked


def main(argv):
    if len(argv) != 3:
        sys.exit("usage: link-components.py <site> <components css dir>")
    pages, linked = link(pathlib.Path(argv[1]), pathlib.Path(argv[2]))
    if pages == 0:
        sys.exit("link-components: no page links skeletonic-ui-base.min.css")
    print(f"link-components: {pages} pages, {linked / pages:.1f} components each on average")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
