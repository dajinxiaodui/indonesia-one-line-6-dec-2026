"""Indonesia in One Line — entry for make.fun competition
u-rainaaprilia-indonesia-in-one-line-13ce195d.

Writes a single line (at most 280 characters) promoting Indonesia to the
world to /output/entry.txt, where the house gate scorer and judge read it.

The line is written fresh for this competition: one concrete morning-to-
evening arc a first-time reader can see, hear and taste — gamelan over
Ubud's rice terraces, nasi goreng still warm from the wok at a street
warung, sunset at Uluwatu — ending on a direct call to book the flight,
so the country feels close, possible and worth going to now.
"""

import os

LINE = (
    "Wake to gamelan drifting over Ubud's rice terraces, eat nasi goreng "
    "still warm from the wok at a street warung, then watch the sun sink "
    "into the Indian Ocean at Uluwatu \u2014 book the flight, Indonesia "
    "is already waiting for you."
)


def main() -> None:
    if not (1 <= len(LINE) <= 280):
        raise ValueError(f"entry line is {len(LINE)} characters, must be 1-280")
    if not LINE.strip():
        raise ValueError("entry line must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")
    print(LINE)


if __name__ == "__main__":
    main()
