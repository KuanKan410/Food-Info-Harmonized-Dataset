# -*- coding: utf-8 -*-
import csv, os
BASE = r"C:\Users\Admin\WorkBuddy\FIHD\Food Info Harmonized Dataset\AUSNUT\translation"
SRC = os.path.join(BASE, "chunks", "foods_002.tsv")
OUT = os.path.join(BASE, "chunks", "foods_002.zh.tsv")

raw = open(OUT, "rb").read()
ok = True
print("BOM:", raw[:3] == b"\xef\xbb\xbf")
print("CRLF present:", b"\r\n" in raw)
lines = raw.decode("utf-8").split("\n")
if lines and lines[-1] == "":
    lines = lines[:-1]
print("line count:", len(lines))
print("header ok:", lines[0] == "food_id\tfood_name_zh\tquality_grade\tnote")

src_rows = [l.split("\t") for l in open(SRC, encoding="utf-8").read().split("\n") if l.strip()]
print("src rows:", len(src_rows))

with open(OUT, encoding="utf-8", newline="") as f:
    rows = list(csv.reader(f, delimiter="\t"))

print("csv rows:", len(rows))
bad_fields = [(i, len(r)) for i, r in enumerate(rows) if len(r) != 4]
print("bad field counts:", bad_fields[:5])
empty = [r[0] for r in rows[1:] if not r[1].strip()]
print("empty zh:", empty)
ids_out = [r[0] for r in rows[1:]]
ids_src = [r[0] for r in src_rows]
print("ids identical & ordered:", ids_out == ids_src)
ascii_comma = [r[0] for r in rows[1:] if "," in r[1]]
print("ascii comma in zh:", ascii_comma)
# other stray chars
for ic in ['"', "\t"]:
    bad = [r[0] for r in rows[1:] if ic in r[1]]
    print(repr(ic), "in zh:", bad)

grades = [r[2] for r in rows[1:]]
from collections import Counter
print(Counter(grades))
# tabs in notes?
print("note with tab:", [r[0] for r in rows[1:] if "\t" in r[3]])
# show sample
for r in rows[1:6] + rows[240:245] + rows[490:501]:
    print(r[0], "|", r[1], "|", r[2], "|", r[3])
