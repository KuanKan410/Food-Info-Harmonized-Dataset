#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""B2 审计脚本：营养素/单位映射完整性与数值保真全量校验（只读）。

统计口径：
  - 输入：源表 ../food_nutrients.csv（103,283 数据行）与交付表 food_nutrients_zh.csv。
  - 两者均以 csv 模块逐行解析（源表 nutrient_name 含逗号，必须按引号解析）。
  - 「逐行比对」= 按数据行序号一一对应，不做 join，不抽样，103,283/103,283 全量。
  - 数值保真：amount_per_100g 以「解析后的字符串」严格相等判定（不做 float 转换），
    因此小数位数、尾随零、空串、特殊值（<、空白）均纳入。
  - 字节保真：把源行按术语表翻译后重建为期望 CSV 行，与交付表原始字节行逐行比较，
    用于捕获引号/转义/列序/编码层面的差异。
  - 映射完整性：交付表出现的每个 nutrient_name_en / unit 取值必须在术语表中有中文，
    且中文不得为空、不得等于英文（透传）。
  - 术语表自身：重复 en、空 zh、含制表符/换行、BOM。
输出：终端打印 + audit/b2_check_result.json（供报告引用）。
"""

import csv
import io
import json
import os
import sys
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                     # .../Ciqual/translation
SRC = os.path.join(os.path.dirname(ROOT), "food_nutrients.csv")
ZH = os.path.join(ROOT, "food_nutrients_zh.csv")
TERM_N = os.path.join(ROOT, "data", "terminology_nutrient.tsv")
TERM_U = os.path.join(ROOT, "data", "terminology_unit.tsv")
OUT = os.path.join(HERE, "b2_check_result.json")

res = OrderedDict()


def read_tsv(path):
    raw = open(path, "rb").read()
    has_bom = raw[:3] == b"\xef\xbb\xbf"
    txt = raw.decode("utf-8-sig")
    rows = [l.split("\t") for l in txt.split("\n") if l != ""]
    header = rows[0]
    body = rows[1:]
    return header, body, has_bom, txt


# ---------- 1. 术语表 ----------
hn, bn, bom_n, txt_n = read_tsv(TERM_N)
hu, bu, bom_u, txt_u = read_tsv(TERM_U)

res["term_nutrient"] = {
    "header": hn, "rows": len(bn), "bom": bom_n,
    "crlf": txt_n.count("\r\n"),
    "dup_en": [k for k, v in Counter(r[0] for r in bn).items() if v > 1],
    "empty_zh": [r[0] for r in bn if len(r) < 2 or r[1].strip() == ""],
    "zh_equals_en": [r[0] for r in bn if len(r) > 1 and r[1].strip() == r[0].strip()],
    "zh_with_ascii_paren": [r[0] for r in bn if len(r) > 1 and ("(" in r[1] or ")" in r[1])],
    "zh_with_space": [r[1] for r in bn if len(r) > 1 and " " in r[1]],
    "zh_lead_trail_space": [r[1] for r in bn if len(r) > 1 and r[1] != r[1].strip()],
    "note_nonempty": [r[0] for r in bn if len(r) > 2 and r[2].strip() != ""],
}
res["term_unit"] = {
    "header": hu, "rows": len(bu), "bom": bom_u, "crlf": txt_u.count("\r\n"),
    "dup_en": [k for k, v in Counter(r[0] for r in bu).items() if v > 1],
    "empty_zh": [r[0] for r in bu if len(r) < 2 or r[1].strip() == ""],
    "zh_equals_en": [r[0] for r in bu if len(r) > 1 and r[1].strip() == r[0].strip()],
}

nmap = {r[0]: r[1] for r in bn}
umap = {r[0]: r[1] for r in bu}

# ---------- 2. 读取两张表 ----------
with open(SRC, "r", encoding="utf-8-sig", newline="") as f:
    src_rows = list(csv.reader(f))
with open(ZH, "r", encoding="utf-8-sig", newline="") as f:
    zh_rows = list(csv.reader(f))

src_header, src_body = src_rows[0], src_rows[1:]
zh_header, zh_body = zh_rows[0], zh_rows[1:]

res["header_src"] = src_header
res["header_zh"] = zh_header
res["n_src"] = len(src_body)
res["n_zh"] = len(zh_body)

# ---------- 3. 逐行比对 ----------
bad_len_src = [i for i, r in enumerate(src_body) if len(r) != 4]
bad_len_zh = [i for i, r in enumerate(zh_body) if len(r) != 6]

mism = {
    "food_id": [], "nutrient_en": [], "unit": [], "amount": [],
    "zh_name_not_from_term": [], "zh_unit_not_from_term": [],
    "empty_zh_name": [], "empty_zh_unit": [],
    "passthrough_name": [], "passthrough_unit": [],
    "unmapped_en": [], "unmapped_unit": [],
}
n = min(len(src_body), len(zh_body))
for i in range(n):
    s = src_body[i]
    z = zh_body[i]
    if len(s) != 4 or len(z) != 6:
        continue
    if s[0] != z[0]:
        mism["food_id"].append((i + 2, s[0], z[0]))
    if s[1] != z[2]:
        mism["nutrient_en"].append((i + 2, s[1], z[2]))
    if s[2] != z[3]:
        mism["unit"].append((i + 2, s[2], z[3]))
    if s[3] != z[5]:
        mism["amount"].append((i + 2, s[3], z[5]))
    if z[1].strip() == "":
        mism["empty_zh_name"].append((i + 2, z[2]))
    if z[4].strip() == "":
        mism["empty_zh_unit"].append((i + 2, z[3]))
    if z[1] == z[2]:
        mism["passthrough_name"].append((i + 2, z[2]))
    if z[4] == z[3]:
        mism["passthrough_unit"].append((i + 2, z[3]))
    if z[2] not in nmap:
        mism["unmapped_en"].append((i + 2, z[2]))
    elif nmap[z[2]] != z[1]:
        mism["zh_name_not_from_term"].append((i + 2, z[2], z[1], nmap[z[2]]))
    if z[3] not in umap:
        mism["unmapped_unit"].append((i + 2, z[3]))
    elif umap[z[3]] != z[4]:
        mism["zh_unit_not_from_term"].append((i + 2, z[3], z[4], umap[z[3]]))

res["col_width_bad_src"] = len(bad_len_src)
res["col_width_bad_zh"] = len(bad_len_zh)
res["mismatch_counts"] = {k: len(v) for k, v in mism.items()}
res["mismatch_samples"] = {k: v[:10] for k, v in mism.items() if v}

# ---------- 4. 取值集合 ----------
en_in_zh = Counter(r[2] for r in zh_body if len(r) == 6)
unit_in_zh = Counter(r[3] for r in zh_body if len(r) == 6)
en_in_src = Counter(r[1] for r in src_body if len(r) == 4)
unit_in_src = Counter(r[2] for r in src_body if len(r) == 4)

res["distinct_en_in_zh"] = len(en_in_zh)
res["distinct_unit_in_zh"] = len(unit_in_zh)
res["en_missing_from_term"] = sorted(set(en_in_zh) - set(nmap))
res["unit_missing_from_term"] = sorted(set(unit_in_zh) - set(umap))
res["term_unused_en"] = sorted(set(nmap) - set(en_in_zh))
res["term_unused_unit"] = sorted(set(umap) - set(unit_in_zh))
res["en_set_equal_src"] = set(en_in_src) == set(en_in_zh)
res["unit_set_equal_src"] = set(unit_in_src) == set(unit_in_zh)

# 交付表实际使用的 (en, unit, zh, unit_zh) 组合与计数
combo = Counter((r[2], r[3], r[1], r[4]) for r in zh_body if len(r) == 6)
res["combos"] = [
    {"en": k[0], "unit": k[1], "zh": k[2], "unit_zh": k[3], "rows": v}
    for k, v in sorted(combo.items())
]

# 每个 en 是否只对应唯一 zh（跨块漂移检查）
en_to_zh = {}
drift = []
for r in zh_body:
    if len(r) != 6:
        continue
    en_to_zh.setdefault(r[2], set()).add(r[1])
for k, v in sorted(en_to_zh.items()):
    if len(v) > 1:
        drift.append((k, sorted(v)))
res["zh_drift_per_en"] = drift

# ---------- 5. 数值分布与特殊值 ----------
amounts = [r[5] for r in zh_body if len(r) == 6]
empty_amt = sum(1 for a in amounts if a == "")
blank_amt = sum(1 for a in amounts if a != "" and a.strip() == "")
with_lt = [a for a in amounts if "<" in a]
nonnum = []
for a in amounts:
    try:
        float(a)
    except ValueError:
        nonnum.append(a)
res["amount_stats"] = {
    "total": len(amounts),
    "empty": empty_amt,
    "whitespace_only": blank_amt,
    "with_lt": len(with_lt),
    "with_lt_samples": sorted(set(with_lt))[:10],
    "non_numeric_count": len(nonnum),
    "non_numeric_samples": sorted(set(nonnum))[:20],
    "leading_zero_count": sum(1 for a in amounts if a.startswith("0") and len(a) > 1 and a[1] == "."),
    "trailing_zero_samples": sorted({a for a in amounts if "." in a and a.endswith("0")})[:15],
    "max_decimals": max((len(a.split(".")[1]) for a in amounts if "." in a), default=0),
}
# 源表数值分布（确认特殊值来自源而非翻译引入）
def is_num(a):
    try:
        float(a)
        return True
    except ValueError:
        return False


s_amounts = [r[3] for r in src_body if len(r) == 4]
res["src_amount_stats"] = {
    "total": len(s_amounts),
    "empty": sum(1 for a in s_amounts if a == ""),
    "with_lt": sum(1 for a in s_amounts if "<" in a),
    "non_numeric_count": len([a for a in s_amounts if a != "" and not is_num(a)]),
    "non_numeric_samples": sorted({a for a in s_amounts if a != "" and not is_num(a)})[:20],
}

# ---------- 6. 字节级重建比对 ----------
def rebuild(s):
    zh_name = nmap.get(s[1], "??")
    uzh = umap.get(s[2], "??")
    return [s[0], zh_name, s[1], s[2], uzh, s[3]]


buf = io.StringIO()
w = csv.writer(buf, lineterminator="\r\n")
w.writerow(zh_header)
for s in src_body:
    if len(s) == 4:
        w.writerow(rebuild(s))
expected = buf.getvalue().encode("utf-8-sig")
actual = open(ZH, "rb").read()
res["byte_identical"] = expected == actual
res["byte_expected_len"] = len(expected)
res["byte_actual_len"] = len(actual)
if expected != actual:
    e = expected.split(b"\r\n")
    a = actual.split(b"\r\n")
    diff = [(i, e[i], a[i]) for i in range(min(len(e), len(a))) if e[i] != a[i]]
    res["byte_diff_lines"] = len(diff)
    res["byte_diff_samples"] = [[i, e[i].decode("utf-8", "replace"), a[i].decode("utf-8", "replace")] for i, ee, aa in diff[:5]]
    res["byte_line_counts"] = [len(e), len(a)]

# ---------- 7. 能量双单位配对 ----------
kcal_rows = {(r[0], r[2]) for r in zh_body if len(r) == 6 and r[3] == "KCAL"}
kj_rows = {(r[0], r[2]) for r in zh_body if len(r) == 6 and r[3] == "kJ"}
res["energy"] = {
    "kcal_rows": len(kcal_rows), "kj_rows": len(kj_rows),
    "kcal_only": len(kcal_rows - kj_rows), "kj_only": len(kj_rows - kcal_rows),
}

# ---------- 8. food_id 集合与顺序 ----------
res["food_id_set_equal"] = [r[0] for r in src_body] == [r[0] for r in zh_body]
res["food_id_distinct"] = len({r[0] for r in zh_body if len(r) == 6})

# 8b. 与 foods.csv 的外键一致性（food_id 是否全部可回指食物主表）
FOODS = os.path.join(os.path.dirname(ROOT), "foods.csv")
try:
    with open(FOODS, "r", encoding="utf-8-sig", newline="") as f:
        fr = list(csv.reader(f))
    food_ids = {r[0] for r in fr[1:] if r}
    nut_ids = {r[0] for r in zh_body if len(r) == 6}
    res["foods_rows"] = len(fr) - 1
    res["fk_orphan_in_nutrients"] = sorted(nut_ids - food_ids)[:10]
    res["fk_orphan_count"] = len(nut_ids - food_ids)
    res["fk_food_without_nutrient"] = len(food_ids - nut_ids)
except Exception as e:  # pragma: no cover
    res["fk_error"] = str(e)

with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, ensure_ascii=False, indent=2)

print(json.dumps(res, ensure_ascii=False, indent=2))
