"""Write an original Libre-inspired kitchen perfume recipe.

The mechanism is a held-back bright top: the most volatile
materials (mandarin and part of the lavender) are withheld
until day 3 of maceration, so they do not fade while the base
and heart marry. The bottle is then reweighed to exactly
20.00g, and a day-14 blotter test at minute 0, 20 and 120
proves the note order. Fragrance is 3.00g (15%) plus 17.00g
perfumer's alcohol; the smallest amount is 0.10g.
"""

import os

TEXT = (
    "Hold Back the Bright Top - original Libre-inspired "
    "perfume, one 20.00g bottle, 15% fragrance (3.00g oils, "
    "17.00g perfumer's alcohol).\n"
    "Day 0: weigh in base musk 0.35g, vanilla 0.25g, cedar "
    "0.15g, ambergris accord 0.10g; heart lavender 0.30g, "
    "orange blossom 0.50g, jasmine 0.25g; top lavender "
    "0.20g, blackcurrant 0.15g, petitgrain 0.20g. Add "
    "16.85g alcohol, cap, shake 30 seconds, rest dark.\n"
    "Day 3: bright notes fade first, so add held-back "
    "mandarin 0.35g and lavender 0.20g, then alcohol to "
    "exactly 20.00g. Shake, rest dark.\n"
    "Day 14: blotter test at minute 0, 20, 120 - citrus "
    "first, orange blossom/jasmine next, warm musk/vanilla "
    "last. If sharp, rest 3 more days. Label/date; keep "
    "from flame/eyes.\n"
    "Patch test: dab inside one elbow, wait 24 hours; do "
    "not wear if skin reddens or itches."
)

# (stage, ingredient, grams)
DAY0 = [
    ("base", "musk", 0.35),
    ("base", "vanilla", 0.25),
    ("base", "cedar", 0.15),
    ("base", "ambergris", 0.10),
    ("heart", "lavender", 0.30),
    ("heart", "orange blossom", 0.50),
    ("heart", "jasmine", 0.25),
    ("top", "lavender", 0.20),
    ("top", "blackcurrant", 0.15),
    ("top", "petitgrain", 0.20),
]
DAY3 = [("top", "mandarin", 0.35), ("top", "lavender", 0.20)]
ALCOHOL_DAY0_G = 16.85
TOTAL_G = 20.00


def check() -> None:
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    oils = round(sum(g for _, _, g in DAY0 + DAY3), 2)
    assert oils == 3.00, oils
    day0 = round(sum(g for _, _, g in DAY0), 2)
    assert round(day0 + ALCOHOL_DAY0_G, 2) == 19.30
    held = round(sum(g for _, _, g in DAY3), 2)
    top_up = round(TOTAL_G - 19.30 - held, 2)
    assert top_up == 0.15, top_up
    assert round(ALCOHOL_DAY0_G + top_up, 2) == 17.00
    for _, name, grams in DAY0 + DAY3:
        assert name in TEXT.lower(), name
        assert f"{grams:.2f}g" in TEXT, name
    for label in ("Day 0:", "Day 3:", "Day 14:", "Patch test"):
        assert label in TEXT, label


def main() -> None:
    check()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
