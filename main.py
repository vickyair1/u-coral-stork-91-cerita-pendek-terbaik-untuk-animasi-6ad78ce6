#!/usr/bin/env python3
"""Entry program for the AI-animation short-story bounty.

Running this file emits the story text to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (default /output). The text
is fixed in the PARAGRAPHS tuple below, so every run produces
byte-identical output with no inputs, network, or randomness.
"""

import os
from pathlib import Path

PARAGRAPHS = (
    "Tiga Batu Keling",
    "Tiap pagi Mbah Kromo menggiring Keling menyeberang sungai. Kerbau tua itu selalu menginjak tiga batu yang sama: datar, miring, berlumut. Mbah Kromo menghitung: satu, dua, tiga.",
    "Hujan semalam menaikkan sungai. Air cokelat menelan batu berlumut. Keling berhenti, menolak melangkah. Di seberang, cucunya Jaka berdiri di batu datar, air sampai lutut dan terus naik. Ia menyeberang sendiri pertama kali, dan terjebak di tengah.",
    "Mbah Kromo masuk sampai pinggang, menarik tali hidungnya. Keling melangkah: batu datar tenggelam, tempat batu miring kosong. Keling berenang melawan arus, Mbah Kromo berpegangan di tanduknya. Jaka naik ke punggungnya, memeluk lehernya. Keling berbalik, berenang pulang.",
    "Mbah Kromo melepaskan tali hidung Keling sesudah empat puluh tahun. Sore itu Jaka menggiring Keling menyeberang, menghitung: satu, dua, tiga. Mbah Kromo menunggu di seberang, memegang tas Jaka. Di air jernih sore itu tampak batu keempat, di samping batu berlumut.",
)

ENTRY_TEXT = "\n\n".join(PARAGRAPHS)
LIMIT = 1000
EXPECTED_PARAGRAPHS = 5  # title + four story paragraphs
EXPECTED_CHARS = 977


def validate(text: str) -> None:
    """Guard the bounty contract before any bytes hit disk.

    The bounty caps the entry at 1000 characters and the story is
    authored in plain ASCII, so a stray smart quote or an accidental
    paragraph merge must fail loudly instead of silently changing
    the judged text. Length is checked in characters and, because
    the text is ASCII, bytes must match characters exactly.
    """
    if len(PARAGRAPHS) != EXPECTED_PARAGRAPHS:
        raise ValueError(
            f"expected {EXPECTED_PARAGRAPHS} paragraphs, got {len(PARAGRAPHS)}"
        )
    if any(not p.strip() for p in PARAGRAPHS):
        raise ValueError("paragraph must not be empty or whitespace-only")
    if text != "\n\n".join(PARAGRAPHS):
        raise ValueError("entry text does not match the paragraph join")
    if not text.isascii():
        raise ValueError("entry text must be plain ASCII")
    size = len(text)
    if size < 1 or size > LIMIT:
        raise ValueError(f"entry text length {size} outside 1..{LIMIT}")
    if size != EXPECTED_CHARS:
        raise ValueError(f"entry text length {size} != {EXPECTED_CHARS}")
    if len(text.encode("ascii")) != size:
        raise ValueError("ASCII byte length must equal character length")
    if text.startswith("\n") or text.endswith("\n"):
        raise ValueError("entry text must not have leading/trailing newlines")
    if "\r" in text:
        raise ValueError("entry text must use LF line endings only")


def destination() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return folder / "entry.txt"


def run() -> None:
    validate(ENTRY_TEXT)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_TEXT, encoding="ascii", newline="\n")
    written = target.read_bytes()
    if written != ENTRY_TEXT.encode("ascii"):
        raise ValueError("written bytes differ from validated entry text")


if __name__ == "__main__":
    run()
