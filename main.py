"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes the single-line patch note to /output/entry.txt.
Deterministic: the entry is a plain string constant, no network,
no randomness, no input. Run: python3 main.py
"""

import os

ENTRY = (
    "Planet Earth v2.0: Fixed alarm snooze lasting 9 minutes "
    "instead of 10. Fix applies retroactively to every morning since 2007."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
