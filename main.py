#!/usr/bin/env python3
"""One ETH forecast for tomorrow: price call, thesis, invalidation.

The call, researched 6 Dec 2026 ~07:30 WIB (00:30 UTC) from public price
feeds (Finnhub/Binance, CoinGlass):

- ETH ~$1,330 now, after Dec 5 closed $1,413 and Dec 4 closed $1,414.
- The Dec 4-5 flush ran $1,627 (4 Dec high) to $1,243 (5 Dec low), a
  $384 range; the daily RSI reads 16, deep in oversold territory, and
  US spot ETFs saw $70M of net outflows on 4 Dec — the selling is
  exhausted, not orderly. The 50% retracement of the flush sits at
  ~$1,435, so a relief bounce retesting the $1,413 close is the natural
  first target; the call rounds it to $1,400.
- Invalidation is checkable and honest: a daily close below $1,243, the
  flush low, means it was not a bounce at all.

One number ($1,400), one mechanism (oversold flush + retrace), one line
in the sand ($1,243). No range, no second guess.
"""

import sys

# The call's price level is derived, not asserted: the flush ran $1,627
# to $1,243; its 50% retracement is $1,243 + 0.5 * $384 = $1,435, and the
# 5 Dec close was $1,413. $1,400 sits just under both: a relief bounce
# that retests the close without claiming the downtrend is over.
HIGH = 1_627
LOW = 1_243
RETRACE = 0.5
TARGET = 1_400
INVALIDATION = 1_243

CALL = (
    f"ETH ${TARGET:,} tomorrow: RSI 16 and a ${LOW:,} capitulation wick "
    f"after the ${HIGH:,}\u2192${LOW:,} flush mean the selling is "
    "exhausted, so the relief bounce retests the $1,413 close. "
    f"Invalidation: a daily close below ${INVALIDATION:,} \u2014 then it "
    "is not a bounce, it is a staircase down."
)
CHAR_LIMIT = 600
OUT_PATH = "/output/entry.txt"


def one_line(text: str) -> str:
    """Collapse the forecast to the character cap, keeping its sentences.

    The gate reads the file as written, so the length check runs on the
    final text (no trailing newline counted). The forecast is two
    sentences by design — call plus thesis, then invalidation — so the
    collapse only normalises whitespace and never joins sentences.
    """
    squashed = " ".join(text.split())
    if not squashed:
        sys.exit("call must not be empty")
    if len(squashed) > CHAR_LIMIT:
        sys.exit(f"call is {len(squashed)} chars, over the {CHAR_LIMIT} cap")
    if "$1,400" not in squashed or "$1,243" not in squashed:
        sys.exit("call must commit to a price level and an invalidation level")
    return squashed


def run() -> int:
    call = one_line(CALL)
    with open(OUT_PATH, "w", encoding="utf-8") as out:
        out.write(call + "\n")
    print(f"{call} ({len(call)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
