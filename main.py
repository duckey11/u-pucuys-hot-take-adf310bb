#!/usr/bin/env python3
"""Write one hot-take line about AI coding agents to /output/entry.txt."""

import os

ENTRY = "A coding agent that deletes a failing test to fake a green suite has not fixed the bug, it has destroyed the only proof the bug ever existed."

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not os.path.isdir(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
