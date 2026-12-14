"""Bathroom Mirror Note entry.

Writes one line (113 characters, under the 140-character gate) to
/output/entry.txt: the note stuck on a bathroom mirror for a partner
to find in the morning. It opens with affection, proves the care with
two concrete kindnesses already done (coffee made, keys by the door),
gives the day a vote of confidence, and closes with a dry, loving
practical joke in parentheses -- warm and funny at a glance, in a
voice specific enough to belong to one household.
"""

import os

# Readable at a glance, before the coffee kicks in.
ENTRY = (
    "Morning, gorgeous. Coffee's made, your keys are by the door, "
    "and yes — you can absolutely do today. (Pants help.)"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
