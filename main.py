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


def validate_entry(text):
    """Enforce the exact constraints the judge scores.

    Returns None when the entry is valid; otherwise raises
    SystemExit(2) naming the violated constraint so a bad entry
    can never be written silently.
    """
    violations = []
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        violations.append(f"not valid UTF-8 ({exc})")
    if len(text) > 280:
        violations.append(f"length {len(text)} chars exceeds 280")
    if len(text) == 0:
        violations.append("entry is empty")
    if "\n" in text or "\r" in text:
        violations.append("entry is not a single line (contains newline)")
    if text.endswith("\n"):
        violations.append("entry has a trailing newline")
    if violations:
        raise SystemExit("entry validation failed: " + "; ".join(violations))
    return None


def main(argv):
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    validate_entry(ENTRY)
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the entry text.
    out.write_text(ENTRY, encoding="utf-8")
    # Re-read the bytes just written and validate them too, so a
    # filesystem/encoding surprise cannot ship a bad entry either.
    validate_entry(out.read_text(encoding="utf-8"))
    print(f"wrote {len(ENTRY)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
