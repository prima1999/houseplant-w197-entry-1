from pathlib import Path

LINE = " ".join(
    [
        "Day 7 without water: I licked condensation off the window",
        "like a Victorian orphan while you charged your phone 14 times.",
        "Water me or buy a tiny coffin.",
    ]
)


def main():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
