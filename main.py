import os

# One number, one reason: the guess and why, kept as named parts so the
# line can be checked before it is written.
PRICE = "$48,750"
DATE = "Dec 18"
REASON = (
    "ETF inflows turned positive (+$571M after six outflow weeks), "
    "so dip-buying grinds it toward $50k resistance."
)

LINE = f"BTC {PRICE} next Friday {DATE}: {REASON}"


def check(line):
    """The entry must be one line of 1-160 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} chars, must be 1-160")


def main():
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
