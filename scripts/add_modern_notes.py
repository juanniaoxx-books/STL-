#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 data/modern_notes.yml 中的现代 C++ 对照标注插入章源文件。"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def block(note):
    sec = note["section"]
    lines = ["<!-- modern:%s:%s:start -->" % (note["chapter"], sec)]
    lines.append('!!! warning "%s"' % note.get("title", "与现代 C++ 的差异"))
    for ln in note["body"].rstrip().splitlines():
        lines.append(("    " + ln) if ln.strip() else "")
    lines.append("<!-- modern:%s:%s:end -->" % (note["chapter"], sec))
    return "\n".join(lines) + "\n"


def main():
    data = yaml.safe_load((ROOT / "data" / "modern_notes.yml").read_text(encoding="utf-8"))
    by_ch = {}
    for n in data["notes"]:
        by_ch.setdefault(int(n["chapter"]), []).append(n)
    for ch, notes in sorted(by_ch.items()):
        path = ROOT / ("c%d.md" % ch)
        text = path.read_text(encoding="utf-8")
        for n in notes:
            sec = n["section"]
            # 去掉旧的标注块
            text = re.sub(
                r"<!-- modern:%d:%s:start -->.*?<!-- modern:%d:%s:end -->\n?" % (ch, re.escape(sec), ch, re.escape(sec)),
                "", text, flags=re.S)
            lines = text.splitlines()
            pat = re.compile(r"^#{2,4}\s+%s(?:\s|$)" % re.escape(sec))
            idx = next((i for i, ln in enumerate(lines) if pat.match(ln)), None)
            if idx is None:
                # 退化为章末
                if not any(ln.strip() == "## 现代 C++ 对照" for ln in lines):
                    lines += ["", "## 现代 C++ 对照", ""]
                lines.append(block(n).rstrip())
                lines.append("")
                text = "\n".join(lines) + "\n"
                print("warn: ch%d section %s not found, appended" % (ch, sec))
                continue
            j = idx + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            lines[j:j] = ["", block(n).rstrip(), ""]
            text = "\n".join(lines) + "\n"
        path.write_text(text, encoding="utf-8")
        print("ch%d: %d notes" % (ch, len(notes)))


if __name__ == "__main__":
    main()
