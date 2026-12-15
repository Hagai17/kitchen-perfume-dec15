"""Kitchen Perfumery entry: writes the recipe to /output/entry.txt.

Deterministic, no network, no clock. The recipe is an original
inspired-by blend built only from La Vie Est Belle's public notes.
"""
import os

ENTRY = """La Vie Est Belle, inspired-by kitchen blend (makes 30.0 g; original blend from the public notes)
Fragrance oils — Top: pear 0.6 g, blackcurrant 0.5 g. Heart: iris 0.8 g, jasmine 0.5 g, orange blossom 0.4 g. Base: praline 1.2 g, vanilla 1.0 g, tonka bean 0.6 g, patchouli 0.4 g. Carrier: perfumer's alcohol 24.0 g. (Oils 6.0 g + alcohol 24.0 g = 30.0 g.)
1. Set a glass spray bottle on a 0.1 g kitchen scale; tare to zero. 2. Weigh in base oils, then heart, then top; swirl 30 seconds. 3. Add alcohol, cap, shake 1 minute. 4. Macerate sealed in a dark cupboard 14 days, shaking every 2-3 days, until the praline-vanilla base rounds out under the fruity iris heart. Spray lightly.
Patch test first: dab a little inside your elbow, wait 24 hours, and do not wear it if skin turns red or itchy."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
