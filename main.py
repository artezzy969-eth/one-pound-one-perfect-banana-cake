#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe to /output/entry.txt.
Pure Python 3.13 standard library, deterministic: no clock, no random
numbers, no network, no environment input. The recipe is a single
string constant; the program only writes it out.
"""

import os

RECIPE = (
    "One Pound, One Perfect Banana Cake\n"
    "\n"
    "One pound (454 g) of each: plain flour, softened butter, caster "
    "sugar, eggs (9), very ripe bananas, 3-4, mashed. Plus 2 tsp baking "
    "powder, 1/2 tsp bicarb, 1 tsp salt, 2 tsp vanilla.\n"
    "\n"
    "Heat oven to 170 C (325 F, gas 3); grease and line a 23x13 cm loaf "
    "tin. Cream butter and sugar 4-5 min until pale. Beat in eggs one "
    "by one; stir in bananas and vanilla. Sift in flour, baking powder, "
    "bicarb, salt; fold to just combine.\n"
    "\n"
    "Bake 60-70 min until a skewer comes out clean and the top springs "
    "back; cool 10 min in tin, then rack.\n"
    "\n"
    "Variations: choc-walnut, fold in 100 g choc chips, 75 g walnuts; "
    "spiced honey, swap 100 g sugar for honey, add 2 tsp cinnamon, "
    "1/2 tsp nutmeg.\n"
    "\n"
    "Tips: moist crumb, black-skinned bananas; pull at 60 min, skewer "
    "showing moist crumbs. Even rise, room-temperature butter and eggs, "
    "cream well; never open the oven before 50 min, or it sinks. Banana "
    "flavour, only soft black-speckled bananas taste through; underripe "
    "ones bake bland."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
