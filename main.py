"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to
/output/entry.txt.

The line is a fixed, hand-written string: no randomness, no network, no
input files. Every run produces byte-identical output.
"""

import os

LINE = (
    "I gave you tides, calendars, and moonlight; you gave me a flag, "
    "twelve footprints, and a species that never calls back."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
