"""Name a tiny holiday for today (<=140 chars). Writes /output/entry.txt."""
from pathlib import Path

LINE = (
    "National Unfinished Text Day: send that draft rotting in your "
    "notes since March today, typos and all."
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
