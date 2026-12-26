# -*- coding: utf-8 -*-
"""Procesa la ilustración editorial generada (GPT-Image-2) para el blog:
recorte 16:9 centrado -> 1200x675, PNG + WebP, y QA programática de paleta.
Uso: python scripts/ilust_ataques_de_panico.py <src.png> <slug>
Ilustración: cuina tranquil·la al matí; un detector de fum al sostre emet anells
terracota (alarma falsa) mentre una persona de quaranta anys seu a taula amb la
ma al pit i una tassa calenta; torrada al toaster; cadira buida i serena."""
import sys
from PIL import Image
import numpy as np

src, slug = sys.argv[1], sys.argv[2]
out_png = f"public/blog/{slug}.png"
out_webp = f"public/blog/{slug}.webp"

im = Image.open(src).convert("RGB")
W, H = im.size
print("source:", im.size)
# recorte centrado a 16:9 exacto
target_ar = 16 / 9
if W / H > target_ar:
    nw = int(round(H * target_ar)); x0 = (W - nw) // 2
    im = im.crop((x0, 0, x0 + nw, H))
else:
    nh = int(round(W / target_ar)); y0 = (H - nh) // 2
    im = im.crop((0, y0, W, y0 + nh))
im = im.resize((1200, 675), Image.Resampling.LANCZOS)
print("resized:", im.size)

# QA de paleta: proporción de píxeles cerca de colores de marca (distancia RGB < 60)
a = np.asarray(im).astype(int)
palette = {
    "terracota #A4511C": (164, 81, 28),
    "terracota_clar #C66C3C": (198, 108, 60),
    "crema #F4E8DE": (244, 232, 222),
    "blanc_càlid #FFF9F3": (255, 249, 243),
    "salvia #7B8872": (123, 136, 114),
    "cacao #30251F": (48, 37, 31),
    "arena #E1D2C6": (225, 210, 198),
}
for name, c in palette.items():
    d = np.sqrt(((a - np.array(c)) ** 2).sum(axis=2))
    frac = (d < 60).mean()
    print(f"  {name:24s} {100*frac:5.1f}%")
mean = a.reshape(-1, 3).mean(axis=0)
print("mean RGB:", mean.round(1), "| luminancia media:", round(a.mean(), 1))
hsv = np.asarray(im.convert("HSV")).astype(int)
print("saturación media:", round(hsv[..., 1].mean(), 1), "| p95 saturación:", int(np.percentile(hsv[..., 1], 95)))
g = np.asarray(im.convert("L")).astype(int)
print("borde sup/inf/izq/der (media L):", g[0].mean().round(1), g[-1].mean().round(1), g[:, 0].mean().round(1), g[:, -1].mean().round(1))

im.save(out_png, optimize=True)
im.save(out_webp, "WEBP", quality=88, method=6)
print("OK:", out_png, out_webp)
