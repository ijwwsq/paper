# Re-tint a light ASCII-photo render (tools/ascii_photo.py) into a dark theme:
# paper background → theme bg, ink → gray → light by darkness.
# usage: python tools/ascii_tint.py IN.png OUT.png [SIDEBAR_PX] [gruvbox|vscode]
#   SIDEBAR_PX — optional darker strip on the left (under a vertical taskbar), 0 = none
import sys

import numpy as np
from PIL import Image, ImageDraw

src, out = sys.argv[1], sys.argv[2]
sidebar = int(sys.argv[3]) if len(sys.argv) > 3 else 0
theme = sys.argv[4] if len(sys.argv) > 4 else "gruvbox"
PAL = {  # bg, faint strokes, dense ink, sidebar, sidebar edge
    "gruvbox": ((40, 40, 40), (146, 131, 116), (235, 219, 178), (29, 32, 33), (60, 56, 54)),
    "vscode": ((31, 31, 31), (110, 118, 129), (204, 204, 204), (24, 24, 24), (43, 43, 43)),
}[theme]
im = np.asarray(Image.open(src).convert("RGB"), np.float32)
L = im.mean(axis=2)
bgL = 243.0                                   # paper background (244,244,241)
k = np.clip((bgL - L) / (bgL - 15), 0, 1)     # 0 = paper, 1 = darkest ink
k = k ** 0.8                                  # lift mid-tones a little
bg, mid, cream = (np.array(c, np.float32) for c in PAL[:3])
col = np.where(k[..., None] < 0.5,
               bg + (mid - bg) * (k[..., None] / 0.5),
               mid + (cream - mid) * ((k[..., None] - 0.5) / 0.5))
img = Image.fromarray(col.clip(0, 255).astype(np.uint8))
if sidebar:
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, sidebar, img.height), fill=PAL[3])
    d.line((sidebar, 0, sidebar, img.height), fill=PAL[4], width=1)
img.save(out, optimize=True)
print("ok", out, img.size)
