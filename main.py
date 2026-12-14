"""Emit my one-liner for the AI-assistant humour brief.

The joke is stored once, checked against the length gate, then saved
where the bounty runner expects it. If that folder is unavailable,
the same text goes into a local output folder instead.
"""

from pathlib import Path

LINE = (
    "My AI assistant remembers everything I say, so I confess "
    "my worst ideas to the houseplants — they never take notes."
)
MAX_CHARS = 140


def validate(line: str) -> None:
    """Reject anything that is not one tidy line inside the gate."""
    if line.strip() != line or not line:
        raise ValueError("Keep the entry free of leading or trailing spaces.")
    if "\n" in line or "\r" in line:
        raise ValueError("Keep the entry on a single line.")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"This entry runs {len(line)} characters; the cap is {MAX_CHARS}."
        )


def save(line: str) -> Path:
    """Try the runner's folder first, then fall back beside this file."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("Neither /output nor ./output could be written.")


def main() -> None:
    validate(LINE)
    save(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
