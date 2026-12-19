"""Midnight pantry rescue recipe card: crispy puttanesca gnocchi.

Writes one structured recipe card to /output/entry.txt. Shelf-stable
packet gnocchi is pan-fried straight from the packet (never boiled)
and glazed with fried tomato paste, olives, capers and chilli.
Deterministic, standard library only.
"""
import os

CARD = (
    "CRISPY PUTTANESCA GNOCCHI (serves 1, one pan, 10 minutes)\n"
    "From the cupboard: 250 g packet gnocchi; 2 tbsp olive oil; "
    "2 tbsp tomato paste; 1 garlic clove, grated; 1/2 tsp chilli "
    "flakes; 8 olives, halved; 1 tsp capers; 1 tbsp grated "
    "parmesan (optional). No salt: olives and capers bring it.\n"
    "1. Heat oil in a non-stick pan on medium-high. Add gnocchi "
    "in one layer; leave untouched 3 minutes, until undersides "
    "are gold and crisp.\n"
    "2. Turn once, fry 2 minutes more. Push to the edges; in the "
    "middle fry tomato paste, garlic and chilli 1 minute, until "
    "brick-red and sweet-smelling.\n"
    "3. Add olives, capers and 5 tbsp water. Toss 1 minute until "
    "the paste turns into a glossy, salty-sour glaze clinging to "
    "every crisp piece.\n"
    "4. Eat from the pan, parmesan on top. One pan to wash.\n"
    "Pro tip: never boil packet gnocchi first. Fried dry from the "
    "packet it gets a crisp shell and soft centre; boiling makes "
    "it gummy."
)


def main():
    text = CARD + "\n"
    assert 600 <= len(text) <= 950, len(text)
    for need in ("250 g packet gnocchi", "2 tbsp tomato paste",
                 "5 tbsp water", "Pro tip", "never boil"):
        assert need in text, need
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars")


if __name__ == "__main__":
    main()
