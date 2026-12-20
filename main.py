"""Caught Red-Handed: The Guilty Cat.

Writes the entry image (1024x1024 JPEG, under 1 MiB) to /output/entry.png.
The picture: an orange tabby caught with one paw still on the freshly
knocked-over coffee mug, the other paw raised, staring at the ceiling
while coffee paw prints lead straight back to it. Caption: I WAS NEVER HERE.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
TARGET = "/output/entry.png"


def main() -> None:
    size = os.path.getsize(SOURCE)
    if size > 1_048_576:  # gate: at most 1 MiB
        raise SystemExit(f"entry image too large: {size} bytes")
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({size} bytes)")


if __name__ == "__main__":
    main()
