"""make.fun entry: One Pan, One Perfect Omelette.

Writes the full one-pan omelette recipe, with amounts, steps, variations and tips, to /output/entry.txt.
"""

import os

RECIPE = """THE ONE-PAN GOLDEN OMELETTE (serves 1)

You need: 3 eggs, 1 tbsp cold water, 1/4 tsp salt, a pinch of pepper, 15 g butter, 40 g cheddar, 2 tbsp chives.

1. Whisk eggs, water, salt and pepper 30 seconds until blended.
2. Melt butter in a 20 cm non-stick pan over medium heat, 1 minute, until foaming, never brown.
3. Pour in eggs. Stir gently 20 seconds, then stop and let the base set 30 seconds.
4. Scatter cheddar and chives on top. Cook 40 seconds on medium-low until the top is just glossy and barely set.
5. Fold in half, slide onto a warm plate, rest 30 seconds. The inside finishes in its own heat and stays soft.

Variations: (1) Mushroom & thyme — swap cheddar for 50 g sauteed mushrooms. (2) Smoked salmon — fold in 30 g salmon and 1 tbsp cream cheese at step 4.

Tips: (1) Cold water makes steam that puffs the eggs. (2) Take the pan off the heat while the top still looks wet — it sets as it rests, never rubbery. (3) Keep heat medium or below; high heat browns eggs before they puff."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
