import os

LINE = (
    "BTC $48,750 next Friday Dec 18: ETF inflows turned positive "
    "(+$571M after six outflow weeks), so dip-buying grinds it toward $50k resistance."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
