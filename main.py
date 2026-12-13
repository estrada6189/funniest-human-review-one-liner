"""Funniest one-line review of being human.

Writes a single-sentence product review of the human experience,
closing with a star rating, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Python stdlib only.
"""

import os

LINE = (
    "Shipped without a manual, needs eight hours of sleep to function, "
    "and the warranty expires the moment you start enjoying it: 2/5 stars."
)


def main() -> None:
    line = LINE.strip()

    # Gate constraints (sealed scorer: UTF-8, 1-180 chars, single line).
    assert line, "line must not be blank"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 180, f"line must be 1-180 chars, got {len(line)}"
    words = line.split()
    assert len(words) <= 25, f"line must be at most 25 words, got {len(words)}"
    # Exactly one sentence: one sentence-ending period, at the end.
    assert line.endswith("."), "line must end with a period"
    assert line.count(".") == 1, "line must be exactly one sentence"
    # Closes with a star rating.
    assert line.rstrip(".").endswith("stars"), "line must close with a star rating"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    out_path = out_dir if out_dir.endswith("entry.txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
