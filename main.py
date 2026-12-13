"""Write one line: the funniest excuse for a 400-line Hello World config.

Entry for the make.fun bounty "Funniest One-Line Excuse: a 400-Line
Config for Hello World"
(u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8).

The line is written to entry.txt (UTF-8, exactly one line, <=160 chars).
The output directory is resolved in this order:
  1. $MAKEFUN_OUTPUT_DIR, when set
  2. /output
  3. ./output (local-run fallback)
"""

import os

LINE = (
    # Winner of the 3 candidates in CANDIDATES.md: 12 + 388 = 400, so the
    # arithmetic IS the joke; "formal apologies" reframes config bloat as
    # diplomacy, and the 3 a.m. page is the concrete lived-in consequence.
    "Hello World is 12 lines; the other 388 are formal apologies "
    "to the 14 services that page me at 3 a.m. if I delete one."
)


def output_dir() -> str:
    """Pick the first writable output directory from the resolution order."""
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    return "./output"


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 160, f"entry must be 1-160 chars, got {len(line)}"
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
