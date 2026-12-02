"""Write the most honest warning label for a human being.

The label is a single plain-text line, written to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Deterministic:
the same label on every run, no randomness, no network, no clock.
"""

import os

LABEL = (
    "WARNING: This human will say 'I'm five minutes away' while "
    "still in bed, then blame traffic it never met."
)


def main() -> None:
    # Self-check the gate before writing: 1-180 chars, at most 25 words,
    # exactly one line of plain text.
    assert 1 <= len(LABEL) <= 180, "label outside 1-180 chars"
    assert len(LABEL.split()) <= 25, "label over 25 words"
    assert "\n" not in LABEL, "label must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
