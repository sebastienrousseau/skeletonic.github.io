#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Fail when an integrity attribute does not match the file it names.

Every <link> and <script> in the built HTML that carries an SRI hash is
checked against the bytes of the file it points to. A file edited after
ssg hashed it (as scripts/build.sh once did to highlight.css) is
refused by every browser, and ssg audit does not catch it.

Usage: python3 scripts/check-sri.py public
"""

import base64
import hashlib
import pathlib
import re
import sys

TAG = re.compile(r"<(?:link|script)\b[^>]*>")
INTEGRITY = re.compile(r'integrity="(sha256|sha384|sha512)-([^"]+)"')
URL = re.compile(r'(?:href|src)="(/[^"?#]+)')
SHOWN = 10


def references(root):
    """Yield (page, url, algorithm, expected digest) for each SRI tag."""
    for page in sorted(root.rglob("*.html")):
        for tag in TAG.findall(page.read_text(encoding="utf-8")):
            integrity = INTEGRITY.search(tag)
            url = URL.search(tag)
            if integrity and url:
                yield page, url.group(1), integrity.group(1), integrity.group(2)


def failure(root, url, algorithm, expected):
    """Return why the file behind url fails its digest, or None."""
    target = root / url.lstrip("/")
    if not target.is_file():
        return "MISSING"
    digest = hashlib.new(algorithm, target.read_bytes()).digest()
    if base64.b64encode(digest).decode() != expected:
        return "MISMATCH"
    return None


def main():
    root = pathlib.Path(sys.argv[1])
    checked = failed = 0
    for page, url, algorithm, expected in references(root):
        checked += 1
        reason = failure(root, url, algorithm, expected)
        if reason is None:
            continue
        failed += 1
        if failed <= SHOWN:
            print(f"{reason} {page.relative_to(root)} -> {url}")
    print(f"sri: {checked} reference(s) checked, {failed} failure(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
