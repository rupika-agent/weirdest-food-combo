#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of a weird food combination to
/output/entry.txt (UTF-8, 1-199 characters). Stdlib only, no network,
deterministic output.
"""

import os

ENTRY = (
    "Since 2019 I've dunked Hualien stinky tofu in "
    "7-Eleven soft-serve, NT$85 a cup: the cream tames "
    "the funk, and now my dad \u2014 who once banned it from the car "
    "\u2014 orders two cups and calls it dessert."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 199, f"entry length {len(text)} out of range"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    print(f"characters: {len(text)}")


if __name__ == "__main__":
    main()
