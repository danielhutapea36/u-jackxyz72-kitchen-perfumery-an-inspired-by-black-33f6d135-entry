"""Black Opium-inspired beginner DIY perfume recipe.

Writes one recipe text (at most 1000 characters) to /output/entry.txt.
Standard library only, fully deterministic.
"""

import os
import re

RECIPE = (
    "Black Opium-Inspired Beginner Perfume (30 ml)\n"
    "\n"
    "Blend (grams): perfumer's alcohol 24.0, vanilla absolute 1.2, "
    "black coffee absolute 0.6, jasmine absolute 0.6, orange blossom "
    "absolute 0.5, patchouli oil 0.5, cedarwood oil 0.4, pear accord "
    "0.4, pink pepper oil 0.3. Total about 28.5 g, about 30 ml.\n"
    "\n"
    "Steps: 1. Weigh the oils and absolutes into a clean 30 ml glass "
    "bottle. 2. Add the alcohol, cap and shake gently for 30 seconds. "
    "3. Macerate 14 days in a cool, dark place, shaking once a day. "
    "4. Chill 2 days, filter through a coffee filter, then bottle.\n"
    "\n"
    "Safety: patch test first. Dab one drop on your inner forearm, "
    "wait 24 hours, and stop if it reddens or itches. Never use "
    "undiluted oils on skin, keep away from eyes, and store out of "
    "reach of children."
)


NOTES = (
    "black coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedarwood",
)


def validate(text: str) -> None:
    """Self-check: length, notes, and gram amounts before writing."""
    if not text.strip():
        raise ValueError("recipe is empty")
    if len(text) > 1000:
        raise ValueError(f"recipe is {len(text)} chars, over 1000")
    lower = text.lower()
    for note in NOTES:
        if note not in lower:
            raise ValueError(f"missing Black Opium note: {note}")
    for note in NOTES:
        tail = lower.split(note, 1)[1][:40]
        if not re.search(r"\d+(\.\d+)?", tail):
            raise ValueError(f"no gram amount near: {note}")


def main() -> None:
    text = RECIPE
    validate(text)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
