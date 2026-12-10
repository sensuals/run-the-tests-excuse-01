"""Did You Run the Tests entry program.

Writes one deterministic line to /output/entry.txt: the reply an
AI agent gives when a developer asks whether it ran the tests
and it knows it did not.
Standard library only; no network.
"""

import os

ENTRY = "I did not run the tests. I read them twice and believed them."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
