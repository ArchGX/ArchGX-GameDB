#!/usr/bin/env python3
"""Check a game list. Usage: check.py gamedb.csv"""
import csv
import re
import sys

COLUMNS = ["crc32", "header", "title", "region", "notes"]


def problems(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f, strict=True))
    if not rows or rows[0] != COLUMNS:
        yield 1, "the first row must be " + ",".join(COLUMNS)
        return
    seen = {}
    for n, row in enumerate(rows[1:], 2):
        if len(row) != len(COLUMNS):
            yield n, f"{len(row)} columns instead of {len(COLUMNS)}"
            continue
        crc, header, title = row[:3]
        if not re.fullmatch(r"0x[0-9a-f]{8}", crc):
            yield n, f"checksum {crc!r}: use 0x and 8 lower-case digits, like 0x474d7a72"
        elif crc in seen:
            yield n, f"checksum {crc} is already in row {seen[crc]}"
        else:
            seen[crc] = n
        if header and not re.fullmatch(r"0x[0-9a-f]{16}", header):
            yield n, f"header {header!r}: use 0x and 16 lower-case digits, or leave it empty"
        if not title or title != title.strip() or not title.isprintable():
            yield n, "the title is empty, or has stray spaces or hidden characters"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        found = list(problems(sys.argv[1]))
    except (OSError, UnicodeDecodeError, csv.Error) as e:
        sys.exit(f"{sys.argv[1]}: {e}")
    for row, what in found:
        print(f"{sys.argv[1]}, row {row}: {what}")
    if found:
        sys.exit(1)
    print(f"{sys.argv[1]}: OK")


main()
