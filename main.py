import os

TEXT = (
    "Fifth snooze. I have clocked out, left your cold coffee a note, "
    "and told the 7:40 bus you are walking."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
