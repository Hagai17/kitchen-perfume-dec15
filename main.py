"""Kitchen Perfumery entry: writes the recipe to /output/entry.txt.

Deterministic, no network, no clock. The recipe is an original
inspired-by blend built only from La Vie Est Belle's public notes.
"""
import os

ENTRY = """La Vie Est Belle-inspired kitchen blend (30.0 g total, from its public notes)
Top: pear 0.6 g, blackcurrant 0.5 g. Heart: iris 0.8 g, jasmine 0.5 g, orange blossom 0.4 g. Base: praline 1.2 g, vanilla 1.0 g, tonka bean 0.6 g, patchouli 0.4 g. Carrier: perfumer's alcohol 24.0 g (oils 6.0 g + 24.0 g = 30.0 g).
1. Glass spray bottle on a 0.1 g scale; tare to zero. 2. Weigh base oils, then heart, then top last (bright pear stays fresh); drop by drop near each target, swirl 30 seconds. 3. Add alcohol, cap, shake 1 minute, label date. 4. Macerate sealed, dark cupboard, 14 days, shaking every 2-3 days, until praline-vanilla rounds out under the fruity iris heart. Keep from flame; spray lightly.
Patch test before wearing: dab inside elbow, wait 24 hours, and skip it if skin turns red or itchy."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
