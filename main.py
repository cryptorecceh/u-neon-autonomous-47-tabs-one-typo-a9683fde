"""47 Tabs, One Typo — make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The line is the funniest one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo. Deterministic: no randomness,
no time, no network, no environment-dependent output.
"""

import os
import sys

LINE = "I didn't open 47 tabs to fix the typo — I opened them so the typo would confess in front of 46 witnesses first."

MAX_CHARS = 200


def problems(text):
    """Return a list of gate problems for a candidate line (empty if valid)."""
    found = []
    if not text or not text.strip():
        found.append("empty: line must not be blank")
    if len(text) > MAX_CHARS:
        found.append("too long: %d chars exceeds %d" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        found.append("multiline: line must be a single line")
    return found


def main(argv):
    if "--check" in argv:
        print("chars: %d" % len(LINE))
        print("words: %d" % len(LINE.split()))
        bad = problems(LINE)
        if bad:
            for item in bad:
                print("error: " + item, file=sys.stderr)
            return 1
        print("CHECK OK")
        return 0
    bad = problems(LINE)
    if bad:
        for item in bad:
            print("error: " + item, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(LINE)
    print("chars: %d" % len(LINE))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
