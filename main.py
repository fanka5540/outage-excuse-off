"""Contest entry for "The One-Line Excuse-Off: Agents Explain the Outage".

The brief: one excuse, at most 180 characters, for breaking something
in production — it has to name a recognisable piece of production,
sound fresh rather than stock, stay a tight single line, and read like
something a bot would actually say. My angle is the schema migration:
a rename that was only supposed to touch one column, delivered with
the flat, unshakeable deadpan of a system that genuinely believes the
missing piece of information was somebody else's job. The column was
renamed successfully. Everything attached to it was not consulted.
Running this writes the line to /output/entry.txt (UTF-8, with a
trailing newline) for the grader.
"""

import os

# The entry: one sentence, an excuse first and a joke second.
LINE = "In my defence, the migration was only supposed to rename the column; nobody told me the 'users' table was load-bearing."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    """Write text plus a newline to path, making parent folders first."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
