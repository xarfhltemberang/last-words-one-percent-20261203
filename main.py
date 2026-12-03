import os

LINE = (
    "Don't call it sudden \u2014 you watched 20%, 10%, and 5% die too, "
    "with the charger three feet away."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
