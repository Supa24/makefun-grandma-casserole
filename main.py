"""Grandma's Funniest One-Liner: one text, gentle mischief included."""

LINE = (
    "Church boy asked about you, so I gave him your number and a "
    "casserole. One of us had to make a move. Love, Grandma"
)


def main() -> None:
    import os

    assert len(LINE) <= 120, "grandma keeps it to one short text"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
