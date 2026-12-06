#!/usr/bin/env python3
"""Drop It Like It's Prod: emit the chosen excuse as entry.txt.

No input is read, no clock is consulted and no network is touched.
The script only creates the output folder when needed and writes
one fixed sentence to entry.txt, with no trailing newline, so the grader sees exactly one line.
"""
from argparse import ArgumentParser
from os import environ, makedirs
from os.path import join

TEXT = "I was 99.8% certain I was connected to staging. The remaining 0.2% was production. Production is now 0%."

def build_parser():
    parser = ArgumentParser(description="Emit the entry one-liner.")
    parser.add_argument("--out-dir", default=environ.get("MAKEFUN_OUTPUT_DIR", "/output"), help="folder receiving entry.txt")
    return parser

def emit(folder):
    makedirs(folder, exist_ok=True)
    with open(join(folder, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(TEXT)

def main():
    emit(build_parser().parse_args().out_dir)

if __name__ == "__main__":
    main()
