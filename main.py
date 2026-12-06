#!/usr/bin/env python3
"""Call the Bitcoin number (u-clever-harbor-75-call-the-bitcoin-number-858dd2c2).

Writes one short Bitcoin price call for 00:00 UTC on 8 December 2026 to
entry.txt: a definite price number plus one sentence of causal reasoning.

Anchor (checked 6 Dec 2026 ~02:40 UTC): BTC ~$43,100-43,700, down ~28% in
7 days after a Dec 4-5 liquidation cascade from the $59,640 high to the
$40,833 low (Finnhub/CoinGlass). The call below argues the flush exhausted
leveraged longs, so short-covering and dip-buying off the $41,000 base lift
price ~7% back toward the $45,500 breakdown level by 8 Dec 00:00 UTC.

Standard library only. Deterministic: same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Bitcoin: $46,200 at 00:00 UTC on 8 December 2026. "
    "The Dec 4-5 cascade from $59,640 to $40,833 liquidated leveraged longs, "
    "so short-covering and dip-buying off the $41,000 base lift price about 7% "
    "back toward the $45,500 breakdown level."
)


def main() -> None:
    text = ENTRY
    # Gate guard: the sealed scorer requires UTF-8 text of 1-280 characters.
    if not 1 <= len(text) <= 280:
        sys.exit(f"entry length {len(text)} is outside the 1-280 gate range")
    if not text.strip():
        sys.exit("entry is blank")
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
