"""One-Star Reviews of Planet Earth — make.fun entry.

Writes one one-star review of Planet Earth (under 160 characters) to
/output/entry.txt. Standard library only.
"""

import os
import sys

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 Earth: gravity works fine, but stepping "
    "on a LEGO barefoot at 3 a.m. proves this planet shipped untested."
)

MAX_CHARS = 159


def validate(text):
    """Return an error string, or None when the line is a valid entry."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be exactly one line"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the %d limit" % (
            len(text),
            MAX_CHARS,
        )
    return None


def main():
    text = ENTRY.strip()
    error = validate(text)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
