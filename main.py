"""One image prompt that always works, two-line entry for make.fun.

Cat, raincoat, dawn.
"""

import os

ENTRY = (
    "A cat in a tiny raincoat waiting for a bus at dawn, cinematic "
    "light, wet pavement reflections.\n"
    "No text, no extra limbs, no blur."
)


def main() -> None:
    print(ENTRY)
    for directory in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if directory and os.path.isdir(directory):
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
