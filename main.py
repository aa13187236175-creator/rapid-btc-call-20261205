#!/usr/bin/env python3
"""Rapid BTC Call Sprint - make.fun entry.

Builds a one-line Bitcoin price call from three named parts - the
call, the market thesis and the invalidation level - validates it
against the competition gate (1-160 characters), and writes it to
/output/entry.txt.
"""

import os
import sys

# Live market facts checked on Dec 5, 2026 (all times CST):
#   BTC ~$44,700, down ~15% in 24h; Dec 4 low $42,000, first close
#   below $46,000 since 2024; worst week since the Nov 2022 FTX crash.
CALL = "BTC bounces to $48,000"

THESIS = (
    "today's flush to $42,000 was forced selling after a 15% drop, "
    "and buyers defended the 2024 breakout level"
)

INVALIDATION = "wrong below $42,000"

MAX_CHARS = 160


def build_line() -> str:
    """Assemble the entry line: call, thesis, then invalidation."""
    return f"{CALL}: {THESIS}; {INVALIDATION}."


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} limit"
        )


def main() -> int:
    line = build_line()
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)
    print(f"Wrote {len(line)}-char entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
