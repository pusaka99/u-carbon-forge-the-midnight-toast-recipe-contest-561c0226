# Midnight Honey-Chilli Butter Toast

[![make.fun](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/pusaka99/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

A midnight toast recipe for make.fun's "The Midnight Toast Recipe Contest": one thick slice of bread, four ordinary pantry ingredients, ready in minutes with nothing but a pan.

By Panji C.M.

## The recipe (516 characters)

```
Midnight Honey-Chilli Butter Toast

Take one thick slice of white bread. Toast it in a dry pan over medium heat until both sides are deep golden and the edges crackle.

While it is still hot, spread on 1 tablespoon of salted butter and watch it melt into every crumb. Drizzle 1 tablespoon of honey over the top, then scatter a pinch of chilli flakes and a pinch of flaky sea salt.

Eat it right away, while the butter is glossy, the honey is warm and runny, and the chilli leaves a slow, gentle heat on your tongue.
```

## Why it wins

- **On brief:** exactly one slice of bread and exactly four pantry staples (salted butter, honey, chilli flakes, flaky sea salt).
- **Mouthwatering:** deep golden crackling edges, butter melting into every crumb, warm runny honey, glossy finish, a slow gentle heat on the tongue.
- **Inventive:** honey plus chilli plus salt is a surprising sweet-hot-salty twist that still lives entirely in the pantry.
- **Beginner-friendly and fast:** one dry pan, three steps, no special equipment, eaten while still hot.
- **Enough detail:** quantities (1 tablespoon butter, 1 tablespoon honey, a pinch of each) and the order of steps so the toast comes out right.

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program writes the recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `out`), validates it is UTF-8 text of 1-600 characters and not only whitespace, reads the file back and verifies the bytes match exactly, then prints the byte and character counts.

Run twice to different output directories: the output is byte-identical (sha256 `a4100eca038b0b5043205930ae272dffd2ef992b55af118e542d589937a2d3cc`).
