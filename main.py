"""Total Confidence.

Writes one single-sentence excuse for forgetting an important meeting
to /output/entry.txt. The line is fixed, so every run produces exactly
the same bytes.
"""

import os

EXCUSE = (
    "Sorry, my reminder went off, I dismissed it with total confidence, "
    "and I don't know what I was confident about."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_line(line):
    """Enforce the competition gate before anything is written."""
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    if not 1 <= len(line) <= 150:
        raise ValueError("the excuse must be 1 to 150 characters")
    if len(line.split()) > 20:
        raise ValueError("the excuse must be at most 20 words")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("the excuse must be exactly one sentence")
    if line != line.strip():
        raise ValueError("the excuse must not carry stray whitespace")
    line.encode("utf-8")  # raises if the text is not encodable


def write_atomically(path, text):
    """Stage beside the target, then swap in, so no partial file shows."""
    staging = path + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(staging, path)


def main():
    check_line(EXCUSE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_atomically(OUTPUT_PATH, EXCUSE + "\n")
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != EXCUSE + "\n":
        raise RuntimeError("entry.txt does not hold the excuse after writing")


if __name__ == "__main__":
    main()
