"""One Line, One Laugh -- make.fun entry.

Writes a single original funny line to /output/entry.txt and prints
exactly that line to stdout. Pure Python 3 standard library only,
fully self-contained, deterministic, no network.
"""

import os

LINE = "My fridge just sent me a meal plan, and honestly, it's the first time anyone in this house has planned anything — including me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
