# SPDX-License-Identifier: MIT
"""Write the recipe card for make.fun's Midnight Pantry Rescue bounty."""

import os

CARD = """MIDNIGHT SARDINE-EGG RICE — serves 1, 8 minutes, 1 pan
Need: 1 x 155g tin sardines in tomato sauce; 180g cooked rice (1 packed cup); 1 egg; 1 tsp oil.
Seasoning: 1 small garlic clove, sliced (or 1/4 tsp garlic powder); 1-2 tsp sambal/chilli sauce; 1 tsp kecap manis (or 1 tsp soy + 1/2 tsp sugar); 1 tsp lime juice/vinegar; pinch of salt.
1. Warm rice. Heat oil medium-high; fry egg 2 min until edges crisp, yolk still runny. Slide onto rice.
2. Same pan, medium: garlic 20 sec. Add sardines with all their sauce; nudge into thumb-size chunks.
3. Simmer 90 sec, stirring once. Stir in sambal and kecap; sauce should be glossy and coat a spoon. Too thick? 1 tbsp water.
4. Spoon sardines/sauce over rice, egg on top. Lime juice and salt over all; break yolk through it.
Pro tip: Keep chunks big and stop at 90 sec — longer makes sardines chalky and sauce fishy, not rich.
No egg? Still works; use a second pinch of salt."""


def main() -> None:
    # Gate: UTF-8 text, 1-1000 characters, not only whitespace.
    # The brief asks for 600-950 characters across several lines.
    assert 600 <= len(CARD) <= 950, len(CARD)
    assert CARD.strip() and "\n" in CARD
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
