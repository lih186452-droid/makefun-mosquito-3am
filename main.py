from pathlib import Path

line = "3:00 a.m. On your pillow, I bit your left eyelid. We make a great team. You did the slapping."


def validate_line(text: str) -> None:
    if not text.strip():
        raise ValueError("Entry cannot be blank")
    if text.splitlines() != [text]:
        raise ValueError("Entry must fit on one line")
    if len(text) > 100:
        raise ValueError(f"Entry has {len(text)} characters. Maximum is 100.")


if __name__ == "__main__":
    validate_line(line)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")
