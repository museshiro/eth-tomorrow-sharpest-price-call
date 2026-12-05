"""ETH Tomorrow entry: writes one short ETH forecast to /output/entry.txt.

Forecast for Sunday 6 Dec 2026: bearish continuation toward $1,160-$1,190,
invalidated by an hourly close above $1,414 (the 4 Dec close).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "ETH breaks lower on Sunday 6 Dec, trading to $1,160\u2013$1,190. "
    "Friday's 16% collapse to $1,243 came a day after a record $3.76B "
    "liquidation flush and $155.3M of spot-ETF outflows, and weekend books "
    "are too thin to absorb the overhang: no ETF flows until Monday, and "
    "forced sellers still hold the tape. A break of today's $1,243 low trips "
    "stop-losses clustered under it and opens an air pocket through $1,200 "
    "toward $1,160. Sell rallies; do not buy the flush. Invalidated by any "
    "hourly close above $1,414 \u2014 yesterday's close \u2014 which would "
    "prove buyers reclaimed the breakdown level."
)


def main():
    # Gate guard: the sealed scorer requires UTF-8 text of 1-600 chars.
    assert 1 <= len(ENTRY) <= 600 and ENTRY.strip(), "entry fails gate length"
    try:
        path = "/output/entry.txt"
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local-run fallback: /output is not writable on this machine.
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
