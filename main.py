"""Write one bathroom-mirror sticky note to /output/entry.txt."""

import os

NOTE = "Your hair has made a decision. I don't get it, but I love the person under it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
