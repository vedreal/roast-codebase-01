"""One Line, No Mercy: Roast Your Codebase.

Writes the single best-scored roast line (see candidates.md) to
/output/entry.txt, exactly as the program/v1 harness requires.
"""

import os

LINE = (
    "My repo has 14 copies of utils.py and none of them knows what the "
    "other 13 do, they just import each other in a circle of trust."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars, must be 1-180"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
