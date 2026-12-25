import os

LINE = "Sorry, I panicked and rebooted. The blinking light was blinking and I took it personally."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
