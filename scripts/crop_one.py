#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按归一化坐标裁一页图，去掉白边。top/bottom 从页面顶部算起，0=顶，1=底。"""
import argparse
from pathlib import Path
from PIL import Image
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "work" / "pages"

ap = argparse.ArgumentParser()
ap.add_argument("--page", type=int, required=True, help="PDF 页码")
ap.add_argument("--top", type=float, required=True, help="页面顶部比例 0-1")
ap.add_argument("--bottom", type=float, required=True, help="页面顶部比例 0-1")
ap.add_argument("--left", type=float, default=0.06)
ap.add_argument("--right", type=float, default=0.94)
ap.add_argument("--out", required=True)
a = ap.parse_args()

im = Image.open(PAGES / ("p%03d.png" % a.page)).convert("L")
W, H = im.size
box = (int(a.left * W), int(a.top * H), int(a.right * W), int(a.bottom * H))
crop = im.crop(box)
small = crop.resize((min(1400, crop.width), max(1, int(crop.height * min(1, 1400 / crop.width)))))
arr = np.asarray(small)
mask = arr < 245
if mask.mean() < 0.001:
    raise SystemExit("区域几乎是空白")
ys, xs = np.where(mask)
pad = 12
x0 = max(0, xs.min() - pad); x1 = min(small.width, xs.max() + pad)
y0 = max(0, ys.min() - pad); y1 = min(small.height, ys.max() + pad)
scale = crop.width / small.width
crop = crop.crop((int(x0 * scale), int(y0 * scale), int(x1 * scale), int(y1 * scale)))
out = Path(a.out)
out.parent.mkdir(parents=True, exist_ok=True)
crop.save(out)
print(out, crop.width, crop.height)
