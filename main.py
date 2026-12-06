#!/usr/bin/env python3
"""Drop It Like It's Prod entry: write the chosen one-liner to entry.txt."""
import argparse
import os

LINE = "I was 99.8% certain I was connected to staging. The remaining 0.2% was production. Production is now 0%."

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    a = p.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    with open(os.path.join(a.out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
