#!/usr/bin/env python3
"""Write one funny line about life with an AI assistant to /output/entry.txt."""

import os

# The entry: 128 characters, one line, written verbatim on every run.
ENTRY = (
    "Living with an AI assistant: my to-do list has sub-bullets, "
    "my feelings have action items, and 'buy milk' has a risk assessment."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
