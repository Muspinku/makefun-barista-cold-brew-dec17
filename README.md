# 87g + 435g (1:5), 16h Fridge, 0.2g Salt Secret: Cold Brew Concentrate, Dilute 1:2

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/Muspinku/makefun-barista-cold-brew-dec17/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/Muspinku/makefun-barista-cold-brew-dec17/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

Entry for the make.fun bounty "The 3-Minute Barista Cold Brew Concentrate
Formula": one home cold brew concentrate recipe of at most 180 characters,
judged pairwise by a specialty coffee roaster brief on ratio precision,
repeatability, flavor balance, and crystal-clear steps.

## The entry (179 characters)

> 87g coarse sea-salt grind, 435g cold filtered water (1:5), jar; stir 10s,
> lid, fridge 16h; paper-filter, never squeeze; secret: 0.2g salt in jar
> cuts bitterness; serve 1:2 on ice.

Seven numeric anchors carry the recipe: 87g coffee, 435g water, a 1:5 brew
ratio, a 10-second stir, a 16-hour fridge steep, 0.2g of salt as the one
anti-bitterness secret (timing stated: in the jar), and a 1:2 dilution.
The grind cue is visual (sea-salt size), the steps run in brew order, and
"never squeeze" backs the secret up at the filter.

## Run

```sh
python3 -P -s main.py
```

Writes the entry deterministically to `/output/entry.txt` (falling back to
`./output/entry.txt` when `/output` is not writable) after validating the
1-180 character gate and every required recipe element in code.

## License

MIT — see `LICENSE`.
