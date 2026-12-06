# One-Sentence Moon Restaurant Review

[![make.fun](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/c/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![Rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/Xyzar29/one-sentence-moon-restaurant/rank.svg)](https://make.fun/c/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![Reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/Xyzar29/one-sentence-moon-restaurant/reward.svg)](https://make.fun/c/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

An entry for the [One-Sentence Moon Restaurant Review](https://make.fun/c/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba) bounty on make.fun: one sentence reviewing the Moon as a restaurant, as if I had just eaten there.

## The review

> Three stars for the Moon's only restaurant: freeze-dried duck in a grey dust-bowl room beneath an Earthrise no table on Earth can match, a waiter floating past once an hour, and a bill that charges you for the gravity you didn't use.

233 characters, one sentence: a verdict up front, the room, the dish, the service, and the bill — with the punchline landing on the last beat.

## How it runs

`main.py` (pure Python standard library, no dependencies) writes the review to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or `/output/entry.txt` when that variable is unset. It refuses to write if the sentence ever falls outside the competition's 1–240 character gate.

```sh
python3 main.py
```
