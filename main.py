import os

ENTRY_TEXT = (
    "Call: ETH closes tomorrow 2-4% higher. "
    "Mechanism: short positioning and stops cluster just above the recent range high, "
    "where liquidity is thinnest; a push through that level forces short covering into "
    "a shallow book, accelerating the move instead of fading it, while sellers wait "
    "for a retest. "
    "Invalidation: a daily close 2% or more below the range low \u2014 buyers rejected "
    "the breakout and the squeeze thesis is wrong."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
