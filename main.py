#!/usr/bin/env python3
"""Write the Kitchen Perfumery recipe entry to /output/entry.txt."""

import os

TITLE = "FIRST BOTTLE, 15 GRAMS"
INTRO = (
    "original inspired-by La Vie Est Belle blend (not its formula); "
    "every amount lands on a 0.1g kitchen-scale step."
)
BASE = (
    "perfumer's alcohol 12.0g; praline accord 0.6g, vanilla absolute 0.5g, "
    "tonka bean absolute 0.4g, patchouli oil 0.3g"
)
HEART = "iris butter 0.4g, jasmine absolute 0.3g, orange blossom absolute 0.3g"
TOP = "blackcurrant bud absolute 0.1g, pear accord 0.1g"
MATH = "Scent 3.0g + alcohol 12.0g = 15.0g total, 20% strength."
METHOD = (
    "Stir base in first until dissolved, then heart, then top last so the "
    "bright opening stays bright. Cap and macerate in the dark: shake 10 "
    "seconds daily for a week, rest one more week, spray on paper before "
    "skin; keep from flame."
)
PATCH = (
    "Patch test first: dab inside one elbow, wait 24 hours, and do not "
    "wear it if that spot itches or reddens."
)


def recipe() -> str:
    weighed = f"Weigh into a glass bottle: {BASE}; {HEART}; {TOP}."
    return f"{TITLE} — {INTRO} {weighed} {MATH} {METHOD} {PATCH}"


def main() -> None:
    text = recipe()
    assert 1 <= len(text) <= 800, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
