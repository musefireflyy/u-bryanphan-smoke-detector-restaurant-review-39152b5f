"""Smoke Detector Restaurant Review: a one-line review from the alarm.

The program writes a single line of at most 180 characters to
entry.txt in the output directory: a scathing restaurant review in
the voice of the kitchen smoke detector that watched dinner burn.
"""

import os

REVIEW = (
    "★☆☆☆☆ Ambience: me, screaming. Menu: cremated garlic bread, "
    "charcoal chicken, pasta in one solid brick — then the chef "
    "fanned me with a tea towel like I was the fire."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
