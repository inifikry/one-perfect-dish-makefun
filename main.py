"""Soto Ayam Lamongan — one perfect Indonesian dish.

Writes a single concrete recipe for a home cook to /output/entry.txt.
Deterministic: the same text on every run.
"""

RECIPE = """Soto Ayam Lamongan — Indonesia's golden chicken soup, for 4.

Broth: 1 whole chicken (about 1.2 kg), 2 litres water, 3 stalks lemongrass (bruised), 4 cm galangal (sliced), 5 kaffir lime leaves, 2 bay leaves, 1 tbsp salt, 1 tsp sugar.

Spice paste: 8 shallots, 4 garlic cloves, 3 cm turmeric, 2 cm ginger, 3 candlenuts, 1 tsp coriander, 1/2 tsp white pepper — blend smooth.

Simmer the chicken in the water for 30 minutes over medium heat until tender, then lift it out and shred the meat. Fry the paste in 3 tbsp oil for 3 minutes until fragrant and golden, stir it into the broth, and simmer 10 minutes more. Taste: salty, warm, bright with lime leaf.

Serve over 200 g rice vermicelli with the shredded chicken, bean sprouts, chopped celery, fried shallots, a halved boiled egg, and sambal. The broth smells of turmeric and lemongrass; the first spoonful is warm, savoury, and gently sour from lime."""


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

