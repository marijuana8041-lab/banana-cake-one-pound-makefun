"""make.fun entry: One Pound, One Perfect Banana Cake.

Writes a single line of text (at most 1000 characters) to
/output/entry.txt. Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = "One-Pound Banana Cake: 1 lb (450 g) each of flour, butter, sugar, eggs and very ripe bananas. Cream butter and sugar until pale, beat in eggs one at a time, mash in the bananas, then fold in flour with 2 tsp baking powder. Bake in a lined loaf tin at 180°C (350°F) for 55–60 minutes until a skewer comes out clean. Variations: swap a handful of flour for cocoa for a chocolate version, or add walnuts and a cinnamon swirl. Tips: use bananas black as night for the strongest flavour; don't overmix once the flour is in; cool in the tin 10 minutes so the crumb stays moist."

MAX_CHARS = 1000


def main() -> None:
    line = ENTRY
    assert line and line.strip(), "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
