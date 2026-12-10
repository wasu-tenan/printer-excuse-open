#!/usr/bin/env python3
"""The Printer Excuse Open — one excuse line for a printer that dies on deadline day.

Stdlib only. Deterministic: the same line on every run.
Writes exactly one line (no trailing newline) to entry.txt in the output
directory: $MAKEFUN_OUTPUT_DIR, --output, or /output by default.
"""

import argparse
import os
import sys

LINE = "My printer waited until the 9 a.m. board pack was due in eleven minutes, then handed in its notice."


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the printer excuse line to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args(argv)
    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
