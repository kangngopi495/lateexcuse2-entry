"""One-line excuse entry: writes the line to /output/entry.txt."""

import os

ENTRY = "Sorry I'm late: my neighbor said 'quick question,' unfolded a lawn chair, so legally I became a hostage."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
