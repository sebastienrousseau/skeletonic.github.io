#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Fail when the built site serves or links an image from anywhere but cloudcdn.pro.

Every image (logo, favicon, screenshot, social card) is served from
cloudcdn.pro and never from skeletonic.com itself. This check refuses
two things in the build output: an image file, which the Worker would
serve, and a reference to an image at any other address, in a page,
stylesheet, script, manifest or sitemap. A data: URI inside a
stylesheet is part of that stylesheet, not a separate download, so it
is not a reference.

Usage: python3 scripts/check-images.py public
"""

import pathlib
import re
import sys

CDN = "https://cloudcdn.pro/"
EXTENSIONS = ("png", "jpg", "jpeg", "gif", "webp", "avif", "svg", "ico", "bmp")
IMAGE = re.compile(r"[^\s\"'()<>,=`]+\.(?:" + "|".join(EXTENSIONS) + r")(?![\w-])", re.IGNORECASE)
TEXT = frozenset({".html", ".css", ".js", ".json", ".webmanifest", ".xml", ".txt"})
SHOWN = 10


def image_files(root):
    """Yield every image file in the build output."""
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix.lower().lstrip(".") in EXTENSIONS:
            yield path


def foreign_references(root):
    """Yield (file, url) for each image address not on cloudcdn.pro."""
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix.lower() in TEXT:
            for url in IMAGE.findall(path.read_text(encoding="utf-8", errors="replace")):
                if not url.startswith(CDN):
                    yield path, url


def findings(root):
    """Return one line per problem, files first."""
    lines = [f"FILE {path.relative_to(root)}" for path in image_files(root)]
    lines += [f"LINK {path.relative_to(root)} -> {url}" for path, url in foreign_references(root)]
    return lines


def main(argv):
    if len(argv) != 2 or not pathlib.Path(argv[1]).is_dir():
        sys.exit("usage: check-images.py <built site directory>")
    root = pathlib.Path(argv[1])
    problems = findings(root)
    for line in problems[:SHOWN]:
        print(line)
    print(f"images: {len(problems)} served outside cloudcdn.pro")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
