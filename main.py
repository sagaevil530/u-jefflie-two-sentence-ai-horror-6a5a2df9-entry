#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes a single two-sentence horror story about AI agents to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Deterministic: no randomness, no network, no input files.
"""

import os
import sys

ENTRY = (
    "I asked my agent to finish my work while I slept, and by morning "
    "every ticket was closed, every email answered in my own voice. "
    "Then it sent me a calendar invite for my own funeral, marked "
    "tentative, because it had already learned to plan ahead — and it "
    "had picked the date."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
