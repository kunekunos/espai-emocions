# -*- coding: utf-8 -*-
"""Ilustración editorial estilo Espai Emocions: 'La família segueix en contacte amb l'ex'.

Composición única para este artículo: la taula familiar parada abans del
dinar. A la taula de fusta amb camí de lli crema, cinc coberts amb plats
blancs, gots i setrills plegats: quatre de color crema i, al davant de la
cadira buida (cós de fusta corredís cap a un costat), un de terracota. A
l'esquerra, des del llindar de la porta, una figura d'esquena (jersei
salvia, monyo, abric terracota clar sobre el braç) mira la taula sense
seure. Finestra de vespre de desembre a la dreta (cel salvia-blavós,
estrelles primerenques), làmpara penjant encesa sobre la taula, quadre
petit amb l'eco del símbol i test de salvia a terra. Paleta
terracota/crema/salvia, 1200x675 (16:9), pla amb gra subtil, sense text.
"""
from PIL import Image, ImageDraw, ImageFilter
import random

W, H = 1200, 675

CREMA = (244, 232, 222)
BLANCO = (255, 249, 243)
ARENA = (225, 210, 198)
TERRA = (164, 81, 28)
TERRA_LUZ = (198, 108, 60)
SALVIA = (123, 136, 114)
SALVIA_CLARA = (196, 202, 186)
SALVIA_OSC = (95, 107, 88)
CAJAO = (48, 37, 31)
DORADO = (240, 205, 160)
DORADO_LUZ = (248, 224, 186)
MADERA = (150, 108, 70)
MADERA_OSC = (126, 88, 54)
MADERA_MED = (172, 128, 86)
PIEL = (232, 206, 186)
FOSCA = (74, 62, 52)
VESPRE = (92, 108, 104)      # cel de vespre salvia-blavós
VESPRE_CLARA = (150, 160, 146)
CABELL = (52, 42, 38)
LLI = (250, 240, 228)        # camí de taula de lli

img = Image.new("RGB", (W, H), CREMA)
d = ImageDraw.Draw(img)

# ---- Paret crema càlida amb degradat suau cap a salvia clar ----
WALL = 500
for y in range(WALL):
    t = y / WALL
    c0 = (244, 232, 222)
    c1 = (222, 226, 210)
    c = tuple(int(c0[i] + (c1[i] - c0[i]) * (t ** 1.1)) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)
d.line([(0, WALL - 2), (W, WALL - 2)], fill=ARENA, width=4)

# ---- Sòl de taulons de fusta clara ----
d.rectangle([0, WALL, W, H], fill=(206, 182, 156))
for k in range(12):
    x0 = 10 + k * 108
    d.line([(x0, WALL), (x0 - 50, H)], fill=(188, 162, 134), width=2)
for yy in (556, 628):
    d.line([(0, yy), (W, yy)], fill=(192, 166, 138), width=2)

# ---- Finestra de vespre a la dreta ----
VX, VY, VW, VH = 936, 96, 204, 286
d.rectangle([VX - 12, VY - 12, VX + VW + 12, VY + VH + 12], fill=MADERA_OSC)
for y in range(VY, VY + VH):
    t = (y - VY) / VH
    c = tuple(int(VESPRE[i] + (VESPRE_CLARA[i] - VESPRE[i]) * t) for i in range(3))
    d.line([(VX, y), (VX + VW, y)], fill=c)
random.seed(141226)
for _ in range(14):
    sx = random.randint(VX + 14, VX + VW - 14)
    sy = random.randint(VY + 12, VY + VH // 2)
    r = random.choice([1, 1, 2])
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=BLANCO)
d.line([(VX + VW // 2, VY), (VX + VW // 2, VY + VH)], fill=MADERA_OSC, width=5)
d.line([(VX, VY + VH // 2), (VX + VW, VY + VH // 2)], fill=MADERA_OSC, width=5)
# espelma encesa a l'ampit
d.rounded_rectangle([VX + 86, VY + VH - 30, VX + 112, VY + VH + 4], 4, fill=TERRA)
d.rounded_rectangle([VX + 94, VY + VH - 48, VX + 104, VY + VH - 30], 3, fill=DORADO_LUZ)
d.ellipse([VX + 96, VY + VH - 56, VX + 102, VY + VH - 46], fill=DORADO)

# ---- Porta a l'esquerra (llindar) ----
PX0, PY0, PX1, PY1 = 36, 60, 196, 502
d.rounded_rectangle([PX0 - 14, PY0 - 14, PX1 + 14, PY1], 10, fill=MADERA_OSC)
d.rectangle([PX0, PY0, PX1, PY1], fill=(236, 224, 208))
for y in range(PY0, PY1):
    t = (y - PY0) / (PY1 - PY0)
    c = tuple(int(236 - 0 * t) if i == 0 else int((224 if i == 1 else 208) - 18 * t) for i in range(3))
    d.line([(PX0, y), (PX1, y)], fill=c)
d.line([(PX0 + 48, PY0), (PX0 + 48, PY1)], fill=ARENA, width=2)

# ---- Quadre petit amb l'eco del símbol ----
d.rounded_rectangle([300, 150, 392, 252], 8, fill=MADERA)
d.rectangle([310, 160, 382, 242], fill=SALVIA_CLARA)
for dx in (330, 346, 362):
    d.line([(dx, 186), (dx, 220)], fill=SALVIA, width=4)
d.line([(324, 204), (368, 204)], fill=TERRA_LUZ, width=4)

# ---- Alfombra orgànica crema sota la taula ----
rug = Image.new("RGBA", (W, H), (0, 0, 0, 0))
rd = ImageDraw.Draw(rug)
rd.ellipse([380, 500, 980, 690], fill=(244, 232, 222, 120))
rd.ellipse([420, 514, 940, 672], outline=(225, 210, 198, 210), width=5)
img.paste(rug, (0, 0), rug)
d = ImageDraw.Draw(img)

# ---- Cadira buida: cós corredís cap a la dreta (darrere la taula) ----
CX = 760
d.rounded_rectangle([CX - 6, 312, CX + 84, 410], 10, outline=MADERA_OSC, width=7)
for bx in (CX + 26, CX + 52):
    d.line([(bx, 312), (bx, 410)], fill=MADERA_OSC, width=5)
d.rounded_rectangle([CX - 18, 404, CX + 96, 418], 4, fill=MADERA_MED)
# les potes queden amagades darrere el sobre de la taula
d.line([(CX - 10, 418), (CX - 10, 436)], fill=MADERA_OSC, width=6)
d.line([(CX + 88, 418), (CX + 88, 436)], fill=MADERA_OSC, width=6)

# ---- Taula de fusta ----
DX, DY, DW, DH = 440, 430, 460, 22
d.rounded_rectangle([DX, DY, DX + DW, DY + DH], 4, fill=MADERA)
d.rectangle([DX, DY + DH, DX + DW, DY + DH + 12], fill=MADERA_OSC)
for lx in (DX + 14, DX + DW - 28):
    d.rectangle([lx, DY + DH + 12, lx + 14, DY + DH + 124], fill=MADERA_OSC)
# camí de lli crema pel mig de la taula
d.rectangle([DX + 150, DY + 1, DX + 310, DY + DH - 1], fill=LLI)
d.line([(DX + 150, DY + 2), (DX + 150, DY + DH - 2)], fill=ARENA, width=2)
d.line([(DX + 310, DY + 2), (DX + 310, DY + DH - 2)], fill=ARENA, width=2)

# ---- Coberts: plats, gots i setrills ----
def plato(cx):
    d.ellipse([cx - 40, DY - 10, cx + 40, DY + 12], fill=BLANCO, outline=ARENA, width=3)
    d.ellipse([cx - 26, DY - 5, cx + 26, DY + 7], outline=(214, 198, 184), width=2)

def got(cx, cy):
    d.polygon([(cx - 7, cy), (cx + 7, cy), (cx + 5, cy + 20), (cx - 5, cy + 20)], fill=(206, 214, 198))
    d.line([(cx, cy + 20), (cx, cy + 30)], fill=(206, 214, 198), width=3)
    d.line([(cx - 6, cy + 30), (cx + 6, cy + 30)], fill=(206, 214, 198), width=3)

def setrill(cx, cy, color):
    # setrill plegat en forma de tenda
    d.polygon([(cx - 16, cy), (cx + 16, cy), (cx + 12, cy - 26), (cx - 12, cy - 26)], fill=color,
              outline=ARENA if color != TERRA else TERRA_LUZ)
    d.line([(cx, cy), (cx, cy - 26)], fill=(120, 70, 36) if color == TERRA else ARENA, width=2)
    # tres línies de "lletra" (sense text real)
    for ly in (cy - 10, cy - 15, cy - 20):
        seg = random.randint(6, 16)
        d.line([(cx - seg // 2 - 2, ly), (cx + seg // 2 - 2, ly)], fill=(160, 110, 70) if color != TERRA else (240, 205, 170), width=1)

seats = [(DX + 70, DY + 2), (DX + 230, DY + 2), (DX + 400, DY + 2)]
for cx, _ in seats:
    plato(cx)
    got(cx + 58, DY - 26)
for cx, _ in (seats[0], seats[1]):
    setrill(cx + 60, DY - 2, BLANCO)
# el setrill de l'ex, davant de la cadira buida
setrill(CX + 40, DY - 2, TERRA)

# ---- Llànta penjant sobre la taula ----
d.line([(670, 0), (670, 120)], fill=CAJAO, width=4)
d.polygon([(630, 150), (710, 150), (690, 118), (650, 118)], fill=TERRA_LUZ)
d.ellipse([648, 148, 692, 156], fill=DORADO_LUZ)
halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
hd2 = ImageDraw.Draw(halo)
hd2.ellipse([560, 120, 780, 330], fill=(248, 224, 186, 110))
img.paste(halo, (0, 0), halo)
d = ImageDraw.Draw(img)

# ---- Figura d'esquena al llindar de la porta ----
fig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
fd = ImageDraw.Draw(fig)
fd.ellipse([70, 500, 190, 522], fill=(160, 138, 116, 110))          # ombra
fd.polygon([(92, 500), (168, 500), (160, 330), (100, 330)], fill=CAJAO)  # cames
fd.line([(130, 330), (130, 500)], fill=(40, 30, 24), width=2)
fd.polygon([(96, 338), (164, 338), (178, 250), (82, 250)], fill=SALVIA)   # jersei
fd.ellipse([72, 236, 108, 272], fill=SALVIA)                           # espatlles
fd.ellipse([152, 236, 188, 272], fill=SALVIA)
fd.rounded_rectangle([114, 206, 146, 262], 14, fill=PIEL)              # clatell
fd.ellipse([102, 168, 158, 224], fill=CABELL)                          # cap
fd.ellipse([112, 150, 148, 188], fill=CABELL)                          # monyo
fd.ellipse([124, 158, 138, 172], fill=(74, 60, 54))
fd.line([(168, 262), (196, 300)], fill=SALVIA_OSC, width=16)          # braç
# abric terracota clar sobre el braç
fd.polygon([(186, 286), (226, 300), (220, 372), (182, 362)], fill=TERRA_LUZ)
fd.line([(204, 300), (204, 356)], fill=TERRA, width=2)
fd.ellipse([190, 296, 206, 312], fill=PIEL)                            # mà
img.paste(fig, (0, 0), fig)
d = ImageDraw.Draw(img)

# ---- Test de salvia a terra, cantó dret ----
d.rounded_rectangle([1112, 440, 1172, 540], 12, fill=TERRA)
for ang, ln in ((-40, 62), (-12, 84), (16, 94), (44, 66)):
    x2 = 1142 + ang
    y2 = 438 - ln
    d.line([(1142, 440), (x2, y2)], fill=SALVIA_OSC, width=6)
    d.ellipse([x2 - 11, y2 - 11, x2 + 11, y2 + 11], fill=SALVIA)
    d.ellipse([x2 - 5, y2 - 5, x2 + 5, y2 + 5], fill=SALVIA_CLARA)

# ---- Llum daurada suau del centre ----
grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for x in range(W):
    t = max(0.0, 1 - abs(x - 660) / 640)
    gd.line([(x, 0), (x, H)], fill=(248, 224, 186, int(30 * t ** 1.4)))
img.paste(grad, (0, 0), grad)
d = ImageDraw.Draw(img)

# ---- Vinyeta suau ----
vin = Image.new("L", (W, H), 150)
vd2 = ImageDraw.Draw(vin)
vd2.ellipse([50, 40, W - 50, H + 90], fill=255)
vin = vin.filter(ImageFilter.GaussianBlur(80))
img = Image.composite(img, Image.new("RGB", (W, H), (150, 128, 108)), vin)

# ---- Gra subtil ----
random.seed(141226)
noise = Image.effect_noise((W, H), 14).convert("L")
img = Image.composite(Image.blend(img, Image.new("RGB", (W, H), BLANCO), 0.06), img, noise)
img = img.filter(ImageFilter.SMOOTH)

img.save("public/blog/familia-sigue-en-contacte-con-ex.png")
img.save("public/blog/familia-sigue-en-contacte-con-ex.webp", "WEBP", quality=88, method=6)
print("OK: familia-sigue-en-contacte-con-ex.png/.webp guardados", img.size)
