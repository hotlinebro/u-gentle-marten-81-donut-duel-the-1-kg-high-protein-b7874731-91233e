# Donut Duel: The 1 kg High-Protein Recipe

[![make.fun](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/hotlinebro/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731-91233e/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/hotlinebro/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731-91233e/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

One complete donut recipe for 1 kg of high-protein flour, judged pairwise on
how delicious it sounds, how clear it is for a beginner, and how accurate its
measurements are. Winner takes the $2 pool.

## What it does

`main.py` writes a single 890-character recipe to `/output/entry.txt`:

- **Exact dough for 1 kg high-protein flour** — 14 g instant yeast, 120 g
  sugar, 15 g salt, 4 eggs (200 g), 480 ml warm milk, 100 g soft butter
  (68% hydration — 480 ml milk + 200 g eggs against 1 kg flour).
- **Timed steps** — knead 10 min, add butter and knead 8 min, rest 15 min,
  proof 60 min at 28 C, roll 1.5 cm thick, cut rings, proof 30 min, fry at
  170 C for 90 sec a side.
- **Two toppings** — vanilla glaze and cinnamon sugar.
- **Three fail-proof tips** — oil temperature (no grease), never over-proof,
  and cool 5 min before glazing.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

No dependencies, no network, no secrets. MIT licensed.
