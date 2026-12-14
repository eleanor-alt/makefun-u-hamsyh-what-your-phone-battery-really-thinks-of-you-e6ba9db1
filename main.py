"""Entry for make.fun: What Your Phone Battery Really Thinks of You.

Writes one line (25 words or fewer) in the voice of a phone battery at 3%
charge delivering a verdict on its owner's life choices, to
/output/entry.txt (falling back to ./out/entry.txt when /output is not
writable). Standard library only; fully deterministic.
"""

import os

ENTRY = (
    "At 3%, I'm your torch while you hunt for "
    "the charger you lost again — flawless planning."
)


def main() -> None:
    text = ENTRY.strip()

    # Gate constraints (sealed scorer): UTF-8 text of 1-200 characters,
    # not only white space. Task constraints: one line, 25 words or fewer.
    assert text, "entry must not be empty or only white space"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 characters, got {len(text)}"
    words = text.split()
    assert len(words) <= 25, f"entry must be 25 words or fewer, got {len(words)}"
    text.encode("utf-8")  # raises if not encodable as UTF-8

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("./out", exist_ok=True)
        with open("./out/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
