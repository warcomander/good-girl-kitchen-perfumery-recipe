"""Kitchen bench perfumery entry: writes the recipe text for grading."""

import os

# The recipe is assembled from its bench sections, in smelling order:
# the bright floral heart, the dark coffee-cacao middle, and the sweet
# almond-tonka-vanilla base, then the beginner making steps and safety.
# Whole grams only on a 100g batch, so any kitchen scale can weigh it
# and each layer total checks itself before the alcohol goes in.
SECTIONS = [
    'GOOD GIRL 100 — whole grams, ready in 14 days\n',
    'Original inspired-by recipe, not the proprietary formula. One 100g bottle on any kitchen scale; fragrance oils in these names, no decimals anywhere:\n',
    'HEART 9g: tuberose 6g, jasmine sambac 3g\n',
    'MIDDLE 4g: coffee 2g, cacao 2g\n',
    'BASE 7g: almond 2g, tonka bean 2g, vanilla 3g\n',
    "Oils 20g + perfumer's alcohol 80g = 100g (20% fragrance; never vodka or rubbing alcohol).\n",
    '1) Tare dark bottle. Base (7g), tare; middle (4g), tare; heart (9g). A wrong layer shows up before the alcohol goes in.\n',
    '2) Add alcohol to 100g total. Cap, shake 30 seconds, label date.\n',
    '3) Macerate 14 days cool and dark, shaking daily in week 1. Day 7, spray paper: flowers over coffee-cacao. Day 14 it is ready: sweet almond-tonka-vanilla lasts longest. Harsh? Rest 7 more days, add nothing.\n',
    'Safety: flammable; ventilate; keep capped from heat, sunlight, eyes, children and broken skin. Patch-test 1 spray on inner forearm, wait 24 hours; stop if redness or itching.',
]

ENTRY = "".join(SECTIONS)

# Bench check before bottling: the batch maths must stay exact, with
# 20g of oils in a 100g bottle giving the stated 20% strength, layer
# subtotals 9 + 4 + 7 = 20g, and every one of the seven public notes
# named in the recipe text.
HEART_GRAMS = (6, 3)
MIDDLE_GRAMS = (2, 2)
BASE_GRAMS = (2, 2, 3)
ALCOHOL_GRAMS = 80
PUBLIC_NOTES = (
    "almond",
    "coffee",
    "tuberose",
    "jasmine sambac",
    "tonka bean",
    "cacao",
    "vanilla",
)


def bench_check() -> None:
    assert sum(HEART_GRAMS) == 9
    assert sum(MIDDLE_GRAMS) == 4
    assert sum(BASE_GRAMS) == 7
    oils = sum(HEART_GRAMS + MIDDLE_GRAMS + BASE_GRAMS)
    assert oils == 20
    assert oils + ALCOHOL_GRAMS == 100
    assert oils / 100 == 0.20
    assert 1 <= len(ENTRY) <= 1000
    lowered = ENTRY.lower()
    for note in PUBLIC_NOTES:
        assert note in lowered, note


def main() -> None:
    bench_check()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
