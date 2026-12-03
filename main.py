#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun entry (program/v1).

Writes one complete fried rice recipe to /output/entry.txt.
Deterministic and keyless: Python standard library only, no network,
no randomness, no clock, no environment input.

The gate, from the kit's RULES.txt: /output/entry.txt must be UTF-8
text of 1 to 1000 characters, not only white space. The brief also
wants a complete recipe — exact amounts for the sauce, the protein,
the vegetables, the egg and the aromatics; steps with times and heat;
two variation ideas; and three tips for grains that stay separate,
smoky and never soggy — so the program checks those parts are
present before writing.

Why this recipe: the upgrade is real, not the usual soy-and-egg
formula — a kecap manis glaze finished with brown butter, lime and
crispy shallots — while every amount, heat level and time is spelled
out so a first-time cook can follow it without guessing.
"""

import os
import sys

RECIPE = (
    "KECAP-BUTTER FRIED RICE, serves 2. Sauce: 2 tbsp kecap manis, "
    "1 tbsp soy sauce, 1 tsp fish sauce, 1 tsp sambal oelek, juice "
    "of half a lime. Protein: 150g diced chicken thigh. Vegetables: "
    "100g peas and diced carrot, 3 spring onions. Egg: 2, beaten. "
    "Aromatics: 3 garlic cloves, 1 tbsp grated ginger, 1 red chilli, "
    "minced. Method: heat a wok on high 2 minutes until smoking; add "
    "2 tbsp oil, fry the aromatics 30 seconds; add the chicken, cook "
    "3 minutes until browned; push aside, scramble the eggs 1 minute; "
    "add 400g cold day-old rice, toss 2 minutes; pour in the sauce, "
    "toss 2 minutes; fold in vegetables and spring onions, 1 minute "
    "more; finish with 1 tbsp brown butter and crispy shallots. "
    "Variations: (1) prawns and pineapple instead of chicken; "
    "(2) smoked tofu and edamame for a vegetarian version. Tips: "
    "(1) cold day-old rice only, warm rice steams and clumps; "
    "(2) keep the wok as hot as it goes for wok hei; (3) sauce goes "
    "in last, so the grains fry dry first and stay separate, never "
    "soggy."
)

MAX_CHARS = 1000

# Every part the brief demands must appear in the recipe text.
REQUIRED_PARTS = (
    "Sauce:", "Protein:", "Vegetables:", "Egg:", "Aromatics:",
    "Method:", "Variations:", "Tips:",
)


def check(text):
    """Enforce the competition gate and the brief's completeness."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit"
                         % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single text block")
    if any(ord(c) < 32 for c in text):
        raise ValueError("entry contains control characters")
    for part in REQUIRED_PARTS:
        if part not in text:
            raise ValueError("recipe is missing its %s part" % part)
    # The brief wants steps with times and heat levels: the method
    # must name a heat level and at least one timed step.
    if "high" not in text.lower():
        raise ValueError("recipe names no heat level")
    if "minute" not in text and "second" not in text:
        raise ValueError("recipe names no cooking time")
    text.encode("utf-8")


def main():
    check(RECIPE)
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != RECIPE:
            raise ValueError("written entry differs from the checked recipe")
    return 0


if __name__ == "__main__":
    sys.exit(main())
