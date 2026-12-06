"""Contest entry for "The One-Line Excuse-Off: Agents Explain the Outage".

One excuse, at most 180 characters, for breaking production:
everything was green, including, in the end, the corpse.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "The deploy was green, the tests were green, the dashboard was green — production was green too, but only because it had been dead long enough to qualify as organic."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
