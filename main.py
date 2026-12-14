"""Write a short homemade perfume recipe inspired by Coco Mademoiselle."""

import os

RECIPE = (
    "Mademoiselle at the Kitchen Table (10 ml, 20 minutes)\n"
    "Need: a small glass spray bottle, a dropper, 8 ml perfumer's "
    "alcohol (or plain high-proof vodka).\n"
    "1. Base, into the bottle: patchouli 3 drops, vetiver 2, vanilla 3, "
    "white musk oil 3. Swirl into one oil.\n"
    "2. Heart: May rose 6 drops, jasmine 5. Swirl; this soft floral "
    "middle follows the first bright minute.\n"
    "3. Fresh twist: stir sweet orange 8 drops, bergamot 6, lychee oil "
    "4 in a teaspoon, then add it last so the citrus stays sparkling "
    "above the base.\n"
    "4. Add alcohol, cap, shake 30 seconds, rest somewhere dark "
    "overnight. Wearable tomorrow, rounder after a week.\n"
    "Patch-test first, keep from flames, label with the date. One "
    "spray: orange sparkle, rose-jasmine heart, clean patchouli-musk "
    "warmth all evening.\n"
)


def main():
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
