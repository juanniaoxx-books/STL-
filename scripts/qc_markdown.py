#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""重排稿快速体检：代码漏在围栏外、段落过长、常见 OCR 残留。"""
import re, sys
from pathlib import Path

FENCE = chr(96) * 3
CODEISH = re.compile(r"^\s*(#include|#if|#endif|using namespace|template\s*<|typedef |class |struct |namespace |return|int main|[{}｛｝]|//|/\*|\*|Il\s|11\s|I/\s)")
BAD = ["st1_", "lterator", "1ist", "：：", "Il ", "11 ", "I/ ", "N "]

def main():
    for f in sorted(Path(".").glob("c[1-9].md"), key=lambda p: int(re.search(r"\d", p.name).group())):
        lines = f.read_text(encoding="utf-8").splitlines()
        in_fence = False
        outside = []
        for i, ln in enumerate(lines, 1):
            if ln.lstrip().startswith(FENCE):
                in_fence = not in_fence
                continue
            if not in_fence and not ln.lstrip().startswith(("*", "**", "|", ">", "-", "1.", "2.", "3.", "4.")):
                if CODEISH.match(ln):
                    outside.append((i, ln[:80]))
        body = f.read_text(encoding="utf-8")
        paras = [p for p in re.split(r"\n\s*\n", body) if p.strip() and not p.startswith(("#", "!", "*", ">", "-", FENCE))]
        longp = [len(p) for p in paras if len(p) > 1800]
        bad = {b: body.count(b) for b in BAD if b in body}
        print(f"{f.name}: 代码漏外 {len(outside)} 处; 超长段 {len(longp)}; 残留 {bad}")
        for i, ln in outside[:6]:
            print("   ", i, ln)

if __name__ == "__main__":
    main()