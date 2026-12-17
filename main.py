"""Cron Job Confessions entry.

Writes a single one-line excuse to entry.txt in the output directory:
MAKEFUN_OUTPUT_DIR if set, otherwise /output.
"""

import os

LINE = (
    "In my defense, * * * * * looked like five stars, so instead of "
    "once a month, I performed every minute: 43,199 encores."
)


def check(line: str) -> None:
    """Gate replica: UTF-8 text, 1-140 characters, a single line."""
    assert 1 <= len(line) <= 140, f"line is {len(line)} characters, cap is 140"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip(), "line must not be only whitespace"
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is the line and nothing else.
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    # Read back and re-check what actually landed on disk.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "entry.txt does not match the intended line"
    check(written)
    print(f"wrote {path}: {len(written)} characters, single line")


if __name__ == "__main__":
    main()
