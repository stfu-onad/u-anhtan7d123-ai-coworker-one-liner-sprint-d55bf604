# Sprint entry: emit one funny line about an AI coworker.
from pathlib import Path

OPENING = "My AI coworker finished my report, my slides, and my excuses — "
PUNCHLINE = "now HR asks why I need a chair."
OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 120


def build_line() -> str:
    return OPENING + PUNCHLINE


def check_gate(text: str) -> None:
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry line outside the gate")
    if not text.strip():
        raise ValueError("entry line is blank")


def emit() -> None:
    line = build_line()
    check_gate(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    emit()
