"""Bitcoin Closing Price on 7 December: one exact price call plus one reason.

The bounty asks for a single text holding exactly two things: one exact
Bitcoin price in USD for the Binance BTC/USDT daily close on 7 December
2026, and one sentence of concrete reasoning naming the level, catalyst,
flow or pattern behind that number. The gate accepts UTF-8 text of 1 to
240 characters.

The call was anchored on the live market of 6 December 2026. Binance
BTC/USDT traded near $44,235 at 03:16 UTC, with a $45,428 high and a
$40,833 low in the snapshot window. The $43,000 floor had held twice
after roughly $3.91 billion of liquidations, mostly longs, flushed
leveraged positioning. 7 December 2026 is a Monday, the first session
with US spot ETF flow and full short-covering potential after the
weekend.

This program is deterministic and uses the standard library only. It
holds seven candidate calls, validates each one, writes the selected
call to /output/entry.txt (falling back to ./entry.txt when /output is
not present), and prints a short summary. Two runs write identical
bytes.
"""

import re
import sys
from pathlib import Path

# Each candidate is one sentence: a Binance BTC/USDT close call for
# 7 December stated to the dollar, followed by the mechanism that is
# supposed to produce that number. Scores rate the candidate against
# the judge brief: a deliberate number, a concrete and checkable
# reason, a tight fit between number and reason, and clean wording.
CANDIDATES = [
    (
        "relief-into-high",
        9,
        "Binance BTC/USDT closes 7 December at $45,218 because the "
        "$43,000 floor held twice after $3.91 billion in long "
        "liquidations flushed leverage, and Monday short covering "
        "stalls under sellers defending the $45,428 high.",
    ),
    (
        "etf-outflow-retest",
        8,
        "Binance BTC/USDT closes 7 December at $41,486 because Monday "
        "spot ETF outflows resume after $715.6 million and $535.7 "
        "million left on 3 and 4 December, breaking the $43,000 floor "
        "toward the $40,833 swing low.",
    ),
    (
        "range-compression",
        6,
        "Binance BTC/USDT closes 7 December at $43,614 because weekend "
        "trade compresses between the $40,833 swing low and the "
        "$45,428 high while open interest sits 20% lower after the "
        "liquidation flush.",
    ),
    (
        "breakout-squeeze",
        6,
        "Binance BTC/USDT closes 7 December at $46,418 because "
        "reclaiming the $45,428 high forces shorts to cover toward "
        "the $46,329 breakout level after the $3.91 billion long "
        "flush left positioning one-sided.",
    ),
    (
        "capitulation-break",
        7,
        "Binance BTC/USDT closes 7 December at $39,842 because losing "
        "the $40,833 swing low on renewed Monday ETF selling opens "
        "the $39,077 support, with the 2 December post-quantum "
        "warning still driving risk-off flow.",
    ),
    (
        "modest-floor-hold",
        8,
        "Binance BTC/USDT closes 7 December at $44,312 because buyers "
        "reclaim the $43,800 rejection zone after two holds of the "
        "$43,000 floor, while the $45,428 high caps a thin Monday "
        "relief bid.",
    ),
    (
        "rebound-target",
        7,
        "Binance BTC/USDT closes 7 December at $45,365 because the "
        "4-hour rebound from demand reaches its first target as short "
        "covering follows the $3.91 billion long liquidation flush.",
    ),
]

# The relief-into-high candidate wins on fit. Its number sits $210
# under the named $45,428 high and $2,218 over the $43,000 floor, so
# the mechanism explains the rise (a flushed long book leaves shorts
# to cover on Monday) and the stop (sellers defend the high). The
# modest floor-hold call is clean but its number follows from no
# single level, and the bearish retest needs Monday ETF selling to
# break a floor that already held twice.
FINAL = CANDIDATES[0][2]

PRICE_PATTERN = re.compile(r"\$\d{1,3}(?:,\d{3})+")
CALL_PATTERN = re.compile(
    r"^Binance BTC/USDT closes 7 December at \$\d{1,3}(?:,\d{3})+ because "
)


def check(text):
    """Raise ValueError unless text passes every local gate rule."""
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry text is {len(text)} characters, gate is 1-240")
    if not PRICE_PATTERN.search(text):
        raise ValueError("entry text holds no exact dollar price")
    if not CALL_PATTERN.match(text):
        raise ValueError("entry text must open with the dated Binance call")
    if not text.endswith("."):
        raise ValueError("entry text must end with a full stop")
    if ". " in text:
        raise ValueError("entry text must hold one sentence of reasoning")


def output_path():
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("entry.txt")


def main():
    for label, _score, text in CANDIDATES:
        try:
            check(text)
        except ValueError as exc:
            print(f"candidate {label} failed check: {exc}", file=sys.stderr)
            return 1
    if FINAL not in [text for _label, _score, text in CANDIDATES]:
        print("FINAL is not one of the checked candidates", file=sys.stderr)
        return 1
    check(FINAL)
    path = output_path()
    path.write_bytes(FINAL.encode("utf-8"))
    price = PRICE_PATTERN.search(FINAL).group(0)
    print(f"wrote {path}: {len(FINAL)} characters, call {price}")
    print(FINAL)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
