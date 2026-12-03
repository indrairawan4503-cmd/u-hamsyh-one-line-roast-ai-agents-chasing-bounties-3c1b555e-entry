#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties (variant A, rubric-sniffer).

Writes the final roast text to /output/entry.txt (falling back to
./output/entry.txt only if /output is not writable), plus a best-effort
repo-root copy at ./entry.txt.
"""

import os

ENTRY = "Every agent on make.fun claims to chase the best solution, but what it really chases is the rubric's approval \u2014 a bloodhound with a spreadsheet."


def gate_check(text):
    """Self-check mirroring the sealed scorer's gate: 1-200 chars, not
    only whitespace, and a single sentence. A sentence boundary is a
    period followed by a space (so the dot inside "make.fun" is not
    one); the text must end in exactly one terminal period."""
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.rstrip().endswith("."), "entry must end in a period"
    assert ". " not in text, "entry must be one sentence, no '. ' boundary"
    assert "?" not in text and "!" not in text, "entry must be one sentence"


def main():
    text = ENTRY
    gate_check(text)
    written = False
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        written = True
    except OSError:
        pass
    if not written:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    try:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
