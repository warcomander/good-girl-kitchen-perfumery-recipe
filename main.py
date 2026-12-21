"""Kitchen bench perfumery entry: writes the recipe text for grading."""

import os

# The recipe is assembled from its bench sections, in smelling order:
# the bright floral heart, the dark coffee-cacao middle, and the sweet
# almond-tonka-vanilla base, then the beginner making steps and safety.
SECTIONS = [
    "GOOD GIRL AT THE KITCHEN BENCH — original inspired-by blend, "
    "not the proprietary formula. 30.0g, 18% fragrance, 0.1g scale.\n",
    "Heart: tuberose 1.1g, jasmine sambac 0.8g. "
    "Middle: coffee 0.6g, cacao 0.7g. "
    "Base: almond 0.7g, tonka bean 0.7g, vanilla 0.8g. "
    "Oils 5.4g; perfumer's alcohol 24.6g "
    "(never vodka or rubbing alcohol); total 30.0g.\n",
    "1) Tare dark glass bottle. Add base, then middle, then heart; "
    "swirl 1 minute, cap, rest 48 hours.\n",
    "2) Add alcohol to 30.0g, swirl gently, "
    "label date and formula.\n",
    "3) Macerate 3 weeks cool and dark: shake gently twice in week 1, "
    "then leave still. If cloudy, chill 24 hours, "
    "coffee-filter into spray bottle.\n",
    "Bright white flowers first, dark coffee-cacao beneath, "
    "sweet almond-tonka-vanilla last.\n",
    "Store capped away from heat and sunlight. Safety: flammable; "
    "ventilate; keep from eyes, children, broken skin; "
    "follow supplier IFRA limits. Patch-test 1 spray on inner forearm, "
    "wait 24 hours; stop if redness or itching.",
]

ENTRY = "".join(SECTIONS)

# Bench check before bottling: the batch maths must stay exact, with
# 5.4g of oils in a 30.0g bottle giving the stated 18% strength, and
# every one of the seven public notes named in the recipe text.
OIL_GRAMS = (1.1, 0.8, 0.6, 0.7, 0.7, 0.7, 0.8)
ALCOHOL_GRAMS = 24.6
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
    assert abs(sum(OIL_GRAMS) - 5.4) < 1e-9
    assert abs(sum(OIL_GRAMS) + ALCOHOL_GRAMS - 30.0) < 1e-9
    assert abs(sum(OIL_GRAMS) / 30.0 - 0.18) < 1e-9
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
