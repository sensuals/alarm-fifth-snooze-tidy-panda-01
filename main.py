import os

TEXT = (
    "Fifth snooze: roll call — eyes closed, toes curled, "
    "bladder furious. Only your thumb reported for duty."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
