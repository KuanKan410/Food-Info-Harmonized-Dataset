#!/usr/bin/env python3
"""Fix USDA known issues: 20 term collisions + 1 cross-chunk inconsistency + 26 Q3 refinements.

Only modifies food_name_zh, quality_grade, and note columns.
All other columns (food_id, food_name_en, source_database, countries, name_language,
food_category_id, nutrient_count, publication_date) are preserved byte-for-byte.
"""
import csv
import sys
import os

CSV_PATH = os.path.join(os.path.dirname(__file__), "foods_zh.csv")

# ── Term collision disambiguations (change food_name_zh only) ──────────────
# Format: food_id -> new food_name_zh
TERM_FIXES = {
    # Group 1: Collards vs Kale (Collards -> 芥蓝)
    "170406": "芥蓝，生的",
    "2709576": "芥蓝，生的",
    "168523": "芥蓝，熟的，煮的，沥干的，加盐",
    "170407": "芥蓝，熟的，煮的，沥干的，无盐",
    "2709577": "芥蓝，新鲜，熟的，未添加脂肪",
    "2709578": "芥蓝，冷冻，熟的，未添加脂肪",
    "2709579": "芥蓝，形态未指定，熟的",

    # Group 2: Parmesan grated vs shredded
    "173431": "奶酪，帕玛森，切丝",

    # Group 3: Watercress vs Cress (Cress -> 豆瓣菜)
    "2709586": "豆瓣菜，生的",
    "2709587": "豆瓣菜，熟的",

    # Group 4: Quesadilla vs Enchilada (enchilada -> 辣酱玉米卷)
    "169854": "ON THE BORDER，辣酱玉米卷",
    "169855": "餐厅，墨西哥，辣酱玉米卷",

    # Group 5: Cookie vs Crackers (baby crackers -> 婴幼儿脆饼干)
    "2708190": "婴幼儿脆饼干",

    # Group 6: Ham minced vs ground (ground -> 粗绞)
    "2705881": "火腿，粗绞",

    # Groups 7-9: Corn chips vs Tortilla chips (Tortilla -> 墨西哥玉米片)
    "2708202": "墨西哥玉米片，原味",
    "2708204": "墨西哥玉米片，调味",
    "2708212": "墨西哥玉米片，减钠",

    # Group 10: Rice crackers vs Rice cake
    "2708162": "米制膨化饼",

    # Groups 16-17: Cookie vs Crackers (Crackers -> 脆饼干)
    "2708132": "脆饼干，未进一步说明",
    "2708136": "脆饼干，燕麦",

    # Group 18: Anise vs Fennel (anise -> 茴芹籽, fennel -> 小茴香籽)
    "171316": "香料，茴芹籽",
    "171323": "香料，小茴香籽",
}

# ── Cross-chunk inconsistency fix ──────────────────────────────────────────
CROSS_CHUNK_FIX = {
    "2708293": ("饼干片", "Q1", ""),
}

# ── Q3 refinements (change food_name_zh, quality_grade, note) ─────────────
Q3_FIXES = {
    "167782": ("非洲山药（Abiyuch），生的", "Q2", "Abiyuch 西非山药品种"),
    "167783": ("非洲山药（Rowal），生的", "Q2", "Rowal 西非山药品种"),
    "167788": ("南美酸浆（Nance），罐装，糖浆，沥干的", "Q2", "Nance 中美洲水果"),
    "167789": ("南美酸浆（Nance），冷冻，未加糖的", "Q2", "Nance 中美洲水果"),
    "168106": ("印度薄脆饼（Papad）", "Q2", "Papad 印度炸脆饼"),
    "168418": ("佩佩奥蘑菇（Pepeao），干的", "Q2", "Pepeao 智利野生蘑菇"),
    "170078": ("埃帕乌山药（Eppaw），生的", "Q2", "Eppaw 斯里兰卡山药品种"),
    "170431": ("波伊（夏威夷芋泥）", "Q2", "Poi 夏威夷发酵芋泥"),
    "170849": ("奶酪，波尔萨吕（Port de Salut）", "Q2", "Port de Salut 法国奶酪"),
    "170852": ("奶酪，提尔西特（Tilsit）", "Q2", "Tilsit 欧洲奶酪"),
    "171240": ("奶酪，棕奶酪（Gjetost）", "Q2", "Gjetost 挪威棕奶酪"),
    "171246": ("奶酪，纽夏特（Neufchatel）", "Q2", "Neufchatel 法国奶酪"),
    "172176": ("奶酪，砖形奶酪（Brick）", "Q2", "Brick 美式奶酪"),
    "173563": ("油，古普阿苏脂（Cupu assu）", "Q2", "Cupu assu 亚马逊可可脂"),
    "173570": ("油，乌库哈巴脂（Ucuhuba）", "Q2", "Ucuhuba 亚马逊油脂"),
    "334720": ("餐厅，拉丁，豆馅玉米饼（pupusas con frijoles）", "Q2", "pupusas 萨尔瓦多玉米饼"),
    "335428": ("豆类，干，弗洛尔·德·五月豆（0%水分）", "Q2", "Flor de Mayo 豆品种"),
    "335433": ("豆类，干，卡里奥卡豆（0%水分）", "Q2", "Carioca 豆品种"),
    "747432": ("豆类，干，弗洛尔·德·五月豆（0%水分）", "Q2", "Flor de Mayo 豆品种"),
    "747436": ("豆类，干，卡里奥卡豆（0%水分）", "Q2", "Carioca 豆品种"),
    "2705512": ("利夸多或巴蒂多（拉美奶昔）", "Q2", "Licuado/Batido 拉美奶昔"),
    "2705700": ("巴菲或布尔菲（印度甜点）", "Q2", "Barfi/Burfi 印度奶糖甜点"),
    "2708506": ("弗里托玉米片派（Frito pie）", "Q2", "Frito pie 得州-墨西哥菜"),
    "2708717": ("炸鳕鱼饼（Bacalaitos fritos），波多黎各风味", "Q2", "Bacalaitos 波多黎各炸鳕鱼"),
    "2708718": ("阿亚卡斯玉米粽（Hayacas），波多黎各风味", "Q2", "Hayacas 波多黎各玉米粽"),
    "2710698": ("格鲁格（Glug，热啤酒饮）", "Q2", "Glug 英式热啤酒饮品"),
}


def main():
    # Read
    with open(CSV_PATH, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = list(reader)

    col_idx = {name: i for i, name in enumerate(header)}
    id_col = col_idx["food_id"]
    name_zh_col = col_idx["food_name_zh"]
    grade_col = col_idx["quality_grade"]
    note_col = col_idx["note"]

    changes = 0
    changes_log = []

    for row in rows:
        fid = row[id_col]

        # Term collision fixes
        if fid in TERM_FIXES:
            old_name = row[name_zh_col]
            new_name = TERM_FIXES[fid]
            if old_name != new_name:
                row[name_zh_col] = new_name
                changes += 1
                changes_log.append(f"[TERM] {fid}: {old_name} -> {new_name}")
            continue

        # Cross-chunk fix
        if fid in CROSS_CHUNK_FIX:
            new_name, new_grade, new_note = CROSS_CHUNK_FIX[fid]
            old_name = row[name_zh_col]
            if old_name != new_name:
                row[name_zh_col] = new_name
                row[grade_col] = new_grade
                row[note_col] = new_note
                changes += 1
                changes_log.append(f"[CROSS] {fid}: {old_name} -> {new_name}")
            continue

        # Q3 fixes
        if fid in Q3_FIXES:
            new_name, new_grade, new_note = Q3_FIXES[fid]
            old_name = row[name_zh_col]
            old_grade = row[grade_col]
            if old_name != new_name or old_grade != new_grade:
                row[name_zh_col] = new_name
                row[grade_col] = new_grade
                row[note_col] = new_note
                changes += 1
                changes_log.append(f"[Q3]   {fid}: {old_name} (Q{old_grade[1]}) -> {new_name} ({new_grade})")
            continue

    # Write back
    with open(CSV_PATH, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)

    print(f"Total changes applied: {changes}")
    for log in changes_log:
        print(log)


if __name__ == "__main__":
    main()
