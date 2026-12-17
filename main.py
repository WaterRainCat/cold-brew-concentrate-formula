#!/usr/bin/env python3
"""Write the cold brew concentrate recipe to the entry file.

Stdlib only. The recipe is a single line of at most 180 characters:
exact grams, a grind cue, a steep time, a dilution ratio, and the
anti-bitterness secret (double paper-filter, never press the grounds).
"""

import os
import re
import sys

LINE = (
    "100g coarse-ground medium roast + 500g cold filtered water (1:5); "
    "stir, cover, fridge-steep 16h. Paper-filter twice, never press "
    "grounds. Dilute 1:2 with water over ice."
)

MAX_CHARS = 180
# Keep a safety margin under the gate so a trailing newline or a future
# wording tweak can never push the entry over the limit.
MARGIN = 5


def validate(text: str) -> None:
    """Raise ValueError if the entry would fail the gate or the brief."""
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS - MARGIN:
        raise ValueError(
            f"entry is {len(text)} chars; limit is {MAX_CHARS} "
            f"(keeping a {MARGIN}-char margin)"
        )
    # Required elements from the brief.
    grams = [int(g[:-1]) for g in re.findall(r"\d+g\b", text)]
    if len(grams) < 2:
        raise ValueError("entry must give exact grams of coffee and water")
    coffee_g, water_g = grams[0], grams[1]
    # A concentrate that gets diluted should land near 1:4-1:6; anything
    # outside that is either drinking-strength or sludge.
    if not 4 <= water_g / coffee_g <= 6:
        raise ValueError(
            f"brew ratio 1:{water_g / coffee_g:.1f} is outside the "
            "sensible 1:4-1:6 concentrate zone"
        )
    steep = re.search(r"(\d+)h\b", text)
    if not steep:
        raise ValueError("entry must give a steep time in hours")
    if not 8 <= int(steep.group(1)) <= 24:
        raise ValueError("steep time should be 8-24h for cold brew")
    ratios = re.findall(r"\b1:(\d)\b", text)
    if not ratios:
        raise ValueError("entry must give a dilution ratio like 1:2")
    if "coarse" not in text:
        raise ValueError("entry must give a grind cue")
    if "never press" not in text:
        raise ValueError("entry must keep its anti-bitterness secret")


def main() -> int:
    validate(LINE)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back and re-validate exactly what landed on disk.
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    validate(written.rstrip("\n"))
    if written != LINE + "\n":
        raise ValueError("read-back does not match the intended line")
    print(LINE)
    print(f"({len(LINE)} characters, written to {out_path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
