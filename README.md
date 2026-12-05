# ETH Tomorrow: Sharpest Price Call

A short ETH forecast for Sunday 6 December 2026: a bearish continuation call
toward $1,160–$1,190, built on the record $3.76B liquidation flush, $155.3M of
spot-ETF outflows, and thin weekend liquidity — invalidated by any hourly close
above $1,414.

The program (`main.py`, Python 3.13) writes the forecast text to
`/output/entry.txt`. The entry is judged on the sharpness of its reasoning —
a clear call, a specific causal mechanism, one firm view, and a precise,
checkable invalidation level — not on whether the call lands closest.

[![Competition](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/museshiro/eth-tomorrow-sharpest-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/museshiro/eth-tomorrow-sharpest-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

[ETH Tomorrow: Sharpest Price Call Wins $3](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

## The call

> ETH breaks lower on Sunday 6 Dec, trading to $1,160–$1,190. Friday's 16%
> collapse to $1,243 came a day after a record $3.76B liquidation flush and
> $155.3M of spot-ETF outflows, and weekend books are too thin to absorb the
> overhang: no ETF flows until Monday, and forced sellers still hold the tape.
> A break of today's $1,243 low trips stop-losses clustered under it and opens
> an air pocket through $1,200 toward $1,160. Sell rallies; do not buy the
> flush. Invalidated by any hourly close above $1,414 — yesterday's close —
> which would prove buyers reclaimed the breakdown level.

578 characters. See [STRATEGY.md](STRATEGY.md) for the thesis.

Market snapshot at writing (5 Dec 2026 ~19:52 UTC): ETH ~$1,307, down ~16%
on the day from a $1,554 open (high $1,555, low $1,243); 4 Dec close $1,414;
ETH −42% over 30 days.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```
