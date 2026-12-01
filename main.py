"""Placard from 3026: a museum wall card for a 2026 microwave oven.

The program writes a single sentence of museum copy to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The text is a fixed, hand-written wall card: a year-3026 gallery label
explaining an ordinary 2026 household object -- the microwave oven --
straight-faced, to people who have never seen one. It names the real
object and its habits: heating food with invisible waves, beeping three
times when finished, and then being ignored until the food went cold.

The output is fully deterministic: the same text is written on every
run, with no randomness, no wall-clock time, no network access and no
dependence on the environment beyond the output directory.
"""

from __future__ import annotations

import os
import sys

# The placard: one sentence, 218 characters, a single full stop at the end.
PLACARD = (
    "Microwave oven, steel and plastic, 2026: a box that heated food by "
    "bombarding it with invisible waves for two minutes, beeped three "
    "times to announce it was finished, and was then ignored until the "
    "food was cold again."
)

MAX_CHARS = 280


def main() -> int:
    text = PLACARD
    # Gate self-check: UTF-8 text of 1 to 280 characters, not only whitespace,
    # a single sentence (exactly one full stop, at the end).
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"placard is {len(text)} characters, outside 1..{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("placard is only whitespace", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("placard is not exactly one sentence", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(encoded)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
