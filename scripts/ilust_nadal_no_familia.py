# -*- coding: utf-8 -*-
"""Ilustración editorial estilo Espai Emocions: 'No passar el Nadal amb la
família: culpa i autonomia'.

Composición única para este artículo (interior habitado, sin figuras):
la taula de dos. Al vespre del 24, en un piso de Barcelona, una mesa redonda
pequeña con dos platos de cerámica crema, dos copas de cava, un bol de salvia
con mandarinas, una vela encendida y un móvil boca abajo que vibra (resplandor
cálido tenue). Al fondo, a la derecha, una ventana grande con la barandilla
de hierro de una galería, la silueta baja de la ciudad con luces cálidas y un
cielo de terracota a salvia. Dos sillas de madera a los lados de la mesa.
Paleta terracota/crema/salvia, 1200x675 (16:9), plano con grano sutil, sin texto.
"""
from PIL import Image, ImageDraw, ImageFilter
import random

W, H = 1200, 675

CREMA = (244, 232, 222)
BLANCO = (255, 249, 243)
ARENA = (225, 210, 198)
TERRA = (164, 81, 28)
TERRA_LUZ = (198, 108, 60)
TERRA_OSC = (132, 62, 20)
MANDARINA = (214, 120, 52)
SALVIA = (123, 136, 114)
SALVIA_CLARA = (196, 202, 186)
SALVIA_OSC = (95, 107, 88)
CAJAO = (48, 37, 31)
DORADO = (240, 205, 160)
DORADO_LUZ = (250, 228, 190)
MADERA = (150, 108, 70)
MADERA_OSC = (126, 88, 54)
MADERA_MED = (172, 128, 86)
MADERA_CLARA = (196, 158, 116)
HIERRO = (60, 54, 50)

img = Image.new("RGB", (W, H), CREMA)
d = ImageDraw.Draw(img)

# ---- Paret crema càlida amb degradat suau cap a salvia clar ----
WALL = 470
for y in range(WALL):
    t = y / WALL
    c0 = (246, 236, 226)
    c1 = (222, 224, 206)
    c = tuple(int(c0[i] + (c1[i] - c0[i]) * (t ** 1.1)) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# ---- Finestra gran amb galeria (dreta) ----
VX, VY, VW, VH = 650, 60, 500, 380
d.rounded_rectangle([VX - 16, VY - 16, VX + VW + 16, VY + VH + 16], 14, fill=MADERA_OSC)
for y in range(VY, VY + VH):
    t = (y - VY) / VH
    top = (76, 92, 88)       # salvia fosca
    mid = (196, 146, 120)   # terracota pàl·lid
    bot = (222, 150, 106)   # terracota clar
    if t < 0.55:
        tt = t / 0.55
        c = tuple(int(top[i] + (mid[i] - top[i]) * (tt ** 0.9)) for i in range(3))
    else:
        tt = (t - 0.55) / 0.45
        c = tuple(int(mid[i] + (bot[i] - mid[i]) * tt) for i in range(3))
    d.line([(VX, y), (VX + VW, y)], fill=c)
# sol baix: disc terracota clar mig amagat per la ciutat
d.ellipse([VX + 300, VY + 180, VX + 390, VY + 270], fill=(238, 186, 140))
# silueta baixa de ciutat (blocs irregulars, cacao translúcid) amb llums tebies
sil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(sil)
random.seed(201224)
x = VX
base = VY + VH
while x < VX + VW:
    w = random.randint(28, 64)
    h = random.randint(40, 120)
    sd.rectangle([x, base - h, x + w, base], fill=(52, 46, 42, 165))
    for _ in range(random.randint(1, 3)):
        lx = x + random.randint(5, max(6, w - 12))
        ly = base - h + random.randint(8, max(9, h - 12))
        sd.rectangle([lx, ly, lx + 5, ly + 7], fill=(248, 214, 150, 200))
    x += w + random.randint(4, 10)
img.paste(sil, (0, 0), sil)
d = ImageDraw.Draw(img)
# travesaner de la finestra (part superior)
d.line([(VX, VY + 150), (VX + VW, VY + 150)], fill=MADERA_OSC, width=6)
# barandilla de ferro de la galeria: part inferior de la finestra
RAIL_Y = VY + 250
d.line([(VX + 6, RAIL_Y), (VX + VW - 6, RAIL_Y)], fill=HIERRO, width=7)
d.line([(VX + 6, RAIL_Y + 60), (VX + VW - 6, RAIL_Y + 60)], fill=HIERRO, width=5)
bx = VX + 14
while bx < VX + VW - 10:
    d.line([(bx, RAIL_Y - 10), (bx, base)], fill=HIERRO, width=4)
    d.ellipse([bx - 5, RAIL_Y - 16, bx + 5, RAIL_Y - 6], fill=HIERRO)
    bx += 34
# ampit de la finestra amb un test petit de salvia
d.rectangle([VX, VY + VH + 16, VX + VW, VY + VH + 26], fill=MADERA_OSC)
d.rectangle([VX - 30, VY + VH + 26, VX + VW + 30, VY + VH + 44], fill=MADERA)
d.rounded_rectangle([VX + 60, VY + VH - 6, VX + 110, VY + VH + 26], 8, fill=TERRA)
for dx, dy in ((0, -46), (-20, -34), (20, -36), (-8, -58), (12, -60)):
    d.line([(VX + 85, VY + VH - 6), (VX + 85 + dx, VY + VH + dy)], fill=SALVIA_OSC, width=4)
    d.ellipse([VX + 85 + dx - 9, VY + VH + dy - 9, VX + 85 + dx + 9, VY + VH + dy + 9], fill=SALVIA)
    d.ellipse([VX + 85 + dx - 4, VY + VH + dy - 4, VX + 85 + dx + 4, VY + VH + dy + 4], fill=SALVIA_CLARA)

# ---- Terra: taulat de fusta clara (primer pla inferior) ----
d.rectangle([0, 560, W, H], fill=(206, 182, 156))
for k in range(11):
    x0 = 20 + k * 118
    d.line([(x0, 560), (x0 - 40, H)], fill=(190, 164, 136), width=2)
d.line([(0, 560), (W, 560)], fill=(180, 152, 124), width=3)
# ombra tova de la taula i les cadires sobre el terra
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
shd = ImageDraw.Draw(sh)
shd.ellipse([140, 540, 750, 640], fill=(120, 90, 70, 80))
shd.ellipse([60, 520, 250, 610], fill=(120, 90, 70, 60))
shd.ellipse([640, 520, 830, 610], fill=(120, 90, 70, 60))
sh = sh.filter(ImageFilter.GaussianBlur(16))
img.paste(sh, (0, 0), sh)
d = ImageDraw.Draw(img)

# ---- Cadires: dues, a banda i banda de la taula ----
def chair(cx):
    top = 300
    d.rounded_rectangle([cx - 70, top, cx + 70, top + 18], 6, fill=MADERA_OSC)
    d.line([(cx - 60, top + 10), (cx - 60, 470)], fill=MADERA_OSC, width=10)
    d.line([(cx + 60, top + 10), (cx + 60, 470)], fill=MADERA_OSC, width=10)
    for yy in (345, 395):
        d.line([(cx - 60, yy), (cx + 60, yy)], fill=MADERA, width=8)
    d.rounded_rectangle([cx - 72, 455, cx + 72, 480], 6, fill=MADERA_MED)
    d.line([(cx - 62, 480), (cx - 62, 600)], fill=MADERA_OSC, width=9)
    d.line([(cx + 62, 480), (cx + 62, 600)], fill=MADERA_OSC, width=9)
chair(165)
chair(725)

# ---- Taula redonda de fusta clara (centre-esquerra) ----
TX, TY, TA, TB = 445, 500, 300, 65
d.ellipse([TX - TA, TY - TB, TX + TA, TY + TB], fill=MADERA_CLARA)
d.ellipse([TX - TA, TY - TB, TX + TA, TY + TB], outline=MADERA_MED, width=3)
for k in range(5):
    yy = TY - 50 + k * 22
    d.arc([TX - 250 + k * 8, yy - 8, TX + 250 - k * 8, yy + 24], start=5, end=175, fill=MADERA_MED, width=2)
d.arc([TX - TA, TY - TB, TX + TA, TY + TB], start=20, end=160, fill=MADERA, width=6)
d.polygon([(TX - 40, TY + 50), (TX + 40, TY + 50), (TX + 28, 590), (TX - 28, 590)], fill=MADERA_OSC)
d.ellipse([TX - 60, 582, TX + 60, 600], fill=MADERA_OSC)

# ---- Dos plats de ceràmica crema amb vora terracota + tovalló de salvia ----
for (px, py, nx) in ((300, 482, -1), (588, 474, 1)):
    d.ellipse([px - 70, py - 24, px + 70, py + 24], fill=CREMA, outline=ARENA, width=2)
    d.arc([px - 70, py - 24, px + 70, py + 24], start=190, end=345, fill=TERRA_LUZ, width=3)
    d.ellipse([px - 46, py - 14, px + 46, py + 14], fill=(238, 224, 212), outline=ARENA, width=2)
    d.rounded_rectangle([px + nx * 82 - 22, py - 14, px + nx * 82 + 22, py + 14], 4, fill=SALVIA_CLARA, outline=SALVIA, width=2)
    d.line([(px + nx * 82 - 8, py - 10), (px + nx * 82 - 8, py + 10)], fill=SALVIA, width=2)

# ---- Bol de salvia amb mandarines (al fons de la taula) ----
BX, BY = 445, 425
d.ellipse([BX - 70, BY - 18, BX + 70, BY + 22], fill=SALVIA)
d.ellipse([BX - 62, BY - 12, BX + 62, BY + 12], fill=(104, 118, 96))
for (mx, my, r) in ((BX - 36, BY - 12, 22), (BX + 4, BY - 20, 24), (BX + 38, BY - 10, 22), (BX - 4, BY + 2, 21)):
    d.ellipse([mx - r, my - r, mx + r, my + r], fill=MANDARINA)
    d.ellipse([mx - r + 6, my - r + 4, mx + r - 10, my + r - 12], fill=TERRA_LUZ)
    d.ellipse([mx - 3, my - r - 3, mx + 3, my - r + 3], fill=SALVIA_OSC)
    d.line([(mx, my - r), (mx + 10, my - r - 8)], fill=SALVIA_OSC, width=3)

# ---- Dues copes de cava ----
def glass(cx, cy):
    d.line([(cx, cy - 70), (cx, cy - 22)], fill=(200, 214, 208), width=4)
    d.polygon([(cx - 26, cy - 130), (cx + 26, cy - 130), (cx + 14, cy - 72), (cx - 14, cy - 72)],
              fill=(236, 242, 238))
    d.polygon([(cx - 24, cy - 128), (cx + 24, cy - 128), (cx + 13, cy - 74), (cx - 13, cy - 74)],
              outline=(180, 196, 190), width=1)
    d.polygon([(cx - 19, cy - 100), (cx + 19, cy - 100), (cx + 14, cy - 74), (cx - 14, cy - 74)], fill=DORADO)
    for (bx_, by_) in ((-8, -92), (4, -86), (-2, -80), (8, -94)):
        d.ellipse([cx + bx_ - 2, cy + by_ - 2, cx + bx_ + 2, cy + by_ + 2], fill=DORADO_LUZ)
    d.line([(cx - 10, cy - 24), (cx + 10, cy - 24)], fill=(200, 214, 208), width=4)
glass(262, 458)
glass(680, 470)

# ---- Vela encesa (al davant, entre els dos plats) ----
CX, CY = 392, 518
d.rounded_rectangle([CX - 34, CY - 4, CX + 34, CY + 6], 4, fill=TERRA)
d.rounded_rectangle([CX - 16, CY - 36, CX + 16, CY], 5, fill=(250, 240, 228), outline=ARENA, width=1)
d.line([(CX, CY - 36), (CX, CY - 44)], fill=CAJAO, width=2)
d.polygon([(CX - 7, CY - 44), (CX + 7, CY - 44), (CX + 4, CY - 52), (CX, CY - 60), (CX - 4, CY - 52)], fill=(236, 150, 70))
d.polygon([(CX - 3, CY - 46), (CX + 3, CY - 46), (CX + 2, CY - 52), (CX, CY - 56), (CX - 2, CY - 52)], fill=(250, 232, 150))

# ---- Mòbil boca avall amb resplandor càlid tènue ----
PHX, PHY = 470, 520
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([PHX - 100, PHY - 50, PHX + 100, PHY + 50], fill=(248, 214, 150, 90))
glow = glow.filter(ImageFilter.GaussianBlur(20))
img.paste(glow, (0, 0), glow)
d = ImageDraw.Draw(img)
d.rounded_rectangle([PHX - 28, PHY - 40, PHX + 28, PHY + 40], 12, fill=CAJAO)
d.rounded_rectangle([PHX - 22, PHY - 34, PHX + 22, PHY + 34], 10, outline=(72, 60, 52), width=2)
d.ellipse([PHX - 16, PHY + 18, PHX - 4, PHY + 30], fill=(90, 78, 70))
d.ellipse([PHX + 4, PHY + 18, PHX + 16, PHY + 30], fill=(90, 78, 70))

# ---- Llum daurada suau del centre ----
grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for x in range(W):
    t = max(0.0, 1 - abs(x - 520) / 640)
    gd.line([(x, 0), (x, H)], fill=(248, 224, 186, int(26 * t ** 1.4)))
img.paste(grad, (0, 0), grad)
halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
hd = ImageDraw.Draw(halo)
hd.ellipse([CX - 70, CY - 140, CX + 70, CY + 20], fill=(248, 224, 186, 70))
halo = halo.filter(ImageFilter.GaussianBlur(18))
img.paste(halo, (0, 0), halo)
d = ImageDraw.Draw(img)

# ---- Vinyeta suau ----
vin = Image.new("L", (W, H), 150)
vd2 = ImageDraw.Draw(vin)
vd2.ellipse([50, 40, W - 50, H + 90], fill=255)
vin = vin.filter(ImageFilter.GaussianBlur(80))
img = Image.composite(img, Image.new("RGB", (W, H), (150, 128, 108)), vin)

# ---- Gra subtil ----
random.seed(201224)
noise = Image.effect_noise((W, H), 14).convert("L")
img = Image.composite(Image.blend(img, Image.new("RGB", (W, H), BLANCO), 0.06), img, noise)
img = img.filter(ImageFilter.SMOOTH)

img.save("public/blog/no-pasar-la-navidad-con-la-familia.png")
img.save("public/blog/no-pasar-la-navidad-con-la-familia.webp", "WEBP", quality=88, method=6)
print("OK: no-pasar-la-navidad-con-la-familia.png/.webp guardados", img.size)
