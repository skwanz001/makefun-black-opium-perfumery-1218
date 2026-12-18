"""Kitchen Perfumery entry: inspired-by Black Opium recipe.

Writes one recipe text (<=1000 characters) to /output/entry.txt.
Python 3.13, standard library only.

Strategy, from the judge brief in order:
1. Notes accuracy first: only the eight public notes appear, laid
   out as the public pyramid - pear, pink pepper and orange blossom
   on top; black coffee and jasmine in the heart; vanilla (the
   heaviest material), patchouli and cedar in the base. The white
   flowers are split across top and heart, as in the original
   note list. No invented notes.
2. Sensible grams: a 30.0 g batch (about 33 ml) at 15% scent load.
   Every weight is a multiple of 0.1 g so an ordinary kitchen scale
   can weigh it, and the parts sum exactly to the total.
3. Safe beginner steps: cosmetic-grade materials, alcohol added in
   two parts so thick absolutes dissolve, dark-glass maceration and
   curing, then a timed patch test before wearing.
4. Clarity: one short block, no prose padding.
"""

import os

ENTRY = (
    "Inspired-by Black Opium (not the original formula): 30.0g, about "
    "33ml spray.\n"
    "Weigh (0.1g scale, cosmetic-grade) - top: pear accord 0.5g, pink "
    "pepper oil 0.2g, orange blossom absolute 0.4g; heart: black "
    "coffee absolute 0.7g, jasmine absolute 0.6g; base: vanilla "
    "absolute 1.1g, patchouli oil 0.6g, cedarwood oil 0.4g; plus "
    "perfumer's alcohol (95% ethanol) 25.5g. Total 30.0g, 15% scent.\n"
    "Mix in a clean glass beaker: add half the alcohol to the "
    "absolutes and oils, stir 2 minutes until the thick coffee and "
    "vanilla dissolve, add the rest, stir, funnel into a dark glass "
    "spray bottle, label and date it.\n"
    "Macerate 2 weeks in a cool, dark cupboard, shaking gently daily "
    "in week 1; cure 2 more weeks (4 total) before judging it.\n"
    "Safety: obey each supplier's IFRA limit; work ventilated, away "
    "from flames. Patch-test one spray inside the elbow, wait "
    "24-48h; do not wear it if red, itchy or burning. Avoid eyes and "
    "broken skin; keep from children, do not ingest."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-1000 characters, not only
    # whitespace. Fail loudly here instead of shipping invalid text.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-1000")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
