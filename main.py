"""Funniest One-Line Excuse for Being Late entry.

Writes one funny excuse line to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, exactly one line.
The joke: a stopped escalator turns a whole crowd into people
waiting for permission to walk -- and the teller was one of them.
"""

import os

LINE = (
    "Sorry I'm late \u2014 an escalator stopped, and everyone on it "
    "forgot walking was still an option, including me."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE.encode("utf-8").decode("utf-8")) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
