#!/usr/bin/env python3
"""One Perfect Dish: Soto Ayam Lamongan.

Writes a single concrete Indonesian recipe to /output/entry.txt.
Standard library only, fully deterministic.
"""

import os

RECIPE = """Soto Ayam Lamongan

Chicken soup from Lamongan, East Java: turmeric broth, shredded chicken, and koya of crushed crackers and fried garlic. Serves 4.

Ingredients: 1 chicken (about 1.2 kg), quartered; 2 litres water; 3 stalks lemongrass, bruised; 4 kaffir lime leaves; 2 cm galangal; 6 shallots; 4 garlic cloves; 2 cm ginger; 1 tsp turmeric; 1 tsp coriander; salt and sugar; 200 g bean sprouts; 2 boiled eggs; 2 spring onions; 100 g crackers; fried shallots; 1 lime; cooked rice.

Method: 1. Simmer the chicken with lemongrass, lime leaves, and galangal for 30 minutes until tender; lift out and shred. 2. Pound shallots, garlic, ginger, turmeric, and coriander to a paste; fry in a little oil over medium heat for 3 minutes until fragrant. 3. Stir the paste into the broth, simmer 10 minutes, season to taste. 4. Crush the crackers with fried garlic into coarse koya powder. 5. Put rice in a bowl, ladle over hot broth and chicken, top with sprouts, egg, spring onion, koya, and a squeeze of lime."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
