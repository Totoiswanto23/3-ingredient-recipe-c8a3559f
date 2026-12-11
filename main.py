#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes one one-line recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Gate: UTF-8 text, 1-160 characters, not only whitespace, single line.
"""

import os
import sys

# The recipe: three cheap staples — eggs, stale bread, canned
# tomatoes — turned into shakshuka; frying the bread and finishing
# with flaky salt is the small trick that makes a $3 pan taste like
# a $30 brunch. Exactly three ingredients named, no extra pantry item.
ENTRY = "Eggs, stale bread, canned tomatoes: fry the bread, simmer the tomatoes, crack in eggs, finish with flaky salt \u2014 a $3 shakshuka that tastes like a $30 brunch."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = ENTRY.strip()

    # Gate validation: 1-160 chars, single line, not only whitespace.
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 160:
        print(f"error: entry is {len(text)} chars, over the 160 limit", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
