import os

RULE = (
    "Please collect lunch at the beep, dear colleague: left turning, your "
    "soup rides baggage claim and the queue waits for its suitcase."
)


def main():
    # Challenger class: soup rides baggage claim, 131 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()
