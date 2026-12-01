"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes the tournament-winning pitch to /output/entry.txt.
Standard library only; deterministic (same bytes on every run).
"""

import os

ENTRY = (
    "One kilo, 145 grams of protein, zero compromise. A hand-stretched crust "
    "brushed with smoky BBQ sauce, piled with 220g of charred chicken breast, "
    "150g of whipped cottage cheese folded through 100g of melted mozzarella, "
    "red onion and jalapeño for bite. The cottage cheese goes creamy, not "
    "squeaky, under the grill — 25 minutes at 250°C in a home oven, everything "
    "from the supermarket, and the edges blister like a pizzeria's. Slice it hot: sweet smoke, salty cheese "
    "pull, chicken that actually fills you up. Gym food that tastes like Friday "
    "night, not a punishment."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 600, "entry must be 1-600 characters"
    assert text.strip(), "entry must not be whitespace only"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
