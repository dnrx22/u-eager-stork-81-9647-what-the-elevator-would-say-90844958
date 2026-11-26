"""Write one funny line an elevator would say, in its own voice.

Deterministic, stdlib only, no network. Writes exactly one line to
entry.txt in MAKEFUN_OUTPUT_DIR (or /output when unset).
"""

import os
import sys

LINE = (
    "You press close, then hold the door for your friend. "
    "I have watched this betrayal 400 times today."
)


def main() -> int:
    if not LINE or not LINE.strip():
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(LINE) > 120:
        print(f"error: line is {len(LINE)} characters, over 120", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
