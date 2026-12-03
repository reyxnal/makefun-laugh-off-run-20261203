"""Entry program for make.fun's laugh-off bounty.

Writes one funny line to /output/entry.txt. The sealed gate requires
UTF-8 text of 1 to 200 characters, so the line is checked first.
"""

import os
import sys

LINE = "I bought a planner to organize my life, and now I have two things to ignore."


def valid(text: str) -> bool:
    return 1 <= len(text) <= 200 and bool(text.strip()) and "\n" not in text


def main() -> int:
    if not valid(LINE):
        print("invalid line", file=sys.stderr)
        return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
