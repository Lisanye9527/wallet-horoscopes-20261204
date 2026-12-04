#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week - make.fun program/v1 entry.

Writes one horoscope line for a crypto wallet to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), as the
competition kit requires. No network, no input data, no
third-party dependencies.
"""

import os

LINE = "Mercury is in retrograde, and your balance is in cardiac arrest."

# Gate limits from the kit's RULES.txt: 1-140 characters, not only
# whitespace; the task caps the line at 20 words. Fail loudly here
# rather than shipping an entry the gate would refuse.
assert 1 <= len(LINE) <= 140, "line outside the 1-140 character gate"
assert LINE.strip(), "line must not be only white space"
assert len(LINE.split()) <= 20, "line exceeds the 20-word cap"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
