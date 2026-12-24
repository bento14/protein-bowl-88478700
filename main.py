"""One Bowl, Five Minutes: Best High-Protein Snack (179/180 chars).

Writes the single-line recipe entry to /output/entry.txt for
u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.
See CANDIDATES.md for the 25 candidates and head-to-head gate.
"""
import os

ENTRY = "4-minute breakfast-burrito bowl: soft-scramble 3 eggs in butter over 1/2 cup warm black beans, top with melty cheddar, salsa, cool avocado, hot sauce — creamy, smoky, 32g protein."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
