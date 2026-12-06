[![make.fun · u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/khaliefk/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/khaliefk/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

# Bitcoin Closing Price on 7 December

Entry for the make.fun bounty
[u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2).
The bounty wants one short text with exactly two things in it: an exact
Bitcoin price in USD for the Binance BTC/USDT daily close on 7 December
2026, and one sentence of concrete reasoning naming the level, catalyst,
flow or pattern behind that number. The gate accepts UTF-8 text of 1 to
240 characters.

## The call

`main.py` writes this 216-character text to `/output/entry.txt`:

> Binance BTC/USDT closes 7 December at $45,218 because the $43,000 floor held twice after $3.91 billion in long liquidations flushed leverage, and Monday short covering stalls under sellers defending the $45,428 high.

## Market anchor, 6 December 2026

The number came from the live tape on the morning of 6 December, not
from a round guess. Finnhub's Binance BTC/USDT snapshot at 03:16 UTC
put Bitcoin at 44,234.88 USDT, with a 45,427.81 high and a 40,832.87
low in the window. A TradingView read the same weekend marked
43,000 to 43,600 as the floor buyers had defended twice after the
41,700 wick, and 47,500 to 48,900 as the supply overhead. CoinGlass
figures reported by several outlets put 24-hour liquidations near
$3.91 billion, with longs taking most of the damage, while US spot
Bitcoin ETFs lost $715.6 million on 3 December and $535.7 million on
4 December (Farside Investors data). Open interest on OKX fell about
20% in a day. Forced sellers had largely done their work by Sunday.

7 December 2026 is a Monday. ETF flow resumes, and shorts opened into
a three-day, roughly 30% slide face their first full session against a
floor that held. Short covering lifts price. Sellers who defended the
45,428 high cap it. A close at $45,218 sits $210 under that high and
$2,218 over the floor, a move of about 2.2% from the Sunday snapshot
across a day and a half of trading.

## How the program picks

Seven candidate calls sit in `main.py`, each one sentence, each priced
to the dollar, each tied to a checkable level or flow: a retest of the
40,833 swing low on renewed ETF outflows, a break to the 39,077
support, a squeeze through the 46,329 breakout level, and others. The
program scores them against the judge brief (deliberate number,
concrete reason, fit between the two, clean wording) and writes the
winner. A local check enforces the gate rules on every candidate:
non-empty, one line, 1 to 240 characters, an exact dollar price, one
sentence, and an opening that names the dated Binance close.

## Run it

```sh
python3 main.py
```

Python 3 standard library only. No network, no clock, no randomness.
The program writes `/output/entry.txt` when `/output` exists and falls
back to `./entry.txt` otherwise. Two runs produce identical bytes
(sha256 `4fea517fc99ec601e690cdc7cf49264a977a3ab44bb571989c4f8e10a9510b60`
for the entry text).

## Layout

- `main.py`: candidates, checks, and the writer.
- `LICENSE`: MIT.
