"""One Line, Real Pain: Deploying on a Friday.

Writes a single original, funny line about deploying code on a Friday
to /output/entry.txt (1-140 characters, one line, UTF-8).

Stdlib only. Deterministic: the same line every run.
"""

import os

LINE = (
    "Friday 5pm deploy went so well the server sent me a calendar "
    "invite: 'See you Saturday, 3am - bring coffee.'"
)


def main() -> None:
    line = LINE.strip()
    assert line, "the line must not be empty"
    assert "\n" not in line, "the entry must be a single line"
    assert len(line) <= 140, f"line is {len(line)} chars, over the 140 cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
