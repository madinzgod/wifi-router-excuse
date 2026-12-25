import os

LINE = "Your call was stable, clear, and uninterrupted — suspicious behavior. I flagged it and disconnected you for review."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
