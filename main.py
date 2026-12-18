"""Write the pillow's midnight text to /output/entry.txt."""

import os

ENTRY = (
    "12:00 a.m. — you flipped me to the cool side, drooled on it, "
    "and somehow I'm still the one losing sleep over you."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
