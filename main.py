import os

LINE = "I didn't drop your call; I set it down gently after the fourth 'per my last email.' Even routers have limits."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
