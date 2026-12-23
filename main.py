"""The elevator explains itself: writes its one-line excuse to /output/entry.txt."""
from pathlib import Path

LINE = (
    "I stopped between 7 and 8 because the man in 8B presses both arrows "
    "every morning since 2019 — today I picked the third option: neither."
)


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
