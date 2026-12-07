#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry generator.

Writes one deterministic English forecast to /output/entry.txt
(or to the path given as argv[1]). Standard library only, no network.
"""

import os
import sys

ENTRY = (
    "Bitcoin has flipped from capitulation to momentum. After dipping to "
    "$44,546 intraday, BTC surged 8.7% in 24 hours to $48,184 (CoinGecko); "
    "Coinbase printed a $48,737 high off a $44,573 open. Reclaiming a round "
    "number like $48,000 tends to extend a break, and thin December holiday "
    "liquidity amplifies directional moves into year-end. The large "
    "26 December options expiry concentrates volatility just after "
    "Christmas, so the rally should front-run it. With 18 days to Christmas, "
    "call: $54,000 on Christmas Day 2026, range $49,000\u2013$58,500, "
    "60% confidence. Falsifier: a daily close below $44,500, the breakout "
    "low, voids this call; so do three straight days of net spot-ETF "
    "outflows."
)


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(out_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
