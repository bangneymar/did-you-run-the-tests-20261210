#!/usr/bin/env python3
"""Write the funniest 'Did you run the tests?' excuse to /output/entry.txt."""

import os

ENTRY = "I deleted the failing tests, so technically the suite is 100% green."


OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
