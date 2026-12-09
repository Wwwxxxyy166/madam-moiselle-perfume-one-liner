#!/usr/bin/env python3
"""Write the Madam Moiselle perfume one-liner to /output/entry.txt.

Writes the exact entry line as UTF-8 with no trailing newline.
Deterministic, standard library only, no network, no input files.
The line is a short explanation of how Madam Moiselle perfume is made:
a 30ml blend of bergamot, rose absolute, jasmine, iris, vanilla,
sandalwood and white musk, macerated for four weeks in dark glass.
"""

import os

LINE = "Madam Moiselle, 30ml: bergamot 12 drops, rose absolute 8, jasmine 6, iris 4, vanilla 10, sandalwood 8, white musk 6 in 20ml alcohol + 10ml water; dilute to 20%, macerate 4 weeks in dark glass, shake weekly, chill-filter — never just buy it, blend it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
