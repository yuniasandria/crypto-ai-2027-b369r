#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 (make.fun b369).

Outputs a single bold prediction line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure standard library only.
"""

import os

LINE = (
    "Bitcoin hits $250,000 in March 2027, the week your barber launches "
    "an AI memecoin \u2014 and the top is the day your Uber driver shows "
    "you his portfolio."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("prediction must be exactly one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise RuntimeError("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
