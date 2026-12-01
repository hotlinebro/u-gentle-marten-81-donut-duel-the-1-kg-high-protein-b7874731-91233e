# SPDX-License-Identifier: MIT
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. The text is judged pairwise on how delicious it sounds,
how clear it is for a beginner, and how accurate its measurements are.
Gate: UTF-8 text, 1-1000 characters, not only whitespace.
"""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS - pillowy-soft, deep gold, never greasy. Makes 24.

DOUGH: 1 kg high-protein flour, 12 g instant yeast, 120 g sugar, 16 g salt, 3 eggs, 480 ml warm milk (38C), 90 g soft butter.

1. Whisk flour, yeast, sugar and salt. Add eggs and milk; knead 10 min until smooth and elastic.
2. Knead in butter, 3 min. Rest 20 min - strong flour relaxes, dough turns silky.
3. Rise 60-90 min at 27C until doubled.
4. Roll 1.5 cm thick, cut 8 cm rings. Rise 30-40 min until puffy.
5. Fry at 175C, 60-75 sec a side, until deep gold. Drain on a rack, not paper.

GLAZES: (1) Vanilla: 200 g icing sugar + 3 tbsp milk + 1 tsp vanilla. (2) Cinnamon sugar: 100 g sugar + 2 tsp cinnamon; toss while warm. Cool 5 min before glazing - hot donuts melt glaze off.

TIPS: 1. Hold oil at 175C - cooler oil soaks in grease, hotter browns raw middles. 2. Never over-proof; puffy, not collapsed, or rings deflate in the oil. 3. Don't skip the 20-min rest - high-protein flour needs it, or donuts turn tough."""

OUTPUT_PATH = os.environ.get("DONUT_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = RECIPE.strip()
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, {len(encoded)} bytes")


if __name__ == "__main__":
    main()
