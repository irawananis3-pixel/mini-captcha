"""Funniest CAPTCHA One-Liner — make.fun mini bounty entry.

Writes one line a CAPTCHA challenge says to a human proving they are
not a robot, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

ENTRY = "I watched your mouse wobble for 4.2 seconds. Humans wobble. Robots glide. You may enter \u2014 barely."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
