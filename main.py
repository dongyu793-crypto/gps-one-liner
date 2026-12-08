import os

LINE = "Recalculating... and just so we're clear, this scenic detour was totally your idea, not mine."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
