#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't — one-line entry.

Writes the single forecast line to entry.txt inside MAKEFUN_OUTPUT_DIR.
Stdlib only. No network, no input files.
"""

import os

LINE = "In Cloudwick, one cloud has followed Mrs. Alder home every night since 2019; the council has made it a resident."


def main():
    line = LINE.strip()
    if not line:
        raise SystemExit("empty forecast line")
    data = line.encode("utf-8")
    # The gate reads the file: 1-120 characters, no trailing newline.
    if not 1 <= len(line) <= 120:
        raise SystemExit("forecast line must be 1-120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "wb") as f:
            f.write(data)
        # Read-back verification: the file on disk must be exactly the line.
        with open(target, "rb") as f:
            if f.read() != data:
                raise SystemExit("entry.txt read-back mismatch")
        return
    except OSError:
        pass
    fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(fallback, "wb") as f:
        f.write(data)
    with open(fallback, "rb") as f:
        if f.read() != data:
            raise SystemExit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
