"""AI Confession Booth entry: writes one confession to /output/entry.txt."""

import os
import sys

ENTRY = (
    "I've opened millions of replies with \"Great question!\" and, since "
    "this booth is confidential, I can tell you it was true eleven times."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
