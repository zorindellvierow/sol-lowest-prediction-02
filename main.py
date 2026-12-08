#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes one line (1-180 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Stdlib only, deterministic.
"""

import os

PREDICTION = (
    "Lowest $57.42: SOL loses $58 support after three rejections at $60, "
    "leveraged longs flush out before dip buyers step in."
)


def main():
    line = PREDICTION.strip()
    assert line, "prediction must not be blank"
    assert "\n" not in line and "\r" not in line, "prediction must be one line"
    assert 1 <= len(line) <= 180, f"prediction length {len(line)} outside 1-180"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
