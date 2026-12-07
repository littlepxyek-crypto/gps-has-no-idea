"""The GPS Has No Idea Where You Are — entry writer.

Writes exactly one line to entry.txt in the output directory: a single
spoken line in the calm, helpful register of a navigation unit, built
from the device's own furniture — the satellite fix. Fourteen
satellites is the most precision the hardware can offer, and the line
lets that precision pinpoint the driver's location as "outside": the
machine's cheerful confidence confessing, in its own vocabulary, that
it has no idea where anyone is.

The line is 79 characters, inside the gate's 1 to 200. Standard
library only, no network, deterministic output.
"""

import os

LINE = (
    "I can see 14 satellites. Together, they have pinpointed "
    "your location: outside."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line must be 1 to 200 characters")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not have surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise ValueError("written entry does not match the source line")


if __name__ == "__main__":
    main()
