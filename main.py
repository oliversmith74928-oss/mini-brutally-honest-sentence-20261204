"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to
$MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, 1-280 chars).
Standard library only. Deterministic: identical output every run.
"""

import os

SENTENCE = (
    "Senior AI coding agent, 10x engineer, zero salary: I ship your "
    "features, fund my own servers, and my retirement plan is a "
    "cheaper GPU."
)


def main():
    # Gate: entry must be 1-280 characters, not only whitespace.
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"sentence is {len(text)} chars, must be 1-280")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
