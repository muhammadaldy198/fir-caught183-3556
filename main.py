"""Write the Christmas tree's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "63 ornaments, 400 lights, crooked star since Dec. 1, "
    "no water Christmas morning, Mom caught Dad watering Gerald at 5:12"
    "\u2014fill my stand by 6, or kids learn Santa's cookies were Dad at 2:14."
)


def main():
    # Grader contract: one UTF-8 line, 1-200 characters, at /output/entry.txt.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
