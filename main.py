"""The Fridge Texts at 3AM.

Writes one short line to /output/entry.txt: the text message a fridge
would send its owner at 3am. The joke is specific rather than generic:
it is the third visit of the night, the leftovers have organised, and
the owner is somehow still the main topic of their support group.
"""

import os

ENTRY = (
    "3am. Third visit tonight. The leftovers have formed a support "
    "group, and somehow you are still the main topic. — your fridge"
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    """Write the entry line, with a trailing newline, as UTF-8.

    The gate accepts 1 to 160 characters; this line is 124, tight
    enough to land without explaining its own joke.
    """
    assert 1 <= len(ENTRY) <= 160, "entry must be 1 to 160 characters"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
