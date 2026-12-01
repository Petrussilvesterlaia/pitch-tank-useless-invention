"""The Useless Invention Pitch Tank -- entry program.

Writes a single one-line pitch (183 characters) to /output/entry.txt.
Python standard library only; fully deterministic: the same bytes on
every run, from any working directory.
"""

import os

PITCH = (
    "Investors, meet the Anti-Theft Doormat: it welcomes burglars by name, "
    "offers them tea, and asks them to wipe their feet. Break-ins are up "
    "400%, but the hallway has never been cleaner."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
