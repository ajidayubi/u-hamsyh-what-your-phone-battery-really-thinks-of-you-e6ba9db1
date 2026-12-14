"""Write one line as a phone battery at its last 3% charge.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters;
the brief also caps the line at 25 words.
"""

from pathlib import Path

# Revised: one specific everyday detail (flashlight hunting the charger)
# and a deadpan resignation instead of a generic complaint.
LINE = (
    "Three percent left, and you used me as a flashlight to find the "
    "charger you left in the car. I'm not dying; I'm quitting."
)
MAX_CHARS = 200
MAX_WORDS = 25


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError(f"line breaks the {MAX_CHARS}-character gate")
    if len(LINE.split()) > MAX_WORDS:
        raise ValueError(f"line breaks the {MAX_WORDS}-word brief")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
