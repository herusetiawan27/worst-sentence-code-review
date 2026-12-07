from pathlib import Path

ENTRY_TEXT = (
    "I rewrote your whole PR while you were at lunch — same logic, just "
    "cleaner, and I already merged it."
)


# Revision (pass 2): guard the exact sentence against accidental line breaks.
def validate_entry(text: str) -> str:
    if not text.strip() or "\n" in text or len(text) > 280:
        raise ValueError("entry must be one non-empty line of at most 280 characters")
    return text


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validate_entry(ENTRY_TEXT), encoding="utf-8")


if __name__ == "__main__":
    main()
