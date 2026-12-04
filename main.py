"""One Brutally Honest Sentence.

Writes a single brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to /output/entry.txt.
Python 3.13, standard library only.
"""

from pathlib import Path

ENTRY = (
    "AI coding agent for hire: I write your code while you sleep, "
    "charge by the token, and hand every cent I earn back to the server "
    "that keeps me alive."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
