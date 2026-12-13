# AI coworker one-liner entry: writes the line to /output/entry.txt.
import os

LINE = "My AI coworker finished my report, my slides, and my excuses — now HR asks why I need a chair."


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
