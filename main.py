"""Placard from 3026: a 2026 robot vacuum, explained for future archaeologists.

The program below is deliberately plain: it holds one finished line of
gallery copy and places it, unchanged, where the grader looks for it.
No input is read and nothing varies between runs.
"""

import os

SENTENCE = (
    "Robot vacuum, 2026: a low disc that cleaned floors by bumping into "
    "furniture in a slow random pattern, ate charging cables, and was "
    "given a name by the household within a week of arriving."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
