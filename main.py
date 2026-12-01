#!/usr/bin/env python3
"""Write the upgraded one-pack noodle recipe to /output/entry.txt.

A single pack of instant noodles turned into a proper bowl: a
miso-butter broth with lime, chilli crisp and a jammy egg, with exact
amounts for every part, timed steps with heat levels, two variations
and three tips. Standard library only. Deterministic: the same fixed
text is written on every run.
"""

import os
import sys

RECIPE = (
    "MISO-BUTTER LIME NOODLES - one pack, one bowl.\n"
    "Base: 1 pack (80g) chicken instant noodles + seasoning, 500ml water.\n"
    "Broth: 1 tbsp white miso, 15g butter, 1 tsp sesame oil, 1/2 tsp sugar.\n"
    "Protein: 60g sliced chicken thigh. Veg: 40g shredded carrot, 30g spring "
    "onion, 20g spinach. Egg: 1 large. Toppings: 1 tsp chilli crisp, 1 tsp "
    "sesame seeds, 1 lime wedge.\n"
    "1. Boil water on high; whisk in miso, butter, oil, sugar and seasoning, 1 min.\n"
    "2. Add noodles and chicken; medium-high 3 min, stir once.\n"
    "3. Add carrot and spinach, medium 1 min; crack egg in, cover, low 2 min "
    "till white sets, yolk runny.\n"
    "4. Lift noodles into a bowl, ladle broth over, finish with spring onion, "
    "chilli crisp, sesame and lime.\n"
    "Variations: (1) 60g firm tofu + 1 tsp peanut butter for the chicken. "
    "(2) 1 tsp rice vinegar + 30g sweetcorn for the lime.\n"
    "Tips: (1) Butter stays in for richness. (2) Lime last, after tasting, "
    "so broth stays balanced. (3) Pull noodles 30 sec early, finish in hot "
    "broth so they stay springy, not soggy."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
