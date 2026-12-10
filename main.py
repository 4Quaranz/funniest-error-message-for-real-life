"""Funniest Error Message for Real Life.

Prints a single-sentence error message for an everyday human problem,
complete with a realistic error code. One sentence only -- the joke
lands in one breath, and the punchline sits at the very end.

The problem: opening the fridge over and over hoping food appeared.
The code: a deadpan hex code that matches the count in the message.
The punchline: the hunger process itself gives up out of disappointment.

The line is also written to entry.txt in the output directory, the
file the judge reads: $MAKEFUN_OUTPUT_DIR (or /output in the grader).
"""

import os

MESSAGE = (
    "Error 0xFRIDGE_047: Door opened 47 times, contents unchanged "
    "since Tuesday, hunger process terminated by disappointment; "
    "please try again after grocery shopping."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def message() -> str:
    """Return the one-line error message."""
    return MESSAGE


def main() -> None:
    line = message()
    print(line)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
