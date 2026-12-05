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


def destination() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return folder / "entry.txt"


def run() -> None:
    size = len(ENTRY_TEXT)
    if size < 1 or size > LIMIT:
        raise ValueError(f"entry text length {size} outside 1..{LIMIT}")
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_TEXT, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    run()
