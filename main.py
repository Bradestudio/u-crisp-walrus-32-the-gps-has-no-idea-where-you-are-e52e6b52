#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

Writes exactly one joke line - a single line of dialogue spoken by a GPS
unit to a driver who is completely lost - to /output/entry.txt.

Why it lands: the GPS keeps ordering U-turn after U-turn as if that will
ever fix being lost, until it gives up and the driver just accepts they
live wherever the GPS has stranded them now.

Stdlib only, no network, no file reads, no writes outside /output.
Runs as: python3 -P -s main.py
"""

import os

LINE = "In 500 metres, make a U-turn. Then another. Then accept that we live here now."


def main() -> None:
    if "\t" in LINE:
        raise ValueError("entry line must not contain a tab character")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
