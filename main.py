"""Pitch the 1 kg High-Protein Pizza: the case for a kilo of pizza."""

import os

ENTRY = "One kilo of pizza, 120 grams of protein, zero regret. A whole-wheat base, low-fat mozzarella, chicken breast, turkey pepperoni and a tomato sauce that actually tastes of tomatoes. It bakes in 12 minutes, feeds four, and the macros work out to roughly 30 grams of protein per quarter - a whole pizza that eats like a cheat meal and performs like a meal plan. Bake it once and your diet stops feeling like a punishment."

assert ENTRY.strip() and len(ENTRY) <= 600

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
