#!/usr/bin/env python3
"""The Worst Pizza Topping — writes the entry to entry.txt.

Pitch a terrible pizza topping. One line, 157 characters.
"""

import os

ENTRY = (
    # 157 characters: named customer, shop, order time, awful topping, inspector.
    "At 11:47 p.m., Dave ordered Tony's 'Leftover Sushi Pizza' — raw "
    "salmon on tomato sauce, wasabi drizzle, and a health inspector who "
    "arrived before the driver."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
