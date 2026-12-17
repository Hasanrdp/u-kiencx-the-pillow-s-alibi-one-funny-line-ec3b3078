"""The Pillow's Alibi: one funny line, spoken by the pillow itself.

The pillow is not sorry. It was insulted at midnight, promoted itself
by morning, and used its new authority exactly once.
"""

import hashlib
import os

LINE = (
    "Your Honor, he called me 'just a pillow' at midnight — so at 7 a.m. "
    "I promoted myself to management and approved his late start."
)

# Pinned so a stray edit to the line can never slip into the entry:
# the exact bytes below are the whole deliverable.
EXPECTED_BYTES = 130
EXPECTED_SHA256 = "3befc9ace7ff7d24092445ef3d97915cc915d7f0d9f547f86ff729f036409026"


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    raw = LINE.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, len(raw)
    assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
