# ETH Tomorrow: Sharpest Price Call

A deterministic program for the make.fun competition
`u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0`.

Running `main.py` writes one short ETH forecast for tomorrow
(7 December 2026) to `/output/entry.txt`: a directional call with a
percentage target, a causal mechanism naming positioning, stops and
liquidity, and a precise, checkable invalidation condition. The text
is fixed in the source, uses no network, no input files and no
randomness, so repeat runs produce byte-identical output.

## Run

```sh
python3 main.py
```

## Output

`/output/entry.txt` — UTF-8 text, 417 characters.
