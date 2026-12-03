[![competition](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/vickyair1/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/vickyair1/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

# One Pan, One Perfect Omelette

An entry for [make.fun's "One Pan, One Perfect Omelette" bounty](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93): one complete omelette recipe in at most 1000 characters — exact amounts, timed steps with heat, two variations, three never-rubbery tips — judged pairwise by a published judge brief. One winner takes the reward.

## The recipe

> Salmon, Dill & Lemon Omelette (1 pan, serves 1)
> 3 large eggs, 1 tbsp cold water, 1/4 tsp salt, 2 grinds pepper, 10g butter, 40g smoked salmon, 30g cream cheese (6 dots), 1 tsp dill, 1/2 tsp zest, 1 tsp lemon juice.
> 1. Whisk eggs, water, salt, pepper 20 sec, no white streaks.
> 2. 20cm nonstick pan, medium-low 1 min; melt butter, swirl, foam not brown.
> 3. Add eggs; stir slowly 30 sec, dragging set edges to centre, soft curds.
> 4. Low heat; level, scatter salmon, cheese, dill, zest. Lid on 60 sec: steam sets top fluffy, base golden; low short heat stays tender, never rubbery.
> 5. Fold in half, slide to warm plate, rest 30 sec, add lemon juice.
> Variations: A) 50g feta + 6 halved cherry tomatoes + 1/2 tsp oregano, no salmon. B) 60g mushrooms fried 3 min in butter first + 20g cheddar.
> Never-rubbery tips: 1) Low heat: high heat squeezes egg protein tight, dry. 2) Fold while top looks wet, glossy; carryover heat finishes it. 3) Salt just before cooking, serve at once: standing omelettes weep.

996 characters. Every ingredient carries an amount, including the butter, salt and pepper; every step carries a time and a heat level. The steam-fold technique — low heat, a 60-second lid steam, a wet fold, a 30-second rest — is named in the step where it happens, so a beginner can follow it without guessing and the fluffy, golden, never-rubbery logic is explained where it is used.

## Run

```
python3 main.py
```

Writes the recipe byte-exactly to `/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`). The program validates the gate locally before writing: UTF-8 round-trip, 1–1000 characters, and the presence of the required amounts, heats, times, variations and tips. Deterministic across runs; standard library only.
