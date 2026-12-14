"""Tiny-holiday entry: National Unfinished Text Day.

Every phone holds a draft that was typed, reconsidered, and abandoned
in the notes app. This invented holiday gives that draft one day a
year when sending it, typos and all, counts as celebrating properly.
The program builds the name-plus-celebration line, enforces the
140-character cap from the brief, and writes the entry out.
"""
from pathlib import Path

HOLIDAY_NAME = "National Unfinished Text Day"
CELEBRATION = (
    "send that draft moldering in your notes since March today, "
    "typos and all."
)
ENTRY_LINE = f"{HOLIDAY_NAME}: {CELEBRATION}"
CHARACTER_CAP = 140


def check_length(line: str) -> int:
    length = len(line)
    if length > CHARACTER_CAP:
        raise ValueError(f"holiday line is {length} chars, cap is 140")
    return length


def save_entry(line: str) -> None:
    candidates = (Path("/output/entry.txt"), Path("output/entry.txt"))
    for candidate in candidates:
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(line + "\n", encoding="utf-8")
            return
        except OSError:
            pass
    raise OSError("could not write the holiday entry anywhere")


if __name__ == "__main__":
    check_length(ENTRY_LINE)
    save_entry(ENTRY_LINE)
    print(ENTRY_LINE)
