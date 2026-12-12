#!/usr/bin/env python3
"""Backfill chunk translations after the _terms_extra2.tsv terminology addition.

Rule 5 of the workflow: a terminology addition is only allowed through a new part file,
a rebuild, and a backfill of the already-finished rows — completed before the next chunk
is dispatched. This script patches the affected rows in the chunk file (never in a
deliverable) so the chunk remains the source of truth for the translation.

The mapping is explicit per food_id: the new 组合 entries collapse the head noun and the
variety into one Chinese unit, which removes the doubled head noun produced by the
head + variety fallback.

Run:  python3 backfill_extra2.py
"""

from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHUNK = HERE / "chunks" / "foods_001.zh.tsv"

PATCH = {
    "9012132": "卡菲利奶酪",
    "9012152": "德比奶酪",
    "9012164": "格吕耶尔奶酪",
    "9012174": "夸克奶酪（quark）",
    "9012175": "红温莎奶酪",
    "9012176": "瑞可塔奶酪",
    "9012177": "罗克福奶酪",
    "9012181": "斯蒂尔顿奶酪，白",
    "9012344": "布里奶酪（brie），去外皮",
    "9012345": "卡芒贝尔奶酪（camembert）",
    "9012348": "切达型奶酪，半脂",
    "9012355": "埃丹奶酪（edam）",
    "9012358": "高达奶酪（gouda）",
    "9012360": "马苏里拉奶酪，新鲜",
    "9012485": "红莱斯特奶酪",
    "9012486": "白柴郡奶酪",
    "9012487": "双格洛斯特奶酪",
    "9012488": "兰开夏奶酪",
    "9012489": "温斯利代尔奶酪",
    "9012490": "马斯卡彭奶酪",
    "9012492": "波特萨吕奶酪（St Paulin 型）",
    "9012493": "埃门塔尔奶酪",
    "9012494": "多尔切拉特奶酪，去外皮",
    "9012495": "帕尼尔奶酪",
    "9012496": "哈罗米奶酪",
    "9012525": "菲达奶酪",
    "9012526": "帕玛森奶酪，新鲜",
    "9011002": "珍珠大麦，生的",
    "9011003": "珍珠大麦，水煮",
    "9011969": "恰巴塔面包",
    "9011952": "姜汁饼干，家庭自制",
    "9011835": "巴滕堡蛋糕，零售",
    "9011800": "原味冰淇淋威化，无馅",
    "9012609": "大豆酸奶，非乳制酸奶替代品，水果，强化",
    "9011719": "鸡蛋面，干制，生的",
    "9011724": "鸡蛋中粗面，干制，无盐水煮",
    "9011941": "鸡蛋细面，干制，无盐水煮",
    "9011865": "布丁用米，生的",
}


def main() -> None:
    with open(CHUNK, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    header, body = rows[0], rows[1:]
    changed = 0
    for row in body:
        new = PATCH.get(row[0])
        if new is None:
            continue
        if row[1] != new:
            print(f"{row[0]}: {row[1]}  ->  {new}")
            row[1] = new
            changed += 1
    with open(CHUNK, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(body)
    missing = set(PATCH) - {r[0] for r in body}
    if missing:
        raise SystemExit(f"ids not found in {CHUNK.name}: {sorted(missing)}")
    print(f"rows patched: {changed} / {len(PATCH)} mapped")


if __name__ == "__main__":
    main()
