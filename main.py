# SPDX-License-Identifier: MIT
"""The Perfect Iced Matcha Latte in Grams: recipe at most 500 chars.

Ratios a home cook can trust: 4 g ceremonial matcha (about 2 tsp) to
60 g water is a strong koicha-leaning base that survives 150 g milk
and ice melt; 12 g honey sweetens without hiding the tea. The tip --
80 C water, never boiling -- is what keeps it sweet, not bitter.
"""
import os
from pathlib import Path

TEXT = (
    "Iced matcha latte (350 ml glass): whisk 4 g ceremonial matcha "
    "with 60 g water at 80 C in a fast W motion for 20 seconds until "
    "foamy and lump-free. Stir in 12 g honey while warm. Fill the "
    "glass with 120 g ice, pour in 150 g cold whole milk, then float "
    "the matcha slowly over the back of a spoon for clean layers. "
    "Tip: water hotter than 80 C scorches matcha bitter; 80 C keeps "
    "it sweet and vivid green, and a 0.5 g pinch of salt in the milk "
    "makes the whole glass taste rounder."
)


def main():
    assert 1 <= len(TEXT) <= 500, len(TEXT)
    assert TEXT.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
