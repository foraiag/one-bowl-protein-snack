#!/usr/bin/env python3
"""One Bowl, Five Minutes: Best High-Protein Snack.

Writes the recipe to /output/entry.txt when the harness provides
/output, otherwise to output/entry.txt beside this file.
Gate: UTF-8 text, 1-180 characters, not only white space.
"""

import os
import sys

# Candidates weighed against the judge brief (one vivid five-minute
# high-protein bowl from everyday ingredients first, then flavour,
# genuine speed, real home ingredients, craving appeal):
#  1. Fork-mash a tin of tuna with Greek yogurt, mustard, lemon,
#     chopped pickles and sweetcorn; scoop with cucumber and crisps.
#     Tangy, crunchy, 38g protein, 4 minutes.
#  2. Whisk 3 eggs, microwave 90 seconds, fold in cottage cheese,
#     hot sauce, spring onions and crushed crisps: fluffy, salty,
#     spicy, 32g protein, 4 minutes.
#  3. Cottage cheese, diced tomato and cucumber, olive oil, black
#     pepper, chilli flakes, torn toast soldiers for scooping.
#     Fresh, salty, 28g protein, 3 minutes.
#  4. (chosen) Dessert-level craving from fridge-and-cupboard staples:
#     cold tangy yogurt, peanut-butter swirl, banana, salted crunch,
#     cinnamon warmth. Quantities prove the protein; '3 minutes'
#     proves the speed; no cooking at all.
LINE = (
    "In one bowl: 200g Greek yogurt swirled with 1 tbsp peanut butter "
    "and honey, topped: banana coins, salted peanuts, cinnamon, "
    "granola. Cold, creamy-crunchy, ~32g protein, 3 minutes."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-180")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    local = os.path.join(here, "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
