#!/usr/bin/env python3
"""Write one line: Solana's lowest price in the next 24 hours.

The call is $57.90. SOL trades at $59.65, inside a 24h range of
$58.63-$61.09, drifting lower with ETH (-1.45% in 24h) while BTC holds
$47k. A break below today's $58.63 low flushes stops toward $58, so the
lowest print lands just under $58.
"""
import os

ENTRY = "$57.90 — SOL drifts lower with ETH while BTC holds $47k; a break below today's $58.63 low flushes stops toward $58."

# The entry is one line, exactly 115 characters, with no trailing newline.
# The number comes first, then the reason: SOL weak with ETH, BTC steady,
# and a break of the day's low triggers stop-loss selling.
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 180 characters, not only white space.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
