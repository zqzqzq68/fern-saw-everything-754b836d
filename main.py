"""Write the houseplant's one-line complaint to /output/entry.txt."""

from pathlib import Path

LINE = (
    "hey. a week without water, so i've stopped leaning toward the sun "
    "and started leaning toward a lawyer — the fern saw everything."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
