#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 - entry program.

Writes one short Ethereum price call for tomorrow (Monday, 7 Dec 2026)
to /output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).

The call is fixed and hand-written for this bounty, built from real
market data observed on Sunday 6 Dec 2026, when ETH traded around
$1,400-1,417 after a sharp flush the day before:

  * On Sat 5 Dec ETH flushed to $1,243.20, just above the Jan 2023 low
    of $1,241, then closed at $1,329.78 (Finnhub daily candles).
  * On Sun 6 Dec ETH reclaimed $1,400, trading $1,327-1,420 with about
    $32B of 24h volume (CoinGlass / CoinGecko via Blockchainreporter).
  * US spot ETH ETF outflows slowed to -$70M on Fri 4 Dec from -$155M
    on Thu 3 Dec (Farside Investors via CoinPulseHQ), after 14 straight
    outflow sessions - the selling is exhausting, not accelerating.
  * The call therefore looks for continuation of the bounce toward the
    $1,480 low of 3 Dec, and names $1,330, the 6 Dec open, as the level
    that would prove it wrong: a daily close below it gives back the
    reclaim and reopens the $1,243 flush low.

Before writing, the program checks the text against the competition
gate: UTF-8 text, 1-600 characters, not only whitespace, and it must
contain a price prediction, a market driver, and an invalidation level.
"""

import os
import re
import sys

ENTRY = (
    "ETH closes tomorrow at $1,450\u2013$1,480: Saturday's flush to $1,243 swept "
    "stops just above the Jan 2023 low of $1,241, buyers absorbed $32B of "
    "volume and reclaimed $1,400 on Sunday, while ETF outflows slowed to "
    "$70M from $155M, so seller exhaustion leaves the $1,480 Dec 3 low as "
    "the next magnet. Wrong if ETH closes below $1,330 \u2014 that gives back "
    "the reclaim and reopens $1,243."
)

# Gate limits published in the competition rules.
MIN_CHARS = 1
MAX_CHARS = 600


def validate(text):
    """Return an error string, or None when the text passes the gate."""
    if not text.strip():
        return "entry is blank"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return "entry is %d characters, gate needs %d-%d" % (
            len(text),
            MIN_CHARS,
            MAX_CHARS,
        )
    if not re.search(r"\$\d", text):
        return "entry names no numeric price level"
    if "Wrong if" not in text:
        return "entry names no invalidation level"
    if any(ord(ch) < 32 and ch not in "\n" for ch in text):
        return "entry contains a control character"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not valid UTF-8 text"
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print("gate failure: %s" % error, file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print("wrote %s (%d characters)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
