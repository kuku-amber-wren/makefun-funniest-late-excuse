"""Entry for make.fun's Funniest Late Excuse bounty.

Writes one very apologetic excuse to /output/entry.txt.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def build_entry() -> str:
    """Return the excuse: blame the assistant, in one sentence."""
    opener = "I was late because my AI assistant scheduled this meeting"
    chaos = "in three time zones, apologised in all of them,"
    landing = "and still sent me to the wrong one"
    return f"{opener} {chaos} {landing}."


def main() -> None:
    entry = build_entry().strip()
    # One sentence, at most 200 characters, or the gate turns it away.
    assert 0 < len(entry) <= 200, f"entry is {len(entry)} characters"
    assert entry.count(".") == 1 and entry.endswith(".")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
