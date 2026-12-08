# -*- coding: utf-8 -*-
"""Ilustración editorial estilo Espai Emocions: 'Les cartes que no s'envien'.

Composición única para este artículo: escena nocturna de sobremesa. Una
figura (jersei salvia, monyo) escriu a mà a l'escriptori de fusta, vista
de tres quarts per darrere, sota la llum càlida de la vetlla. A la dreta
de la figura, ben visible sobre l'escriptori: el full actiu amb línies
de mà, un sobre tancat amb segell de lacre terracota i una tassa de te
amb vapor. A terra, al costat de l'escriptori, una pila de sobres no
enviats amb els seus segells: tot el que s'ha escrit i no ha sortit de
casa. Finestra de nit d'hivern a la dreta (cel salvia blavós, lluna
minvant i estrelles) amb un test a l'ampit; a l'esquerra, planta de
salvia, quadre petit amb l'eco del símbol i làmpara de peu encesa al
fons dreta. Paleta terracota/crema/salvia, 1200x675 (16:9), pla amb gra
subtil, sense text.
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
NIT = (64, 78, 74)        # cel de nit salvia-blavós
NIT_CLARA = (88, 104, 98)
CABELL = (52, 42, 38)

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

# zòcol arena
d.line([(0, WALL - 2), (W, WALL - 2)], fill=ARENA, width=4)

# ---- Sòl de taulons de fusta clara ----
d.rectangle([0, WALL, W, H], fill=(206, 182, 156))
for k in range(11):
    x0 = 30 + k * 122
    d.line([(x0, WALL), (x0 - 66, H)], fill=(188, 162, 134), width=2)
for yy in (560, 636):
    d.line([(0, yy), (W, yy)], fill=(192, 166, 138), width=2)

# ---- Finestra de nit a la dreta ----
VX, VY, VW, VH = 940, 96, 208, 290
d.rectangle([VX - 12, VY - 12, VX + VW + 12, VY + VH + 12], fill=MADERA_OSC)
for y in range(VY, VY + VH):
    t = (y - VY) / VH
    c = tuple(int(NIT[i] + (NIT_CLARA[i] - NIT[i]) * t) for i in range(3))
    d.line([(VX, y), (VX + VW, y)], fill=c)
# lluna minvant (creixent cap a l'esquerra-amunt)
d.ellipse([VX + 104, VY + 30, VX + 158, VY + 84], fill=DORADO_LUZ)
d.ellipse([VX + 124, VY + 22, VX + 178, VY + 76], fill=NIT)  # ombra creixent
# estrelles (fora de la lluna)
random.seed(181208)
for _ in range(16):
    sx = random.randint(VX + 14, VX + VW - 14)
    sy = random.randint(VY + 14, VY + VH - 96)
    if VX + 108 <= sx <= VX + 190 and VY + 24 <= sy <= VY + 92:
        continue
    r = random.choice([1, 1, 2])
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=SALVIA_CLARA)
# creu de la finestra
d.line([(VX + VW // 2, VY), (VX + VW // 2, VY + VH)], fill=MADERA_OSC, width=5)
d.line([(VX, VY + VH // 2), (VX + VW, VY + VH // 2)], fill=MADERA_OSC, width=5)
# test a l'ampit de la finestra
d.rounded_rectangle([VX + 24, VY + VH - 2, VX + 66, VY + VH + 34], 6, fill=TERRA)
d.line([(VX + 45, VY + VH), (VX + 45, VY + VH - 24)], fill=SALVIA_OSC, width=5)
d.ellipse([VX + 34, VY + VH - 42, VX + 56, VY + VH - 20], fill=SALVIA)

# ---- Quadre petit a l'esquerra (eco del símbol) ----
d.rounded_rectangle([126, 150, 214, 252], 8, fill=MADERA)
d.rectangle([136, 160, 204, 242], fill=SALVIA_CLARA)
for dx in (154, 170, 186):
    d.line([(dx, 186), (dx, 220)], fill=SALVIA, width=4)
d.line([(148, 204), (192, 204)], fill=TERRA_LUZ, width=4)

# ---- Rètol de paret amb claus (domèstic, sense text) ----
d.line([(240, 268), (430, 268)], fill=MADERA_OSC, width=5)
d.ellipse([236, 264, 244, 272], fill=FOSCA)
d.ellipse([426, 264, 434, 272], fill=FOSCA)

# ---- Alfombra orgànica crema sota l'escena ----
rug = Image.new("RGBA", (W, H), (0, 0, 0, 0))
rd = ImageDraw.Draw(rug)
rd.ellipse([140, 508, 860, 690], fill=(244, 232, 222, 120))
rd.ellipse([190, 522, 810, 672], outline=(225, 210, 198, 210), width=5)
img.paste(rug, (0, 0), rug)
d = ImageDraw.Draw(img)

# ---- Làmpara de peu ENCESA al fons dreta ----
d.line([(880, 330), (880, 500)], fill=MADERA, width=7)
d.rounded_rectangle([848, 500, 912, 516], 8, fill=MADERA_OSC)
d.polygon([(852, 330), (908, 330), (922, 276), (838, 276)], fill=DORADO)
halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
hd2 = ImageDraw.Draw(halo)
hd2.ellipse([800, 240, 960, 420], fill=(248, 224, 186, 110))
img.paste(halo, (0, 0), halo)
d = ImageDraw.Draw(img)

# ---- Escriptori de fusta ----
DX, DY, DW, DH = 300, 430, 420, 22  # sobre de l'escriptori
d.rounded_rectangle([DX, DY, DX + DW, DY + DH], 4, fill=MADERA)
d.rectangle([DX, DY + DH, DX + DW, DY + DH + 12], fill=MADERA_OSC)  # vora gruixuda
# potes
d.rectangle([DX + 10, DY + DH + 12, DX + 24, DY + DH + 122], fill=MADERA_OSC)
d.rectangle([DX + DW - 24, DY + DH + 12, DX + DW - 10, DY + DH + 122], fill=MADERA_OSC)
# calaixó tancat al front (amb pom)
d.rounded_rectangle([DX + 120, DY + DH + 14, DX + 300, DY + DH + 60], 4, fill=MADERA_MED)
d.ellipse([DX + 202, DY + DH + 32, DX + 218, DY + DH + 46], fill=MADERA_OSC)

# ---- Papers sobre l'escriptori ----
# dos fulls de mà escampats (queden en part darrere la figura)
for ang, px in ((-7, 440), (5, 512)):
    hoja = Image.new("RGBA", (140, 98), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hoja)
    hd.rounded_rectangle([0, 0, 140, 98], 3, fill=BLANCO, outline=ARENA)
    for ly in (20, 34, 48, 62, 76):
        seg = random.randint(44, 104)
        hd.line([(14, ly), (14 + seg, ly)], fill=(198, 168, 142), width=2)
    hoja = hoja.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(hoja, (px, DY - 94), hoja)
d = ImageDraw.Draw(img)
# full actiu, inclinat, davant la mà
d.polygon([(535, DY - 92), (665, DY - 98), (673, DY - 4), (543, DY + 2)], fill=BLANCO, outline=ARENA)
for ly in range(18, 88, 16):
    seg = random.randint(58, 112)
    d.line([(553, DY - 92 + ly), (553 + seg, DY - 94 + ly)], fill=(198, 168, 142), width=2)

# ---- Sobre tancat amb segell de lacre terracota (sobre l'escriptori) ----
d.polygon([(578, DY - 40), (692, DY - 44), (688, DY + 6), (574, DY + 2)], fill=BLANCO, outline=ARENA)
d.line([(578, DY - 40), (632, DY - 14)], fill=ARENA, width=2)
d.line([(692, DY - 44), (636, DY - 16)], fill=ARENA, width=2)
d.ellipse([620, DY - 26, 636, DY - 10], fill=TERRA)   # lacre
d.ellipse([624, DY - 22, 632, DY - 14], fill=TERRA_LUZ)

# ---- Tassa de te amb vapor (canton dreta, davant del sobre) ----
d.ellipse([668, DY - 28, 716, DY - 2], fill=BLANCO, outline=ARENA, width=3)
d.arc([706, DY - 26, 732, DY - 4], 110, 260, fill=BLANCO, width=5)
d.ellipse([672, DY - 26, 712, DY - 22], fill=DORADO_LUZ)
vapor = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(vapor)
for i, (vx0, vy0) in enumerate([(690, DY - 42), (698, DY - 60), (694, DY - 78)]):
    vd.arc([vx0 - 12, vy0 - 10, vx0 + 12, vy0 + 10], 200 + i * 30, 380, fill=(255, 249, 243, 150), width=3)
img.paste(vapor, (0, 0), vapor)
d = ImageDraw.Draw(img)

# ---- Figura asseguda (d'esquena, tres quarts): jersei salvia, monyo ----
fig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
fd = ImageDraw.Draw(fig)
# ombra de la figura a terra
fd.ellipse([330, 540, 540, 584], fill=(160, 138, 116, 110))
# cadira de fusta darrere la figura
fd.rounded_rectangle([356, 350, 470, 470], 10, outline=MADERA_OSC, width=6)
fd.line([(413, 350), (413, 470)], fill=MADERA_OSC, width=6)
# espatlles arrodonides (jersei)
fd.ellipse([322, 372, 388, 432], fill=SALVIA)
fd.ellipse([442, 372, 508, 432], fill=SALVIA)
# tors: jersei salvia
fd.polygon([(352, 470), (478, 470), (500, 392), (330, 392)], fill=SALVIA)
fd.polygon([(330, 392), (500, 392), (492, 366), (338, 366)], fill=SALVIA_OSC)
# clatell (pell) que connecta cap amb tors
fd.rounded_rectangle([406, 300, 450, 400], 16, fill=PIEL)
# collar del jersei
fd.ellipse([396, 372, 460, 404], fill=SALVIA_OSC)
fd.ellipse([404, 368, 452, 392], fill=SALVIA)
# cap i monyo
fd.ellipse([396, 262, 460, 326], fill=CABELL)
fd.ellipse([404, 252, 452, 300], fill=CABELL)
fd.ellipse([412, 240, 448, 276], fill=CABELL)       # monyo
fd.ellipse([420, 248, 440, 268], fill=(74, 60, 54)) # brill del cabell
# braç dret cap al paper (escriptura)
fd.line([(474, 424), (516, 416)], fill=SALVIA_OSC, width=18)
fd.line([(516, 416), (556, 406)], fill=SALVIA, width=16)
fd.ellipse([548, 396, 566, 412], fill=PIEL)         # mà
fd.line([(558, 402), (582, 398)], fill=CAJAO, width=3)  # bolígraf
img.paste(fig, (0, 0), fig)
d = ImageDraw.Draw(img)

# ---- Pila de sobres no enviats a terra (costat esquerre de l'escriptori) ----
def sobre(x, y, w, h, ang):
    env = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
    ed = ImageDraw.Draw(env)
    x0, y0 = 10, 10
    ed.polygon([(x0, y0), (x0 + w, y0), (x0 + w // 2, y0 + h)], fill=BLANCO, outline=ARENA)
    ed.line([(x0, y0), (x0 + w // 2, y0 + h // 2)], fill=ARENA, width=2)
    ed.line([(x0 + w, y0), (x0 + w // 2, y0 + h // 2)], fill=ARENA, width=2)
    ed.ellipse([x0 + w // 2 - 8, y0 + h // 2 - 8, x0 + w // 2 + 8, y0 + h // 2 + 8], fill=TERRA)
    env = env.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(env, (x, y), env)

sobre(196, 566, 132, 84, -6)
sobre(206, 588, 132, 84, 3)
sobre(190, 604, 132, 84, -2)
d = ImageDraw.Draw(img)

# ---- Planta de salvia gran a l'esquerra ----
d.rounded_rectangle([96, 430, 146, 530], 12, fill=TERRA)
for ang, ln in ((-40, 62), (-12, 84), (16, 94), (44, 66)):
    x2 = 121 + ang
    y2 = 428 - ln
    d.line([(121, 432), (x2, y2)], fill=SALVIA_OSC, width=6)
    d.ellipse([x2 - 11, y2 - 11, x2 + 11, y2 + 11], fill=SALVIA)
    d.ellipse([x2 - 5, y2 - 5, x2 + 5, y2 + 5], fill=SALVIA_CLARA)

# ---- Llum daurada suau del centre (vetlla de nit) ----
grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for x in range(W):
    t = max(0.0, 1 - abs(x - 560) / 640)
    gd.line([(x, 0), (x, H)], fill=(248, 224, 186, int(30 * t ** 1.4)))
img.paste(grad, (0, 0), grad)
d = ImageDraw.Draw(img)

# ---- Vinyeta suau: fosqueix les vores, no el centre ----
vin = Image.new("L", (W, H), 150)
vd2 = ImageDraw.Draw(vin)
vd2.ellipse([50, 40, W - 50, H + 90], fill=255)
vin = vin.filter(ImageFilter.GaussianBlur(80))
img = Image.composite(img, Image.new("RGB", (W, H), (150, 128, 108)), vin)

# ---- Gra subtil ----
random.seed(181208)
noise = Image.effect_noise((W, H), 14).convert("L")
img = Image.composite(Image.blend(img, Image.new("RGB", (W, H), BLANCO), 0.06), img, noise)

# ---- Suavitzat mantenint detall ----
img = img.filter(ImageFilter.SMOOTH)
img.save("public/blog/cartas-que-no-se-envian.png")
img.save("public/blog/cartas-que-no-se-envian.webp", "WEBP", quality=88, method=6)
print("OK: cartas-que-no-se-envian.png/.webp guardados", img.size)
