#!/usr/bin/env python3
"""The Self-Checkout Is Judging You — make.fun entry.

Writes one funny line in the voice of a smug self-checkout machine
to /output/entry.txt (the gate wants 1-200 UTF-8 characters).

Pure standard library only; no third-party packages, no network,
no files read from anywhere else. The line is fixed in this file.
"""

import os

LINE = (
    "I have scanned 47 items and not one of them is a vegetable. "
    "At this point I am a vending machine with opinions."
)


def main() -> None:
    # 111 characters: inside the 1-200 gate, single line, no padding.
    # Explicit checks, not asserts: asserts vanish under `python -O`,
    # and the gate must hold in every run, optimized or not.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} characters, gate is 1-200")
    if LINE.strip() != LINE or "\n" in LINE:
        raise ValueError("line must be a single line with no padding")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
