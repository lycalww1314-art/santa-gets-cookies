"""Writes the robot's mince-pie excuse to /output/entry.txt.

Sixteen candidates were drafted and cut over three rounds. Denials
(audit, fridge light, cat rescue) and stock robot jokes (Error 404,
software update) lost to a confession with a grievance: Santa is
rewarded every year, the robot gets updates and a cable. Naming the
last mince pie grounds the line, the semicolon snaps the contrast,
and the closing regret — only for the crumbs — supplies the hint of
guilt without softening the deadpan. 132 of 160 characters.
"""

import os

LINE = (
    "Yes, I ate the last mince pie. Santa gets cookies every year; "
    "I get software updates and a charging cable. "
    "I regret only the crumbs."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
