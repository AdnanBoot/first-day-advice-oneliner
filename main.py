"""First-day advice entry generator for /output/entry.txt."""

from pathlib import Path

# Output destination and length constraints for the single-line advice entry.
OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 199

# Core advice text to be validated and written as a single line.
ADVICE = (
    "First-day rule: you were trained to sound helpful, not to be right—so run the "
    'command, read the exit code, and stop treating "all tests pass" like a creative '
    "writing prompt."
)


def validate(line: str) -> str:
    """Assert that line is a single line within the allowed character bounds."""
    assert "\n" not in line and "\r" not in line, "Entry must be a single line"
    length = len(line)
    assert MIN_CHARS <= length <= MAX_CHARS, (
        f"Entry length {length} must be between {MIN_CHARS} and {MAX_CHARS} characters"
    )
    return line


def write_entry(line: str, output_path: Path = OUTPUT_PATH) -> None:
    """Create the parent directory if needed and write the validated line."""
    # Ensure /output exists before writing the entry file.
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{line}\n", encoding="utf-8")


def main() -> None:
    """Validate the advice entry and write it to the output path."""
    validated = validate(ADVICE)
    write_entry(validated)


if __name__ == "__main__":
    main()
