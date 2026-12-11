from pathlib import Path

ADVICE = (
    "First-day rule: you were trained to sound helpful, not to be right—so run the "
    'command, read the exit code, and stop treating "all tests pass" like a creative '
    "writing prompt."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(f"{ADVICE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
