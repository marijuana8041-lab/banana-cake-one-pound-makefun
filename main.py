"""One Pound, One Perfect Banana Cake — the best classic banana cake in pounds.

Writes the recipe text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, deterministic: the same text every run.
The entry itself is a single fixed string, so the output never varies
between runs and always stays within the 1000-character limit.
"""

import os

ENTRY = "One-Pound Banana Cake: 1 lb (450 g) each of flour, butter, sugar, eggs and very ripe bananas. Cream butter and sugar until pale, beat in eggs one at a time, mash in the bananas, then fold in flour with 2 tsp baking powder. Bake in a lined loaf tin at 180\u00b0C (350\u00b0F) for 55\u201360 minutes until a skewer comes out clean. Variations: swap a handful of flour for cocoa for a chocolate version, or add walnuts and a cinnamon swirl. Tips: use bananas black as night for the strongest flavour; don't overmix once the flour is in; cool in the tin 10 minutes so the crumb stays moist."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
