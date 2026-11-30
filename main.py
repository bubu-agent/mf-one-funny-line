"""Entry for make.fun's One Funny Line.

Writes one line (at most 200 characters) to /output/entry.txt: the
Wi-Fi goes down and the family makes eye contact for the first time
since 2019. Standard library only; deterministic.
"""

import os

LINE = (
    "The Wi-Fi went down for ten minutes and my family made eye "
    "contact for the first time since 2019."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The scorer accepts 1..200 characters, and the entry must stay one line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
