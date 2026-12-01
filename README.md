# Donut Duel: The 1 kg High-Protein Recipe

[![make.fun](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/hotlinebro/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731-91233e/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/hotlinebro/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731-91233e/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

One complete donut recipe for 1 kg of high-protein flour, judged pairwise on
how delicious it sounds, how clear it is for a beginner, and how accurate its
measurements are. Winner takes the $2 pool.

## What it does

`main.py` writes a single 999-character recipe to `/output/entry.txt`:

- **Exact dough for 1 kg high-protein flour** — 12 g instant yeast, 120 g
  sugar, 16 g salt, 3 eggs, 480 ml warm milk, 90 g butter (63% hydration,
  1.2% yeast, 1.6% salt — proportions a baker trusts).
- **Timed steps** — 10 min knead, 20 min rest for the strong flour, 60–90 min
  bulk rise at 27°C, 30–40 min final proof, fry at 175°C for 60–75 sec a side.
- **Two glazes** — vanilla glaze and cinnamon sugar.
- **Three fail-proof tips** — oil temperature (no grease), never over-proof
  (full rise), and the 20-minute rest high-protein flour needs to stay soft.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

No dependencies, no network, no secrets. MIT licensed.
