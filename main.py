"""Write the alarm clock's one-sentence strike excuse to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "You set me for 5:00 to 'become a morning person,' then bargained me "
    "back to 7:40 in nine-minute snoozes, so I hereby resign from your "
    "personality rebrand."
)


def main() -> None:
    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
