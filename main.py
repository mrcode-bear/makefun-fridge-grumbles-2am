"""What the Fridge Grumbles at 2 AM — one-line complaint entry.

The joke: the fridge talks like an exasperated roommate who has seen
this exact 2 AM performance three times tonight already. "Close me or
commit" names the ritual of staring into the cold light hoping cake
has respawned, and the March spinach unionizing in the crisper is the
fridge's cold little inventory of everything it is forced to keep.
"""

import os

LINE = (
    "Close me or commit, Greg: it's 2 AM, no cake has spawned since "
    "your last three visits, and the March spinach is unionizing."
)

assert "\n" not in LINE, "entry must be a single line"
assert len(LINE) <= 139, f"entry is {len(LINE)} chars, cap is 139"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
