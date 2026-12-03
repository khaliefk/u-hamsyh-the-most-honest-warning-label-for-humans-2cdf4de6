"""Write one honest warning label for humans to /output/entry.txt."""

import os

LABEL = 'WARNING: Contents will say "I\'m fine," mean the opposite, and resent you for believing it.'


def main():
    assert "\n" not in LABEL
    assert 1 <= len(LABEL) <= 180
    assert len(LABEL.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LABEL + "\n")


if __name__ == "__main__":
    main()
