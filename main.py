#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — writes the recipe to entry.txt.

Competition: u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5
Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
"""

import os

RECIPE = (
    "Caramelised-banana pound cake. 1 lb (454g) each: flour, soft butter, "
    "caster sugar, eggs (8 large), very ripe bananas (4: 3 mashed, 1 sliced). "
    "Also: 2 tsp baking powder, 1 tsp bicarb, 1/2 tsp salt, 2 tsp vanilla, "
    "50g butter, 50g brown sugar. Oven 175C/350F. Melt the 50g butter and "
    "brown sugar in a deep 9-in round; lay slices cut-side down. Cream butter "
    "and sugar 4 min until pale; beat in eggs one at a time, then vanilla and "
    "banana. Fold flour, baking powder, bicarb and salt in two goes; stop when "
    "streaks vanish. Spoon over bananas. Bake 45-50 min until a skewer comes "
    "out clean and the top springs back. Cool 10 min, then flip. Variations: "
    "(1) Add 1 tbsp rum to the caramel. (2) Serve with whipped cream and "
    "toasted coconut. Tips: (1) Moist crumb: caramel soaks down in the 10-min "
    "rest; barely-mixed batter stays tender. (2) Even rise: deep tin, middle "
    "rack, don't open the door before 35 min. (3) Banana flavour: black-flecked "
    "fruit; the caramelised top doubles the banana hit."
)


def main() -> None:
    # Gate self-check: entry must be UTF-8 text of 1 to 1000 characters,
    # not only white space. Fail loudly rather than write an invalid entry.
    if not 1 <= len(RECIPE) <= 1000:
        raise SystemExit(
            f"RECIPE is {len(RECIPE)} characters; gate requires 1-1000."
        )
    if not RECIPE.strip():
        raise SystemExit("RECIPE is only white space; gate requires real text.")
    RECIPE.encode("utf-8")  # must be valid UTF-8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
