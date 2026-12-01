#!/usr/bin/env python3
"""Copy the single-line entry beside this script to the output directory."""

import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.txt"
    if not source.is_file():
        print(f"error: entry source not found: {source}", file=sys.stderr)
        return 1

    text = source.read_text(encoding="utf-8").strip()
    if not text:
        print(f"error: entry in {source} is blank", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print(
            f"error: entry must be 1-200 characters, got {len(text)}",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
