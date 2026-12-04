#!/usr/bin/env python3
"""Bitcoin Price Call entry writer (route-c2, post-opening rebuild).

Writes the single 280-character forecast to /output/entry.txt
(the path the competition grader expects), or to the path given
as the first argument. Stdlib only, no network, deterministic:
the forecast text is a fixed constant, so every run produces
byte-identical output.
"""

import sys
from pathlib import Path

ENTRY = (
    "BTC $55,500 at 21:00 WIB, 5 Dec 2026. "
    "The Dec 2 US quantum warning flushed $2B+ of leveraged longs to a "
    "$50,730 low, but changes nothing in Bitcoin's code today. "
    "Dip buyers and ETF inflows ($190M, Dec 2) retrace it to the $55,500 "
    "reclaim level. Below $50,730 invalidates it."
)


def main(argv):
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the entry text.
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
