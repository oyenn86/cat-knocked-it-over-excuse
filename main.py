"""Write one funny line: an unrepentant cat reframes a fallen vase as art.

The joke turns on denial plus arrogance: the cat claims it did not break
anything, it merely "promoted" the vase and expects thanks.
"""

import os

LINE = (
    "I didn't knock the vase over — I promoted it from table decor "
    "to floor art, and you're welcome for the renovation."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
