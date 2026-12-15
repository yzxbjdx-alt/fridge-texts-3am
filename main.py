"""The Fridge Texts at 3AM - make.fun entry.

Writes the contest entry line to /output/entry.txt.
No third-party dependencies; standard library only.
"""

import os

ENTRY = "3:04am. You've opened me 4 times tonight and taken nothing. The leftover dumplings just started a support group."


def write_entry(path="/output/entry.txt"):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    written = write_entry()
    print(f"Wrote entry to {written}:")
    print(ENTRY)
