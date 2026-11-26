#!/usr/bin/env python3
"""News-image entry for make.fun news-image-20261125 (trial b112, NUMBERS).

Stdlib-only (os + shutil): copies the pre-rendered entry.png (built by
gen.py with Pillow at build time) into the grader output directory. No
image library is imported here, so this runs in the grader's
stdlib-only environment.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("copied %s -> %s (%d bytes)" % (src, dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()
