"""Midnight pantry rescue recipe card: chili-crisp tuna spaghetti.

Writes one structured recipe card (600-950 characters) to
/output/entry.txt. Everything comes from the cupboard: spaghetti,
tinned tuna, garlic, chilli flakes, soy and bottled lemon.
Deterministic, standard library only.
"""
import os

CARD = (
    "MIDNIGHT CHILI-CRISP TUNA SPAGHETTI (serves 1, 12 minutes)\n"
    "From the cupboard: 90 g spaghetti; 1 x 145 g tin tuna in oil; "
    "2 garlic cloves, sliced; 1/2 tsp chilli flakes; 1 tbsp soy "
    "sauce; 2 tsp bottled lemon juice; black pepper.\n"
    "1. Boil spaghetti in 1 litre water with 1 tsp salt until 1 "
    "minute shy of the packet time. Save 150 ml pasta water.\n"
    "2. Meanwhile warm 2 tbsp of the tuna's oil in a wide pan on low. "
    "Fry garlic and chilli flakes 1 minute, until pale gold, "
    "never brown.\n"
    "3. Add drained spaghetti, soy and 100 ml pasta water. Toss "
    "hard 1 minute until glossy; add more water a splash at a "
    "time if it looks dry.\n"
    "4. Off the heat, fold in tuna in big flakes and the lemon. "
    "Pepper generously and eat from the pan.\n"
    "Pro tip: tuna goes in last, off the heat, so it stays moist; "
    "the starchy pasta water, not extra oil, makes the sauce cling."
)


def main():
    text = CARD + "\n"
    assert 600 <= len(text) <= 950, len(text)
    for need in ("90 g spaghetti", "145 g tin tuna", "150 ml",
                 "Pro tip", "Off the heat"):
        assert need in text, need
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars")


if __name__ == "__main__":
    main()
