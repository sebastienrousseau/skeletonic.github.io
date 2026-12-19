#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Resource hints for the images every page loads from cloudcdn.pro.

Every image is served from cloudcdn.pro (scripts/check-images.py), so the
header logo, and on /templates/ the largest paint, wait for a connection
to a second host. A preconnect in <head> opens it while the HTML is still
arriving. It has no crossorigin attribute: images are fetched in no-cors
mode, and a connection opened for CORS would not be reused for them.

A decorative image from cloudcdn.pro (alt="", such as the 32-pixel header
logo and the footer logo) is fetched at low priority, so it never competes
with the stylesheets and text that make the page's first and largest
paint. Without it the components pages reached their largest paint 60 to
210 ms later in Lighthouse than with a same-origin logo.

Usage: python3 scripts/cdn-hints.py public
"""

import pathlib
import re
import sys

HINT = '<link rel="preconnect" href="https://cloudcdn.pro">'
IMAGE = re.compile(r'<(?:img|link)\b[^>]*\b(?:src|href)="https://cloudcdn\.pro/')
CHARSET = re.compile(r"<meta charset=[^>]*>", re.IGNORECASE)
DECORATIVE = re.compile(r'(<img src="https://cloudcdn\.pro/[^"]+" alt="")(?! fetchpriority=)')


def hinted(text):
    """The page with both hints, or None if it needs neither."""
    text2 = DECORATIVE.sub(r'\1 fetchpriority="low"', preconnected(text) or text)
    return text2 if text2 != text else None


def preconnected(text):
    """The page with the preconnect after its charset, or None if it needs none."""
    if HINT in text or not IMAGE.search(text):
        return None
    charset = CHARSET.search(text)
    if charset is None:
        return None
    return text[: charset.end()] + HINT + text[charset.end() :]


def main(argv):
    if len(argv) != 2 or not pathlib.Path(argv[1]).is_dir():
        sys.exit("usage: cdn-hints.py <built site directory>")
    added = 0
    for page in sorted(pathlib.Path(argv[1]).rglob("*.html")):
        text = hinted(page.read_text(encoding="utf-8"))
        if text is not None:
            page.write_text(text, encoding="utf-8")
            added += 1
    print(f"cdn-hints: hinted {added} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
