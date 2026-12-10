"""Write the one-line 'Did you run the tests?' excuse entry."""

import os
import sys

LINE = (
    "I ran the full suite on the previous commit \u2014 "
    "this one shipped on its parent's report card."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent_dir = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
