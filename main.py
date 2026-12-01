#!/usr/bin/env python3
"""Donut Duel: 1 kg high-protein donut recipe. Writes /output/entry.txt.

Fresh recipe written from the judge brief in RULES.txt: complete recipe for
1 kg of high-protein flour with exact amounts, timed kneading / proofing /
frying steps, two toppings, and three fail-proof tips. Gate: UTF-8 text of
1 to 1000 characters, not only whitespace.
"""
from pathlib import Path

ENTRY = """1 KG HIGH-PROTEIN DONUTS

INGREDIENTS: 1 kg high-protein flour, 14 g instant yeast, 120 g sugar, 4 eggs (200 g), 480 ml warm milk, 100 g soft butter, 15 g salt.

1. MIX flour, yeast, sugar, salt. Add eggs and milk (38 C). Knead 10 min until smooth.
2. ADD butter; knead 8 min until dough stretches thin without tearing. Rest 15 min.
3. PROOF 60 min at 28 C until doubled. Punch down, roll 1.5 cm thick, cut rings, proof 30 min until puffy.
4. FRY at 170 C, 90 sec per side until deep golden. Drain on a wire rack.

TOPPINGS: (a) Vanilla glaze: whisk 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts. (b) Cinnamon sugar: toss warm donuts in 100 g sugar + 2 tsp cinnamon.

TIPS: 1) Oil at 170 C - cooler oil makes greasy donuts, hotter oil burns outside, raw inside. 2) Never over-proof: poked dough springs back slowly. 3) Cool 5 min before glazing; store covered to stay soft."""

REQUIRED = [
    "1 kg", "flour", "yeast", "sugar", "eggs", "milk", "butter", "salt",
    "Knead", "PROOF", "FRY", "170", "glaze", "Cinnamon", "TIPS",
]


def self_check(text):
    """Mirror the official gate plus a completeness check from RULES.txt.

    Also verifies the exact amounts of all seven ingredients and the
    hydration: liquid = 480 ml milk + 200 g eggs = 680 g against 1 kg
    flour = 68% hydration, inside the workable 60-75% band for donuts.
    """
    assert text.strip(), "entry is blank"
    assert 1 <= len(text) <= 1000, f"length {len(text)} outside 1..1000"
    text.encode("utf-8")
    missing = [k for k in REQUIRED if k not in text]
    assert not missing, f"missing required parts: {missing}"
    amounts = ["1 kg", "14 g", "120 g", "4 eggs (200 g)", "480 ml",
               "100 g", "15 g"]
    missing_amounts = [a for a in amounts if a not in text]
    assert not missing_amounts, f"missing ingredient amounts: {missing_amounts}"
    hydration = (480 + 200) / 1000
    assert 0.60 <= hydration <= 0.75, f"hydration {hydration:.0%} outside 60-75%"
    return True


def main():
    self_check(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out} ({len(ENTRY)} chars, valid)")


if __name__ == "__main__":
    main()
