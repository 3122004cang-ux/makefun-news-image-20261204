#!/usr/bin/env python3
"""Entry program for the 4 December 2026 news-image bounty.

The front page itself ships as a file, entry.png, and this program's only
job is to place an exact copy of it at /output/entry.png, then prove the
copy is byte-identical by comparing SHA-256 digests.

Nothing here is random and nothing depends on the clock, so running it
twice writes the same bytes both times.
"""

import hashlib
import os
import shutil
import sys

EXPECTED = "b644aede9adea31fc1eaac53d33a2d42f2197f52d1b294f2a7077073905ebd2d"


def _digest_of(path):
    """SHA-256 of a file, read in one go; the page is far under 1 MiB."""
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    digest = _digest_of(target)
    if digest != EXPECTED:
        print(f"error: {target} sha256 {digest} != expected {EXPECTED}",
              file=sys.stderr)
        sys.exit(1)
    print(f"Wrote {target} ({os.path.getsize(target)} bytes, sha256={digest})")


if __name__ == "__main__":
    main()
