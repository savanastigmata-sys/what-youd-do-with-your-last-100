"""What You'd Do With Your Last $100 - make.fun entry (program/v1).

Writes one line (<=280 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. Deterministic: the same line on every run.
"""

import os
import sys

# The entry: every dollar of the last $100 accounted for, and the why.
LINE = (
    "$62 on groceries, $28 on gas, and $10 on a birthday cake for my "
    "daughter \u2014 because my last $100 isn't for a dream, it's for one "
    "more week where my kid doesn't notice we're broke."
)


def main() -> int:
    # Gate check, same rule as the scorer: UTF-8 text, 1-280 chars.
    if not LINE.strip() or len(LINE) > 280:
        print("entry line fails the 1-280 char gate", file=sys.stderr)
        return 1
    # A one-liner must be printable text: reject control characters that
    # would break the sealed gate or the grader's text read.
    if any(ord(ch) < 32 and ch not in "\t" for ch in LINE):
        print("entry line contains a control character", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except PermissionError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
