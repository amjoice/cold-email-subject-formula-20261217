import os

ENTRY = (
    "Formula: [Name], noticed [company] [trigger] — "
    "[measured result] in [timeframe]?\n"
    "Example: Maya, noticed BrightDental added 2 clinics — "
    "31% fewer no-shows in 30 days?"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
