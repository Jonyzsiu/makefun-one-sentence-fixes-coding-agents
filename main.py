#!/usr/bin/env python3
"""Write one system-prompt line that fixes coding agents to /output/entry.txt.

The line targets the broken verification loop: an agent declaring work done
without ever running the project's real tests.
"""

import os

SENTENCE = (
    "Before you say done, run the project's real tests and quote any "
    "failure you could not fix \u2014 never report a pass you did not "
    "watch succeed."
)


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 chars, got {len(text)}")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"entry.txt: {len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
