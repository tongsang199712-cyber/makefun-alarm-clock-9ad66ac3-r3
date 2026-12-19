"""World's Worst Alarm Clock: Wake the Cat — entry program.

Writes the bundled artwork to the output directory as entry.png.
Deterministic: the same bytes on every run.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "entry.png")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.png")


def main():
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(ASSET, "rb") as src:
        payload = src.read()
    with open(dest, "wb") as dst:
        dst.write(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
