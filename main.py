#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — make.fun entry.

The contest asks for one short story, at most 1000 characters, in
Indonesian, that would make the strongest AI animation: original,
moving, easy to visualise. The entry is at most 1000 characters on
one line; the assert below enforces that before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 536 characters — Lentera Terakhir, a paper lantern that remembers the village.
ENTRY = "Lentera Terakhir. Di desa pesisir, Nara (9) menemukan lentera kertas tua yang masih menyala meski tanpa api. Setiap malam, lentera itu menunjukkan satu kenangan desa yang hilang: pasar yang ramai, perahu ayahnya, tawa neneknya. Suatu malam lentera meredup — apinya habis, kenangan pun memudar. Nara tidak menangis; ia menggambar semua kenangan itu di dinding rumahnya, satu per satu, sampai desa mengingat lagi. Pagi harinya, lentera menyala kembali — kini apinya adalah gambar-gambar Nara. Desa itu tidak pernah melupakan apa pun lagi."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 1000
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
