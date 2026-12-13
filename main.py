"""Fridge-light one-liner for make.fun.

Writes a single line (160 characters or fewer), spoken by the fridge
light at 3 a.m., to /output/entry.txt.
"""

import os

ENTRY = (
    "3 a.m.: you're leveling your sister's labeled tiramisu with one finger, "
    "'so it looks untouched,' and blaming the cat "
    "I've watched sleep on the dryer since ten."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters, limit is 160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
