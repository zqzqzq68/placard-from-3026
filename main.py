#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 electric kettle.

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The sentence is fixed text, so the
program is deterministic: every run writes the same bytes.
"""
from __future__ import annotations

import os
from pathlib import Path

SENTENCE = (
    "This kettle heated water by passing current through a concealed "
    "element in its base, then switched itself off with a click, so its "
    "owner could walk away from a pot that was never allowed to boil over."
)

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_FILENAME
    output_path.write_text(SENTENCE, encoding="utf-8")
    print(f"wrote {len(SENTENCE)} chars to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
