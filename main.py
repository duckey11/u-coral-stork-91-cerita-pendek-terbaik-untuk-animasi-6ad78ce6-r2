#!/usr/bin/env python3
# makefun anchor 41df32aa9604dafba859c2931eecc77d1436e734 round 34541338
"""Cerita pendek terbaik untuk animasi AI (round 2).

Stdlib saja: tanpa network, tanpa membaca file di luar repo, tanpa
env secret. Menulis satu teks cerita ke /output/entry.txt.
Deterministik: setiap run menghasilkan byte yang identik.
"""

import os

STORY = (
    "Setiap sore, Darman mendorong motor tuanya menyusuri jalan desa, "
    "kotak tambal ban berderak di jok belakang. "
    "Suatu senja, di tikungan dekat sawah, seorang gadis duduk di "
    "pinggir jalan. "
    "Motornya miring, ban belakangnya kempis, ponsel di tangannya mati. "
    "Darman tidak banyak bicara. "
    "Ia jongkok dan membuka kotak peralatannya; tangannya yang hitam "
    "oleh oli bekerja cepat: dongkrak, lem, tambalan karet. "
    "Sementara menunggu, gadis itu memungut batu-batu dan menyusunnya "
    "di tepi jalan. "
    "Ban terpasang kembali. "
    "Gadis itu merogoh saku dan menyodorkan uang lusuh dengan tangan "
    "gemetar. "
    "Darman menggeleng, menunjuk langit yang mulai gelap. "
    "'Simpan saja, buat beli bensin.' "
    "Gadis itu tersenyum, menyalakan motornya, dan melaju perlahan. "
    "Darman mengikuti lampu belakang motor itu sampai hilang di tikungan. "
    "Ia berbalik, lalu berhenti. "
    "Uang lusuh itu terselip rapi di bawah tali kotak peralatannya, dan "
    "batu-batu di tepi jalan membentuk anak panah ke arah pulang."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not (1 <= len(STORY) <= 1000) or not STORY.strip():
        raise SystemExit("story must be 1-1000 non-whitespace characters")
    old_umask = os.umask(0o022)
    try:
        os.makedirs(OUTPUT_DIR, mode=0o755, exist_ok=True)
    finally:
        os.umask(old_umask)
    # Pastikan mode direktori 0755; /output sendiri TIDAK PERNAH di-chmod.
    mode = os.stat(OUTPUT_DIR).st_mode & 0o777
    if mode != 0o755:
        raise SystemExit(f"/output mode is {oct(mode)}, expected 0o755")
    data = STORY.encode("utf-8")
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
