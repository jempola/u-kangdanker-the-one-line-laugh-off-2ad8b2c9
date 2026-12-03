#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun entry.

Writes a single funny line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, deterministic, offline, no input.
"""

import os
import sys

# The line: everyone knows the 3 a.m. low-battery beep. The turn is not the
# beep itself but what it implies — the detector is not broken, it is
# deliberate, and it holds a grudge. One idea, no wind-up, lands on first read.
LINE = (
    "My smoke detector only beeps at 3 a.m., "
    "which is how I know it has a sense of humour and a grudge."
)

MIN_CHARS = 1
MAX_CHARS = 200


def gate_ok(text: str) -> str | None:
    """Return an error message if text fails the competition gate, else None."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return f"entry is {len(text)} characters, gate allows 1-200"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not UTF-8 text"
    return None


def main() -> int:
    text = LINE.strip()
    error = gate_ok(text)
    if error is not None:
        print(f"entry fails the gate: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
