#!/usr/bin/env python3
"""Sauvage at Home — one short DIY recipe rebuilding the Dior Sauvage scent
at home from its public notes, with proportions, maceration and dilution
steps, and safety notes. Writes the recipe to /output/entry.txt.
Deterministic: no input, no network, same bytes on every run.
"""

import os

RECIPE = (
    "Sauvage at Home - DIY Eau de Toilette (inspired-by, not the commercial formula)\n"
    "Top: Calabrian bergamot 12 drops. Heart: Sichuan pepper 4 drops, lavender 8 drops, "
    "star anise 2 drops. Base: ambroxan 6 drops, vanilla absolute 5 drops.\n"
    "Blend: in a 30 ml amber glass bottle, add base notes first, then heart, then top; "
    "swirl gently, never shake. Add 22 ml perfumer's alcohol (190 proof) and 3 ml distilled "
    "water for a ~20% extrait; for lighter EDT strength use 12 ml alcohol + 13 ml water.\n"
    "Macerate: cap, store dark and cool for 4 weeks, swirling once a week. Chill 24 h, "
    "filter through coffee paper, rest 48 h before wearing.\n"
    "Wear: 2 sprays on pulse points; lasts 6-8 h. Safety: patch-test on the inner arm first; "
    "never apply undiluted oils; keep from flame; avoid sun on sprayed skin (bergamot is "
    "phototoxic); keep away from children and pets."
)


def main() -> None:
    # The sealed scorer accepts 1 to 1000 characters; guard the text at runtime.
    assert 1 <= len(RECIPE) <= 1000, "entry text must be 1-1000 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
