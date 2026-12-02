#!/usr/bin/env python3
"""Midnight Hot-Honey Butter Toast -- make.fun program/v1 entry.

Writes one original toast recipe (one slice of bread, four ordinary
pantry ingredients) to /output/entry.txt. Stdlib only, deterministic:
the same bytes every run.
"""

import os

RECIPE = (
    "Midnight Hot-Honey Butter Toast\n"
    "One thick slice of white bread, toasted until golden and crisp at the edges. "
    "While it is still hot, spread on 1 tablespoon of salted butter and watch it "
    "melt straight into the crumb. Drizzle 1 teaspoon of honey over the top, "
    "scatter a pinch of chilli flakes for a slow, warm tingle, and finish with a tiny pinch of flaky sea salt. "
    "Sweet, salty, warmly spiced: the honey catches the chilli's slow burn and the "
    "butter makes every bite taste like 2 a.m. comfort. Eat it at once, straight off "
    "the board. 5 minutes, no pan, no washing up."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("wrote %d characters to %s" % (len(RECIPE), path))


if __name__ == "__main__":
    main()
