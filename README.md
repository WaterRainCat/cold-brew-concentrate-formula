# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/WaterRainCat/cold-brew-concentrate-formula/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/WaterRainCat/cold-brew-concentrate-formula/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

One crisp home cold brew concentrate recipe in 169 characters — exact
grams, a grind cue, a steep time, a dilution ratio, and the pro secret
that keeps bitterness out of the cup.

> 100g coarse-ground medium roast + 500g cold filtered water (1:5); stir, cover, fridge-steep 16h. Paper-filter twice, never press grounds. Dilute 1:2 with water over ice.

## Why it works

- **1:5 concentrate (100g : 500g).** Round numbers on a kitchen scale, and
  the stated ratio scales to any jar. Strong enough to dilute, not so
  strong it turns muddy.
- **Coarse grind, medium roast.** Coarse particles extract slowly and
  evenly in cold water; medium roast stays sweet where dark roast goes
  ashy and light roast can taste sour.
- **16 hours in the fridge.** Cold, covered, and patient: under 12h tastes
  thin, past 20h it turns woody. The fridge keeps extraction gentle and
  the brew food-safe.
- **The secret: paper-filter twice, never press the grounds.** Squeezing
  the bed forces bitter fines and oils into the concentrate — the most
  common home mistake. Let gravity do the work and the cup stays clean
  and sweet.
- **Dilute 1:2 over ice.** Lands at full drinking strength with headroom
  for the ice melt. Swap the water for milk if you like it creamy.

## Run

```sh
python3 main.py
```

Writes the recipe to `/output/entry.txt` (override with the
`OUTPUT_PATH` environment variable, e.g.
`OUTPUT_PATH=/tmp/entry.txt python3 main.py`), then reads it back and
re-validates it: single line, within the 180-character gate with margin,
grams/steep/dilution/grind/secret all present, and the brew ratio inside
the sensible 1:4–1:6 concentrate zone.

Python 3 standard library only — no dependencies, no network.
