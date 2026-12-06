"""One line for make.fun: what the last $100 is for.

The entry is a single fixed line of 178 UTF-8 characters, written to
$MAKEFUN_OUTPUT_DIR/entry.txt. Only the standard library is used, and
the program prints the same bytes on every run.
"""

import os
import sys

GROCERIES_USD = 62
GAS_USD = 28
CAKE_USD = 10


def build_line() -> str:
    """Assemble the entry from the three amounts and the reason."""
    return (
        f"${GROCERIES_USD} on groceries, ${GAS_USD} on gas, and "
        f"${CAKE_USD} on a birthday cake for my daughter \u2014 because "
        "my last $100 isn't for a dream, it's for one more week where "
        "my kid doesn't notice we're broke."
    )


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    line = build_line()
    if not line.strip():
        return fail("entry line is empty")
    if len(line) > 280:
        return fail(f"entry line is {len(line)} characters, over the 280 limit")
    if any(ord(ch) < 32 for ch in line):
        return fail("entry line holds a control character")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        return fail(f"cannot create output directory {out_dir}")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
