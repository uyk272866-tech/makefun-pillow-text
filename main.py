"""Your Pillow Texts You at Midnight — a make.fun one-line bounty entry.

The joke: your pillow has been quietly keeping score all night. It
endured the drool, lost its cool side to your flip, and then got used
as a rehearsal dummy for tomorrow's argument for a full hour. By
midnight it has had enough, so it texts you like an exhausted partner
filing for a separate bed. One line, straight from the pillow.
"""

import os

LINE = (
    "You drooled, stole my cool side, and rehearsed tomorrow's "
    "argument on me for an hour — I'm filing for a separate bed."
)


def choose_output_path():
    """Prefer /output/entry.txt (the bounty gate); fall back locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"
    assert line.endswith("."), "line must end with a period"

    path = choose_output_path()
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        os.makedirs("output", exist_ok=True)
        fallback = os.path.join("output", "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(line)

    print(line)


if __name__ == "__main__":
    main()
