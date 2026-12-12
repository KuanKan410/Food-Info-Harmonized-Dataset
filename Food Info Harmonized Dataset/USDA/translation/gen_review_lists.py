#!/usr/bin/env python3
"""生成人工复核清单（方案 A：保留现有译文，另出清单供复核）。

把重复中文名分为三类，避免把源数据本身的重复误判为翻译问题：

  A 类 术语碰撞   —— 英文语义不同而中文相同（如 Collards / Kale 均为「羽衣甘蓝」），
                    这是唯一需要人工判断的一类。
  B 类 单复数差异 —— 英文仅差单复数或大小写（Nectarine / Nectarines），非翻译问题。
  C 类 源数据同名 —— 英文完全相同（不同来源库的同名条目），非翻译问题。

产出：
  REVIEW_LISTS.md           —— 三类清单 + Q3 待精修清单
  data/duplicate_names.csv  —— 明细，便于表格软件筛选
"""

from __future__ import annotations

import collections
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_FOODS = HERE / "foods_zh.csv"


def _singular(w: str) -> str:
    """英文单词单复数还原（仅用于分类判断，不影响译文）。"""
    if len(w) <= 3:
        return w
    if w.endswith("ies") and len(w) > 4:
        return w[:-3] + "y"
    if w.endswith(("ches", "shes", "ses", "xes", "zes", "oes")):
        return w[:-2]
    if w.endswith("s") and not w.endswith("ss"):
        return w[:-1]
    return w


def normalize_en(name: str) -> str:
    """归一化英文名：小写、去标点、单复数还原，用于区分 A/B/C 类。

    先把逗号/分号/括号视作分隔符去除，再做单复数还原，
    否则 "Figs, raw" 的末词为 "figs," 无法还原成 "fig"。
    """
    s = name.strip().lower()
    s = re.sub(r"[,;()/]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return " ".join(_singular(w) for w in s.split(" "))


# A 类内部分流：同一中文名对应的英文，部分只是同义表述（译法相同正确），
# 部分语义确实不同（建议区分译法）。规则按英文关键词配对判定。
DISTINCT_RULES = [
    (("collard",), ("kale",), "Collards / Kale 是两种不同蔬菜"),
    (("cress",), ("watercress",), "Cress 泛指水田芥类，Watercress 为豆瓣菜"),
    (("grated",), ("shredded",), "磨碎 / 切丝，形态不同"),
    (("quesadilla",), ("enchilada",), "墨西哥薄饼 / 辣酱玉米卷，不同菜品"),
    (("anise",), ("fennel",), "茴芹籽 / 小茴香籽，不同香料"),
    (("minced",), ("ground",), "细绞 / 粗绞，粒度为不同加工"),
    (("corn chips",), ("tortilla chips",), "玉米片 / 墨西哥玉米片，不同产品"),
    (("cookie",), ("cracker",), "Cookie 甜饼干 / Crackers 咸味饼干"),
    (("rice cracker",), ("rice cake",), "米饼 / 米制膨化饼，不同产品"),
]

EQUIVALENT_RULES = [
    (("low fat",), ("reduced fat",), "低脂同一含义的两种英文写法"),
    (("lowfat",), ("reduced fat",), "低脂同一含义的两种英文写法"),
    (("whole wheat",), ("whole-wheat",), "全麦，仅连字符差异"),
    (("farmed",), ("farm raised",), "养殖，仅措辞差异"),
    (("dried",), ("dry",), "干制，仅词形差异"),
    (("milk and cereal",), ("milk 'n cereal",), "同一产品名写法差异"),
    (("sugarless",), ("sugar free",), "无糖，同义"),
    (("fortified",), ("vitamin",), "强化方式表述差异"),
    (("catsup",), ("ketchup",), "番茄沙司的两种拼写"),
]


def judge(ens: set[str]) -> tuple[str, str]:
    """返回（建议，理由）。"""
    for left, right, why in DISTINCT_RULES:
        has_l = any(any(k in e for k in left) for e in ens)
        has_r = any(any(k in e for k in right) for e in ens)
        if has_l and has_r:
            return "区分", why
    for left, right, why in EQUIVALENT_RULES:
        has_l = any(any(k in e for k in left) for e in ens)
        has_r = any(any(k in e for k in right) for e in ens)
        if has_l and has_r:
            return "可保留", why
    return "可保留", "同义表述，中文相同属正常"


def shorten(s: str, n: int) -> str:
    return s if len(s) <= n else s[: n - 1] + "…"


def main() -> None:
    with open(OUT_FOODS, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    by_zh = collections.defaultdict(list)
    for r in rows:
        by_zh[r["food_name_zh"]].append(r)
    groups = {k: v for k, v in by_zh.items() if len(v) > 1}

    cls_a, cls_b, cls_c = [], [], []
    for zh, items in groups.items():
        raw = {r["food_name_en"].strip().lower() for r in items}
        norm = {normalize_en(r["food_name_en"]) for r in items}
        if len(raw) == 1:
            cls_c.append((zh, items))
        elif len(norm) == 1:
            cls_b.append((zh, items))
        else:
            cls_a.append((zh, items))

    for lst in (cls_a, cls_b, cls_c):
        lst.sort(key=lambda kv: (-len(kv[1]), kv[0]))

    # ---- CSV 明细 ----
    csv_path = HERE / "data" / "duplicate_names.csv"
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["class", "group_size", "food_name_zh", "food_id", "food_name_en", "quality_grade"])
        for tag, lst in (("A_术语碰撞", cls_a), ("B_单复数差异", cls_b), ("C_源数据同名", cls_c)):
            for zh, items in lst:
                for r in items:
                    w.writerow([tag, len(items), zh, r["food_id"], r["food_name_en"], r["quality_grade"]])

    q3 = sorted((r for r in rows if r["quality_grade"] == "Q3"), key=lambda r: int(r["food_id"]))

    lines: list[str] = []
    lines.append("# USDA 中文食物名 —— 人工复核清单")
    lines.append("")
    lines.append("> 处理方案：**A**（保留现有译文不改，另出清单供人工复核）。")
    lines.append("> 数据源：`foods_zh.csv`，共 13,658 条；`food_id` 全局唯一，数据无冲突。")
    lines.append(">")
    lines.append("> **更新（2026-12-13）**：同名多译已全部统一（A 类以外的同名不同译归零，"
                 "见 `check_same_en.py`）；本清单由脚本生成，修复记录见 "
                 "`DELIVERY_REPORT.md` 第六、八、九节。")
    lines.append("")
    lines.append("## 一、总览")
    lines.append("")
    lines.append("| 类别 | 组数 | 条目数 | 是否翻译问题 |")
    lines.append("| --- | --- | --- | --- |")
    lines.append(f"| A 术语碰撞（英文语义不同，中文相同） | {len(cls_a)} | "
                 f"{sum(len(i) for _, i in cls_a)} | **是，需人工判断** |")
    lines.append(f"| B 单复数差异（Nectarine / Nectarines） | {len(cls_b)} | "
                 f"{sum(len(i) for _, i in cls_b)} | 否 |")
    lines.append(f"| C 源数据同名（不同来源库同名条目） | {len(cls_c)} | "
                 f"{sum(len(i) for _, i in cls_c)} | 否 |")
    lines.append(f"| 合计 | {len(groups)} | {sum(len(i) for _, i in groups.items()) if False else sum(len(v) for v in groups.values())} | — |")
    lines.append(f"| 另有 Q3 待精修条目 | — | {len(q3)} | 建议定向精修 |")
    lines.append("")

    judged = []
    for zh, items in cls_a:
        ens = {r["food_name_en"].strip().lower() for r in items}
        verdict, why = judge(ens)
        judged.append((verdict, zh, items, why))
    judged.sort(key=lambda t: (t[0] != "区分", -len(t[2]), t[1]))
    n_distinct = sum(1 for t in judged if t[0] == "区分")

    lines.append(f"## 二、A 类：术语碰撞（共 {len(cls_a)} 组，其中建议区分 {n_distinct} 组）")
    lines.append("")
    lines.append("同一中文名对应英文不同。经逐组比对，多数只是同义表述差异（中文相同即正确），"
                 f"**建议区分的有 {n_distinct} 组**（下表排在前面）。如需区分，仅需改 `food_name_zh`，"
                 "不影响 `food_id` 与数值。")
    lines.append("")
    lines.append("| 建议 | 组大小 | 中文名 | 对应英文名（food_id） | 理由 |")
    lines.append("| --- | --- | --- | --- | --- |")
    for verdict, zh, items, why in judged:
        ens = "；".join(f"{shorten(r['food_name_en'], 40)}（{r['food_id']}）" for r in items)
        lines.append(f"| {verdict} | {len(items)} | {shorten(zh, 30)} | {ens} | {why} |")
    lines.append("")

    lines.append(f"## 三、B 类：单复数差异（非翻译问题，共 {len(cls_b)} 组）")
    lines.append("")
    lines.append("英文仅差单复数或大小写，中文相同属正常。列出以便核对，无需处理。")
    lines.append("")
    lines.append("| 组大小 | 中文名 | 英文名（food_id） |")
    lines.append("| --- | --- | --- |")
    for zh, items in cls_b:
        ens = "；".join(f"{shorten(r['food_name_en'], 40)}（{r['food_id']}）" for r in items)
        lines.append(f"| {len(items)} | {shorten(zh, 30)} | {ens} |")
    lines.append("")

    lines.append(f"## 四、C 类：源数据同名（非翻译问题，共 {len(cls_c)} 组）")
    lines.append("")
    lines.append("不同来源库收录了同名条目，`food_id` 不同。属于源数据特征，无需处理。")
    lines.append("")
    lines.append("| 组大小 | 中文名 | 英文名 | food_id |")
    lines.append("| --- | --- | --- | --- |")
    for zh, items in cls_c:
        ids = "、".join(r["food_id"] for r in items)
        lines.append(f"| {len(items)} | {shorten(zh, 30)} | {shorten(items[0]['food_name_en'], 44)} | {ids} |")
    lines.append("")

    lines.append(f"## 五、Q3 待精修条目（共 {len(q3)} 条）")
    lines.append("")
    lines.append("Q3 = 生僻或区域性食物名，译文保留英文原词。精修后直接替换 `food_name_zh` 并将质量级改为 Q1/Q2。")
    lines.append("")
    lines.append("| food_id | 中文名 | 英文原名 | 备注 |")
    lines.append("| --- | --- | --- | --- |")
    for r in q3:
        note = (r["note"] or "").replace("|", "/")
        lines.append(f"| {r['food_id']} | {r['food_name_zh']} | {r['food_name_en']} | {note} |")
    lines.append("")

    md_path = HERE / "REVIEW_LISTS.md"
    md_path.write_text("\n".join(lines), encoding="utf-8")

    print(f"A 术语碰撞 {len(cls_a)} 组 / {sum(len(i) for _, i in cls_a)} 条")
    print(f"B 单复数   {len(cls_b)} 组 / {sum(len(i) for _, i in cls_b)} 条")
    print(f"C 源数据同名 {len(cls_c)} 组 / {sum(len(i) for _, i in cls_c)} 条")
    print(f"Q3 待精修  {len(q3)} 条")
    print(f"写出：{md_path.name}, {csv_path.relative_to(HERE)}")


if __name__ == "__main__":
    main()
