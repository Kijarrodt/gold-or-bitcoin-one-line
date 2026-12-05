"""Write one entry line to /output/entry.txt.

This script exists for a make.fun one-liner bounty ("Gold or Bitcoin:
One Line, One Year Out"). It keeps a single line of text, checks the
line fits inside the bounty's 140-character limit, and writes it out
as UTF-8 with no trailing newline. It needs nothing beyond the Python
standard library, so it runs wherever python3 is installed.
"""

import os

LINE = "Gold, a year out: central banks bought 1,000+ tonnes a year and never sell, while Bitcoin fell 30% as ETF money fled — even up 70%."

MAX_LEN = 140


def main():
    """Check the line, then write it to /output/entry.txt."""
    if not 1 <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"LINE must be between 1 and {MAX_LEN} characters, got {len(LINE)}"
        )
    if "\n" in LINE or not LINE.strip():
        raise ValueError("LINE must be exactly one non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
