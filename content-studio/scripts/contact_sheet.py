#!/usr/bin/env python3
"""contact_sheet.py <out.png> <png> [png...] — tile renders at reduced size for visual review."""
import sys
from PIL import Image
out, files = sys.argv[1], sys.argv[2:]
ims = [Image.open(f).convert("RGB") for f in files]
h = 900
th = [im.resize((int(im.width * h / im.height), h)) for im in ims]
cols = min(len(th), 4); rows = (len(th) + cols - 1) // cols
W = max(sum(t.width for t in th[r*cols:(r+1)*cols]) + 20*(cols+1) for r in range(rows))
sheet = Image.new("RGB", (W, rows * (h + 20) + 20), (40, 40, 40))
for r in range(rows):
    x = 20
    for t in th[r*cols:(r+1)*cols]:
        sheet.paste(t, (x, 20 + r * (h + 20))); x += t.width + 20
sheet.save(out)
