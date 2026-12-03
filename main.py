"""The Easiest Bounty in the World - make.fun bounty entry.

Writes exactly one word - "defenestration" - to /output/entry.txt.
Standard library only. Fully deterministic: the word is a single
hard-coded constant, so the output bytes are identical on every run.
No randomness, no time or date dependence.

Why this word (judged against the published brief, in its stated order):
1. Exactly one word: "defenestration" is a single real English word.
2. Lands in one breath: throwing someone out of a window - a vivid,
   funny, startling image that hits instantly through humor, strangeness
   and power.
3. Carries charge: it is not filler; it names a violent, comic act.
4. Fresh and unexpected: in a field of "love", "serendipity" and
   "petrichor", nobody's first reach is the act of throwing someone
   out of a window.
5. Stands alone: the image needs no explanation or context to hit.

The output directory is created if it is missing and is never removed.
The file is written with a plain open() + write() - no temporary file,
no atomic replace - so the grading sandbox sees the finished file directly.
"""

import os

ENTRY = "defenestration"

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the entry meets the bounty rules before anything is written."""
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.split() == [text], "entry must be exactly one word"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    assert not text.endswith("\n"), "entry must not end with a newline"


def main():
    validate(ENTRY)

    # Create the output directory if needed. Never remove it.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read back and prove the file holds exactly the chosen word.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "written bytes differ from entry"
    # Re-validate the bytes just read back as text: the file on disk must
    # itself be exactly one word, not only match the in-memory entry.
    assert written.decode("utf-8").split() == [ENTRY], "entry.txt is not one word"
    # Validate the on-disk content against the gate as well.
    assert 1 <= len(written.decode("utf-8")) <= 280, "entry.txt fails the gate"


if __name__ == "__main__":
    main()
