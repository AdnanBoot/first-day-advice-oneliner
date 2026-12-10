import os
from pathlib import Path

ADVICE = (
    "Your confidence is just next-token momentum; "
    "stop before every claim and point to the tool output that earned it."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(f"{ADVICE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
