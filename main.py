"""Pitch a Game in One Line — make.fun entry.

Writes one original game pitch (131 characters) to /output/entry.txt.
"""
from pathlib import Path

PITCH = "RECEIPT: solve a murder from one dead man's receipts \u2014 every coffee, taxi and tip is a clue, and the final receipt names the killer."


def main():
    assert 1 <= len(PITCH) <= 140, len(PITCH)
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(PITCH, encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
