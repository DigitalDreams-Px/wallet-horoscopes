#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week - make.fun entry.

Writes one horoscope line (at most 20 words, at most 140 characters)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only.
"""

import os

LINE = "Next week, Saturn enters your wallet: you will check the chart at 3am, find nothing changed, and check again anyway."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
