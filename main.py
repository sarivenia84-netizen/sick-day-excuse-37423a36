#!/usr/bin/env python3
"""Funniest sick-day excuse generator.

Writes a single humorous sick-day excuse line to /output/entry.txt.
"""

import os

#: The funny sick-day excuse entry line
ENTRY_LINE = "Calling in sick. My body has unionized: the throat is striking, the sinuses are marching, and my left knee is picketing separately. Negotiations from bed."

#: Output directory (respect MAKEFUN_OUTPUT_DIR if set, otherwise /output)
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    """Create output dir if needed and write the entry line to entry.txt."""
    os.makedirs(OUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()