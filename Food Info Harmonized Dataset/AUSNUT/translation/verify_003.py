# -*- coding: utf-8 -*-
import csv, os
from collections import Counter

BASE = r"C:\Users\Admin\WorkBuddy\FIHD\Food Info Harmonized Dataset\AUSNUT\translation"
SRC = os.path.join(BASE, "chunks", "foods_003.tsv")
OUT = os.path.join(BASE, "chunks", "foods_003.zh.tsv")

raw = open(OUT, "rb").read()
print("BOM:", raw[:3] == b"\xef\xbb\xbf")
print("CRLF present:", b"\r\n" in raw)
print("CR present:", b"\r" in raw)

lines = raw.decode("utf-8").split("\n")
if lines and lines[-1] == "":
    lines = lines[:-1]
print("line count:", len(lines))
print("header ok:", lines[0] == "food_id\tfood_name_zh\tquality_grade\tnote")

src_rows = [l.split("\t") for l in open(SRC, encoding="utf-8").read().split("\n") if l.strip()]
print("src rows:", len(src_rows), "expect 500")

with open(OUT, encoding="utf-8", newline="") as f:
    rows = list(csv.reader(f, delimiter="\t"))
print("csv rows:", len(rows), "(header+data)")
bad_fields = [(i, len(r)) for i, r in enumerate(rows) if len(r) != 4]
print("bad field counts:", bad_fields[:5])

empty = [r[0] for r in rows[1:] if not r[1].strip()]
print("empty zh:", empty)
ids_out = [r[0] for r in rows[1:]]
ids_src = [r[0] for r in src_rows]
print("ids identical & ordered:", ids_out == ids_src)
print("dup ids:", [k for k, v in Counter(ids_out).items() if v > 1])

ascii_comma = [r[0] for r in rows[1:] if "," in r[1]]
print("ascii comma in zh:", ascii_comma)
for ic in ['"', "\t", "(", ")", ";", ":"]:
    bad = [r[0] for r in rows[1:] if ic in r[1]]
    print(repr(ic), "in zh:", bad)
# parentheses balance (full-width)
bad_par = [r[0] for r in rows[1:] if r[1].count("（") != r[1].count("）")]
print("unbalanced fullwidth parens:", bad_par)
print("space chars in zh:", [r[0] for r in rows[1:] if " " in r[1]])
print("leading/trailing space:", [r[0] for r in rows[1:] if r[1] != r[1].strip()])
print("zh contains / or ***:", [r[0] for r in rows[1:] if "/" in r[1]])

grades = [r[2] for r in rows[1:]]
print("grades:", Counter(grades))
print("note with tab:", [r[0] for r in rows[1:] if "\t" in r[3]])
print("note with ascii comma:", [r[0] for r in rows[1:] if "," in r[3]])
print("rows with note:", sum(1 for r in rows[1:] if r[3].strip()))
