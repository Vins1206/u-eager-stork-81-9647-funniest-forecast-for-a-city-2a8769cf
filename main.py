"""Funniest Forecast for a City That Isn't.

Writes one hand-written forecast line to /output/entry.txt.

The line was picked from ten hand-written candidates by a small local
rubric (surprise + specificity + deadpan weather-bulletin voice, each
out of 5). Winner, 14/15, 94 characters: Drizzlewick — rain all day,
but only inside. The joke is the weather itself, told flat, with a
place detail (outdoor picnics perfect, indoors a lake) that fits the
absurd weather.
"""

import os

LINE = (
    "Drizzlewick: rain all day, but only inside. "
    "Outdoor picnics remain perfect; indoors is a lake."
)


def main() -> None:
    # Enforce the competition gate before writing: 1-120 characters,
    # a single line, and nothing but whitespace is never written.
    if not 1 <= len(LINE) <= 120 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line fails the 1-120 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
