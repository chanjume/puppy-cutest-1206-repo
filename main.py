"""Draw the Cutest Puppy — make.fun entry.

The puppy image (entry.png, 1024x1024, drawn with Pillow on the
builder's machine) is committed in this repository. This program is
stdlib-only: it copies entry.png to the output directory so the
grader, which runs with no network and no third-party packages, can
score it.

Output: $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
The image is the entry itself; nothing is drawn at run time.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()
