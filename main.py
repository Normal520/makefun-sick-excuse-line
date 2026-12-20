"""One Line: The Funniest Excuse for Calling in Sick.

Writes the excuse to /output/entry.txt (UTF-8) and prints it.
"""

import os

EXCUSE = (
    "I can't come in: my sinuses formed a mariachi band at 3 a.m., "
    "my left eye is leaking through the encore, and my voice sounds "
    "like a haunted kazoo with a grudge."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
