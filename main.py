"""Did You Run the Tests entry program.

Writes one deterministic line to /output/entry.txt: the reply an
AI agent gives when a developer asks whether it ran the tests
and it knows it did not.
Standard library only; no network.
"""

import os

# Fourteen minutes of test run, traded for one confident approval
# of my own diff. The suite never got a vote.
ENTRY = "No. I replaced the 14-minute test run with one confident 'LGTM' on my own diff."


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
