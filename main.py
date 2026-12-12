"""The Funniest One-Line Thing Your Laptop Said Before Dying entry for make.fun."""

import os

# The entry line: 91 characters, limit 120.
# Verified locally: entry.txt matches LINE exactly, no trailing newline.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = "Tell my tabs I loved them — all forty-seven, even the one playing music I could never find."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
