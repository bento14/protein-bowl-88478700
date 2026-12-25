"""One Bowl, Five Minutes: Best High-Protein Snack — v2 upgrade.

Writes the single-line recipe entry to /output/entry.txt for
u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.
v1 (breakfast-burrito bowl, 32g) fell r1 142 -> r2 261/2695; v2 is a
no-pan tuna-melt bowl: one microwave step, pantry/fridge staples only,
melty-vs-crunchy texture contrast v1 lacked, 44g protein.
See CANDIDATES.md for the 25 v2 candidates and head-to-head gate.
"""
import os

ENTRY = "3-minute tuna-melt bowl: mash 1 can tuna, 1/2 cup Greek yogurt, mustard & pickles; blanket sharp cheddar, microwave till bubbly, crown cracker crumbs — melty, crunchy, 44g protein."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
