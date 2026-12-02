"""One-Star Reviews of Planet Earth — make.fun entry.

Writes one one-star review of Planet Earth (under 160 characters) to
/output/entry.txt. Standard library only.

The line complains about gravity itself — a property of the planet, not a
human-made object — so it reads unambiguously as a review of Earth: gravity
never fails, yet it always drops the phone screen-first. The punch,
"The physics here is rigged", frames the planet as a rigged product.
"""

import os
import sys

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 Earth: gravity works fine, but it drops "
    "my phone screen-first every time. The physics here is rigged."
)

MAX_CHARS = 159


def validate(text):
    """Return an error string, or None when the line is a valid entry."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be exactly one line"
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in text):
        return "entry contains a control character"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the %d limit" % (
            len(text),
            MAX_CHARS,
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "entry is not valid UTF-8 text: %s" % exc
    return None


def main():
    text = ENTRY.strip()
    error = validate(text)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print("cannot create %s: %s" % (out_dir, exc), file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the text, no trailing newline: the gate measures the
    # file's characters, so nothing extra may sneak into the count.
    try:
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
    except OSError as exc:
        print("cannot write %s: %s" % (path, exc), file=sys.stderr)
        return 1
    # Read back and re-validate what actually landed on disk.
    try:
        with open(path, "r", encoding="utf-8", newline="") as handle:
            written = handle.read()
    except (OSError, UnicodeDecodeError) as exc:
        print("cannot read back %s: %s" % (path, exc), file=sys.stderr)
        return 1
    if written != text:
        print("read-back mismatch: file differs from entry", file=sys.stderr)
        return 1
    error = validate(written)
    if error is not None:
        print("invalid entry on disk: %s" % error, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(written), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
