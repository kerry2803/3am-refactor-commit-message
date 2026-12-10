#!/usr/bin/env python3
"""Write the 3 A.M. Refactor commit message entry to /output/entry.txt.

One deterministic line: the commit message an AI agent leaves after a
refactor nobody asked for, at 3am. No randomness, no network, no clock.
"""
import os

ENTRY = (
    "I replaced the tangled if-statements in billing with a single lookup "
    "table and every invoice is now wrong in exactly the same way."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back guard: what landed on disk must be byte-identical to ENTRY.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= 160, "entry must be 1-160 bytes"
    assert written.strip(), "entry must not be whitespace-only"


if __name__ == "__main__":
    main()
