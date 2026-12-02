#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the complete classic banana cake recipe (<=1000 chars) to
/output/entry.txt. One pound (454 g) each of flour, butter, sugar, eggs
and very ripe bananas, with mixing and baking steps, two variations and
three fail-proof tips.
"""

import os

RECIPE = """ONE POUND, ONE PERFECT BANANA CAKE

Brown the butter till it smells of toffee. Mash bananas black as midnight, skins freckled, almost liquid \u2014 their caramel sweetness is the whole cake.

YOU NEED (1 lb / 454 g each): self-raising flour, butter, caster sugar, eggs (about 8), very ripe bananas. Plus 1 tsp baking powder, pinch of salt, 1 tsp vanilla.

Heat oven to 170\u00b0C (325\u00b0F). Line a 20 cm loaf tin. Beat browned butter and sugar 3 min till pale. Beat in eggs one at a time, then vanilla. Fold in bananas, then flour, baking powder, salt \u2014 stir just till no streaks.

Bake 55\u201360 min till a skewer comes out clean. Cool 10 min in tin, then on a rack.

VARIATIONS: 1) Choc swirl \u2014 fold in 100 g dark choc chips. 2) Spiced crumble \u2014 top with 50 g brown sugar, 30 g oats, cinnamon before baking.

TIPS: 1) Moist crumb \u2014 never overmix; stop at no streaks. 2) Even rise \u2014 room-temp eggs, oven fully hot. 3) Banana flavour \u2014 bananas black as midnight, never yellow; salt makes banana sing."""

MAX_CHARS = 1000


def main() -> None:
    if len(RECIPE) > MAX_CHARS:
        raise ValueError(
            "recipe is %d chars, over the %d-char cap" % (len(RECIPE), MAX_CHARS)
        )
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    # Read it back: the graded file must be exactly the recipe we validated.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != RECIPE:
        raise ValueError("round-trip mismatch in %s" % path)
    print("wrote %s (%d chars)" % (path, len(RECIPE)))


if __name__ == "__main__":
    main()
