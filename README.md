# Crispy Puttanesca Gnocchi — Midnight Pantry Rescue Card

[![make.fun](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![Rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/indra260/midnight-pantry-rescue-1217/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![Reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/indra260/midnight-pantry-rescue-1217/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

Entry for the make.fun bounty "Midnight Pantry Rescue Recipe
Cards": one structured multi-line recipe card written
deterministically to `/output/entry.txt`.

Shelf-stable packet gnocchi is pan-fried dry, straight from the
packet and never boiled, until crisp, then glazed in the same pan
with tomato paste fried brick-red, garlic, chilli, olives and
capers. Exact ratios, four numbered steps with heat and timing, one
pan, ten minutes, nothing fresh to shop for, and one pro tip: dry
frying gives a crisp shell and soft centre that boiling destroys.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness. The program checks
its own output against the 600–950 character card length and the key
ratios before writing.
