"""Your Fridge Writes Your Dating Profile.

One sentence, written by the fridge in earnest: a tidy list of dating
profile virtues, then the evidence from inside. One lonely pickle and
nine hot sauces set the scene; the bag of spinach that died still
believing in him lands the punchline and quietly contradicts the claim
that he is emotionally available.
"""

import os


LINE = (
    "His fridge here: loyal, employed, emotionally available, and keeping "
    "one lonely pickle, nine hot sauces, and a bag of spinach that died "
    "still believing in him."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
