#!/usr/bin/env python3
"""Midnight Honey-Chilli Butter Toast: writes the recipe to entry.txt.

One slice of bread, four ordinary pantry ingredients, no special equipment.
"""
import os

RECIPE = """Midnight Honey-Chilli Butter Toast

Take one thick slice of white bread. Toast it in a dry pan over medium heat until both sides are deep golden and the edges crackle.

While it is still hot, spread on 1 tablespoon of salted butter and watch it melt into every crumb. Drizzle 1 tablespoon of honey over the top, then scatter a pinch of chilli flakes and a pinch of flaky sea salt.

Eat it right away, while the butter is glossy, the honey is warm and runny, and the chilli leaves a slow, gentle heat on your tongue.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"recipe length {len(text)} chars outside 1-600")
    if not text.strip():
        raise SystemExit("recipe is only whitespace")
    data = text.encode("utf-8")
    data.decode("utf-8")  # validate UTF-8 round-trip
    if "\u2014" in text or "\u2013" in text:
        raise SystemExit("recipe must not contain em/en dashes")
    if not text.isascii():
        raise SystemExit("recipe must be plain ASCII")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("verification failed: bytes on disk differ")
    print(f"wrote {path}: {len(data)} bytes, {len(text)} chars")


if __name__ == "__main__":
    main()
