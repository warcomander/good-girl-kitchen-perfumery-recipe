"""Good Girl inspired kitchen perfumery recipe entry."""

import os

ENTRY = "GOOD GIRL AT THE KITCHEN BENCH — original inspired-by blend, not the proprietary formula. 30.0g, 18% fragrance, 0.1g scale.\nHeart: tuberose 1.1g, jasmine sambac 0.8g. Middle: coffee 0.6g, cacao 0.7g. Base: almond 0.7g, tonka bean 0.7g, vanilla 0.8g. Oils 5.4g; perfumer's alcohol 24.6g (never vodka or rubbing alcohol); total 30.0g.\n1) Tare dark glass bottle. Add base, then middle, then heart; swirl 1 minute, cap, rest 48 hours.\n2) Add alcohol to 30.0g, swirl gently, label date and formula.\n3) Macerate 3 weeks cool and dark: shake gently twice in week 1, then leave still. If cloudy, chill 24 hours, coffee-filter into spray bottle.\nBright white flowers first, dark coffee-cacao beneath, sweet almond-tonka-vanilla last.\nStore capped away from heat and sunlight. Safety: flammable; ventilate; keep from eyes, children, broken skin; follow supplier IFRA limits. Patch-test 1 spray on inner forearm, wait 24 hours; stop if redness or itching."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
