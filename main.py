#!/usr/bin/env python3
"""Rapid BTC Call Sprint - make.fun entry.

Writes the one-line entry to /output/entry.txt.
"""

import os

LINE = ("BTC bounces to $48,000: today's flush to $42,000 was forced selling after a 15% drop, and buyers defended the 2024 breakout level; wrong below $42,000.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
