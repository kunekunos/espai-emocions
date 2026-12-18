# -*- coding: utf-8 -*-
"""Ilustración editorial estilo Espai Emocions: 'Agotament a la feina: quan dormir
més no et refas'.

Composición única para este artículo (naturaleza morta habitada, sin figuras):
el got amb una escletxa. Sobre una taula de fusta clara, un got de ceràmica
terracota amb una escletxa visible des de la vora fins a la base; per l'escletxa
llisquen tres gotes que deixen un bassiol discret al plat. Al fons, una finestra
de diumenge al vespre (cel terracota clar cap a salvia, silueta baixa de ciutat,
llums tebies). A la dreta de la taula, dos fulls de paper (les dues llistes), un
amb línies i l'altre en blanc, i un llapis. Llànta penjant amb llum daurada suau.
Paleta terracota/crema/salvia, 1200x675 (16:9), pla amb gra subtil, sense text.
"""
from PIL import Image, ImageDraw, ImageFilter
import math
import random

W, H = 1200, 675

CREMA = (244, 232, 222)
BLANCO = (255, 249, 243)
ARENA = (225, 210, 198)
TERRA = (164, 81, 28)
TERRA_LUZ = (198, 108, 60)
TERRA_OSC = (132, 62, 20)
SALVIA = (123, 136, 114)
SALVIA_CLARA = (196, 202, 186)
SALVIA_OSC = (95, 107, 88)
SALVIA_FOSC = (72, 84, 68)
CAJAO = (48, 37, 31)
DORADO = (240, 205, 160)
DORADO_LUZ = (248, 224, 186)
MADERA = (150, 108, 70)
MADERA_OSC = (126, 88, 54)
MADERA_MED = (172, 128, 86)
TERRACOTA_CLAR = (214, 140, 96)
VESPRE = (84, 104, 104)
VESPRE_CLARA = (146, 158, 146)

img = Image.new("RGB", (W, H), CREMA)
d = ImageDraw.Draw(img)

# ---- Paret crema càlida amb degradat suau cap a salvia clar ----
WALL = 400
for y in range(WALL):
    t = y / WALL
    c0 = (244, 232, 222)
    c1 = (216, 222, 204)
    c = tuple(int(c0[i] + (c1[i] - c0[i]) * (t ** 1.1)) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)
d.line([(0, WALL - 2), (W, WALL - 2)], fill=ARENA, width=4)

# ---- Taula de fusta clara (primer pla) ----
d.rectangle([0, WALL, W, H], fill=(206, 182, 156))
for k in range(10):
    x0 = 30 + k * 124
    d.line([(x0, WALL), (x0 - 70, H)], fill=(190, 164, 136), width=2)
for yy in (482, 566, 650):
    d.line([(0, yy), (W, yy)], fill=(192, 166, 138), width=2)

# ---- Finestra de diumenge al vespre (esquerra) ----
VX, VY, VW, VH = 70, 72, 330, 290
d.rounded_rectangle([VX - 14, VY - 14, VX + VW + 14, VY + VH + 14], 12, fill=MADERA_OSC)
for y in range(VY, VY + VH):
    t = (y - VY) / VH
    # cel: terracota clar a la base -> salvia fosca a dalt
    top = (72, 90, 86)
    bot = (222, 150, 106)
    c = tuple(int(top[i] + (bot[i] - top[i]) * (t ** 0.9)) for i in range(3))
    d.line([(VX, y), (VX + VW, y)], fill=c)
# sol baix, com un disc terracota clar mig amagat per la silueta
d.ellipse([VX + 180, VY + 150, VX + 260, VY + 230], fill=(238, 186, 140))
# silueta baixa de ciutat (blocs irregulars, cacao translúcid)
sil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(sil)
random.seed(181226)
x = VX
base = VY + VH
while x < VX + VW:
    w = random.randint(26, 58)
    h = random.randint(38, 110)
    sd.rectangle([x, base - h, x + w, base], fill=(52, 46, 42, 170))
    # llums tebies d'algunes finestres
    for _ in range(random.randint(1, 3)):
        lx = x + random.randint(5, max(6, w - 12))
        ly = base - h + random.randint(8, max(9, h - 12))
        sd.rectangle([lx, ly, lx + 5, ly + 7], fill=(248, 214, 150, 200))
    x += w + random.randint(4, 10)
img.paste(sil, (0, 0), sil)
d = ImageDraw.Draw(img)
# marcs de la finestra
d.line([(VX + VW // 2, VY), (VX + VW // 2, VY + VH)], fill=MADERA_OSC, width=6)
d.line([(VX, VY + VH // 2), (VX + VW, VY + VH // 2)], fill=MADERA_OSC, width=6)
d.rectangle([VX, VY + VH + 14, VX + VW, VY + VH + 22], fill=MADERA_OSC)
# ampit amb un test petit de salvia
d.rectangle([VX - 24, VY + VH + 22, VX + VW + 24, VY + VH + 36], fill=MADERA)
d.rounded_rectangle([VX + 40, VY + VH - 4, VX + 84, VY + VH + 22], 6, fill=TERRA)
for dx, dy in ((0, -44), (-18, -34), (18, -36), (-10, -54), (10, -56)):
    d.line([(VX + 62, VY + VH - 4), (VX + 62 + dx, VY + VH + dy)], fill=SALVIA_OSC, width=4)
    d.ellipse([VX + 62 + dx - 9, VY + VH + dy - 9, VX + 62 + dx + 9, VY + VH + dy + 9], fill=SALVIA)
# vora de la taula (per davant de l'ampit de la finestra, que és al fons)
d.rectangle([0, WALL - 10, W, WALL], fill=MADERA_MED)
d.line([(0, WALL - 10), (W, WALL - 10)], fill=MADERA, width=3)
d.line([(0, WALL), (W, WALL)], fill=MADERA_OSC, width=2)

# ---- Llànta penjant sobre la taula ----
d.line([(760, 0), (760, 96)], fill=CAJAO, width=4)
d.polygon([(710, 128), (810, 128), (786, 94), (734, 94)], fill=TERRA_LUZ)
d.ellipse([730, 126, 790, 134], fill=DORADO_LUZ)

# ---- Dos fulls (les dues llistes) i un llapis a la dreta ----
paper1 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
p1 = ImageDraw.Draw(paper1)
p1.rounded_rectangle([880, 440, 1080, 590], 6, fill=(255, 249, 243, 255), outline=(225, 210, 198, 255), width=2)
for k in range(6):
    y = 470 + k * 20
    p1.line([(900, y), (1060, y)], fill=(225, 210, 198, 255), width=2)
    # dues marques de verificació discretes
p1.line([(910, 466), (916, 472), (926, 460)], fill=SALVIA_OSC, width=3)
p1.line([(910, 486), (916, 492), (926, 480)], fill=SALVIA_OSC, width=3)
p1.line([(910, 506), (916, 512), (926, 500)], fill=TERRA, width=3)
paper1 = paper1.rotate(-4, center=(980, 515))
img.paste(paper1, (0, 0), paper1)
d = ImageDraw.Draw(img)
paper2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
p2 = ImageDraw.Draw(paper2)
p2.rounded_rectangle([930, 470, 1120, 610], 6, fill=(244, 232, 222, 255), outline=(225, 210, 198, 255), width=2)
paper2 = paper2.rotate(5, center=(1025, 540))
img.paste(paper2, (0, 0), paper2)
d = ImageDraw.Draw(img)
# llapis
d.line([(930, 600), (1080, 556)], fill=TERRA_OSC, width=8)
d.polygon([(1080, 556), (1100, 550), (1084, 562)], fill=CAJAO)
d.line([(930, 600), (948, 595)], fill=ARENA, width=8)

# ---- Plat i got amb escletxa (centre) ----
# ombra suau
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
shd = ImageDraw.Draw(sh)
shd.ellipse([470, 520, 820, 600], fill=(120, 90, 70, 70))
sh = sh.filter(ImageFilter.GaussianBlur(14))
img.paste(sh, (0, 0), sh)
d = ImageDraw.Draw(img)
# bassiol d'aigua al plat i una mica sobre la taula
wet = Image.new("RGBA", (W, H), (0, 0, 0, 0))
wd = ImageDraw.Draw(wet)
wd.ellipse([560, 536, 700, 572], fill=(120, 150, 150, 110))
wd.ellipse([520, 570, 660, 596], fill=(120, 150, 150, 70))
wet = wet.filter(ImageFilter.GaussianBlur(3))
img.paste(wet, (0, 0), wet)
d = ImageDraw.Draw(img)
# plat (ceràmica crema)
d.ellipse([500, 526, 790, 582], fill=CREMA, outline=ARENA, width=3)
d.ellipse([540, 536, 750, 572], fill=(238, 224, 212), outline=ARENA, width=2)
# nansa del got (abans del cos perquè quedi darrere)
d.arc([720, 430, 800, 520], start=-80, end=100, fill=TERRA_OSC, width=14)
d.arc([720, 430, 800, 520], start=-80, end=100, fill=TERRA, width=8)
# cos del got: trapezi amb base arrodonida
cup = Image.new("RGBA", (W, H), (0, 0, 0, 0))
cd = ImageDraw.Draw(cup)
cd.polygon([(560, 430), (740, 430), (716, 546), (584, 546)], fill=TERRA)
cd.ellipse([584, 530, 716, 560], fill=TERRA)
# ombra lateral (sali) per donar volum
cd.polygon([(560, 430), (600, 430), (606, 546), (584, 546)], fill=TERRA_LUZ)
cd.polygon([(690, 430), (740, 430), (716, 546), (690, 546)], fill=TERRA_OSC)
# vora superior (el·lipse) i interior
cd.ellipse([560, 418, 740, 448], fill=TERRA_LUZ)
cd.ellipse([570, 423, 730, 441], fill=(96, 60, 40))
# escletxa: línia dentada de la vora a la base
crack = [(640, 446), (628, 468), (650, 486), (632, 508), (646, 526), (636, 546)]
cd.line(crack, fill=(60, 36, 24), width=4)
cd.line([(632, 508), (656, 512)], fill=(60, 36, 24), width=3)
# gotes que llisquen per l'escletxa
for (gx, gy, r) in ((642, 514, 4), (634, 534, 5), (637, 556, 6)):
    cd.ellipse([gx - r, gy - r, gx + r, gy + r], fill=(196, 210, 204))
    cd.ellipse([gx - r + 1, gy - r + 1, gx, gy - 1], fill=(236, 244, 238))
img.paste(cup, (0, 0), cup)
d = ImageDraw.Draw(img)

# ---- Test gran de salvia al cantó dret ----
d.rounded_rectangle([1130, 440, 1190, 540], 12, fill=TERRA)
for ang, ln in ((-46, 70), (-14, 100), (18, 112), (48, 76)):
    x2 = 1160 + ang
    y2 = 440 - ln
    d.line([(1160, 440), (x2, y2)], fill=SALVIA_OSC, width=6)
    d.ellipse([x2 - 13, y2 - 13, x2 + 13, y2 + 13], fill=SALVIA)
    d.ellipse([x2 - 6, y2 - 6, x2 + 6, y2 + 6], fill=SALVIA_CLARA)

# ---- Llum daurada suau del centre (làmpara) ----
grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for x in range(W):
    t = max(0.0, 1 - abs(x - 760) / 640)
    gd.line([(x, 0), (x, H)], fill=(248, 224, 186, int(30 * t ** 1.4)))
img.paste(grad, (0, 0), grad)
halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
hd = ImageDraw.Draw(halo)
hd.ellipse([640, 110, 880, 330], fill=(248, 224, 186, 95))
img.paste(halo, (0, 0), halo)
d = ImageDraw.Draw(img)

# ---- Vinyeta suau ----
vin = Image.new("L", (W, H), 150)
vd2 = ImageDraw.Draw(vin)
vd2.ellipse([50, 40, W - 50, H + 90], fill=255)
vin = vin.filter(ImageFilter.GaussianBlur(80))
img = Image.composite(img, Image.new("RGB", (W, H), (150, 128, 108)), vin)

# ---- Gra subtil ----
random.seed(181226)
noise = Image.effect_noise((W, H), 14).convert("L")
img = Image.composite(Image.blend(img, Image.new("RGB", (W, H), BLANCO), 0.06), img, noise)
img = img.filter(ImageFilter.SMOOTH)

img.save("public/blog/agotamiento-trabajo-descanso-no-repone.png")
img.save("public/blog/agotamiento-trabajo-descanso-no-repone.webp", "WEBP", quality=88, method=6)
print("OK: agotamiento-trabajo-descanso-no-repone.png/.webp guardados", img.size)
