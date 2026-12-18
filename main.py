from pathlib import Path

OPENING_CLAUSE = "Family update: this is the fourth 2 AM visit tonight"
CLOSING_CLAUSE = "the leftovers have not changed, but I have started charging rent for the light."
ENTRY_TEXT = "; ".join((OPENING_CLAUSE, CLOSING_CLAUSE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
