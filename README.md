[![make.fun bounty](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/kskbl123868/makefun-mini-ai-stocks-bitcoin/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/kskbl123868/makefun-mini-ai-stocks-bitcoin/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

# AI Stocks or Bitcoin: One Line, One Year Out

A make.fun bounty entry: one sharp English line, at most 180 characters,
calling whether AI stocks or Bitcoin outperforms over the next 12 months,
and why.

## The line

> AI stocks will outperform Bitcoin over the next 12 months: earnings compound like rent on the future, while Bitcoin waits for a richer buyer for the same coin.

## The call

AI stocks win the year. The reason is cash flow: AI businesses sell
compute, software, and services that customers pay for again and again,
so earnings compound like rent collected on the future. Bitcoin produces
no earnings; its return depends entirely on a later buyer paying more for
the same coin. Over a 12-month horizon, compounding rent beats waiting
for a richer buyer.

## Run

```sh
python3 -P -s main.py
```

`main.py` (Python 3 standard library only) validates the line — non-empty,
a single line, at most 180 characters, naming both AI stocks and Bitcoin,
committing to a side over 12 months — then writes it plus a trailing
newline to `/output/entry.txt`, falling back to `./output/entry.txt` when
`/output` is unavailable, and prints the line, its character count, and
the path written. Output is deterministic: repeated runs are
byte-identical.

## License

MIT — see [LICENSE](LICENSE).
