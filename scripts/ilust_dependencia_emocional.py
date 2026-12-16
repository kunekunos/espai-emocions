# -*- coding: utf-8 -*-
"""Ilustración editorial estilo Espai Emocions: 'Dependència emocional: quan la
teva calma depèn de l'altre'.

Composición única para este artículo: el sofà de dues places al vespre. A la
butaca de l'esquerra, una figura (jersei terracota, monyo) seu inclinada cap a
la dreta, amb la mà sobre el mòbil encès que descansa al coixí buit del costat;
el mòbil fa una llum daurada que és l'única llau de l'escena. A la dreta, una
segona figura (jersei salvia fosc) seu d'esquena davant la finestra de vespre,
mirant enfora, amb una tassa a la mà. Rellotge de paret petit, làmpara penjant,
taula baixa amb una tè freda i test amb salvia. Paleta terracota/crema/salvia,
1200x675 (16:9), pla amb gra subtil, sense text.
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
SALVIA_FOSC = (72, 84, 68)
CAJAO = (48, 37, 31)
DORADO = (240, 205, 160)
DORADO_LUZ = (248, 224, 186)
MADERA = (150, 108, 70)
MADERA_OSC = (126, 88, 54)
MADERA_MED = (172, 128, 86)
PIEL = (232, 206, 186)
CABELL = (52, 42, 38)
CABELL_CLAR = (112, 84, 62)
VESPRE = (84, 104, 104)
VESPRE_CLARA = (146, 158, 146)

img = Image.new("RGB", (W, H), CREMA)
d = ImageDraw.Draw(img)

# ---- Paret crema càlida amb degradat suau cap a salvia clar ----
WALL = 500
for y in range(WALL):
    t = y / WALL
    c0 = (244, 232, 222)
    c1 = (218, 224, 206)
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
VX, VY, VW, VH = 930, 90, 220, 300
d.rounded_rectangle([VX - 12, VY - 12, VX + VW + 12, VY + VH + 12], 10, fill=MADERA_OSC)
for y in range(VY, VY + VH):
    t = (y - VY) / VH
    c = tuple(int(VESPRE[i] + (VESPRE_CLARA[i] - VESPRE[i]) * t) for i in range(3))
    d.line([(VX, y), (VX + VW, y)], fill=c)
random.seed(161226)
for _ in range(12):
    sx = random.randint(VX + 14, VX + VW - 14)
    sy = random.randint(VY + 12, VY + VH // 2)
    r = random.choice([1, 1, 2])
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=BLANCO)
d.line([(VX + VW // 2, VY), (VX + VW // 2, VY + VH)], fill=MADERA_OSC, width=5)
d.line([(VX, VY + VH // 2), (VX + VW, VY + VH // 2)], fill=MADERA_OSC, width=5)
# ampit amb un test petit de salvia
d.rectangle([VX - 22, VY + VH + 12, VX + VW + 22, VY + VH + 26], fill=MADERA)
d.rounded_rectangle([VX + 30, VY + VH - 22, VX + 70, VY + VH + 12], 6, fill=TERRA)
for dx, dy in ((0, -46), (-16, -36), (16, -38), (-8, -56), (8, -58)):
    d.line([(VX + 50, VY + VH - 22), (VX + 50 + dx, VY + VH + dy)], fill=SALVIA_OSC, width=4)
    d.ellipse([VX + 50 + dx - 9, VY + VH + dy - 9, VX + 50 + dx + 9, VY + VH + dy + 9], fill=SALVIA)

# ---- Rellotge de paret petit (més tard del que sembla) ----
CXc, CYc, R = 330, 170, 36
d.ellipse([CXc - R - 5, CYc - R - 5, CXc + R + 5, CYc + R + 5], fill=MADERA_OSC)
d.ellipse([CXc - R, CYc - R, CXc + R, CYc + R], fill=BLANCO)
for ang in range(0, 360, 90):
    import math
    x1 = CXc + int((R - 8) * math.cos(math.radians(ang)))
    y1 = CYc + int((R - 8) * math.sin(math.radians(ang)))
    x2 = CXc + int((R - 3) * math.cos(math.radians(ang)))
    y2 = CYc + int((R - 3) * math.sin(math.radians(ang)))
    d.line([(x1, y1), (x2, y2)], fill=ARENA, width=3)
d.line([(CXc, CYc), (CXc + 2, CYc - 20)], fill=CAJAO, width=4)   # minut
d.line([(CXc, CYc), (CXc + 14, CYc + 6)], fill=CAJAO, width=4)   # hora (passada)
d.ellipse([CXc - 3, CYc - 3, CXc + 3, CYc + 3], fill=TERRA)

# ---- Alfombra orgànica crema sota el sofà ----
rug = Image.new("RGBA", (W, H), (0, 0, 0, 0))
rd = ImageDraw.Draw(rug)
rd.ellipse([240, 470, 900, 690], fill=(244, 232, 222, 120))
rd.ellipse([280, 486, 860, 672], outline=(225, 210, 198, 200), width=5)
img.paste(rug, (0, 0), rug)
d = ImageDraw.Draw(img)

# ---- Llànta penjant sobre el sofà ----
d.line([(560, 0), (560, 108)], fill=CAJAO, width=4)
d.polygon([(520, 136), (600, 136), (580, 104), (540, 104)], fill=TERRA_LUZ)
d.ellipse([538, 134, 582, 142], fill=DORADO_LUZ)

# ---- Sofà de dues places (salvia) ----
SX0, SX1 = 300, 760
# respatller
d.rounded_rectangle([SX0, 356, SX1, 448], 18, fill=SALVIA)
# braços
d.rounded_rectangle([SX0 - 22, 396, SX0 + 26, 486], 12, fill=SALVIA_OSC)
d.rounded_rectangle([SX1 - 26, 396, SX1 + 22, 486], 12, fill=SALVIA_OSC)
# seient
d.rounded_rectangle([SX0 + 10, 440, SX1 - 10, 486], 10, fill=SALVIA_CLARA)
d.line([(530, 442), (530, 484)], fill=(178, 186, 170), width=3)
# potes
for lx in (SX0 + 6, SX1 - 16):
    d.rectangle([lx, 486, lx + 10, 506], fill=MADERA_OSC)
# coixinets
d.rounded_rectangle([SX0 + 36, 372, 460, 446], 10, fill=(206, 214, 196))
d.rounded_rectangle([560, 372, 690, 446], 10, fill=(206, 214, 196))

# ---- Figura A: seu a l'esquerra, inclinada cap al mòbil ----
fig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
fd = ImageDraw.Draw(fig)
# malles (cacao) doblades
fd.rounded_rectangle([350, 430, 470, 482], 14, fill=CAJAO)
# cos: jersei terracota, tronc inclinat cap a la dreta
fd.polygon([(352, 444), (476, 444), (470, 318), (376, 322)], fill=TERRA)
# espatlles arrodonides
fd.ellipse([372, 300, 416, 344], fill=TERRA)
fd.ellipse([440, 298, 482, 340], fill=TERRA)
# braç estès cap al mòbil
fd.line([(462, 334), (520, 392)], fill=(140, 68, 24), width=16)
fd.line([(520, 392), (566, 418)], fill=(140, 68, 24), width=15)
fd.ellipse([558, 406, 584, 432], fill=PIEL)
# clatell i cap (inclinats cap a la dreta)
fd.rounded_rectangle([428, 268, 462, 322], 14, fill=PIEL)
fd.ellipse([412, 222, 474, 284], fill=CABELL)
fd.ellipse([468, 230, 496, 270], fill=PIEL)            # perfil (cara cap a la dreta)
fd.ellipse([462, 206, 500, 244], fill=CABELL)          # monyo
fd.ellipse([474, 218, 490, 234], fill=(74, 60, 54))
img.paste(fig, (0, 0), fig)
d = ImageDraw.Draw(img)

# ---- Mòbil encès al coixí de la dreta ----
d.rounded_rectangle([570, 418, 626, 440], 5, fill=CAJAO)
d.rounded_rectangle([574, 421, 622, 437], 3, fill=DORADO_LUZ)
halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
hd2 = ImageDraw.Draw(halo)
hd2.ellipse([520, 380, 690, 490], fill=(248, 224, 186, 150))
hd2.ellipse([548, 398, 660, 470], fill=(248, 224, 186, 90))
img.paste(halo, (0, 0), halo)
d = ImageDraw.Draw(img)
# halo de la làmpara
lamp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ld = ImageDraw.Draw(lamp)
ld.ellipse([470, 100, 650, 330], fill=(248, 224, 186, 95))
img.paste(lamp, (0, 0), lamp)
d = ImageDraw.Draw(img)

# ---- Taula baixa amb una tè freda ----
TX, TY, TW = 440, 548, 220
d.rounded_rectangle([TX, TY, TX + TW, TY + 14], 4, fill=MADERA)
for lx in (TX + 12, TX + TW - 24):
    d.rectangle([lx, TY + 14, lx + 12, TY + 70], fill=MADERA_OSC)
d.ellipse([TX + 70, TY - 8, TX + 130, TY + 8], fill=BLANCO, outline=ARENA, width=2)
d.rounded_rectangle([TX + 84, TY - 34, TX + 116, TY - 6], 5, fill=CREMA, outline=ARENA, width=2)
d.ellipse([TX + 112, TY - 28, TX + 126, TY - 14], outline=ARENA, width=3)
d.rounded_rectangle([TX + 150, TY - 10, TX + 206, TY - 2], 3, fill=ARENA)   # llibret plegat

# ---- Figura B: d'esquena davant la finestra, amb una tassa ----
fig2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
f2 = ImageDraw.Draw(fig2)
f2.ellipse([800, 540, 930, 566], fill=(160, 138, 116, 110))   # ombra
f2.polygon([(826, 540), (900, 540), (894, 372), (832, 372)], fill=CAJAO)   # cames
f2.line([(862, 372), (862, 540)], fill=(40, 30, 24), width=2)
f2.rounded_rectangle([818, 362, 908, 384], 10, fill=CAJAO)                 # malucs
f2.polygon([(820, 372), (906, 372), (912, 262), (814, 262)], fill=SALVIA_FOSC)  # jersei
f2.ellipse([806, 250, 846, 290], fill=SALVIA_FOSC)
f2.ellipse([880, 250, 920, 290], fill=SALVIA_FOSC)
f2.rounded_rectangle([840, 232, 876, 276], 12, fill=PIEL)                 # clatell
f2.ellipse([830, 190, 886, 246], fill=CABELL_CLAR)                        # cap
f2.ellipse([866, 198, 894, 236], fill=PIEL)                               # perfil cap a la finestra
f2.line([(900, 276), (938, 318)], fill=(60, 72, 56), width=16)            # braç amb la tassa
f2.rounded_rectangle([924, 312, 956, 338], 6, fill=CREMA, outline=ARENA, width=2)
f2.ellipse([950, 318, 966, 332], outline=ARENA, width=3)
img.paste(fig2, (0, 0), fig2)
d = ImageDraw.Draw(img)

# ---- Test gran de salvia al cantó esquerre ----
d.rounded_rectangle([40, 452, 108, 548], 12, fill=TERRA)
for ang, ln in ((-52, 70), (-20, 100), (14, 112), (46, 76)):
    x2 = 74 + ang
    y2 = 450 - ln
    d.line([(74, 452), (x2, y2)], fill=SALVIA_OSC, width=6)
    d.ellipse([x2 - 13, y2 - 13, x2 + 13, y2 + 13], fill=SALVIA)
    d.ellipse([x2 - 6, y2 - 6, x2 + 6, y2 + 6], fill=SALVIA_CLARA)

# ---- Llum daurada suau del centre ----
grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for x in range(W):
    t = max(0.0, 1 - abs(x - 600) / 640)
    gd.line([(x, 0), (x, H)], fill=(248, 224, 186, int(28 * t ** 1.4)))
img.paste(grad, (0, 0), grad)
d = ImageDraw.Draw(img)

# ---- Vinyeta suau ----
vin = Image.new("L", (W, H), 150)
vd2 = ImageDraw.Draw(vin)
vd2.ellipse([50, 40, W - 50, H + 90], fill=255)
vin = vin.filter(ImageFilter.GaussianBlur(80))
img = Image.composite(img, Image.new("RGB", (W, H), (150, 128, 108)), vin)

# ---- Gra subtil ----
random.seed(161226)
noise = Image.effect_noise((W, H), 14).convert("L")
img = Image.composite(Image.blend(img, Image.new("RGB", (W, H), BLANCO), 0.06), img, noise)
img = img.filter(ImageFilter.SMOOTH)

img.save("public/blog/dependencia-emocional.png")
img.save("public/blog/dependencia-emocional.webp", "WEBP", quality=88, method=6)
print("OK: dependencia-emocional.png/.webp guardados", img.size)
