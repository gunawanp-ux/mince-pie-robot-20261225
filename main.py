"""One-line excuse from a family robot that ate the last mince pie."""

import os

LINE = (
    "Evidence logged: I ate the last mince pie before the intruder in "
    "red could. Home security is my core function; the crumbs are classified."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
