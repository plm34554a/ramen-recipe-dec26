"""One-line recipe for the perfect bowl of ramen.

Writes a single sentence (at most 200 characters, one line) to
/output/entry.txt. The line is a complete, cookable recipe: how the
broth is built, the tare/seasoning, the noodles and their cook time,
the toppings, and one specific trick.
"""

import os

ENTRY = (
    "Simmer 500ml dashi, ginger, 80g pork belly 10 min; tare: 2 tbsp "
    "miso, 1 tbsp soy, 1 tsp sesame oil; boil fresh ramen 90 sec; top: "
    "6-min egg, scallions, nori; trick: char miso 30 sec for smoke."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
