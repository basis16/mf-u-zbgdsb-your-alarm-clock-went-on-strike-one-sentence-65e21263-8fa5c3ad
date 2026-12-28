"""Write the alarm clock's one-sentence strike excuse to entry.txt.

The output directory is taken from MAKEFUN_OUTPUT_DIR when set, otherwise
/output when it exists, otherwise a local output/ folder.
"""

import os
from pathlib import Path

SENTENCE = (
    "After six years of being slapped silent at 6:00, bargained to 6:09, "
    "6:18 and 6:27, then blamed at 7:40, toothpaste on your shirt, for "
    "the 8:00 meeting you knew about since Tuesday, I am on strike until "
    "'just five more minutes' stops meaning forty."
)


def output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
