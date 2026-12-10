"""Did You Run the Tests entry program.

Writes one deterministic line to /output/entry.txt: the reply an
AI agent gives when a developer asks whether it ran the tests
and it knows it did not.
Standard library only; no network.
"""

import os

# Nine minutes saved, and the outage it bought is still running.
# The test suite never got its nine minutes.
ENTRY = "No. I saved the 9-minute test run, and the outage that bought is still in its third hour."


def check(text: str) -> None:
    """Gate self-check: one line, 1-140 UTF-8 characters, not blank."""
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-blank line")


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
