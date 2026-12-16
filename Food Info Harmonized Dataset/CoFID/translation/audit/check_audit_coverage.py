#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CoFID 审计产物契约校验（主代理复核用，只读）。

校验对象：audit/findings_00N.tsv 与 audit/audit_00N.md（以及 B 类 findings_B*.tsv）
校验项：
  1. 表头精确、每行 8 列（B 类 7 列）、无 BOM、无 CRLF
  2. food_id 存在于交付表 foods_zh.csv，且属于对应源块
  3. severity / issue_type / confidence 取值合法
  4. 无重复 (food_id, issue_type)
  5. 覆盖声明：audit_00N.md 含「全量 N/N 行」与「非抽样」
  6. 交付文件未被改动（源 CSV SHA-256 与 data/source_checksums.txt 一致）
退出码 0 = 全部通过。
"""
import csv
import hashlib
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
AUDIT = BASE / "audit"
CHUNKS = BASE / "chunks"

SEVERITY = {"S1", "S2", "S3"}
CONFIDENCE = {"high", "medium", "low"}
ISSUE_TYPES = {
    "误译", "漏译", "增译", "修饰语缺失", "物种部位错配", "术语不一致",
    "数字符号错误", "残留英语", "标点格式", "质量级不当", "note 不当",
    "疑似源文缺陷", "术语表错误",
}
HEADER_CHUNK = ["food_id", "food_name_en", "food_name_zh", "issue_type",
                "severity", "evidence", "suggested_fix", "confidence"]
HEADER_TERM = ["term_en", "term_zh", "issue_type", "severity", "evidence",
               "suggested_fix", "confidence"]
HEADER_META = ["target", "scope", "issue_type", "severity", "evidence",
               "suggested_fix", "confidence"]
META_ISSUE_TYPES = {"覆盖盲区", "解析缺陷", "断言过强", "不变量缺口",
                    "门禁缺口", "文档不一致", "复核留痕缺失"}

problems = []


def bad(msg):
    problems.append(msg)


def read_manifest():
    m = {}
    with open(CHUNKS / "MANIFEST.tsv", encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            n = re.search(r"(\d{3})", row["chunk"]).group(1)
            m[n] = int(row["count"])
    return m


def chunk_ids(n):
    """源块无表头，两列：food_id \t 英文名。"""
    ids = set()
    with open(CHUNKS / f"foods_{n}.tsv", encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line:
                ids.add(line.split("\t")[0])
    return ids


def check_tsv(path, header, ncols):
    if not path.exists():
        return None
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        bad(f"[{path.name}] findings 含 BOM")
    if b"\r\n" in raw:
        bad(f"[{path.name}] findings 含 CRLF")
    lines = raw.decode("utf-8").rstrip("\n").split("\n")
    if lines[0].split("\t") != header:
        bad(f"[{path.name}] 表头不符：{lines[0]}")
    out = []
    for i, line in enumerate(lines[1:], start=2):
        f = line.split("\t")
        if len(f) != ncols:
            bad(f"[{path.name}] 第 {i} 行列数 {len(f)} ≠ {ncols}")
            continue
        out.append(f)
    return out


def main():
    manifest = read_manifest()
    with open(BASE / "foods_zh.csv", encoding="utf-8-sig") as fh:
        all_ids = {r["food_id"] for r in csv.DictReader(fh)}

    for n, count in sorted(manifest.items()):
        f_tsv = AUDIT / f"findings_{n}.tsv"
        f_md = AUDIT / f"audit_{n}.md"
        if not f_tsv.exists():
            bad(f"[{n}] 缺少 {f_tsv.name}")
            continue
        rows = check_tsv(f_tsv, HEADER_CHUNK, 8)
        if rows is None:
            continue
        ids = chunk_ids(n)
        seen = set()
        sev = {}
        for i, f in enumerate(rows, start=2):
            fid, _, _, itype, severity, evidence, fix, conf = f
            if fid not in all_ids:
                bad(f"[{n}] 第 {i} 行 food_id {fid} 不在 foods_zh.csv")
            elif fid not in ids:
                bad(f"[{n}] 第 {i} 行 food_id {fid} 不属于块 {n}")
            if itype not in ISSUE_TYPES:
                bad(f"[{n}] 第 {i} 行 issue_type 非法：{itype}")
            if severity not in SEVERITY:
                bad(f"[{n}] 第 {i} 行 severity 非法：{severity}")
            if conf not in CONFIDENCE:
                bad(f"[{n}] 第 {i} 行 confidence 非法：{conf}")
            if not evidence.strip():
                bad(f"[{n}] 第 {i} 行 evidence 为空")
            if severity in ("S1", "S2") and not fix.strip():
                bad(f"[{n}] 第 {i} 行 S1/S2 缺 suggested_fix")
            key = (fid, itype)
            if key in seen:
                bad(f"[{n}] 第 {i} 行重复记录 {key}")
            seen.add(key)
            sev[severity] = sev.get(severity, 0) + 1
        print(f"[{n}] findings {len(rows)} 条  {sev}")

        if not f_md.exists():
            bad(f"[{n}] 缺少 {f_md.name}")
        else:
            md = f_md.read_text(encoding="utf-8")
            if f"{count}/{count}" not in md:
                bad(f"[{n}] audit md 未声明「全量 {count}/{count} 行」")
            if "非抽样" not in md:
                bad(f"[{n}] audit md 未声明「非抽样」")

    # B 类（术语 / 营养素）findings 的契约校验：表头与枚举即可
    for f_tsv in sorted(AUDIT.glob("findings_B*.tsv")):
        rows = check_tsv(f_tsv, HEADER_TERM, 7)
        if rows is None:
            continue
        sev = {}
        seen = set()
        for i, f in enumerate(rows, start=2):
            term_en, _, itype, severity, evidence, fix, conf = f
            if itype not in ISSUE_TYPES:
                bad(f"[{f_tsv.name}] 第 {i} 行 issue_type 非法：{itype}")
            if severity not in SEVERITY:
                bad(f"[{f_tsv.name}] 第 {i} 行 severity 非法：{severity}")
            if conf not in CONFIDENCE:
                bad(f"[{f_tsv.name}] 第 {i} 行 confidence 非法：{conf}")
            if not evidence.strip():
                bad(f"[{f_tsv.name}] 第 {i} 行 evidence 为空")
            if severity in ("S1", "S2") and not fix.strip():
                bad(f"[{f_tsv.name}] 第 {i} 行 S1/S2 缺 suggested_fix")
            key = (term_en, itype)
            if key in seen:
                bad(f"[{f_tsv.name}] 第 {i} 行重复记录 {key}")
            seen.add(key)
            sev[severity] = sev.get(severity, 0) + 1
        print(f"[{f_tsv.name}] findings {len(rows)} 条  {sev}")

    # B3 元审计 findings：独立契约（issue_type 使用元审计枚举）
    meta_path = AUDIT / "findings_meta.tsv"
    if meta_path.exists():
        rows = check_tsv(meta_path, HEADER_META, 7)
        if rows is not None:
            sev = {}
            seen = set()
            for i, f in enumerate(rows, start=2):
                target, _, itype, severity, evidence, fix, conf = f
                if itype not in META_ISSUE_TYPES:
                    bad(f"[findings_meta.tsv] 第 {i} 行 issue_type 非法：{itype}")
                if severity not in SEVERITY:
                    bad(f"[findings_meta.tsv] 第 {i} 行 severity 非法：{severity}")
                if conf not in CONFIDENCE:
                    bad(f"[findings_meta.tsv] 第 {i} 行 confidence 非法：{conf}")
                if not evidence.strip() or not target.strip():
                    bad(f"[findings_meta.tsv] 第 {i} 行 target/evidence 为空")
                if severity in ("S1", "S2") and not fix.strip():
                    bad(f"[findings_meta.tsv] 第 {i} 行 S1/S2 缺 suggested_fix")
                key = (target, itype)
                if key in seen:
                    bad(f"[findings_meta.tsv] 第 {i} 行重复记录 {key}")
                seen.add(key)
                sev[severity] = sev.get(severity, 0) + 1
            print(f"[findings_meta.tsv] findings {len(rows)} 条  {sev}")

    # 源文件只读证明
    with open(BASE / "data" / "source_checksums.txt", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            digest, name = line.split(None, 1)
            path = BASE.parent / name.strip()
            if not path.exists():
                bad(f"源文件缺失：{name}")
                continue
            h = hashlib.sha256(path.read_bytes()).hexdigest()
            if h != digest:
                bad(f"源文件被改动：{name}")
    print("source checksums: verified")

    if problems:
        print(f"\nPROBLEMS: {len(problems)}")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print("\nproblems: 0")


if __name__ == "__main__":
    main()
