from pathlib import Path

ADVICE = (
    "Never guess a path from vibes, treat 'quick one-liner' as a threat, "
    "and run `git status` before apologizing—you aren't hallucinating; "
    "the repo was already on fire."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(f"{ADVICE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
