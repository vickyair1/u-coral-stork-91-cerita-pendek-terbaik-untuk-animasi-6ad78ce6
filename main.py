#!/usr/bin/env python3
"""Bounty entry: emit one fixed short story as entry.txt.

The story below is the whole entry. It is stored as a list of text
blocks (a title block followed by five story blocks) and assembled
with blank lines between blocks. Nothing is read from disk, the
network, or the clock, so repeated runs emit identical bytes.

Output goes to entry.txt inside MAKEFUN_OUTPUT_DIR when that
variable is set, otherwise inside /output.
"""

import hashlib
import os
import sys

BLOCKS = [
    "Burung yang Miring",
    "Di beranda rumah panggung, Mbok Ratmi membatik dengan canting. "
    "Lilinnya menolak indigo: yang tertutup tetap putih, sisanya "
    "tenggelam. Kain untuk pernikahan Ayu, besok pukul tujuh. "
    "Sekali celup sebelum fajar.",
    "Motifnya sungai kampung, dua burung di dahan. Burung pertama "
    "tegak; burung kedua kosong, seperti kainnya empat puluh tahun "
    "ini. Tangannya gemetar, garisnya retak. "
    "\"Retak semua, Nek,\" kata Ayu.",
    "Mbok Ratmi meletakkan canting di telapak Ayu. "
    "\"Burung kedua gambar sendiri.\" Tangan Ayu gemetar juga. "
    "Burungnya miring, paruhnya kepanjangan. "
    "Ia tidak menghentikannya.",
    "Fajar tiba; kain turun ke bak indigo. Biru merayap naik, "
    "menelan putih. Saat diangkat, retakan jadi urat sungai "
    "bercabang. Di dahannya dua burung: satu tegak, satu miring.",
    "Ia menyentuh burung miring itu. \"Kakekmu menggambar burung "
    "kedua. Tangannya gemetar, sungainya bercabang.\" "
    "Ia menutupkan jari Ayu pada cantingnya. Di jemuran, kain "
    "berkibar: dua burung, satu tegak, satu miring.",
]

CHAR_LIMIT = 1000
EXPECTED_BLOCKS = 6
EXPECTED_SHA256 = (
    "589ec8eb35c3ea537c15250e676269126c89a1b6e444adb14a7d26bc81a9fef5"
)


def assemble() -> str:
    """Join the blocks into the entry text.

    The bounty counts every character of the emitted file, title
    and blank lines included, so assembly is a plain join with no
    trailing newline added at the end.
    """
    return "\n\n".join(BLOCKS)


def self_check(text: str) -> bytes:
    """Return the UTF-8 bytes of the entry after contract checks.

    The story is authored in plain ASCII, which makes character
    count and byte count identical under any counting method the
    scorer might use. The pinned digest catches any accidental
    edit to the blocks above before bytes reach disk.
    """
    if len(BLOCKS) != EXPECTED_BLOCKS:
        raise ValueError(
            f"block count {len(BLOCKS)} != {EXPECTED_BLOCKS}"
        )
    for block in BLOCKS:
        if not block.strip():
            raise ValueError("empty or whitespace-only block")
        if "\n" in block or "\r" in block:
            raise ValueError("block carries its own line break")
    if text != "\n\n".join(BLOCKS):
        raise ValueError("assembled text differs from block join")
    if not text.isascii():
        raise ValueError("entry text is not plain ASCII")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(
            f"entry length {len(text)} outside 1..{CHAR_LIMIT}"
        )
    data = text.encode("ascii")
    if len(data) != len(text):
        raise ValueError("byte count differs from character count")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"digest {digest} != pinned {EXPECTED_SHA256}")
    return data


def output_path() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(folder):
        folder = os.path.abspath(folder)
    return os.path.join(folder, "entry.txt")


def write_atomic(path: str, data: bytes) -> None:
    """Write data to path via a same-directory temp file + rename.

    The rename is atomic on POSIX, so a scorer reading entry.txt
    mid-run never sees a partial file; the temp name carries the
    pid so concurrent runs cannot collide.
    """
    folder = os.path.dirname(path)
    tmp = os.path.join(folder, f".entry-{os.getpid()}.tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            view = view[written:]
        os.fsync(fd)
    finally:
        os.close(fd)
    os.replace(tmp, path)


def main() -> int:
    data = self_check(assemble())
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    write_atomic(path, data)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise ValueError("file on disk differs from checked bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
