"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "In our defense, you left us on the kitchen counter next to the warm "
    "radiator, and honestly, who among us hasn't fallen asleep somewhere "
    "they shouldn't?"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
