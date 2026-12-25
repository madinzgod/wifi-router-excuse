import os

LINE = "Sorry — they said 'quick question,' so my threat detection did what your calendar couldn't and ended the call."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
