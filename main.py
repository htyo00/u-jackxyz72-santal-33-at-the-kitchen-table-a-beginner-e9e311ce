#!/usr/bin/env python3
"""Write the Santal 33-inspired beginner perfume recipe entry."""

import os

ENTRY = """Santal 33 at the Kitchen Table: beginner 100 g batch
Inspired by Santal 33. Use skin-safe cosmetic materials; obey each supplier's IFRA fine-fragrance limit.
Perfumer's alcohol 83.2 g; sandalwood oil 6.4 g; cedarwood oil 2.8 g; iris accord 2.4 g; ambroxan 1.8 g; leather accord 1.6 g; violet accord 0.8 g; cardamom oil 0.6 g; papyrus (cypriol) oil 0.4 g. Total: 100.0 g.
1. In a clean glass bottle on a scale, add the alcohol and ambroxan; stir until dissolved.
2. Add the rest in listed order, cap, and swirl gently. Label the date and ingredients.
3. Macerate and cure for 4 weeks in a cool, dark cupboard, swirling every few days. Decant into a spray bottle, leaving sediment behind.
Patch test: spray a small patch inside your elbow, wait 24 hours, and use more widely only if there is no redness, itching, or burning. Stop and rinse if irritated. Keep from flames, eyes, children, and broken skin.
"""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
