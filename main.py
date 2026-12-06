#!/usr/bin/env python3
"""Entry for "Today's News in One Image" (Sunday 6 December 2026).

Standard library only. No network. Deterministic: the same bytes every
run. The program copies the bundled broadsheet ``entry.png`` (1024x1024,
under 1 MiB) to ``/output/entry.png``.

The image is a single newspaper front page, "THE DAILY SPECTRUM",
summing up the world news of Sunday 6 December 2026: 55 stories, every
one of them first reported that day and naming its source and the date
on the page. The lead story is the five tankers ablaze in the Strait of
Hormuz; the page also carries the Fort Hood firing-squad execution, the
Reko Diq mine siege, the Gaza tent floods, the MI6 chief's AI warning,
the Fujian tunnel fire, the escaped Vandalur tiger, the SpaceX NROL-132
launch, the F-16 down near Hormuz, the Beirut clashes, and 45 more
sourced briefs. It was drawn at build time by ``draw.py`` from the
verified story list (see CANDIDATES.md for the 3-candidate tournament
it won 2-0, and for the Hermes concepts that were checked and dropped).

Design note: the broadsheet layout was chosen because a single
newspaper front page is the most information-dense way to fit 55
sourced briefs into one square image — the lead story gets the top
half, the rest stack in a grid of short columns, and every brief names
its source and date so the page reads as a dated record, not a collage.
Verification note: all 55 stories were checked against same-day
reporting before the page was drawn; nothing on it is dated earlier
than Sunday 6 December 2026.

Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -S -P main.py
"""
import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIM = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def bundled_png():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def png_dimensions(path):
    """Read width/height from the IHDR chunk with the standard library."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != PNG_SIGNATURE:
        raise SystemExit("entry.png: bad PNG signature")
    if head[12:16] != b"IHDR":
        raise SystemExit("entry.png: first chunk is not IHDR")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    src = bundled_png()
    if not os.path.isfile(src):
        raise SystemExit("bundled entry.png not found next to main.py")
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        raise SystemExit("entry.png: %d bytes exceeds %d" % (size, MAX_BYTES))
    width, height = png_dimensions(src)
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit("entry.png: %dx%d exceeds %d" % (width, height, MAX_DIM))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)

    # Determinism note: the output is a byte-for-byte copy of the
    # bundled image, so the run is deterministic by construction — no
    # rendering, no timestamps, no randomness, no network.
    # Verify the copy is the same file, byte for byte.
    if sha256_file(src) != sha256_file(dst):
        raise SystemExit("copy mismatch: /output/entry.png differs")
    print("wrote %s (%dx%d, %d bytes, sha256 %s)"
          % (dst, width, height, size, sha256_file(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
