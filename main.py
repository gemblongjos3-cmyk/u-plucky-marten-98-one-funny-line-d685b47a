"""Entry for make.fun's "One Funny Line" bounty.

The program writes one funny line to /output/entry.txt.
"""

import os

ENTRY = "I told my plants I was going on holiday; they have already started planning their own funeral."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
