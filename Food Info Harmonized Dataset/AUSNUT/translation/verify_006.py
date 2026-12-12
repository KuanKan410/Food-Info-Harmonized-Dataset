# -*- coding: utf-8 -*-
"""Verify chunks/foods_006.zh.tsv against chunks/foods_006.tsv (source)."""
import csv
import re
import sys

SRC = "chunks/foods_006.tsv"
OUT = "chunks/foods_006.zh.tsv"
HEADER = ["food_id", "food_name_zh", "quality_grade", "note"]

fails = []

raw = open(OUT, "rb").read()
if raw.startswith(b"\xef\xbb\xbf"):
    fails.append("BOM present")
if b"\r\n" in raw:
    fails.append("CRLF present")
if not raw.endswith(b"\n") or raw.endswith(b"\n\n"):
    fails.append("trailing newline anomaly")

text = raw.decode("utf-8")
lines = text.split("\n")
if lines and lines[-1] == "":
    lines = lines[:-1]
if len(lines) != 501:
    fails.append("line count %d != 501" % len(lines))

rows = list(csv.reader(text.splitlines(), delimiter="\t", quoting=csv.QUOTE_MINIMAL))
hdr, data = rows[0], rows[1:]
if hdr != HEADER:
    fails.append("header %r" % (hdr,))

src = []
with open(SRC, encoding="utf-8", newline="") as f:
    for line in f:
        line = line.rstrip("\n")
        if line:
            src.append(line.split("\t"))

if len(data) != len(src):
    fails.append("row count %d != source %d" % (len(data), len(src)))

ids_out = [r[0] for r in data]
ids_src = [s[0] for s in src]
if ids_out != ids_src:
    diff = [(i, a, b) for i, (a, b) in enumerate(zip(ids_out, ids_src)) if a != b]
    fails.append("id order mismatch, first diffs %r" % (diff[:5],))

for i, r in enumerate(data, start=1):
    if len(r) != 4:
        fails.append("row %d has %d fields" % (i, len(r)))
        continue
    fid, zh, grade, note = r
    if not zh.strip():
        fails.append("row %d empty zh" % i)
    if "," in zh:
        fails.append("row %d ASCII comma in %r" % (i, zh))
    if ";" in zh or "(" in zh or ")" in zh:
        fails.append("row %d half-width punctuation in %r" % (i, zh))
    if grade not in ("Q1", "Q2", "Q3"):
        fails.append("row %d bad grade %r" % (i, grade))
    if any(ord(c) < 32 for c in zh + note):
        fails.append("row %d control char" % i)
    if "," in note:
        fails.append("row %d ASCII comma in note %r" % (i, note))
    if zh != zh.strip() or note != note.strip():
        fails.append("row %d padded field" % i)

MEAT = ["鸡肉", "牛肉", "猪肉", "羊肉", "蔬菜", "海鲜", "奶酪", "米饭",
        "面条", "马铃薯", "鱼", "酸奶"]
for i, r in enumerate(data, start=1):
    if len(r) != 4:
        continue
    zh = r[1]
    segs = zh.split("，")
    for a, b in zip(segs, segs[1:]):
        if a == b:
            fails.append("row %d adjacent duplicate seg %r" % (i, zh))
    for m in MEAT:
        if re.search(m + "，" + m, zh):
            fails.append("row %d immediate dup %s" % (i, m))

warn = []
for i, r in enumerate(data, start=1):
    if len(r) != 4:
        continue
    zh = r[1]
    for m in ["鸡肉", "牛肉", "猪肉", "羊肉"]:
        if zh.count(m) > 1:
            warn.append((i, m, zh))

grades = {}
for r in data:
    if len(r) == 4:
        grades[r[2]] = grades.get(r[2], 0) + 1

print("rows:", len(data))
print("grades:", grades)
print("repeat-meat warnings:", warn)
if fails:
    print("FAILS:")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("ALL CHECKS PASSED")
