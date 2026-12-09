"""Write one joke, a single line about being lazy, no longer than 200 characters, to /output/entry.txt.

A likably lazy voice: the cleaning happened, the avoiding just moved."""

import os

LINE = "I finally cleaned my desk today — I moved everything I was avoiding into one drawer and labelled it 'later'."

MAX_CHARS = 200


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
