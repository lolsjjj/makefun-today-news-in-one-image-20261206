#!/usr/bin/env python3
"""Write the entry image for make.fun: Today's News in One Image.

The page (a 1024x1024 newspaper-style front page summing up the world
news of Sunday 6 December 2026) is bundled with this program as
entry.png.  This program only copies that bundled image to the output
directory the grader provides, using the standard library only, so it
runs in a bare environment with no network and no third-party packages.

After copying, it verifies the output: the file must start with the PNG
signature and must be exactly as large as the bundled source, so a
truncated or failed copy is reported instead of silently passing.
"""

import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")

    shutil.copyfile(source, target)

    with open(target, "rb") as handle:
        header = handle.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        print("error: output is not a PNG file", file=sys.stderr)
        return 1
    if os.path.getsize(target) != os.path.getsize(source):
        print("error: output size does not match the bundled image",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
