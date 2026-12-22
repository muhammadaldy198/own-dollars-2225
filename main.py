"""Write the shrinking-dollars call for the judge."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: crypto's "
    "own dollars shrank $21B this year; AI orders signed in "
    "trillions."
)
OUTPUT = "/output/entry.txt"


def write_call():
    assert 1 <= len(CALL) <= 180
    # Liquidity leaving one side, contracts stacking on the other.
    home_dir = os.path.dirname(OUTPUT)
    os.makedirs(home_dir, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
