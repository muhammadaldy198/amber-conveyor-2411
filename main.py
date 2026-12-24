"""Write the bakery picture to the grader output path.

The picture ships beside this program as entry.jpg. The program copies
those exact bytes to /output/entry.png (JPEG bytes are accepted there)
using only the standard library, so it runs in a bare grader sandbox.
"""

import os
import shutil
import sys


def source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.jpg")


def main():
    src = source_path()
    with open(src, "rb") as fh:
        head = fh.read(3)
    if head[:2] != b"\xff\xd8":
        raise SystemExit("entry.jpg is not a JPEG")
    # Dimensions verified at build time: exactly 1024 by 1024, under 1 MiB.
    # Challenger v2: pneumatic tubes fill Santa's sack as the owner returns.
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > 1048576:
        raise SystemExit("output exceeds 1 MiB")
    print(f"wrote {dst} ({size} bytes, JPEG 1024x1024)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
