#!/usr/bin/env python3
"""Build structured extraction text and translation worksheets from workbuddy-pdf md-plain output.

Inputs:  <workspace>/GB/extracted/GB_*.md  (md-plain extraction, original PDF order preserved)
Outputs: <workspace>/GB/extracted/GB_*.structured.md
         <workspace>/GB/extracted/EXTRACTION_REPORT.md
         <skill>/references/<doc>.translation.md
         <skill>/references/terminology.md
"""

from __future__ import annotations

import os
import re
import sys
from collections import defaultdict
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parents[4]
GB_DIR = WORKSPACE / "GB"
SRC_DIR = GB_DIR / "extracted"
SKILL_DIR = Path(__file__).resolve().parents[1]
REF_DIR = SKILL_DIR / "references"

DOCS = [
    {
        "src": "GB_14880-2012.md",
        "source_pdf": "GB 14880-2012 食品安全国家标准 食品营养强化剂使用标准.pdf",
        "prefix": "G14880",
        "title": "食品安全国家标准 食品营养强化剂使用标准",
        "date": "2012-03-15 发布 / 2013-01-01 实施",
        "scope": "规定食品营养强化剂的使用品种、使用范围、使用量以及化合物来源要求。",
    },
    {
        "src": "GB_16740-2014.md",
        "source_pdf": "GB 16740-2014 食品安全国家标准 保健食品.pdf",
        "prefix": "G16740",
        "title": "食品安全国家标准 保健食品",
        "date": "2014-12-24 发布 / 2015-05-24 实施",
        "scope": "规定保健食品的术语和定义、技术要求、标签标识等要求。",
    },
    {
        "src": "GB_2760-2024.md",
        "source_pdf": "GB 2760-2024 食品安全国家标准 食品添加剂使用标准.pdf",
        "prefix": "G2760",
        "title": "食品安全国家标准 食品添加剂使用标准",
        "date": "2024-02-08 发布 / 2025-02-08 实施",
        "scope": "规定食品添加剂的使用原则、允许使用品种、使用范围、最大使用量或残留量，以及食品用香料、加工助剂要求。",
    },
    {
        "src": "GB_28050-2025.md",
        "source_pdf": "GB 28050-2025 食品安全国家标准 预包装食品营养标签通则.pdf",
        "prefix": "G28050",
        "title": "食品安全国家标准 预包装食品营养标签通则",
        "date": "2025 发布（以原 PDF 封面为准）",
        "scope": "规定预包装食品营养标签的标示内容、表达方式与能量和营养素参考值要求。",
    },
    {
        "src": "GB_7718-2025.md",
        "source_pdf": "GB 7718-2025 食品安全国家标准 预包装食品标签通则.pdf",
        "prefix": "G7718",
        "title": "食品安全国家标准 预包装食品标签通则",
        "date": "2025 发布（以原 PDF 封面为准）",
        "scope": "规定预包装食品标签的标示内容、标示位置与字体、字号等通用要求。",
    },
]

CONTROL_CHAR = "\x02"
CAPTION_RE = re.compile(r"^表\s*[A-Z]?(?:\.\d+)?(?:\s*\([^)]*\))?\s")
SECTION_RE = re.compile(r"^\d+(?:\.\d+)+\s+\S")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
PAGE_RE = re.compile(r"<!-- page (\d+) -->")


def md_escape(s: str) -> str:
    """Make text safe inside a Markdown table cell without losing visible characters."""
    return (
        s.replace("\\", "\\\\")
        .replace("|", "\\|")
        .replace("\r", "")
        .replace("\n", "<br>")
    )


def clean_text(s: str) -> str:
    return s.replace("\r", "").rstrip()


def split_table_row(line: str) -> list[str]:
    cells = line.strip().strip("|").split("|")
    return [c.strip() for c in cells]


def parse_document(doc: dict) -> dict:
    path = SRC_DIR / doc["src"]
    lines = path.read_text(encoding="utf-8").split("\n")
    items: list[dict] = []
    page = 0
    section = "封面"
    last_caption = ""
    n = 0
    i = 0
    skipped_header_footer = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        m = PAGE_RE.match(stripped)
        if m:
            page = int(m.group(1))
            i += 1
            continue

        if stripped.startswith("<!-- header") or stripped.startswith("<!-- footer"):
            while i < len(lines) and "-->" not in lines[i]:
                i += 1
            i += 1
            skipped_header_footer += 1
            continue

        if stripped.startswith("<!-- image:"):
            n += 1
            reason = "位图图像对象，文本层无可提取内容；提取工具未输出图像文字"
            items.append(
                {
                    "id": f"{doc['prefix']}-{n:04d}",
                    "page": page,
                    "type": "不可识别-位图",
                    "section": section,
                    "text": "",
                    "unrecognized": reason,
                    "caption": "",
                    "line": i + 1,
                }
            )
            i += 1
            continue

        if stripped.startswith("<!-- figure:"):
            n += 1
            count = re.search(r"(\d+)\s+shape", stripped)
            reason = (
                f"矢量图形对象（{count.group(1) if count else '?'} 个形状），"
                "文本层未包含可读文字；可能为线条/边框或图形化文字"
            )
            items.append(
                {
                    "id": f"{doc['prefix']}-{n:04d}",
                    "page": page,
                    "type": "不可识别-矢量图",
                    "section": section,
                    "text": "",
                    "unrecognized": reason,
                    "caption": "",
                    "line": i + 1,
                }
            )
            i += 1
            continue

        if stripped.startswith("<!--"):
            i += 1
            continue

        if stripped.startswith("|"):
            rows: list[str] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(clean_text(lines[i]))
                i += 1
            table_id = f"T{sum(1 for x in items if x['type'].startswith('表格')) + 1:03d}"
            for row in rows:
                cells = split_table_row(row)
                if all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells):
                    continue
                n += 1
                items.append(
                    {
                        "id": f"{doc['prefix']}-{n:04d}",
                        "page": page,
                        "type": "表格行",
                        "section": section,
                        "text": " | ".join(cells),
                        "unrecognized": "",
                        "caption": last_caption,
                        "table_id": table_id,
                        "line": i - len(rows) + 1,
                    }
                )
            continue

        # Paragraph / heading block: consecutive non-empty lines until a marker, table or blank
        buf: list[str] = []
        start_line = i + 1
        while i < len(lines):
            cur = lines[i]
            s = cur.strip()
            if not s or s.startswith("<!--") or s.startswith("|"):
                break
            buf.append(clean_text(cur))
            i += 1
        text = "\n".join(buf)
        hm = HEADING_RE.match(text)
        typ = "标题" if hm else "正文"
        if hm:
            section = hm.group(2).strip()
        else:
            clause = re.match(r"^(\d+(?:\.\d+)*)\s+\S{1,40}$", text)
            if clause:
                typ = "条款标题"
                section = text
            elif CAPTION_RE.match(text):
                last_caption = text
        n += 1
        items.append(
            {
                "id": f"{doc['prefix']}-{n:04d}",
                "page": page,
                "type": typ,
                "section": section,
                "text": text,
                "unrecognized": "",
                "caption": "",
                "line": start_line,
            }
        )

    return {
        "doc": doc,
        "items": items,
        "page": page,
        "skipped_header_footer": skipped_header_footer,
        "source_lines": len(lines),
    }


def write_structured(result: dict) -> None:
    doc = result["doc"]
    out = SRC_DIR / (doc["src"].replace(".md", ".structured.md"))
    buf = [
        f"<!-- 结构化提取结果 | 原文件: {doc['source_pdf']} -->",
        f"<!-- 提取来源: extracted/{doc['src']} | 顺序: 原 PDF 页序与文本顺序 -->",
        "<!-- ITEM 编号为稳定对照 ID；页眉/页脚已跳过；不可识别块已标注位置与原因；段落内换行原样保留 -->",
        "",
    ]
    for item in result["items"]:
        header = (
            f"<!-- ITEM {item['id']} | PDF p.{item['page']} | 类型: {item['type']} "
            f"| 章节: {md_escape(item['section'])} | 源行: {item['line']} -->"
        )
        buf.append(header)
        if item["unrecognized"]:
            buf.append(
                f"[不可识别] {item['unrecognized']}；位置：PDF 第 {item['page']} 页，"
                f"源文本第 {item['line']} 行。"
            )
        else:
            buf.append(item["text"])
        buf.extend(["<!-- /ITEM -->", ""])
    out.write_text("\n".join(buf), encoding="utf-8")


def original_text(item: dict) -> str:
    """Return the original wording without Markdown heading markers."""
    if item["unrecognized"]:
        return ""
    return re.sub(r"^#{1,6}\s+", "", item["text"])


def cell_terms(item: dict) -> str:
    if item["unrecognized"]:
        return "—"
    if item["type"] in ("标题", "条款标题"):
        title = original_text(item).strip()
        return title if title else "—"
    if item["type"] == "表格行":
        first = item["text"].split(" | ")[0].strip()
        return first if first else "—"
    if SECTION_RE.match(item["text"]):
        return item["text"].split()[0]
    ctrl = item["text"].count(CONTROL_CHAR)
    if ctrl:
        return f"含 {ctrl} 处不可识别字符 U+0002（见校验要点）"
    return "—"


def cell_context(item: dict) -> str:
    parts = [f"章节：{item['section']}"]
    if item["caption"]:
        parts.append(f"所属表：{item['caption']}")
    if item["unrecognized"]:
        parts.append(f"不可识别原因：{item['unrecognized']}")
    return "；".join(parts)


def cell_check(item: dict) -> str:
    if item["unrecognized"]:
        return "对照原 PDF 人工补全，不得依据上下文猜测；补全后移除不可识别标记"
    checks = []
    if item["type"] in ("标题", "条款标题"):
        checks.append("章节编号、破折号与标点保持原样")
    if item["type"] == "表格行":
        checks.append("食品分类号、数值、单位、脚注上标保持原样")
        checks.append("同类表格行采用相同句式")
    if CONTROL_CHAR in item["text"]:
        checks.append(
            f"含 {item['text'].count(CONTROL_CHAR)} 处 U+0002 字符（原 PDF 换行/分栏残留），须对照原 PDF 核定断词"
        )
    if re.search(r"GB[/ ]?T?\s?\d|GB\s?\d", item["text"]):
        checks.append("标准编号与年份不得翻译、不得改写")
    if re.search(r"\d\s*(mg|g|μg|kg|mL|L|%)", item["text"]):
        checks.append("数值与单位保持原样，单位不得换算")
    if re.search(r"应|不应|宜|可|不得", item["text"]):
        checks.append("能愿动词译法与一致性表一致（应/不应/宜/可/不得）")
    checks.append("术语译法与 terminology.md 一致")
    return "；".join(dict.fromkeys(checks))


def write_translation(result: dict) -> None:
    doc = result["doc"]
    items = result["items"]
    out = REF_DIR / f"{doc['src'].replace('.md', '.translation.md')}"
    ctrl_count = sum(i["text"].count(CONTROL_CHAR) for i in items)
    unrec = sum(1 for i in items if i["unrecognized"])
    buf = [
        f"# {doc['title']} — 翻译对照工作表",
        "",
        f"- **原文件**：`{doc['source_pdf']}`",
        f"- **提取文本**：`GB/extracted/{doc['src']}`（结构化文本：`{doc['src'].replace('.md', '.structured.md')}`）",
        f"- **标准信息**：{doc['date']}",
        f"- **适用范围**：{doc['scope']}",
        f"- **条目数**：{len(items)}；表格按行拆分编号；页码为 PDF 页序（非印刷页码）。",
        f"- **提取质量**：全文数字文本，无扫描页；不可识别块 {unrec} 处；U+0002 字符 {ctrl_count} 处（须对照原 PDF 核定）。",
        "",
        "## 填写与对照规则",
        "",
        "1. 仅填写「译文（待填）」列，**保持 ID 不变**，即可与 `GB/extracted/*.structured.md` 中同 ID 条目逐项对照。",
        "2. 表格行的「原文」以 ` \\| ` 分隔各单元格，顺序与原表一致；译文按同一顺序用 ` \\| ` 分隔。",
        "3. 「不可识别」条目需对照原 PDF 人工补全，补全前不得翻译或猜测。",
        "4. 术语、上下文、校验要点为预填提示，可补充；译法须与 `terminology.md` 保持一致。",
        "",
        "## 逐条对照",
        "",
        "| ID | PDF页 | 类型 | 原文 | 译文（待填） | 术语/专有名词 | 上下文说明 | 一致性校验要点 |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for item in items:
        original = (
            f"[不可识别] {item['unrecognized']}"
            if item["unrecognized"]
            else md_escape(original_text(item))
        )
        row = [
            item["id"],
            str(item["page"]),
            item["type"],
            original,
            "",
            md_escape(cell_terms(item)),
            md_escape(cell_context(item)),
            md_escape(cell_check(item)),
        ]
        buf.append("| " + " | ".join(row) + " |")
    out.write_text("\n".join(buf) + "\n", encoding="utf-8")


def collect_definitions(results: list[dict]) -> dict[str, list[str]]:
    defs: dict[str, list[str]] = defaultdict(list)
    def_re = re.compile(r"^(\d+(?:\.\d+)+)\s+(.+)$")
    clause_in_text = re.compile(r"\s+\d+\.\d+\s+")
    for result in results:
        items = result["items"]
        for idx, item in enumerate(items):
            if item["type"] not in ("条款标题", "正文") or item["unrecognized"]:
                continue
            m = def_re.match(item["text"])
            if not m:
                continue
            term = m.group(2).strip()
            if not term or len(term) > 30 or "|" in term:
                continue
            definition = ""
            for j in range(idx + 1, min(idx + 4, len(items))):
                nxt = items[j]
                if not nxt["text"] or nxt["type"] not in ("正文", "表格行") or nxt["unrecognized"]:
                    continue
                if def_re.match(nxt["text"]):
                    continue
                definition = nxt["text"].replace("\n", " ")
                # Drop a following clause number that the PDF extraction glued on
                definition = clause_in_text.split(definition, maxsplit=1)[0].strip()
                definition = re.split(r"(?<=。)\d+\.\d+\s", definition)[0].strip()
                break
            if definition:
                defs[result["doc"]["prefix"]].append(
                    f"| {m.group(1)} {md_escape(term)} | {md_escape(definition)} |  | {item['id']} |"
                )
    return defs


CORE_TERMS = [
    ("食品安全国家标准", "national food safety standard", "五份标准通用；名称整体译法固定"),
    ("中华人民共和国国家标准", "national standard of the People's Republic of China", "封面统一译法"),
    ("范围", "scope", "章节标题"),
    ("术语和定义", "terms and definitions", "章节标题"),
    ("前言", "foreword", "固定译法"),
    ("目次", "contents", "固定译法"),
    ("附录", "annex", "附录编号与字母保持原样，如附录 A"),
    ("表", "table", "表号保持原样，如表 A.1"),
    ("最大使用量", "maximum level of use", "GB 2760 / GB 14880 核心量值术语"),
    ("残留量", "residue limit", "与最大使用量并列时保持区分"),
    ("按生产需要适量使用", "as needed in accordance with good manufacturing practice", "GB 2760 固定表述，不得逐字直译"),
    ("食品分类号", "food category number", "分类号原样保留"),
    ("营养强化剂", "food nutrition enhancer", "GB 14880 核心术语"),
    ("食品添加剂", "food additive", "GB 2760 核心术语"),
    ("食品用香料", "food flavouring", "附录 B 核心术语"),
    ("食品工业用加工助剂", "processing aid for food industry", "附录 C 核心术语"),
    ("预包装食品", "prepackaged food", "GB 7718 / GB 28050 核心术语"),
    ("营养标签", "nutrition label", "GB 28050 核心术语"),
    ("保健食品", "health food", "GB 16740 标准名称，全文统一"),
    ("应", "shall", "强制性要求"),
    ("不应", "shall not", "禁止性要求"),
    ("宜", "should", "推荐性要求"),
    ("可", "may", "允许性表述"),
    ("不得", "shall not / must not", "禁止性表述，按上下文选定后全文一致"),
    ("国家卫生健康委员会", "National Health Commission", "发布机构；历史名称按原文区分"),
    ("国家卫生和计划生育委员会", "National Health and Family Planning Commission", "历史发布机构，保持原文历史称谓"),
    ("国家市场监督管理总局", "State Administration for Market Regulation", "发布机构"),
    ("中华人民共和国卫生部", "Ministry of Health of the People's Republic of China", "历史发布机构"),
]


def write_terminology(results: list[dict]) -> None:
    defs = collect_definitions(results)
    buf = [
        "# GB 标准翻译术语与专有名词表",
        "",
        "本表用于五份 GB 标准的交叉一致性校验。**建议译法**为初始建议，须由译者确认后锁定；锁定后不得在同一批译文中改动。",
        "",
        "## 一、跨标准核心术语（建议译法）",
        "",
        "| 中文原文 | 建议译法（待确认） | 使用说明 | 确认状态 |",
        "| --- | --- | --- | --- |",
    ]
    for zh, en, note in CORE_TERMS:
        buf.append(f"| {zh} | {en} | {note} | 待确认 |")
    buf.extend(
        [
            "",
            "## 二、各标准「术语和定义」条目（自动提取，待补译文）",
            "",
            "> 译文列留空填写；条目 ID 可回查对应翻译工作表。",
            "",
        ]
    )
    for result in results:
        doc = result["doc"]
        rows = defs.get(doc["prefix"], [])
        buf.extend(
            [
                f"### {doc['title']}（{doc['prefix']}）",
                "",
            ]
        )
        if rows:
            buf.extend(
                [
                    "| 定义条目（原文） | 定义正文（原文） | 译文（待填） | 条目 ID |",
                    "| --- | --- | --- | --- |",
                ]
            )
            for row in rows:
                buf.append(row)
        else:
            buf.append("_未识别到编号式定义条目；请查阅该标准翻译工作表「术语和定义」章节。_")
        buf.append("")

    buf.extend(
        [
            "## 三、专有名词处理规则",
            "",
            "1. 标准编号（GB 2760—2024、GB/T 5009.11 等）原样保留，不翻译。",
            "2. 机构名称按原文所处年代译出，1997 年前的「卫生部」与现行「国家卫生健康委员会」不得混用。",
            "3. 化学物质的英文别名若原文已给出（如 D-isoascorbic acid），优先沿用原文拼写，仅统一空格与大小写。",
            "4. 食品分类号、INS 号、CAS 号等编号一律原样保留。",
            "5. 新增术语须同步登记到本表并标注适用标准，避免跨文件冲突。",
            "",
        ]
    )
    (REF_DIR / "terminology.md").write_text("\n".join(buf), encoding="utf-8")


def write_report(results: list[dict]) -> None:
    buf = [
        "# GB 标准文本提取报告",
        "",
        "## 提取方法",
        "",
        "- 工具：workbuddy-pdf（`md-plain` 版面归组文本提取）",
        "- 输入：`GB/` 目录下 5 份 PDF，按原文件名与 PDF 页序处理",
        "- 原始输出：`GB/extracted/GB_*.md`",
        "- 结构化输出：`GB/extracted/GB_*.structured.md`（逐块分配稳定 ID，保留段落内换行）",
        "- 本次环境不支持 PDF 页面渲染（`-f png` 返回“cannot read the input PDF”），因此未对图形区域做逐页视觉复核。",
        "",
        "## 各文件提取统计",
        "",
        "| 原文件名 | 原始提取文件 | PDF 页数 | 文本条目数 | 表格行条目 | 不可识别块 | U+0002 字符 | 页眉/页脚块（已跳过） |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    total_items = 0
    total_unrec = 0
    total_ctrl = 0
    for result in results:
        doc = result["doc"]
        items = result["items"]
        unrec = sum(1 for i in items if i["unrecognized"])
        ctrl = sum(i["text"].count(CONTROL_CHAR) for i in items)
        tables = sum(1 for i in items if i["type"] == "表格行")
        total_items += len(items)
        total_unrec += unrec
        total_ctrl += ctrl
        buf.append(
            f"| {doc['source_pdf']} | {doc['src']} | {result['page']} | {len(items)} | {tables} | {unrec} | {ctrl} | {result['skipped_header_footer']} |"
        )
    buf.extend(
        [
            f"| **合计** | — | — | **{total_items}** | — | **{total_unrec}** | **{total_ctrl}** | — |",
            "",
            "## 无法识别部分：位置与原因",
            "",
            "### 1. 位图图像（image）",
            "",
            "| 文件 | PDF 页 | 结构化文本位置 | 原因 |",
            "| --- | --- | --- | --- |",
        ]
    )
    for result in results:
        for item in result["items"]:
            if item["type"] == "不可识别-位图":
                buf.append(
                    f"| {result['doc']['source_pdf']} | {item['page']} | {item['id']}（源行 {item['line']}） | 位图对象无文本层，提取工具未输出图像内文字；可能为徽标、印章或签名 |"
                )
    buf.extend(
        [
            "",
            "### 2. 矢量图形（figure）",
            "",
            "| 文件 | PDF 页 | 数量 | 原因 |",
            "| --- | --- | --- | --- |",
        ]
    )
    for result in results:
        by_page: dict[int, int] = defaultdict(int)
        for item in result["items"]:
            if item["type"] == "不可识别-矢量图":
                by_page[item["page"]] += 1
        for page, count in sorted(by_page.items()):
            buf.append(
                f"| {result['doc']['source_pdf']} | {page} | {count} | 矢量形状对象未包含在文本层；依上下文多为表格边框/装饰线，亦可能含图形化文字，需人工核对原页 |"
            )
    buf.extend(
        [
            "",
            "### 3. 文本内的不可识别字符 U+0002",
            "",
            "| 文件 | PDF 页 | 涉及条目 ID（前 20 个） | 出现次数 | 原因 |",
            "| --- | --- | --- | --- | --- |",
        ]
    )
    for result in results:
        by_page: dict[int, list[str]] = defaultdict(list)
        counts: dict[int, int] = defaultdict(int)
        for item in result["items"]:
            c = item["text"].count(CONTROL_CHAR)
            if c:
                by_page[item["page"]].append(item["id"])
                counts[item["page"]] += c
        for page, ids in sorted(by_page.items()):
            buf.append(
                f"| {result['doc']['source_pdf']} | {page} | {', '.join(ids[:20])}{' …' if len(ids) > 20 else ''} | {counts[page]} | 原 PDF 分栏/换行控制符残留，位于化学名称英文长句换行处，导致断词不确定 |"
            )
    buf.extend(
        [
            "",
            "## 质量说明与人工复核建议",
            "",
            "1. 五份 PDF 均识别为数字文本（scanned pages = 0），提取工具未报告警告；不存在整页 OCR 失败。",
            "2. 页眉、页脚为重复的标准编号与页码，已跳过，不计入翻译条目；如译文需保留页眉页脚，请按原 PDF 另行补入。",
            "3. 部分正文存在章节号与前一段粘连（如「…有关规定。3.2 感官要求」），结构化文本保留原顺序与文字，不擅自拆改；翻译时按条目 ID 对照处理。",
            "4. GB 2760—2024 的附录表格规模较大，表格按行拆分编号；合并单元格的原表结构需回查原 PDF 或原始 md 文件。",
            "5. 所有「不可识别」条目均已在结构化文本与翻译工作表中以相同 ID 标注，补全后应保留标注痕迹以便审计。",
            "",
        ]
    )
    (SRC_DIR / "EXTRACTION_REPORT.md").write_text("\n".join(buf), encoding="utf-8")


def main() -> int:
    if not SRC_DIR.is_dir():
        print(f"Missing source directory: {SRC_DIR}", file=sys.stderr)
        return 1
    REF_DIR.mkdir(parents=True, exist_ok=True)
    results = []
    for doc in DOCS:
        if not (SRC_DIR / doc["src"]).exists():
            print(f"Missing extraction: {doc['src']}", file=sys.stderr)
            return 1
        result = parse_document(doc)
        write_structured(result)
        write_translation(result)
        results.append(result)
        print(
            f"{doc['prefix']}: {len(result['items'])} items, "
            f"{result['page']} pages -> structured + translation worksheet"
        )
    write_terminology(results)
    write_report(results)
    print(f"Wrote {REF_DIR / 'terminology.md'}")
    print(f"Wrote {SRC_DIR / 'EXTRACTION_REPORT.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
