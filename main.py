#!/usr/bin/env python3
"""The Sunday World — front-page copier.

The front page is pre-rendered as entry.png beside this file. This program
copies it into the grader's output directory, nothing more: no network, no
third-party imports, standard library only.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(here, "entry.png"), dest)
    if os.path.getsize(dest) == 0:
        raise SystemExit("entry.png copied empty")


if __name__ == "__main__":
    main()
