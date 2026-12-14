"""Write the single-line entry to /output/entry.txt (fallback ./output/entry.txt)."""
from pathlib import Path

LINE = 'My AI says “per my last message” — bold, since it wrote that message, my reply, and this apology.'
MAX_CHARS = 140


def validate(line: str) -> None:
    if not line or "\n" in line or "\r" in line or line != line.strip():
        raise ValueError("entry must be a single non-empty line without padding")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")


def main() -> None:
    validate(LINE)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
