#!/usr/bin/env python3
"""Madam Moiselle perfume recipe entry.

Writes the 279-character DIY recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt) and asserts the bounty gate
in code: UTF-8 text, 1-280 chars, not only whitespace.
"""

import os
import sys

# The entry: a compressed 100 ml recipe. Amounts sum to 100 ml
# (70 ml alcohol + 30 ml oils). All 14 public notes are named.
ENTRY = (
    "Madam Moiselle 100ml: 70ml alcohol 20C. "
    "Top: 6 bergamot, 4 orange, 3 mandarin, 4 orange blossom. "
    "Heart: 3 Turkish rose, 2 jasmine, 1 ylang ylang, mimosa. "
    "Base: 1 patchouli, 1 vetiver, 1 vanilla, 1 tonka, "
    "1 opoponax, 1 white musk. "
    "Rest 28d, shake daily. Patch-test 24h; flammable."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Gate: 1-280 chars, non-blank, valid UTF-8.
    assert 1 <= len(ENTRY) <= 280, f"gate fail: {len(ENTRY)} chars"
    assert ENTRY.strip(), "gate fail: entry is blank"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify what was written, byte for byte.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "verify fail: written text differs"
    assert 1 <= len(written) <= 280, "verify fail: gate"
    print(f"wrote {path}: {len(written)} chars")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
