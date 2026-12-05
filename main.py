#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes a single short ETH forecast for tomorrow to /output/entry.txt.

The call is grounded in the live market snapshot taken at build time
(2026-12-05 ~23:56 WIB / 16:56 UTC, CoinGecko):
  ETH $1,297.57, -16.6% in 24h, 24h volume $46.6B,
  24h range $1,280.62 - $1,555.49.
The program is fully deterministic and stdlib-only: it writes the same
text on every run, with no network access, no randomness and no input.
"""

import os

ENTRY = (
    "ETH falls to $1,210 tomorrow. It just dropped 16.6% in 24 hours on "
    "$46.6B of volume and sits $17 above its $1,280 low with no bounce: "
    "sellers are hitting bids, not meeting buyers. That is a liquidation "
    "cascade \u2014 leveraged longs forced to sell into thinning bids, each "
    "broken round number triggering the next stop cluster. Below $1,280 "
    "there is no traded floor until $1,200, so momentum will keep pressing. "
    "Wrong if ETH closes a 4-hour candle above $1,400: that would mean dip "
    "buyers absorbed the supply and the cascade is over."
)


def _validate(entry: str) -> None:
    """Gate check (competition rules): entry must be 1-600 characters.

    Fail hard instead of writing an out-of-gate file, so a bad edit can
    never silently produce an invalid submission.
    """
    n = len(entry)
    if not 1 <= n <= 600:
        raise SystemExit(f"entry violates 1-600 char gate: {n} chars")
    if entry != entry.strip():
        raise SystemExit("entry has leading/trailing whitespace")


def main() -> None:
    _validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
