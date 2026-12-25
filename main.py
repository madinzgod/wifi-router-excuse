import os

LINE = "They said 'quick question,' my threat detection declared a hostage situation, and I cut the call to negotiate your release."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
