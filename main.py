import os

TEXT = """Santal 33 at home: 18% eau de parfum, one 100 g batch.

Weigh in grams (0.01 g scale): perfumer's alcohol 82.0; sandalwood oil
5.4 (creamy heart); cedarwood oil 3.2; cardamom oil 1.2 (spicy sparkle);
orris butter 10% in DPG 2.4 (iris); alpha-ionone 1.6 (violet);
ambroxan 10% in DPG 2.0 (ambrox); leather accord 10% 1.2 (suede);
cypriol oil 1.0 (papyrus). Fragrance 18.0 g + alcohol 82.0 g = 100.0 g.

Method: in a clean glass bottle add sandalwood, cedar, cypriol and
leather first, then orris, ionone, ambroxan, cardamom last. Swirl, cap,
rest concentrate 48 hours. Add alcohol, shake gently, macerate 3 weeks
cool and dark, shaking weekly. If cloudy, chill overnight and coffee-
filter. Label with date; keep from flames, eyes, children.

Safety: never wear undiluted. Check each material's supplier IFRA
category-4 limit against its share of the finished perfume. Patch-test:
one drop on inner elbow, wait 24 hours; if red or itchy, do not use wider.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
