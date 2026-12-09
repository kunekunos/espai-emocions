# -*- coding: utf-8 -*-
"""Ilustración editorial estilo Espai Emocions: 'Necessitar espai en la parella'.

Composición única para este artículo: el salón en una tarde de diciembre.
A la izquierda, una ventana grande con luz de invierno. Al lado, de espaldas,
una figura con abrigo terracota y bufanda salvia, con un libro bajo el brazo,
a punto de salir a caminar. A la derecha, otra figura sentada en un sofá
salvia, de espaldas, leyendo. Entre las dos, una alfombra que abarca toda la
escena y una mesita baja con dos tazas: una humea, la otra espera. Planta
en maceta terracota, lámpara de pie encendida y un cuadro pequeño con el
eco del símbolo. Misma casa, dos cuartos: nadie se va, nadie se queda solo.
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
SALVIA = (123, 136, 114)
SALVIA_CLARA = (196, 202, 186)
SALVIA_OSC = (95, 107, 88)
CACAO = (48, 37, 31)
DORADO = (240, 205, 160)
DORADO_LUZ = (248, 224, 186)
MADERA = (150, 108, 70)
MADERA_OSC = (126, 88, 54)
PIEL = (232, 206, 186)
CABELL = (52, 42, 38)
PANTALO = (78, 70, 64)
CEL_BAIX = (212, 222, 216)
CEL_ALT = (172, 190, 186)

img = Image.new("RGB", (W, H), CREMA)
d = ImageDraw.Draw(img)

# ---- Paret crema amb degradat suau cap a salvia clar ----
WALL = 470
for y in range(WALL):
    t = y / WALL
    c0 = (246, 236, 226)
    c1 = (224, 228, 212)
    c = tuple(int(c0[i] + (c1[i] - c0[i]) * (t ** 1.1)) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)
d.line([(0, WALL - 2), (W, WALL - 2)], fill=ARENA, width=4)

# ---- Sòl de taulons de fusta clara ----
d.rectangle([0, WALL, W, H], fill=(208, 184, 158))
for k in range(11):
    x0 = 30 + k * 122
    d.line([(x0, WALL), (x0 - 66, H)], fill=(190, 164, 136), width=2)
for yy in (540, 612):
    d.line([(0, yy), (W, yy)], fill=(194, 168, 140), width=2)

# ---- Finestra gran d'hivern (esquerra) ----
VX, VY, VW, VH = 120, 80, 320, 320
d.rectangle([VX - 14, VY - 14, VX + VW + 14, VY + VH + 14], fill=MADERA_OSC)
for y in range(VY, VY + VH):
    t = (y - VY) / VH
    c = tuple(int(CEL_ALT[i] + (CEL_BAIX[i] - CEL_ALT[i]) * t) for i in range(3))
    d.line([(VX, y), (VX + VW, y)], fill=c)
# línia d'horitzó llunyana (teulades suaus)
d.polygon([(VX, VY + 250), (VX + VW, VY + 250), (VX + VW, VY + VH), (VX, VY + VH)], fill=(190, 204, 196))
for bx, bh in ((VX + 10, 30), (VX + 70, 44), (VX + 150, 26), (VX + 230, 38)):
    d.rectangle([bx, VY + 250 - bh, bx + 46, VY + 250], fill=(176, 192, 184))
# arbre nu (branques salvia fosca) des de la cantonada inferior esquerra
random.seed(912)
def branca(x, y, ang, ln, w, depth):
    if depth == 0 or ln < 10:
        return
    import math
    x2 = x + math.cos(ang) * ln
    y2 = y - math.sin(ang) * ln
    d.line([(x, y), (x2, y2)], fill=SALVIA_OSC, width=w)
    branca(x2, y2, ang + 0.42, ln * 0.72, max(2, w - 1), depth - 1)
    branca(x2, y2, ang - 0.38, ln * 0.68, max(2, w - 1), depth - 1)
branca(VX + 40, VY + 320, 1.25, 78, 7, 4)
# creu de la finestra
d.line([(VX + VW // 2, VY), (VX + VW // 2, VY + VH)], fill=MADERA_OSC, width=6)
d.line([(VX, VY + VH // 2), (VX + VW, VY + VH // 2)], fill=MADERA_OSC, width=6)
# ampit amb test petit
d.rectangle([VX - 20, VY + VH + 14, VX + VW + 20, VY + VH + 30], fill=MADERA)
d.rounded_rectangle([VX + 230, VY + VH - 18, VX + 270, VY + VH + 14], 6, fill=TERRA)
d.ellipse([VX + 236, VY + VH - 46, VX + 264, VY + VH - 20], fill=SALVIA)

# ---- Llum de la finestra sobre el sòl ----
light = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ld = ImageDraw.Draw(light)
ld.polygon([(VX, VY + VH + 30), (VX + VW, VY + VH + 30), (VX + VW + 150, H), (VX - 40, H)], fill=(255, 249, 243, 70))
img.paste(light, (0, 0), light)
d = ImageDraw.Draw(img)

# ---- Quadre petit a sobre del sofà (eco del símbol) ----
d.rounded_rectangle([790, 120, 882, 222], 8, fill=MADERA)
d.rectangle([800, 130, 872, 212], fill=SALVIA_CLARA)
for dx in (820, 836, 852):
    d.line([(dx, 156), (dx, 190)], fill=SALVIA, width=4)
d.line([(814, 172), (858, 172)], fill=TERRA_LUZ, width=4)

# ---- Alfombra orgànica que abraça tota l'escena ----
rug = Image.new("RGBA", (W, H), (0, 0, 0, 0))
rd = ImageDraw.Draw(rug)
rd.ellipse([410, 520, 1060, 700], fill=(244, 232, 222, 140))
rd.ellipse([440, 536, 1030, 684], outline=(225, 210, 198, 220), width=5)
img.paste(rug, (0, 0), rug)
d = ImageDraw.Draw(img)

# ---- Làmpara de peu encesa (dreta) ----
d.line([(1080, 300), (1080, 520)], fill=MADERA, width=7)
d.rounded_rectangle([1046, 520, 1114, 536], 8, fill=MADERA_OSC)
d.polygon([(1052, 300), (1108, 300), (1124, 246), (1036, 246)], fill=DORADO)
halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
hd2 = ImageDraw.Draw(halo)
hd2.ellipse([990, 210, 1170, 400], fill=(248, 224, 186, 110))
img.paste(halo, (0, 0), halo)
d = ImageDraw.Draw(img)

# ---- Planta en test terracota (extrem dreta) ----
d.rounded_rectangle([1120, 450, 1176, 548], 12, fill=TERRA)
for ang, ln in ((-42, 58), (-14, 80), (14, 90), (46, 60)):
    x2 = 1148 + ang
    y2 = 448 - ln
    d.line([(1148, 450), (x2, y2)], fill=SALVIA_OSC, width=6)
    d.ellipse([x2 - 12, y2 - 12, x2 + 12, y2 + 12], fill=SALVIA)
    d.ellipse([x2 - 5, y2 - 5, x2 + 5, y2 + 5], fill=SALVIA_CLARA)

# ---- Sofà salvia amb la persona asseguda llegint (dreta, d'esquena) ----
SOFA_X0, SOFA_X1 = 740, 1010
d.rounded_rectangle([SOFA_X0, 470, SOFA_X1, 560], 22, fill=SALVIA)            # seient
d.rounded_rectangle([SOFA_X0 - 10, 408, SOFA_X1 + 10, 478], 24, fill=SALVIA_OSC)  # respatller
d.rounded_rectangle([SOFA_X0 - 30, 440, SOFA_X0 + 30, 560], 18, fill=SALVIA)  # braç esquerre
d.rounded_rectangle([SOFA_X1 - 30, 440, SOFA_X1 + 30, 560], 18, fill=SALVIA)  # braç dret
for lx in (SOFA_X0 + 30, SOFA_X1 - 44):  # potes de fusta
    d.rectangle([lx, 560, lx + 14, 592], fill=MADERA_OSC)
# coixí terracota al costat dret
d.rounded_rectangle([760, 440, 820, 500], 12, fill=TERRA_LUZ)

fig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
fd = ImageDraw.Draw(fig)
CX = 920
# tors: jersei crema, d'esquena, inclinat lleugerament cap a la finestra
fd.polygon([(CX - 62, 480), (CX + 58, 480), (CX + 52, 392), (CX - 50, 392)], fill=BLANCO)
fd.ellipse([CX - 62, 372, CX - 6, 430], fill=BLANCO)   # espatlla esquerra arrodonida
fd.ellipse([CX + 2, 376, CX + 56, 430], fill=BLANCO)   # espatlla dreta
fd.ellipse([CX - 50, 384, CX + 52, 412], fill=(236, 226, 214))  # ombra suau del coll
# clatell
fd.rounded_rectangle([CX - 18, 338, CX + 18, 400], 14, fill=PIEL)
# cap i recollit (cabell fosc)
fd.ellipse([CX - 30, 300, CX + 30, 360], fill=CABELL)
fd.ellipse([CX - 22, 292, CX + 22, 330], fill=CABELL)
fd.ellipse([CX - 10, 286, CX + 12, 306], fill=CABELL)       # monyo
fd.ellipse([CX - 4, 292, CX + 6, 302], fill=(84, 70, 60))   # brill
# braços cap al llibre (cap a la finestra, a l'esquerra)
fd.line([(CX - 56, 410), (CX - 96, 440)], fill=(240, 232, 220), width=18)
fd.line([(CX - 96, 440), (CX - 118, 452)], fill=BLANCO, width=16)
fd.ellipse([CX - 128, 440, CX - 110, 458], fill=PIEL)       # mà
# llibre obert (pàgines blanques amb coberta terracota)
fd.polygon([(CX - 150, 430), (CX - 104, 440), (CX - 104, 476), (CX - 150, 466)], fill=TERRA)
fd.polygon([(CX - 146, 436), (CX - 108, 445), (CX - 108, 470), (CX - 146, 462)], fill=BLANCO)
img.paste(fig, (0, 0), fig)
d = ImageDraw.Draw(img)

# ---- Figura dreta amb abric terracota, d'esquena, a punt de sortir ----
st = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(st)
PX = 520
FEET = 604
sd.ellipse([PX - 70, FEET - 8, PX + 70, FEET + 14], fill=(160, 138, 116, 100))  # ombra
# cames i sabates
sd.polygon([(PX - 34, 500), (PX - 12, 500), (PX - 10, FEET - 14), (PX - 36, FEET - 14)], fill=PANTALO)
sd.polygon([(PX + 12, 500), (PX + 34, 500), (PX + 36, FEET - 14), (PX + 10, FEET - 14)], fill=PANTALO)
sd.rounded_rectangle([PX - 46, FEET - 18, PX - 4, FEET], 8, fill=CACAO)
sd.rounded_rectangle([PX + 4, FEET - 18, PX + 46, FEET], 8, fill=CACAO)
# abric terracota (faldó una mica amplat)
sd.polygon([(PX - 46, 508), (PX + 46, 508), (PX + 40, 398), (PX - 40, 398)], fill=TERRA)
sd.ellipse([PX - 44, 384, PX - 2, 424], fill=TERRA)     # espatlla esquerra
sd.ellipse([PX + 2, 384, PX + 44, 424], fill=TERRA)     # espatlla dreta
sd.line([(PX, 400), (PX, 508)], fill=TERRA_LUZ, width=4)   # solapa
# bufanda salvia al coll
sd.rounded_rectangle([PX - 26, 386, PX + 26, 414], 12, fill=SALVIA)
sd.rounded_rectangle([PX + 6, 410, PX + 24, 450], 8, fill=SALVIA_OSC)  # punta de la bufanda
# clatell i cap (el clatell queda per sota de la bufanda)
sd.rounded_rectangle([PX - 16, 352, PX + 16, 390], 12, fill=PIEL)
sd.ellipse([PX - 28, 318, PX + 28, 376], fill=CABELL)
sd.ellipse([PX - 6, 326, PX + 12, 344], fill=(84, 70, 60))
# braç dret amb el llibre sota el braç
sd.line([(PX + 42, 412), (PX + 56, 470)], fill=TERRA_LUZ, width=18)
sd.ellipse([PX + 44, 464, PX + 64, 484], fill=PIEL)
sd.rounded_rectangle([PX + 40, 462, PX + 84, 474], 3, fill=BLANCO)   # llibre de butxaca
sd.rectangle([PX + 40, 462, PX + 46, 474], fill=SALVIA)
img.paste(st, (0, 0), st)
d = ImageDraw.Draw(img)

# ---- Mesita baixa de fusta amb dues tasses (entre les dues figures) ----
TX, TY, TW = 600, 522, 90
d.rounded_rectangle([TX, TY, TX + TW, TY + 14], 5, fill=MADERA)
d.rectangle([TX + 10, TY + 14, TX + 24, TY + 66], fill=MADERA_OSC)
d.rectangle([TX + TW - 24, TY + 14, TX + TW - 10, TY + 66], fill=MADERA_OSC)
# tassa que humea (costat de la persona asseguda)
d.ellipse([TX + 22, TY - 22, TX + 58, TY + 4], fill=BLANCO, outline=ARENA, width=3)
d.arc([TX + 52, TY - 20, TX + 74, TY + 0], 110, 260, fill=BLANCO, width=5)
d.ellipse([TX + 26, TY - 20, TX + 54, TY - 16], fill=DORADO_LUZ)
vapor = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(vapor)
for i, (vx0, vy0) in enumerate([(TX + 40, TY - 30), (TX + 46, TY - 48), (TX + 42, TY - 66)]):
    vd.arc([vx0 - 12, vy0 - 10, vx0 + 12, vy0 + 10], 200 + i * 30, 380, fill=(255, 249, 243, 150), width=3)
img.paste(vapor, (0, 0), vapor)
d = ImageDraw.Draw(img)
# tassa que espera: a l'ampit de la finestra, prop de la persona que surt
SX, SY = 214, 414
d.ellipse([SX, SY - 24, SX + 34, SY + 2], fill=BLANCO, outline=ARENA, width=3)
d.arc([SX + 28, SY - 22, SX + 50, SY - 2], 110, 260, fill=BLANCO, width=5)
d.ellipse([SX + 4, SY - 22, SX + 30, SY - 18], fill=DORADO_LUZ)

# ---- Llum daurada suau del centre ----
grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for x in range(W):
    t = max(0.0, 1 - abs(x - 700) / 700)
    gd.line([(x, 0), (x, H)], fill=(248, 224, 186, int(26 * t ** 1.4)))
img.paste(grad, (0, 0), grad)
d = ImageDraw.Draw(img)

# ---- Vinyeta suau ----
vin = Image.new("L", (W, H), 150)
vd2 = ImageDraw.Draw(vin)
vd2.ellipse([50, 40, W - 50, H + 90], fill=255)
vin = vin.filter(ImageFilter.GaussianBlur(80))
img = Image.composite(img, Image.new("RGB", (W, H), (150, 128, 108)), vin)

# ---- Gra subtil ----
random.seed(91209)
noise = Image.effect_noise((W, H), 14).convert("L")
img = Image.composite(Image.blend(img, Image.new("RGB", (W, H), BLANCO), 0.06), img, noise)
img = img.filter(ImageFilter.SMOOTH)

img.save("public/blog/necesitar-espacio-en-la-pareja.png")
img.save("public/blog/necesitar-espacio-en-la-pareja.webp", "WEBP", quality=88, method=6)
print("OK: necesitar-espacio-en-la-pareja.png/.webp guardados", img.size)
