#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""清理重排稿：把散落在代码块外的代码行收回代码块，并合并相邻代码块。"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reflow_book import clean_code, ascii_ratio

ROOT = Path(__file__).resolve().parent.parent
FENCE = chr(96) * 3


def looks_code(s: str) -> bool:
    t = s.strip()
    if not t:
        return False
    if t in ("｝", "}", "｛", "{"):
        return True
    if re.match(r"^(#|//|/\*|\*|using namespace|template\s*<|typedef |namespace |class |struct |public:|private:|protected:)", t):
        return True
    if ascii_ratio(t) > 0.30 and re.search(r"[;{}｛｝]", t):
        return True
    if ascii_ratio(t) > 0.45 and re.search(r"(<<|>>|::|->|\+\+|--)", t):
        return True
    if re.match(r"^(int|void|char|bool|double|float|long|short|unsigned|size_t)\b.*[;{)]", t):
        return True
    return False


def wrap_stray(text: str) -> str:
    lines = text.splitlines()
    out = []
    in_fence = False
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith(FENCE):
            in_fence = not in_fence
            out.append(line)
            i += 1
            continue
        if not in_fence and looks_code(line):
            run = []
            while i < len(lines) and not lines[i].startswith(FENCE) and looks_code(lines[i]):
                run.append(clean_code(lines[i]))
                i += 1
            if run:
                out.append(FENCE + "cpp")
                out.extend(run)
                out.append(FENCE)
            continue
        out.append(line)
        i += 1
    return "\n".join(out)


def merge_fences(text: str) -> str:
    pat = re.compile(
        r"```cpp\n(.*?)\n```\n[ \t]*\n(?=```cpp\n)", re.S)
    prev = None
    while prev != text:
        prev = text
        text = pat.sub(lambda m: "```cpp\n" + m.group(1) + "\n", text)
    return text


def main():
    targets = sys.argv[1:] or [str(p) for p in sorted(ROOT.glob("c[1-9].md"))]
    for f in targets:
        p = Path(f)
        t = p.read_text(encoding="utf-8")
        t = wrap_stray(t)
        t = merge_fences(t)
        p.write_text(t, encoding="utf-8")
        print("cleaned", p.name)


if __name__ == "__main__":
    main()