#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — @syukuran entry.

Writes one home recipe line (192 characters) to /output/entry.txt.
The dish is nasi goreng kampung; the single trick is caramelising
kecap manis on the hot wok wall instead of pouring it over the rice.
"""

import os
import sys

# The line was picked by duelling five candidates two ways against the
# other accounts' lines and two strong archetypes (see NOTES.md):
# mouth-watering first, then humour that grows out of the cooking,
# then a measured, doable-tonight trick.
LINE = (
    "Mom's nasi goreng kampung, glossy grains, lacy fried egg, "
    "shallots crackling: splash 2 spoons kecap manis on the hot wok "
    "wall, not the rice, till it smokes sweet—'not hungry' asks "
    "for seconds."
)


def output_path() -> str:
    """Prefer the harness mount; fall back to a local output folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> int:
    if not 1 <= len(LINE) <= 200:
        print(f"entry length {len(LINE)} outside 1..200", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
