#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe to /output/entry.txt: an original inspired-by
blend recreating the Baccarat Rouge 540 scent at home from its public
notes (saffron and jasmine on top; amberwood and ambergris in the heart;
fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base).

The blend is a 30 mL bottle at 20%: 6 mL of concentrate plus 24 mL of
perfumer's alcohol. The concentrate is about 108 drops, topped up to 6 mL,
so the proportions add up: base notes first, then the amberwood heart,
then jasmine and saffron last; 4 weeks of maceration for the heavy amber;
a 48-hour rest after dilution. Oakmoss is kept to a 10% dilution within
IFRA limits, and the sugar-cane sweetness comes from a 10% ethyl maltol
dilution.
"""

import os

RECIPE = (
    "Baccarat Rouge 540, Inspired-By Home Blend (30 mL, 20%)\n\n"
    "Concentrate (6 mL): amberwood 24 drops, ambroxan 10% 24 drops, "
    "cedarwood 16 drops, jasmine absolute 12 drops, saffron absolute 10% "
    "12 drops, fir balsam 8 drops, oakmoss absolute 10% 8 drops, ethyl "
    "maltol 10% 4 drops (for the sugar-cane sweetness). Buy the absolutes "
    "and aroma chemicals from a perfumery supplier (Perfumer's Apprentice, "
    "Creating Perfume, Pell Wall).\n\n"
    "1. Add base notes first \u2014 cedar, fir balsam, oakmoss, ambroxan "
    "\u2014 then amberwood, then jasmine and saffron last. 2. Top up to 6 "
    "mL with perfumer's alcohol, cap and shake. 3. Macerate 4 weeks in a "
    "cool dark place, shaking weekly. 4. Dilute: 6 mL concentrate + 24 mL "
    "perfumer's alcohol. 5. Rest 48 hours before wearing.\n\n"
    "Wear: 2 sprays on pulse points; it blooms warm and lasts all day. "
    "Store cool and dark, away from light. Patch-test first; flammable; "
    "saffron can stain light fabric, and oakmoss is kept to a 10% "
    "dilution within IFRA limits."
)


def main() -> None:
    # Gate check, run before writing: 1-1000 characters, not only
    # whitespace, UTF-8, and the recipe must be complete (ingredients with
    # proportions, maceration and dilution steps, wear and storage notes).
    # The recipe is 964 characters.
    assert 1 <= len(RECIPE) <= 1000, "recipe outside the 1-1000 character gate"
    assert RECIPE.strip(), "recipe must not be only whitespace"
    for marker in ("saffron", "amberwood", "ambroxan", "4 weeks", "24 mL"):
        assert marker in RECIPE, f"recipe must contain {marker}"
    RECIPE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
