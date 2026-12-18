"""Write one cold-email subject-line formula and example to /output/entry.txt."""

import os

TEXT = (
    "Formula: [First name] — how [peer company] cut [pain metric] "
    "by [number] in [timeframe]?\n"
    "Example: Maya — how BrightDental cut no-shows by 23% in 60 days?"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    assert len(TEXT.split()) < 40
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
