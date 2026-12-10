"""The One-Sentence Office Joke-Off — make.fun entry.

Writes a single original one-line office joke to /output/entry.txt.

The joke: the office printer only ever jams on urgent documents, so
IT now lists it as the most reliable deadline detector in the building.
Setup (a printer with suspicious timing), turn (IT treats the jam as a
feature), punchline (the jammer is the deadline detector).

The program validates its own output against the competition gate
before finishing: UTF-8 text of 1 to 199 characters, a single sentence,
and not only white space.
"""

import os

JOKE = (
    "The office printer only ever jams on urgent documents, so IT now "
    "lists it as our most reliable deadline detector."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def validate(text: str) -> None:
    """Enforce the competition gate; fail loudly instead of writing bad output."""
    if not text.strip():
        raise ValueError("joke must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"joke is {len(text)} chars, over the {MAX_CHARS} limit")
    if len(text) < 1:
        raise ValueError("joke must be at least 1 character")
    if "\n" in text.strip():
        raise ValueError("joke must be a single line")
    # Exactly one sentence: exactly one sentence-ending mark, at the end.
    terminators = sum(text.count(m) for m in ".?!")
    if terminators != 1 or not text.rstrip().endswith((".", "?", "!")):
        raise ValueError("joke must be exactly one sentence")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def verify_written() -> None:
    """Read back what was written and re-validate it against the gate."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != JOKE:
        raise ValueError("written file differs from the joke")
    validate(written)
    if len(written.encode("utf-8")) != len(JOKE.encode("utf-8")):
        raise ValueError("written byte length mismatch")


def main() -> None:
    validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)
    verify_written()


if __name__ == "__main__":
    main()
