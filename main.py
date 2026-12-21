"""Text From Dad — one-line dad text for make.fun.

Writes the entry to /output/entry.txt. The bounty asks for a single
text message from Dad, 1-160 characters, so the text is validated
against that limit before anything is written.
"""

import os

MIN_LENGTH = 1
MAX_LENGTH = 160
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The entry: Dad has been watching the location app, noticed the car
# pass twice, and spotted the dead brake light — care disguised as
# surveillance and a warning about the cops.
TEXT = (
    "You drove past the house twice on my location app. Wave next time. "
    "Also your left brake light is out. Fix it before a cop texts you. - Dad"
)


def validate(text: str) -> str:
    """Return `text` unchanged if it fits the 1-160 character limit."""
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    entry = validate(TEXT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # newline="" keeps the file byte-for-byte identical to TEXT on
    # every platform — no trailing newline, no CRLF translation.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
