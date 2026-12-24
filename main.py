#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest entry.

Writes one funny one-line excuse for being late to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, defaulting to ./output).
"""

import os

EXCUSE = "Sorry I'm late — I set three alarms, and all three voted I deserved twenty more minutes."


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, f"excuse must be 1-160 chars, got {len(EXCUSE)}"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")

    print(EXCUSE)


if __name__ == "__main__":
    main()
