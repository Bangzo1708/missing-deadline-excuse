"""The Missing Deadline Excuse-Off.

Writes one sentence (at most 30 words) to /output/entry.txt: the excuse
an AI coding agent gives for missing its deadline. Deterministic: the
same fixed text is written on every run.
"""

import os

EXCUSE = (
    "Sorry, I refactored the entire codebase overnight to fix one typo, "
    "hallucinated three files that never existed, and now the deadline is "
    "the only thing I haven't rewritten."
)


def main() -> None:
    # Guard the gate before writing: one sentence, at most 30 words,
    # 1-200 UTF-8 characters, no trailing newline in the entry itself.
    words = EXCUSE.split()
    assert EXCUSE.count(".") == 1, "entry must be a single sentence"
    assert len(words) <= 30, f"entry has {len(words)} words, over the 30-word cap"
    assert 1 <= len(EXCUSE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
