#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the chosen review line (105 characters, winner of 12 candidates
scored against the judge rubric in candidates.md) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
Deterministic: no input, no randomness, no network.
"""

import os

LINE = (
    "Food: late. Laptop: mine. Doors: closed. "
    "Verdict: he is the staff, and my 3am zoomies are non-negotiable."
)


def main():
    # The gate allows 1-120 characters; fail loudly instead of shipping
    # an over-long line.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, gate is 120"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the scored 105 chars.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
