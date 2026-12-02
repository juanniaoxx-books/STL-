#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把扫描页 OCR 结果重排为 Markdown 章节。

用法：
    python3 scripts/reflow_book.py --chapter 1
    python3 scripts/reflow_book.py --all
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, "/tmp/pdflibs")

from PIL import Image
import numpy as np
import yaml

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "work"
OCR = WORK / "ocr"
PAGES = WORK / "pages"
IMAGES = ROOT / "images"
REPORT = WORK / "report"

FW = str.maketrans({
    "（": "(", "）": ")", "｛": "{", "｝": "}", "；": ";", "，": ",",
    "：": ":", "！": "!", "＝": "=", "＜": "<", "＞": ">", "＆": "&",
    "｜": "|", "＊": "*", "＋": "+", "－": "-", "／": "/", "＃": "#",
    "％": "%", "＾": "^", "～": "~", "．": ".", "“": '"', "”": '"',
    "‘": "'", "’": "'", "　": " ", "＿": "_", "—": "_",
})

CAP_RE = re.compile(r"^\s*(图|表)\s*(\d+)\s*[-－.．]\s*(\d+)\s*(.*)$")
SENT_END = "。！？…"
CODE_START = re.compile(r"^\s*(//|/\*|\*/|#include|#define|#if|#endif|template\s*<|typedef|class |struct |namespace |using |return|if\s*\(|else|for\s*\(|while\s*\(|switch|case |public:|private:|protected:|Il\s|11\s|I/\s|N\s|[{}｛｝])")
CJK = re.compile(r"[\u4e00-\u9fff]")
ASCII_ALNUM = re.compile(r"[A-Za-z0-9_]")


def norm(s: str) -> str:
    s = s.replace("\x00", "").replace("\r", "")
    s = re.sub(r"[\s\u3000]+", "", s)
    s = s.replace("＿", "_").replace("－", "-").replace("／", "/")
    return s.lower()


def cjk_ratio(s: str) -> float:
    if not s:
        return 0.0
    return sum(1 for ch in s if "\u4e00" <= ch <= "\u9fff") / len(s)


def ascii_ratio(s: str) -> float:
    if not s:
        return 0.0
    return sum(1 for c in s if ord(c) < 128) / len(s)


def load_rows(pno: int):
    path = OCR / ("p%03d.json" % pno)
    raw = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for r in raw:
        t = r["text"].replace("\x00", "").strip()
        t = t.replace("‹", "<").replace("›", ">").replace("«", "<").replace("»", ">")
        if not t:
            continue
        y, x, w, h = r["y"], r["x"], r["w"], r["h"]
        # 页眉、页脚、页码
        if y > 0.938 or y < 0.092:
            continue
        if y > 0.84 and x > 0.75 and re.fullmatch(r"[\dIVXivx]+", t):
            continue
        if cjk_ratio(t) > 0.35 and not re.search(r"[，。；：？！]", t) and re.search(r"[火大太女我赛有发]", t):
            continue
        rows.append({"y": y, "x": x, "w": w, "h": h, "text": t, "parts": [r]})
    rows.sort(key=lambda z: (-z["y"], z["x"]))

    # 合并同一基线上的碎片
    merged = []
    for r in rows:
        if merged:
            p = merged[-1]
            same = abs(r["y"] - p["y"]) < max(0.0045, 0.35 * max(r["h"], p["h"]))
            gap = r["x"] - (p["x"] + p["w"])
            if same and gap < 0.045:
                if gap > 0.0025:
                    p["text"] += " " + r["text"]
                else:
                    p["text"] += r["text"]
                p["w"] = max(p["w"], r["x"] + r["w"] - p["x"])
                p["h"] = max(p["h"], r["h"])
                p["parts"].append(r)
                continue
        merged.append(dict(r))
    for m in merged:
        parts = sorted(m["parts"], key=lambda z: z["x"])
        txt = ""
        for p in parts:
            if not txt:
                txt = p["text"]
            else:
                prev_right = max(q["x"] + q["w"] for q in parts if q is not p and q["x"] < p["x"]) if any(q["x"] < p["x"] for q in parts) else None
                gap = p["x"] - prev_right if prev_right is not None else 0.01
                txt += (" " if gap > 0.0025 else "") + p["text"]
        m["text"] = txt
        m["x"] = parts[0]["x"]
        m["w"] = max(q["x"] + q["w"] for q in parts) - m["x"]

    # 英文 OCR 对纯 ASCII 代码行更可靠：用它替换中文 OCR 的对应行
    en_path = WORK / "ocr_en" / ("p%03d.json" % pno)
    if en_path.exists():
        try:
            en_raw = json.loads(en_path.read_text(encoding="utf-8"))
        except Exception:
            en_raw = []
        en_rows = []
        for r in en_raw:
            t = r["text"].replace("\x00", "").strip()
            if t and 0.092 < r["y"] < 0.938:
                en_rows.append(r)
        for m in merged:
            best = None
            for r in en_rows:
                if abs(r["y"] - m["y"]) < 0.006 and abs(r["x"] - m["x"]) < 0.035:
                    best = r
                    break
            if best is None:
                continue
            et = best["text"].strip()
            if not et:
                continue
            if cjk_ratio(m["text"]) < 0.08 and ascii_ratio(et) > 0.45:
                if ascii_ratio(et) >= ascii_ratio(m["text"]) - 0.05:
                    m["text"] = et
    return merged


def rule_y(pno: int):
    """返回脚注分隔线的 normalized y（自下而上）；没有则 None。"""
    try:
        im = Image.open(PAGES / ("p%03d.png" % pno)).convert("L")
    except Exception:
        return None
    im = im.resize((900, 1200))
    a = np.asarray(im)
    H, W = a.shape
    for y in range(int(H * 0.78), H):
        row = a[y] < 210
        d = np.diff(np.concatenate(([0], row.astype(np.int8), [0])))
        starts = np.where(d == 1)[0]
        ends = np.where(d == -1)[0]
        if len(starts) and int((ends - starts).max()) > W * 0.085:
            return 1.0 - y / H
    return None


def crop_ink(pno: int, top: float, bottom: float, x0=0.10, x1=0.90):
    """top/bottom 为 normalized（自下而上）。返回裁剪后的 PIL 图或 None。"""
    if top - bottom < 0.035:
        return None
    im = Image.open(PAGES / ("p%03d.png" % pno)).convert("L")
    W, H = im.size
    box = (int(x0 * W), int((1 - top) * H), int(x1 * W), int((1 - bottom) * H))
    if box[2] <= box[0] or box[3] <= box[1]:
        return None
    crop = im.crop(box)
    small = crop.resize((min(1200, crop.width), max(1, int(crop.height * min(1, 1200 / crop.width)))))
    a = np.asarray(small)
    mask = a < 245
    if mask.mean() < 0.002:
        return None
    ys, xs = np.where(mask)
    pad = 10
    x0p = max(0, xs.min() - pad); x1p = min(small.width, xs.max() + pad)
    y0p = max(0, ys.min() - pad); y1p = min(small.height, ys.max() + pad)
    scale = crop.width / small.width
    box2 = (int(x0p * scale), int(y0p * scale), int(x1p * scale), int(y1p * scale))
    return crop.crop(box2)


def clean_code(s: str) -> str:
    s = s.translate(FW)
    s = s.replace("\u00a0", " ")
    s = re.sub(r"^(\s*)(?:1/|l/|11|I/)\s*", r"\1// ", s)
    s = re.sub(r"^(\s*)//\s*", r"\1// ", s)
    # 常见 OCR 混淆
    fixes = [
        (r"\bst1_", "stl_"), (r"\bst1\.", "stl."), (r"\bst1-", "stl_"),
        (r"\b1ist\b", "list"), (r"\b1ink\b", "link"), (r"\b1ong\b", "long"),
        (r"\b1en\b", "len"), (r"\bEree\b", "free"), (r"\ba11oc", "alloc"),
        (r"\bma11oc", "malloc"), (r"\bmal1oc", "malloc"), (r"\bca11\b", "call"),
        (r"\b1e\b", "le"), (r"\b1t\b", "lt"), (r"\b1b\b", "lb"),
        (r"FREEL,IST", "FREELIST"), (r"FREEL1ST", "FREELIST"),
        (r"\brstl_", "<stl_"), (r"rst1_", "<stl_"),
        (r"—MAX_BYTES", "_MAX_BYTES"), (r"—ALIGN", "_ALIGN"),
        (r"\bvo1atile\b", "volatile"), (r"\bwhi1e\b", "while"),
        (r"\bsta11oc\b", "stalloc"), (r"\bsize_t\b", "size_t"),
        (r"::", "::"), (r"：：", "::"),
    ]
    for pat, rep in fixes:
        s = re.sub(pat, rep, s)
    s = s.replace("：：", "::").replace("->", "->")
    s = re.sub(r"\s+([;,)\]}])", r"\1", s)
    s = re.sub(r"\(\s+", "(", s)
    s = re.sub(r"[ \t]{2,}", "  ", s.rstrip())
    return s.strip()


def join_prose(a: str, b: str) -> str:
    if not a:
        return b
    if not b:
        return a
    a = a.rstrip()
    b = b.lstrip()
    if not a:
        return b
    if not b:
        return a
    ca, cb = a[-1], b[0]
    if ca in "，。；：、！？）》”’…":
        sep = ""
    elif cb in "，。；：、！？）》”’…":
        sep = ""
    elif ca == "-" and cb.isalpha():
        a = a[:-1]
        sep = ""
    elif CJK.match(ca) and CJK.match(cb):
        sep = ""
    elif (ASCII_ALNUM.match(ca) and CJK.match(cb)) or (CJK.match(ca) and ASCII_ALNUM.match(cb)):
        sep = " "
    elif ASCII_ALNUM.match(ca) and ASCII_ALNUM.match(cb):
        sep = " "
    else:
        sep = ""
    out = a + sep + b
    return re.sub(r"[ \t]{2,}", " ", out)


LIST_RE = re.compile(r"^\s*(?:\d+[.、]|[•·●])\s*")


def clean_prose(s: str) -> str:
    s = s.replace("\x00", "").replace("\r", "")
    s = s.replace("•", "")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\s+([，。；：、！？）》”’])", r"\1", s)
    s = re.sub(r"([（《“‘])\s+", r"\1", s)
    s = s.strip()
    # 中文之间的多余空格
    s = re.sub(r"(?<=[\u4e00-\u9fff])\s+(?=[\u4e00-\u9fff])", "", s)
    # 中英文之间补空格
    s = re.sub(r"(?<=[\u4e00-\u9fff])(?=[A-Za-z])", " ", s)
    s = re.sub(r"(?<=[A-Za-z])(?=[\u4e00-\u9fff])", " ", s)
    s = re.sub(r"\s{2,}", " ", s)
    fixes = {
        "选代器": "迭代器", "输人": "输入", "进人": "进入", "加人": "加入",
        "纳人": "纳入", "导人": "导入", "嵌人": "嵌入", "列人": "列入",
        "賦值": "赋值", "販卖": "贩卖", "認": "认", "奧": "奥", "刧": "却",
        "RaugeWave": "Rogue Wave", "RougeWave": "Rogue Wave", "Rouge Wave": "Rogue Wave",
        "Aiexander": "Alexander", "Staliman": "Stallman", "Prograrming": "Programming",
        "Joural": "Journal", "Stepanou": "Stepanov", "apen source": "open source",
        "ExperimentaVEnhanced": "Experimental Enhanced", "CIC++": "C/C++",
        "templatecclass": "template <class", "lterator": "Iterator",
        "1ist": "list", "SGi": "SGI", "ATL tree": "AVL tree",
        "C++Standard": "C++ Standard", "dequesint>": "deque<int>",
        "hashL_x": "hash_*", "RF-tree": "RB-tree", "C++Builder": "C++Builder",
    }
    for a, b in fixes.items():
        s = s.replace(a, b)
    s = s.replace("：：", "::")
    s = re.sub(r"STL\.(?=[的版实所])", "STL ", s)
    s = re.sub(r"STL\.(?=[在是哪这那])", "STL。", s)
    s = re.sub(r"STL\.(?=[\u4e00-\u9fff])", "STL ", s)
    return s


def heading_level(lv: int) -> int:
    return {3: 2, 4: 3, 5: 4}.get(lv, 2)


def clean_title(t: str) -> str:
    t = t.replace("＿", "_").replace("－", "-").replace("／", "/")
    t = re.sub(r"\s+", " ", t).strip()
    t = t.replace("find_it", "find_if").replace("bindlst", "bind1st")
    t = t.replace("make heap", "make_heap")
    t = t.replace("Rouge Wave", "Rogue Wave")
    return t


def is_figure_caption(r) -> bool:
    m = CAP_RE.match(r["text"])
    if not m:
        return False
    if m.group(1) == "图":
        if re.search(r"(显示了|所示|如下图|见图|参见图|对这些)", r["text"][:40]):
            return False
        if re.match(r"^图\s*\d+\s*[-－.．]\s*\d+\s*(是|为|鸟瞰|显示|说明|表示|给出|列出|描绘|展示|参见|见|对|将|所)", r["text"]):
            return False
    return True


def match_score(a: str, b: str) -> float:
    from difflib import SequenceMatcher
    a, b = norm(a), norm(b)
    if not a or not b:
        return 0.0
    if a in b or b in a:
        return 0.92
    return SequenceMatcher(None, a, b).ratio()

def table_score(r):
    parts = r["parts"]
    if len(parts) < 2:
        return False
    xs = sorted((p["x"], p["x"] + p["w"]) for p in parts)
    gaps = [xs[i + 1][0] - xs[i][1] for i in range(len(xs) - 1)]
    return bool(gaps) and max(gaps) > 0.055


def is_code_row(r, body_x=0.19):
    t = r["text"]
    if CODE_START.match(t) or re.match(r"^\s*/\*", t):
        return True
    if re.match(r"^\s*\*", t) and ascii_ratio(t) > 0.5:
        return True
    if (r["h"] < 0.0190 and r["x"] > body_x + 0.012 and ascii_ratio(t) > 0.50
            and not re.search(r"[。，！？；]", t) and len(t) < 100):
        return True
    if re.search(r"(::|->|#include|template\s*<|std::|return\s*\()", t) and ascii_ratio(t) > 0.45:
        return True
    return False




def code_region_ids(rows, body_x, specials, heading_rows):
    """按版面把成片的代码行聚成区域，避免把函数体切成碎片。"""
    def is_special(r):
        return any(b - 0.002 < r["y"] < t + 0.002 for t, b, _, _ in specials)

    anchors = []
    for r in rows:
        if is_special(r) or id(r) in heading_rows:
            continue
        t = r["text"]
        if re.match(r"^\s*(//|/\*|#include|#define|#if|#endif|\*|Il\s|11\s|I/\s|N\s)", t) and ascii_ratio(t) > 0.35:
            anchors.append(r)
        elif r["h"] < 0.0192 and r["x"] > body_x + 0.006 and ascii_ratio(t) > 0.50:
            anchors.append(r)
    clusters = []
    for r in anchors:
        if clusters and clusters[-1][-1]["y"] - r["y"] < 0.075:
            clusters[-1].append(r)
        else:
            clusters.append([r])
    ids = set()
    for cl in clusters:
        if len(cl) < 2:
            continue
        top = cl[0]["y"] + cl[0]["h"] + 0.002
        bottom = cl[-1]["y"] - 0.002
        if top - bottom < 0.015:
            continue
        region = [r for r in rows if bottom <= r["y"] <= top and not is_special(r) and id(r) not in heading_rows]
        prose = [r for r in region if r["h"] >= 0.019 and cjk_ratio(r["text"]) > 0.30
                 and not r["text"].startswith(("//", "/*", "*"))]
        if len(prose) > 2:
            continue
        for r in region:
            ids.add(id(r))
    return ids


def process_page(pno, ch, toc_entries, fig_counters):
    rows = load_rows(pno)
    log = {"page": pno, "skipped": [], "headings": [], "figures": [], "tables": [], "footnotes": 0}
    if not rows:
        return [], log, []

    xs = sorted(r["x"] for r in rows if r["w"] > 0.45 and r["h"] >= 0.017)
    body_x = xs[len(xs) // 2] if xs else 0.19

    if pno == ch["start"]:
        dropped = [r for r in rows if r["y"] >= 0.715]
        log["skipped"] += ["[章首标题区] " + r["text"] for r in dropped]
        rows = [r for r in rows if r["y"] < 0.715]

    ry = rule_y(pno)
    foot = []
    if ry is not None:
        foot = [r for r in rows if r["y"] < ry - 0.001]
        rows = [r for r in rows if r["y"] >= ry - 0.001]
        log["footnotes"] = len(foot)
    else:
        # 扫描件有时缺分隔线：用「底部的数字编号 + 上方大间距」兜底
        cand = [r for r in rows if r["y"] < 0.24 and r["x"] < body_x + 0.02
                and re.match(r"^\d{1,2}\s+\S", r["text"])]
        if cand:
            y0 = max(cand, key=lambda r: r["y"])["y"]
            above = [r for r in rows if r["y"] > y0 + 0.02]
            if above:
                gap = min(r["y"] for r in above) - y0
                if gap > 0.025:
                    foot = [r for r in rows if r["y"] < y0 + 0.02]
                    rows = [r for r in rows if r["y"] >= y0 + 0.02]
                    log["footnotes"] = len(foot)

    specials = []
    skip_ids = set()

    # ---- 图 ----
    caps = [r for r in rows if is_figure_caption(r)]
    for cap in caps:
        m = CAP_RE.match(cap["text"])
        if not m or m.group(1) != "图":
            continue
        # 题注正上方若是正文行，说明这是正文中的「图 X-Y……」引用
        if any(cap["y"] < r["y"] < cap["y"] + 0.05 and r["w"] > 0.40 and r["h"] >= 0.017 for r in rows):
            log["skipped"].append("[正文引用] " + cap["text"])
            continue
        fig_ch = int(m.group(2)); fig_no = int(m.group(3))
        bottom = cap["y"] + cap["h"] + 0.004
        top = None
        prev_caps = [c for c in caps if c is not cap and c["y"] > cap["y"] and c["y"] - cap["y"] < 0.40]
        if prev_caps:
            pc = min(prev_caps, key=lambda c: c["y"] - cap["y"])
            top = pc["y"] - 0.012
        else:
            texts = [r for r in rows if r["y"] > bottom + 0.01 and r["y"] < 0.93
                     and len(r["text"]) >= 10 and not CAP_RE.match(r["text"])
                     and (r["text"][-1] in "。！？" or (r["h"] > 0.020 and r["x"] < body_x + 0.03))]
            if texts:
                # 取「紧贴图上方」的那一行正文（y 最小），避免把上方标题/段落一起裁进来
                tr = min(texts, key=lambda r: r["y"])
                top = tr["y"] - 0.006
            else:
                top = 0.925
        if top - bottom < 0.04:
            log["skipped"].append("[图题无空间] " + cap["text"])
            continue
        # 题注可能跨行，吸收紧邻的续行
        cap_text = clean_prose(cap["text"])
        below = sorted([r for r in rows if r["y"] < cap["y"] and not CAP_RE.match(r["text"])
                        and r["x"] > 0.14], key=lambda z: -z["y"])
        last_y = cap["y"]
        for r in below:
            gap = last_y - (r["y"] + r["h"])
            if gap > 0.016:
                if last_y - r["y"] > 0.05:
                    break
                continue
            cap_text = join_prose(cap_text, clean_prose(r["text"]))
            skip_ids.add(id(r))
            last_y = r["y"]
        img = crop_ink(pno, top, bottom)
        if img is None:
            log["skipped"].append("[图裁剪失败] " + cap["text"])
            continue
        key = ("fig", fig_ch, fig_no)
        idx = fig_counters.setdefault(key, 0) + 1
        fig_counters[key] = idx
        name = "fig-%d-%d%s.png" % (fig_ch, fig_no, "" if idx == 1 else "-%d" % idx)
        outdir = IMAGES / ("ch%02d" % ch["num"])
        outdir.mkdir(parents=True, exist_ok=True)
        img.save(outdir / name)
        specials.append((top, bottom, ("fig", "images/ch%02d/%s" % (ch["num"], name), cap_text), "fig"))
        skip_ids.add(id(cap))
        log["figures"].append({"name": name, "caption": cap_text, "rect": [round(bottom, 3), round(top, 3)]})

    def in_special(y):
        return any(b - 0.002 < y < t + 0.002 for t, b, _, _ in specials)

    # ---- 表 ----
    big_fig = any(t - b > 0.55 for t, b, _, k in specials if k == "fig")
    cand = [] if big_fig else [r for r in rows if table_score(r) and not in_special(r["y"])]
    clusters = []
    for r in cand:
        if clusters and clusters[-1][-1]["y"] - r["y"] < 0.135:
            clusters[-1].append(r)
        else:
            clusters.append([r])
    for cl in clusters:
        if len(cl) < 8 or cl[0]["y"] - cl[-1]["y"] < 0.12:
            continue
        top = cl[0]["y"] + cl[0]["h"] + 0.006
        bottom = cl[-1]["y"] - 0.008
        # 紧邻的「表 x-y」题注
        above = [r for r in rows if r["y"] > top and r["y"] - top < 0.06]
        title_row = None
        for r in above:
            m = CAP_RE.match(r["text"])
            if m and m.group(1) == "表":
                title_row = r
                top = r["y"] + r["h"] + 0.006
                break
        if title_row is not None:
            m = CAP_RE.match(title_row["text"])
            tch, tno = int(m.group(2)), int(m.group(3))
            cap_text = clean_prose(title_row["text"])
            key = ("tab", tch, tno)
            base = "tab-%d-%d" % (tch, tno)
        else:
            cap_text = "原书图表（第 %d 页）" % (pno - 33)
            key = ("tab", pno)
            base = "tab-p%03d" % pno
        # 无编号表：把紧邻上文作为裁剪上界，避免把截图标题栏留在正文
        if title_row is None:
            above_prose = [r for r in rows if r["y"] > top and r["y"] - top < 0.10
                           and r["w"] > 0.20 and not table_score(r)]
            if above_prose:
                pr = min(above_prose, key=lambda r: r["y"] - top)
                top = max(top, pr["y"] - 0.006)
        img = crop_ink(pno, top, bottom, x0=0.10, x1=0.90)
        if img is None:
            continue
        idx = fig_counters.setdefault(key, 0) + 1
        fig_counters[key] = idx
        name = base + ("" if idx == 1 else "-%d" % idx) + ".png"
        outdir = IMAGES / ("ch%02d" % ch["num"])
        outdir.mkdir(parents=True, exist_ok=True)
        img.save(outdir / name)
        specials.append((top, bottom, ("table", "images/ch%02d/%s" % (ch["num"], name), cap_text), "tab"))
        log["tables"].append({"name": name, "caption": cap_text, "rect": [round(bottom, 3), round(top, 3)]})

    # ---- TOC 标题匹配 ----
    heading_rows = {}
    used_titles = set()
    for ent in toc_entries:
        if ent["level"] < 3:
            continue
        title = clean_title(ent["title"])
        best = None
        for r in rows:
            if id(r) in heading_rows or id(r) in skip_ids or in_special(r["y"]):
                continue
            sc = match_score(r["text"], title)
            if sc > 0.58 and (best is None or sc > best[0]):
                best = (sc, r)
        if best:
            heading_rows[id(best[1])] = (heading_level(ent["level"]), title, best[0])
            used_titles.add(title)
            log["headings"].append({"title": title, "score": round(best[0], 2), "y": round(best[1]["y"], 3)})
        else:
            log["headings"].append({"title": title, "score": 0, "missing": True})

    code_ids = code_region_ids(rows, body_x, specials, heading_rows)

    blocks = []
    for ent in toc_entries:
        if ent["level"] < 3:
            continue
        title = clean_title(ent["title"])
        if title not in used_titles:
            blocks.append(("h", heading_level(ent["level"]), title))

    i = 0
    para = []
    code = []
    emitted = set()
    in_comment = False

    def flush_para():
        nonlocal para
        if para:
            text = ""
            for rr in para:
                text = join_prose(text, rr["text"]) if text else rr["text"]
            text = clean_prose(text)
            if text:
                cont = para[0]["x"] <= body_x + 0.022
                blocks.append(("p", text, cont))
            para = []

    def flush_code():
        nonlocal code
        if code:
            blocks.append(("code", code[:]))
            code = []

    def special_for(y):
        for si, (t, b, blk, k) in enumerate(specials):
            if b - 0.001 < y < t + 0.001:
                return si, blk
        return None, None

    while i < len(rows):
        r = rows[i]
        if id(r) in skip_ids:
            i += 1
            continue
        si, blk = special_for(r["y"])
        if si is not None:
            flush_para(); flush_code()
            if si not in emitted:
                blocks.append(blk)
                emitted.add(si)
            i += 1
            continue

        if id(r) in heading_rows:
            flush_para(); flush_code()
            lv, title, _ = heading_rows[id(r)]
            blocks.append(("h", lv, title))
            i += 1
            continue

        # 成片代码区域：整段收集，不再逐行判断
        if id(r) in code_ids:
            flush_para()
            j = i
            while j < len(rows) and id(rows[j]) in code_ids:
                code.append(rows[j])
                j += 1
            flush_code()
            i = j
            continue

        # 小字号接口/定义行：单独成段，避免整页合成一段
        if r["h"] < 0.0158 and r["x"] < body_x + 0.06 and ascii_ratio(r["text"]) > 0.25:
            flush_para()
            blocks.append(("p", clean_prose(r["text"]), r["x"] <= body_x + 0.022))
            i += 1
            continue

        # 列表项：单独成段
        if LIST_RE.match(r["text"]):
            flush_para(); flush_code()
            item = [r["text"]]
            i += 1
            while i < len(rows):
                q = rows[i]
                if id(q) in heading_rows or id(q) in skip_ids or special_for(q["y"])[0] is not None:
                    break
                if LIST_RE.match(q["text"]):
                    break
                gap = rows[i - 1]["y"] - (q["y"] + q["h"])
                if gap > 0.012 or is_code_row(q, body_x):
                    break
                item.append(q["text"])
                i += 1
            text = ""
            for t in item:
                text = join_prose(text, t) if text else t
            blocks.append(("p", clean_prose(text), False))
            continue

        # 块注释：从 /* 一直吃到 */
        if "/*" in r["text"] and "*/" not in r["text"]:
            flush_para()
            in_comment = True
        if in_comment or is_code_row(r, body_x):
            flush_para()
            code.append(r)
            i += 1
            if "*/" in r["text"]:
                in_comment = False
                flush_code()
                continue
            while i < len(rows) and id(rows[i]) not in heading_rows:
                q = rows[i]
                if special_for(q["y"])[0] is not None:
                    break
                gap = code[-1]["y"] - (q["y"] + q["h"])
                if gap > 0.021:
                    break
                if in_comment or is_code_row(q, body_x) or (q["x"] > body_x + 0.015 and ascii_ratio(q["text"]) > 0.10):
                    code.append(q)
                    i += 1
                    if "*/" in q["text"]:
                        in_comment = False
                        break
                else:
                    break
            if len(code) == 1 and not CODE_START.match(code[0]["text"]) and not re.search(r"[;{}]", code[0]["text"]):
                para.append(code[0])
                code = []
            else:
                flush_code()
            continue

        flush_code()
        if is_figure_caption(r):
            flush_para()
            blocks.append(("caption", clean_prose(r["text"])))
            i += 1
            continue

        if para:
            prev = rows[i - 1] if i > 0 else None
            gap = (prev["y"] - (r["y"] + r["h"])) if prev else 0
            indented = r["x"] > body_x + 0.028
            if gap > 0.0145 or indented:
                flush_para()
        para.append(r)
        i += 1
    flush_para(); flush_code()

    # 脚注按编号合并续行
    entries = []
    for f in sorted(foot, key=lambda z: -z["y"]):
        t = clean_prose(f["text"])
        if re.match(r"^\d+\s", t) or not entries:
            entries.append(t)
        else:
            entries[-1] = join_prose(entries[-1], t)
    return blocks, log, entries

def format_code(lines):
    if not lines:
        return []
    base = min(r["x"] for r in lines)
    widths = []
    for r in lines:
        t = r["text"]
        n = len(t)
        if n >= 8 and ascii_ratio(t) > 0.6:
            widths.append(r["w"] / n)
    char_w = sorted(widths)[len(widths) // 2] if widths else 0.0085
    out = []
    for r in lines:
        t = clean_code(r["text"])
        cols = int(round((r["x"] - base) / char_w)) if char_w > 0 else 0
        cols = max(0, min(40, cols))
        out.append(" " * cols + t)
    return out


def merge_blocks(all_blocks):
    merged = []
    for b in all_blocks:
        # 只有「页首未缩进」的段落才视为上一页段落的续行
        if b[0] == "p" and merged and merged[-1][0] == "p":
            cont = b[2] if len(b) > 2 else False
            prev = merged[-1][1]
            if cont and not prev.endswith(tuple("。！？…”’：")):
                merged[-1] = ("p", join_prose(prev, b[1]), False)
                continue
        if b[0] == "code" and merged and merged[-1][0] == "code":
            merged[-1][1].extend(b[1])
            continue
        merged.append(b)
    return merged


def render_chapter(ch, blocks, notes=None):
    lines = []
    lines.append("# 第%d章 %s" % (ch["num"], ch["title"]))
    lines.append("")
    lines.append("> 原书章节：第 %d 章 %s（2002 年 6 月第 1 版）  " % (ch["num"], ch["en"]))
    lines.append("> 术语约定：首次出现以「中文（English）」标注；代码保留 SGI STL 原貌，现代 C++ 差异见提示块。")
    lines.append("")
    abstract = ROOT / "work" / ("ch%d_abstract.md" % ch["num"])
    lines.append('!!! abstract "本章导读"')
    if abstract.exists():
        for ln in abstract.read_text(encoding="utf-8").strip().splitlines():
            lines.append("    " + ln if ln.strip() else "")
    else:
        lines.append("    本章导读待补。")
    lines.append("")

    footnotes = []
    for b in blocks:
        kind = b[0]
        if kind == "h":
            lines.append("")
            lines.append("#" * b[1] + " " + b[2])
            lines.append("")
        elif kind == "p":
            lines.append(b[1])
            lines.append("")
        elif kind == "caption":
            lines.append("*" + b[1] + "*")
            lines.append("")
        elif kind == "code":
            code = format_code(b[1])
            if not code:
                continue
            fence = chr(96) * 3
            lines.append(fence + "cpp")
            lines.extend(code)
            lines.append(fence)
            lines.append("")
        elif kind == "fig":
            alt = b[2].replace("]", "）")
            lines.append("![%s](%s)" % (alt, b[1]))
            lines.append("")
            lines.append("*%s*" % b[2])
            lines.append("")
        elif kind == "table":
            lines.append("![%s](%s)" % (b[2].replace("]", "）"), b[1]))
            lines.append("")
            lines.append("*%s*" % b[2])
            lines.append("")
        elif kind == "footnote":
            footnotes.append((b[1], b[2]))

    all_notes = list(notes or []) + footnotes
    if all_notes:
        lines.append("## 原书脚注")
        lines.append("")
        for pno, text in all_notes:
            lines.append("- 第 %d 页：%s" % (pno - 33, text))
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def load_book():
    cfg = yaml.safe_load((ROOT / "book.yml").read_text(encoding="utf-8"))
    chapters = []
    for c in cfg["chapters"]:
        chapters.append({"num": c["num"], "title": c["zh"], "en": c["en"]})
    return chapters


def chapter_ranges(toc):
    starts = {}
    order = []
    for e in toc:
        if e["level"] == 2:
            m = re.match(r"^第\s*(\d+)\s*章", e["title"])
            if m:
                n = int(m.group(1))
                starts[n] = e["page"]
                order.append(n)
    out = []
    for idx, n in enumerate(order):
        nxt = starts[order[idx + 1]] if idx + 1 < len(order) else 494
        out.append((n, starts[n], nxt - 1))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapter", type=int)
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()

    toc = json.loads((WORK / "toc.json").read_text(encoding="utf-8"))
    ranges = {n: (s, e) for n, s, e in chapter_ranges(toc)}
    chapters = {c["num"]: c for c in load_book()}
    toc_by_page = {}
    for e in toc:
        toc_by_page.setdefault(e["page"], []).append(e)

    REPORT.mkdir(parents=True, exist_ok=True)
    targets = [args.chapter] if args.chapter else (sorted(ranges) if args.all else [])
    for num in targets:
        if num not in chapters:
            continue
        ch = dict(chapters[num])
        start, end = ranges[num]
        ch["start"] = start
        ch["end"] = end
        all_blocks = []
        all_notes = []
        logs = []
        fig_counters = {}
        for pno in range(start, end + 1):
            entries = toc_by_page.get(pno, [])
            blk, log, notes = process_page(pno, ch, entries, fig_counters)
            all_blocks.extend(blk)
            all_notes.extend((pno, t) for t in notes)
            logs.append(log)
        blocks = merge_blocks(all_blocks)
        md = render_chapter(ch, blocks, all_notes)
        (ROOT / ("c%d.md" % num)).write_text(md, encoding="utf-8")
        rep = ["# 第%d章 重排报告" % num, "", "PDF 页 %d–%d" % (start, end), ""]
        for lg in logs:
            rep.append("## p%d" % lg["page"])
            if lg["headings"]:
                rep.append("- 标题：" + "；".join("%s(%s)" % (h["title"], h.get("score")) for h in lg["headings"]))
            if lg["figures"]:
                rep.append("- 图：" + "；".join(f["name"] for f in lg["figures"]))
            if lg["tables"]:
                rep.append("- 表：" + "；".join(f["name"] for f in lg["tables"]))
            if lg["skipped"]:
                rep.append("- 略过：")
                for s in lg["skipped"]:
                    rep.append("    - " + s)
            rep.append("")
        (REPORT / ("ch%02d.md" % num)).write_text("\n".join(rep), encoding="utf-8")
        nchar = sum(len(b[1]) if b[0] in ("p",) else len(b[2]) for b in blocks if b[0] in ("p", "h"))
        print("ch%d: PDF %d-%d, %d blocks, %d chars" % (num, start, end, len(blocks), nchar))


if __name__ == "__main__":
    main()