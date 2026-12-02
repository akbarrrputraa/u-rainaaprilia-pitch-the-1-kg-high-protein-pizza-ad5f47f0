#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza -- make.fun program/v1 entry.

Writes one short pitch (1-600 characters) to /output/entry.txt and
prints it to stdout. Deterministic: the same text on every run, no
network, no randomness, no input files.

The pitch makes the case for a 1 kg high-protein pizza: a Greek-yogurt
crust, grilled chicken breast and mozzarella carrying about 150 g of
protein in a whole kilo, baked in an ordinary home oven.
"""

import os

PITCH = (
    "One kilo of pizza. Around 150 grams of protein. Zero compromise.\n"
    "\n"
    "The crust is 300 g Greek yogurt kneaded with 250 g self-raising flour "
    "\u2014 soft inside, crisp at the edges. Spread 100 g tomato sauce, then "
    "200 g grilled chicken breast, 150 g mozzarella, torn basil, a drizzle "
    "of olive oil.\n"
    "\n"
    "Fifteen minutes in a 220\u00b0C home oven and it comes out golden and "
    "bubbling, smelling like Friday night. That is a whole kilo of pizza "
    "carrying about 150 g of protein \u2014 roughly 40 g a slice.\n"
    "\n"
    "Bake it tonight. It eats like a cheat meal and counts like meal prep."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 600 chars.
    if not 1 <= len(PITCH) <= 600:
        raise SystemExit(f"pitch is {len(PITCH)} chars, outside the 1-600 gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH, end="")  # stdout is exactly the pitch, same as the file


if __name__ == "__main__":
    main()
