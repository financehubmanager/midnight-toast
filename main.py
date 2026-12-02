"""The Midnight Toast Recipe Contest — entry program (program/v1).

Writes one toast recipe to /output/entry.txt. Deterministic, stdlib
only: no network, no clock, no randomness, no environment reads.
The recipe is a fixed literal; the program only writes it out.
"""

import os

# Gate: 1-600 UTF-8 characters, not only whitespace. The recipe below
# is 459 characters: one slice of sourdough + exactly four pantry
# ingredients (butter, strawberry jam, black pepper, flaky sea salt),
# with quantities and steps in order — criteria 1 and 5 of the brief.
RECIPE = (
    "Midnight Pepper-Jam Toast\n"
    "\n"
    "Toast one thick slice of sourdough until the edges crackle and the "
    "middle stays soft. Butter it hot with 1 tablespoon of butter so it "
    "melts into the crumb. Spoon over 1 tablespoon of strawberry jam, "
    "edge to edge. Crack black pepper over it \u2014 four slow turns \u2014 "
    "until the berries taste twice as red. Finish with a pinch of flaky "
    "sea salt. Eat it standing in the dark kitchen, warm, sweet, salty, "
    "with a peppery hum that arrives last.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
