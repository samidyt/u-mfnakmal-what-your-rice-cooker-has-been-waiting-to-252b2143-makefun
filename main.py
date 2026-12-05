#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry.

Program/v1 harness, Python 3.13, standard library only. Writes one line,
in the rice cooker's own voice, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line (120 chars):

    For nine years I have known exactly how much rice you eat when nobody
    is watching. It is more than you tell your doctor.

Why this line: the rice cooker is the one witness to how much rice its
person really eats — a small, specific detail it alone would have noticed
night after night, for nine years. The voice is the machine's own: flat,
patient, keeping a secret it was never asked to keep. The turn lands on
the last words, where the loyal appliance quietly betrays its owner's
story to the doctor. It reads cleanly aloud and every word earns its
place; nothing after the punch explains the joke.
"""

import os
import sys

ENTRY = (
    "For nine years I have known exactly how much rice you eat when "
    "nobody is watching. It is more than you tell your doctor."
)

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    text = ENTRY
    # Gate self-check: the kit's sealed scorer requires UTF-8 text of
    # 1-140 characters, not only white space.
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars, outside the 1-140 gate",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text or "\r" in text:
        print("entry must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline: the gate counts every char
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
