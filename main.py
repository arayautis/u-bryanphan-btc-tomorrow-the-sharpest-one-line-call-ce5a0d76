#!/usr/bin/env python3
"""Stranded at $51,100 - BTC Tomorrow: The Sharpest One-Line Call.

Entry for make.fun competition
u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.

The program writes one sentence (133 characters) to /output/entry.txt:
an exact BTC/USD close call for tomorrow and the single catalyst behind it.

Thesis (grounded 10 Dec 2026, ~04:50 UTC):
- BTC bounced from the $40,833 low (5 Dec) and reclaimed $50,000 intraday,
  topping at $51,100 right before the Fed's 9 Dec hike; it dipped to $49,123
  after the announcement and closed the day back near $50,400. The hike is
  absorbed, so the $51,100 top is the level to beat.
- November CPI prints today (10 Dec, 08:30 ET); consensus is -0.1% m/m
  headline. A cool print strands the shorts who sold the $51,100 top, and
  they pay up to get back in, lifting the close to $51,400.
No network, no input files: the call is fixed text, written verbatim.
"""

import os

CALL = (
    "Bitcoin closes tomorrow at $51,400 as a -0.1% November CPI print "
    "strands the shorts who sold $51,100, and they pay up to get back in."
)


def main() -> None:
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars, must be 1-160"
    assert CALL.strip() == CALL and CALL.count("\n") == 0
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
