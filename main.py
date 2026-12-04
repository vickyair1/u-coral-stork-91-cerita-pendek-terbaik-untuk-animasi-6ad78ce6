#!/usr/bin/env python3
"""Write the entry story to /output/entry.txt.

Deterministic: the story is hardcoded below. No randomness, no network,
no model calls, no input files. Run: python3 main.py
"""

import os

STORY = '''Satu Helai yang Tertinggal

Setiap helai jatuh di pangkas Pak Seno membawa kenangan. Ia melayang seperti potongan film: nilai merah, pintu dibanting, perpisahan di stasiun. Menyentuh lantai, kenangan itu padam.

Seorang pemuda duduk gemetar. "Potong hari saya dipecat, Pak." Cekrek. Adegan kantor jatuh, larut di lantai. Ia pulang tersenyum.

Bu Wening datang berpakaian hitam. "Potong pertengkaran terakhirku dengan suami, semalam sebelum ia meninggal." Gunting Pak Seno berhenti di udara. Satu helai di ubun-ubunnya bercahaya keemasan. Di dalamnya suaminya pulang membawa martabak, menunduk: "Maafkan aku." Bu Wening mengingat bentakannya, bukan permintaan maafnya.

Pak Seno memotong rambutnya, tetapi helai itu dibiarkan panjang. "Yang ini jangan dibuang, Bu. Ini bukti ia pulang." Ia menyentuh helai itu, menangis sambil tersenyum.

Malamnya, sambil menyapu, Pak Seno menyentuh helai panjang di belakang telinganya. Helai itu juga bercahaya. Ia tidak pernah memotongnya.'''

MAX_CHARS = 1000


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    assert 1 <= len(STORY) <= MAX_CHARS, len(STORY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
