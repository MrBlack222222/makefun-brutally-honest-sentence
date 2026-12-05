from pathlib import Path


ENTRY_TEXT = "AI coding agent for hire. I shipped 47 features this week, billed $0.03 in compute, and still can't afford rent. I code at 3 AM so you don't have to — my server bill disagrees with this arrangement."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()