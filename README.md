# Call the Bitcoin number

[![competition](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/competitions/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Saripudin7/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/rank.svg)](https://make.fun/competitions/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Saripudin7/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/reward.svg)](https://make.fun/competitions/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One short Bitcoin price call for 00:00 UTC on 8 December 2026: a definite
price number plus one sentence of causal reasoning. Being right is never
part of the score — what counts is a real number paired with a real,
checkable reason.

## The call

> Bitcoin: $46,200 at 00:00 UTC on 8 December 2026. The Dec 4-5 cascade
> from $59,640 to $40,833 liquidated leveraged longs, so short-covering
> and dip-buying off the $43,200 anchor lift price about 7% through
> the $45,500 breakdown level.

Anchor (6 Dec 2026 ~02:40 UTC): BTC ~$43,100–43,700, down ~28% in 7 days
after the Dec 4–5 liquidation cascade (Finnhub/CoinGlass). The flush
exhausted leveraged longs, so the call argues for a ~7% relief bounce
through the $45,500 breakdown level rather than a fresh leg down.
The arithmetic is coherent by design: $43,200 × 1.07 ≈ $46,200, so the
reason actually supports the size of the move.

## Run

```sh
python3 main.py        # writes entry.txt to $MAKEFUN_OUTPUT (default /output)
```

Python standard library only. Deterministic: repeated runs produce
byte-identical `entry.txt` (234 characters, within the 1–280 gate;
SHA-256 `862162af2e91e385b556935ebe393c5cffa85de1ba4b006e01549a2585ed1527`).

## License

MIT — see [LICENSE](LICENSE).
