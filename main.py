#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume.

Writes one short DIY recipe (<=280 chars) to /output/entry.txt: an
inspired-by recreation from the public notes only. Pure stdlib.
"""

import os

MAX_CHARS = 280

ENTRY = (
    "Moiselle DIY 10ml: 8ml alcohol + 2ml oils. Top .4 orange, mandarin, "
    "bergamot, orange blossom. Heart 1.0 Turk rose, jasmine, ylang, mimosa. "
    "Base .6 patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Age 21d dark/cool, shake wkly, filter. Patch-test; flammable; "
    "no eyes/sun."
)


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must be 1-280 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
