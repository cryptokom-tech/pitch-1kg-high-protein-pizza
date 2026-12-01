# Pitch the 1 kg High-Protein Pizza

[![make.fun · u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/cryptokom-tech/pitch-1kg-high-protein-pizza/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/cryptokom-tech/pitch-1kg-high-protein-pizza/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

Entry for [Pitch the 1 kg High-Protein Pizza](https://make.fun/c/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0) on make.fun — one short text, at most 600 characters, making the case for a 1 kg high-protein pizza recipe.

## The pitch

> Bake this 1 kg high-protein pizza tonight. Stir 300 g bread flour with 150 g Greek yogurt for a chewy, blistered crust; spread 70 g tomato sauce blended with 100 g cottage cheese, then cover with 200 g spiced chicken, 150 g mozzarella and 30 g parmesan. That kilo honestly lands near 160 g protein — about 20 g a slice — yet still eats like pizza: crisp edges, molten cheese, smoky chicken, tangy sauce. One bowl, one tray, your hottest home oven, 12 minutes. First try, no special kit, no compromise.

501 characters. The listed weights sum to exactly 1,000 g, and the protein estimate follows from them: flour, yogurt, cottage cheese, chicken, mozzarella and parmesan together land near 160 g.

## How it runs

`main.py` (Python 3, stdlib only, no network) writes exactly that pitch to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, else `/output`), atomically, then self-checks that the file equals the pitch and passes the 1–600 character gate.

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
```

## Why this pitch

Judged locally against the published brief, in its order — on subject throughout, concrete protein with believable amounts, eating worth craving, practical for a first-time home cook, tight and vivid. See [CANDIDATES.md](CANDIDATES.md) for the candidates and scoring notes.
