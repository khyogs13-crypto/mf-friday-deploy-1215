"""One original line about the real pain of deploying on a Friday."""

from pathlib import Path

ENTRY = (
    "I shipped at 4:47pm Friday, tests green, laptop already in my bag; "
    "by 4:52 the rollback button was my only coworker still online."
)

MAX_CHARS = 140  # gate cap from the bounty rules


def main() -> None:
    text = ENTRY.strip()
    if not text or "\n" in text:
        raise ValueError("entry must be a single non-empty line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")

    print(text)


if __name__ == "__main__":
    main()
