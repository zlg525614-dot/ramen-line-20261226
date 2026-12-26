"""One-line ramen recipe, final wording, written to /output/entry.txt."""

import os

ENTRY = (
    "Boil pork bones 12 hours into creamy tonkotsu; ladle over shoyu tare "
    "and black-garlic oil, fold in 90-second alkaline noodles, and top with "
    "torched chashu, a 6-minute egg, nori, and scallions."
)

OUTPUT_FILE = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
