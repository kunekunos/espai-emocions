# -*- coding: utf-8 -*-
"""Procesa la ilustración editorial generada (GPT-Image-2) para el blog:
recorte 16:9 -> 1200x675 (banda con más "energía de borde" dentro del tercio central
para no perder el sujeto si la fuente no es panorámica), PNG + WebP y QA de paleta.
Uso: python scripts/ilust_ruptura_amistad.py <src.png> <slug>
Ilustración: terrassa de cafeteria a l'Eixample a la tarda; taula rodona amb dues tasses
terracota, una cadira buida girada cap enfora, planta salvia al costat de la porta; al fons,
dos adults de quaranta anys (dona i home, formes planes d'esquena, sense detall facial)
s'allunyen en direccions oposades per la cantonada xamfrana; façanes crema, tendal
terracota, un plàtan; paleta terracota/crema/salvia."""
import sys
from PIL import Image, ImageFilter
import numpy as np

src, slug = sys.argv[1], sys.argv[2]
out_png = f"public/blog/{slug}.png"
out_webp = f"public/blog/{slug}.webp"

im = Image.open(src).convert("RGB")
W, H = im.size
print("source:", im.size)
target_ar = 16 / 9
if W / H > target_ar:
    nw = int(round(H * target_ar)); x0 = (W - nw) // 2
    im = im.crop((x0, 0, x0 + nw, H))
else:
    nh = int(round(W / target_ar))
    # elegir la franja vertical (dentro del 60% central) con más detalle
    edges = np.asarray(im.convert("L").filter(ImageFilter.FIND_EDGES)).astype(float)
    rows = edges.mean(axis=1)
    best, best_y = -1, (H - nh) // 2
    lo, hi = int(H * 0.2), int(H * 0.8) - nh
    step = 4
    for y0 in range(max(lo, 0), max(hi, (H - nh) // 2) + 1, step):
        s = rows[y0:y0 + nh].sum()
        if s > best:
            best, best_y = s, y0
    print("crop y0:", best_y, "of", H - nh)
    im = im.crop((0, best_y, W, best_y + nh))
im = im.resize((1200, 675), Image.Resampling.LANCZOS)
print("resized:", im.size)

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
