"""The Printer's Defence: one line, in the printer's own voice."""

import os

LINE = (
    "I wasn't jammed, I was clinging: nobody talks to me until "
    "five minutes before a deadline, and I wasn't ready to let go."
)


def main() -> None:
    # The gate allows 1 to 200 characters; keep the line inside it.
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
