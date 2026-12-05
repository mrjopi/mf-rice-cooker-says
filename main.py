#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — one-line entry writer.

Writes the single entry line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic: same bytes every run.
"""
import os

ENTRY = "Nine years on this counter, and I've outlasted three phones, two diets, and every man who swore he'd cook for you."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
