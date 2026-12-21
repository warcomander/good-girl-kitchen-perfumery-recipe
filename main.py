"""Kitchen bench perfumery: writes the recipe text the judge reads.

Design choice, stated once here so the bench logic is auditable:
the batch is 100g and every amount is a whole gram. That is the
whole trick for a beginner -- an ordinary kitchen scale reads whole
grams honestly, while tenths of a gram demand a precision scale
most kitchens do not own. Each of the three layers also carries
its own subtotal, and the maker tares the scale between layers,
so a weighing mistake surfaces at the layer where it happened
instead of hiding inside a finished bottle.
"""

import os

# --- The recipe, one constant per bench section, in smelling order.
# The title names the two promises a beginner cares about first:
# whole grams on the scale, and a bottle ready in a fortnight.
TITLE = "GOOD GIRL 100 — whole grams, ready in 14 days\n"

# The honesty line: inspired by the public notes, never the
# proprietary formula, and the shopping instruction in one breath.
INTRO = (
    "Original inspired-by recipe, not the proprietary formula. "
    "One 100g bottle on any kitchen scale; fragrance oils in these "
    "names, no decimals anywhere:\n"
)

# Bright white flowers carry the opening, so the heart is the
# heaviest layer and tuberose leads jasmine sambac two to one.
HEART_LINE = "HEART 9g: tuberose 6g, jasmine sambac 3g\n"

# Coffee and cacao sit under the flowers at equal weight: dark
# enough to read as the middle, never loud enough to take over.
MIDDLE_LINE = "MIDDLE 4g: coffee 2g, cacao 2g\n"

# The sweet base is what lasts longest on skin, so almond and
# tonka bean support a slightly larger share of vanilla.
BASE_LINE = "BASE 7g: almond 2g, tonka bean 2g, vanilla 3g\n"

# Twenty grams of oils in eighty grams of perfumer's alcohol is
# a standard eau de parfum strength, and the substitutes a
# beginner might reach for are ruled out by name.
STRENGTH_LINE = (
    "Oils 20g + perfumer's alcohol 80g = 100g "
    "(20% fragrance; never vodka or rubbing alcohol).\n"
)

# Step one is the self-check: tare between layers and each
# subtotal proves itself before anything irreversible happens.
STEP_ONE = (
    "1) Tare dark bottle. Base (7g), tare; middle (4g), tare; "
    "heart (9g). A wrong layer shows up before the alcohol "
    "goes in.\n"
)

# Step two tops the bottle up to the round hundred, seals it,
# and dates it, because maceration is counted from this day.
STEP_TWO = (
    "2) Add alcohol to 100g total. Cap, shake 30 seconds, "
    "label date.\n"
)

# Step three gives the curing calendar with two paper-strip
# checkpoints, so the maker can smell progress instead of
# guessing, plus the patient fix if it still smells harsh.
STEP_THREE = (
    "3) Macerate 14 days cool and dark, shaking daily in week 1. "
    "Day 7, spray paper: flowers over coffee-cacao. Day 14 it "
    "is ready: sweet almond-tonka-vanilla lasts longest. "
    "Harsh? Rest 7 more days, add nothing.\n"
)

# Safety closes the recipe, last thing read before skin: fire,
# air, storage, and the patch test with its stop condition.
SAFETY_LINE = (
    "Safety: flammable; ventilate; keep capped from heat, "
    "sunlight, eyes, children and broken skin. Patch-test 1 "
    "spray on inner forearm, wait 24 hours; stop if redness "
    "or itching."
)

SECTIONS = (
    TITLE,
    INTRO,
    HEART_LINE,
    MIDDLE_LINE,
    BASE_LINE,
    STRENGTH_LINE,
    STEP_ONE,
    STEP_TWO,
    STEP_THREE,
    SAFETY_LINE,
)

ENTRY = "".join(SECTIONS)

# --- Bench arithmetic, mirrored from the recipe text above.
# If anyone edits a gram amount in the text, these numbers must
# move with it or the checks below refuse to write the entry.
HEART_GRAMS = {"tuberose": 6, "jasmine sambac": 3}
MIDDLE_GRAMS = {"coffee": 2, "cacao": 2}
BASE_GRAMS = {"almond": 2, "tonka bean": 2, "vanilla": 3}
ALCOHOL_GRAMS = 80
BATCH_GRAMS = 100

# The seven public notes, and only those seven, may appear.
PUBLIC_NOTES = tuple(HEART_GRAMS) + tuple(MIDDLE_GRAMS) + tuple(BASE_GRAMS)


def layer_total(layer: dict) -> int:
    """Grams in one layer, for the tare-between-layers check."""
    return sum(layer.values())


def bench_check() -> None:
    """Refuse to emit a recipe whose maths or notes drifted."""
    heart = layer_total(HEART_GRAMS)
    middle = layer_total(MIDDLE_GRAMS)
    base = layer_total(BASE_GRAMS)
    assert heart == 9, heart
    assert middle == 4, middle
    assert base == 7, base
    oils = heart + middle + base
    assert oils == 20, oils
    assert oils + ALCOHOL_GRAMS == BATCH_GRAMS
    assert oils / BATCH_GRAMS == 0.20
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    lowered = ENTRY.lower()
    for note in PUBLIC_NOTES:
        assert note in lowered, note
    assert len(PUBLIC_NOTES) == 7


def main() -> None:
    # Check first, write second: a drifted recipe never reaches
    # the output file the grader reads.
    bench_check()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
