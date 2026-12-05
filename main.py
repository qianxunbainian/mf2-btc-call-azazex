#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case - make.fun entry.

Writes one forecast text (at most 280 characters) to /output/entry.txt:
a specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026,
plus the reasoning behind that number and what would change the call.

Standard library only; no network access; deterministic output.
"""

import os

# The call, in the judge's order: the number first, then the case that
# produces it, then what would change the call.
HEADLINE = "BTC/USD $43,850 at 21:00 WIB (14:00 UTC), 5 Dec 2026."
CASE = (
    "Two record long-liquidation days ($3.9B) and a 14-day RSI near 13 "
    "say forced selling is spent; the twice-defended $42,000 low anchors "
    "a bounce into the print, capped below $45,500 by ETF outflows."
)
RISK = "Dead if $42,000 breaks."

ENTRY = f"{HEADLINE} {CASE} {RISK}"

# The gate only accepts UTF-8 text of 1 to 280 characters.
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"


def output_path() -> str:
    """Where the entry is written: /output in the grading sandbox; when that
    is not writable (a local dry run as an unprivileged user), fall back to
    ./output so the entry can still be inspected."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except PermissionError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> None:
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
