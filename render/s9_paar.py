"""Die beiden, die unten winken: er (rechts, linke Hand oben, Schlafanzug) und sie (links). Beide mit Hoernern."""
from core import *
from s7_outro import *
import s7_outro
HG, HJ = "efc6a4", "f0c4a2"
@functools.lru_cache(1)
def _stoff():                                                    # Schlafanzugstoff: gruene Portale, Kopf mit hellblauen Zacken, Kopf mit braunem Haar
    im = flat("27305e", W, 300); d = D(im)
    for j in range(12):
        for i in range(18):
            x, y, k = i * 30 + (j % 2) * 15 - 5, j * 25 + 8, (i + j * 2) % 3
            if k == 0: el(d, x, y, 8, 8, "3fae3a"); el(d, x, y, 6, 6, "97e64a"); d.arc((x - 4, y - 4, x + 4, y + 4), 20, 290, hx("e6ffb0")); d.point((x, y), hx("e6ffb0"))
            elif k == 1:
                d.polygon([(x - 8, y - 2), (x - 9, y - 7), (x - 5, y - 6), (x - 4, y - 10), (x, y - 7), (x + 4, y - 10), (x + 5, y - 6), (x + 9, y - 7), (x + 8, y - 2), (x + 6, y + 3), (x - 6, y + 3)], hx("a9dcee")); bx(d, x - 5, y - 4, 10, 11, "ead2bc"); [bx(d, x + q, y - 2, 3, 3, "ffffff") for q in (-4, 1)]; [d.point((x + q, y - 1), (20, 20, 30)) for q in (-3, 2)]; bx(d, x - 4, y - 4, 8, 1, "8fc4d8"); bx(d, x - 2, y + 4, 4, 1, "7a4a4a")
            else: el(d, x, y - 2, 7, 6, "7a4e2c"); el(d, x, y + 1, 5, 6, "efc9a4"); [bx(d, x + q, y - 1, 3, 3, "ffffff") for q in (-4, 1)]; [d.point((x + q, y), (20, 20, 30)) for q in (-3, 2)]; bx(d, x - 1, y + 4, 3, 1, "7a4a4a"); bx(d, x - 4, y + 7, 8, 3, "ffd83d")
    return im
def horn(d, x, y, s, k=1.):
    P_ = lambda L, col: d.polygon([(x + s * a * k, y + b * k) for a, b in L], hx(col)); P_([(-7, 4), (7, 4), (12, -5), (13, -20), (7, -12), (-2, -5)], "c01f34"); P_([(-4, 3), (2, 3), (9, -7), (12, -17), (6, -10), (-1, -4)], "ff6a5e")
def auge(d, x, y, iris, zu, w=8, h=6):
    if zu: d.arc((x - w, y - 4, x + w, y + 5), 10, 170, hx("3a2420"), 2); return
    el(d, x, y, w, h, "ffffff"); el(d, x, y, 4.6, 4.8, iris); el(d, x, y, 2, 2.2, "14101a"); bx(d, x + 1, y - 3, 2, 2, "ffffff")
TATTOO = []                                                       # im Dotstyle: je Ziffernpixel ein eigener kleiner Punkt, nur wenn die beiden das ganze Bild fuellen
def unterarm(w):                                                 # linker Unterarm mit offener Hand, Innenseite zu uns, Daumen zum Kopf
    a = Image.new("RGBA", (210, 210), (0, 0, 0, 0)); d = D(a); x, y = 105, 105; sk = hx(HG) + (255,); sch = hx(dk(HG, .82)) + (255,); C_ = lambda q: q
    d.polygon([(x - 11, y), (x + 11, y), (x + 8, y - 64), (x - 8, y - 64)], sk); d.polygon([(x + 6, y), (x + 11, y), (x + 8, y - 58), (x + 4, y - 58)], sch); d.ellipse((x - 11, y - 9, x + 11, y + 11), sk)
    for fx, fl, r in ((-9, 17, -5), (-3, 22, -2), (4, 21, 2), (10, 15, 6)): d.line((x + fx, y - 72, x + fx + r, y - 74 - fl), sk, 6); d.ellipse((x + fx + r - 3, y - 77 - fl, x + fx + r + 3, y - 71 - fl), sk)
    d.line((x - 8, y - 64, x - 21, y - 77), sk, 7); d.ellipse((x - 24, y - 81, x - 18, y - 74), sk); d.rounded_rectangle((x - 12, y - 78, x + 13, y - 57), 6, sk); d.arc((x - 9, y - 74, x + 9, y - 58), 100, 200, sch)
    a = a.rotate(w, Image.NEAREST); r = math.radians(w)          # 666 klein, mitten auf der Innenseite; erst nach dem Drehen gesetzt, damit die Ziffern beim Winken sauber bleiben
    for k in (4, 0, -4):
        px, py = round(x + (k - 39) * math.sin(r)), round(y + (k - 39) * math.cos(r))
        for zy, z in enumerate(("###", "#..", "###", "#.#", "###")):
            for zx, v in enumerate(z):
                if v == "#": TATTOO.append((px - 3 + zy - 105, py + 1 - zx - 105)) if DOT else a.putpixel((px - 3 + zy, py + 1 - zx), hx("2b3350") + (255,))
    return a
def er(c, im, x, y):
    d = D(im); m = Image.new("L", im.size, 0); q = ImageDraw.Draw(m); q.rounded_rectangle((x - 48, y + 45, x + 48, 260), 20, 255); q.polygon([(x - 30, y + 47), (x + 30, y + 47), (x + 12, y + 37), (x - 12, y + 37)], 255); q.line((x + 38, y + 58, x + 72, y + 80), 255, 27); q.ellipse((x + 60, y + 68, x + 85, y + 93), 255); sw = 13 * math.sin(c.t * 9) - 6
    TATTOO.clear(); u = unterarm(sw); s7_outro.TINTE = [(round(x + 73) + a + .5, round(y + 79) + b + .5) for a, b in TATTOO]; im.paste(u, (round(x + 73 - 105), round(y + 79 - 105)), u); st = Image.new("RGB", im.size); st.paste(_stoff(), (0, round(y) - 90)); im.paste(st, (0, 0), m); d = D(im); ln(d, (x + 41, y + 72), (x + 50, y + 82), "1a2148", 2); ln(d, (x, y + 52), (x, 201), "1a2148"); [el(d, x + 4, y + k, 2, 2, "e8ecff") for k in (66, 86, 106)]
    bx(d, x - 11, y + 26, 22, 22, dk(HG, .78)); d.polygon([(x - 22, y + 42), (x - 11, y + 38), (x, y + 53), (x + 11, y + 38), (x + 22, y + 42), (x + 4, y + 62), (x - 4, y + 62)], hx("35407a")); d.polygon([(x - 10, y + 38), (x + 10, y + 38), (x, y + 52)], hx(HG))
    [(el(d, x + s * 31, y + 3, 6, 9, HG), el(d, x + s * 32, y + 4, 3, 5, dk(HG, .82))) for s in (-1, 1)]; ha, ba = "6e5a49", "8a6d55"
    el(d, x, y - 2, 31, 37, ha); el(d, x, y + 5, 29, 34, HG); [el(d, x + s * 13, y - 20, 13, 12, HG) for s in (-1, 1)]; d.polygon([(x - 6, y - 38), (x + 6, y - 38), (x, y - 24)], hx(ha))                     # Geheimratsecken
    d.chord((x - 30, y - 30, x + 30, y + 40), 8, 172, hx(ba)); [el(d, x + s * 13, y + 9, 13, 8, HG) for s in (-1, 1)]; el(d, x, y + 11, 6, 6, HG); [d.point((x + dx, y + dy), hx(dk(ba, .8))) for dx, dy in ((i * 7 % 47 - 23, 19 + i * 5 % 17) for i in range(46)) if (dx / 26) ** 2 + ((dy - 4) / 34) ** 2 < .95]
    lach = c.t % 4 < 3.4; d.chord((x - 10, y + 15, x + 10, y + 30), 5, 175, hx("7a2430")); bx(d, x - 7, y + 23, 14, 2, "ffffff"); d.arc((x - 6, y + 3, x + 6, y + 13), 30, 150, hx(dk(HG, .7)), 2)
    zu = blinz(c.t, 1); [auge(d, x + s * 13, y - 3, "4f92d8", zu, 7, 5) for s in (-1, 1)]; [ln(d, (x + s * 6, y - 15), (x + s * 21, y - 14 - (1 if s > 0 else 0)), "5a4636", 3) for s in (-1, 1)]
    for s in (-1, 1): d.rounded_rectangle((x + s * 13 - 10, y - 10, x + s * 13 + 10, y + 4), 2, None, hx("2a2226"))
    ln(d, (x - 3, y - 6), (x + 3, y - 6), "2a2226"); [ln(d, (x + s * 23, y - 6), (x + s * 30, y - 3), "2a2226", 2) for s in (-1, 1)]; [ln(d, (x + s * 13 - 7, y - 2), (x + s * 13 - 3, y - 7), "ffffff") for s in (-1, 1)] if not zu else None
    [horn(d, x + s * 17, y - 33, s) for s in (-1, 1)]
def pluesch(d, x, y, r, seed):                                   # Teddyfell-Ohr: Schwarz, Gruen, Rosa, mit knubbeligem Rand
    g = rnd(seed); F_ = ("1b1f20", "46604f", "d678ac", "1b1f20", "e59ac2", "2c3a34")
    for a in range(16): w = a / 16 * 6.2832; el(d, x + math.cos(w) * r * .86, y + math.sin(w) * r * .86, 4, 4, F_[(a // 3) % 6])
    el(d, x, y, r * .86, r * .86, "1b1f20")
    for k in range(34): w, q = g.random() * 6.2832, math.sqrt(g.random()) * r * .8; px, py = math.cos(w) * q, math.sin(w) * q; f = F_[int((px * .8 + py * .5 + 40) // 7) % 6]; el(d, x + px, y + py, 3.4, 3, f); d.point((round(x + px - 1), round(y + py - 1)), hx(dk(f, 1.35)))
def sie(c, im, x, y):
    d = D(im); hd, hm, hl = "3a261d", "5c3d2c", "7d5640"; sw, sr, si = "17161d", "2b2934", "0b0a0f"; we = 1.1 * math.sin(c.t * 2.2); wip = 1.5 * c.swing(1)
    for s in (-1, 1): pluesch(d, x + s * 34, y - 37 + wip * s * .5, 16, 5 + s)
    d.rounded_rectangle((x - 45, y + 46, x + 45, 260), 20, hx(sw)); el(d, x, y - 1, 43, 48, sr); el(d, x, y, 42, 47, sw); d.polygon([(x - 40, y + 14), (x + 40, y + 14), (x + 32, y + 60), (x - 32, y + 60)], hx(sw))     # Kapuze
    el(d, x, y + 3, 33, 40, si); ln(d, (x, y - 47), (x, y - 37), sr); d.arc((x - 37, y - 40, x + 37, y + 46), 150, 390, hx(sr))
    bx(d, x - 9, y + 26, 18, 22, dk(HJ, .74)); el(d, x, y + 5, 25, 33, HJ)
    d.polygon([(x - 2, y - 32), (x - 26, y - 20), (x - 31, y + 26), (x - 23, y + 20), (x - 20, y - 8), (x - 2, y - 25)], hx(hm)); d.polygon([(x - 2, y - 32), (x + 25, y - 22), (x + 31, y + 26), (x + 23, y + 18), (x + 21, y - 8), (x - 2, y - 25)], hx(hm))
    for s in (-1, 1):                                            # Haare fallen vorn aus der Kapuze
        for k, (o, col, br) in enumerate(((25, hd, 13), (24, hm, 10), (28, hl, 3), (20, hl, 2))):
            pr = None
            for i in range(11): yy = y + 12 + i * 7; xx = x + s * (o + 4 * math.sin(i * .9 + k * .8) + i * .2) + we * i / 8; dick(d, pr, (xx, yy), col, br) if pr else None; pr = (xx, yy)
        ln(d, (x - 1, y - 30), (x + s * 23, y - 12), hl)
    zu = blinz(c.t, 2)
    for s in (-1, 1):
        auge(d, x + s * 11, y + 1, "94863f", zu, 6, 4.4)
        if not zu: d.chord((x + s * 11 - 7, y - 5, x + s * 11 + 7, y + 7), 200, 340, hx(dk(HJ, .9))); ln(d, (x + s * 11 - 6, y - 2), (x + s * 11 + 6, y - 2), "5a3c30")
        ln(d, (x + s * 5, y - 9), (x + s * 13, y - 11), "5a3c2c", 2); ln(d, (x + s * 13, y - 11), (x + s * 19, y - 8), "5a3c2c"); el(d, x + s * 15, y + 13, 5, 3, mix(HJ, "ff7a6a", .13))
    ln(d, (x - 2, y + 13), (x + 2, y + 13), dk(HJ, .74), 2); d.point((round(x + 19), round(y + 8)), hx("6a4032")); d.point((round(x + 12), round(y + 25)), hx("a87860"))
    d.arc((x - 9, y + 11, x + 9, y + 25), 25, 155, hx("a5605c"), 2); el(d, x, y + 25, 5, 1.6, "d58f86"); [horn(d, x + s * 13, y - 45, s, .7) for s in (-1, 1)]
    px, py = x - 34, y + 92; dick(d, (px - 20, py + 34), (px - 14, py + 12), HJ, 12)                                                             # Controller in der anderen Hand
    d.rounded_rectangle((px - 22, py - 10, px + 22, py + 9), 8, hx("2d2f3a")); [dick(d, (px + s * 16, py + 2), (px + s * 20, py + 15), "2d2f3a", 11) for s in (-1, 1)]; d.rounded_rectangle((px - 7, py - 8, px + 7, py - 1), 2, hx("4a4e5e")); bx(d, px - 16, py - 5, 3, 9, "8b90a4"); bx(d, px - 19, py - 2, 9, 3, "8b90a4"); [el(d, px + 15 + a, py - 1 + b, 1.2, 1.2, f) for a, b, f in ((0, -4, "5ee08a"), (4, 0, "ff5d73"), (0, 4, "5aa9ff"), (-4, 0, "ff8ad8"))]; [el(d, px + s * 7, py + 5, 3.4, 3.4, "14151c") for s in (-1, 1)]
    [dick(d, (px - 24, py - 1 + i * 5), (px - 17, py + i * 5), HJ, 4) for i in range(3)]
def paar(c):
    im = grad(TAG, n=8); haeuser(im, 68, 176, 60, 120, True, 44); w = c.swing(2); k = 2 * abs(w)
    sie(c, im, 178 + 1.5 * w, 84 - k); er(c, im, 268 + 1.5 * w, 80 - 2 * abs(c.swing(2)))
    d = D(im); x, y = 212, 158 - k; dick(d, (x - 10, 215), (x + 8, y + 14), HJ, 15); dick(d, (x - 14, 222), (x - 9, 203), "17161d", 21); [el(d, x - 8 + a, 196 + b, 4, 4, col) for a, b, col in ((0, 0, "b0485a"), (6, -5, "7a8a92"), (-3, -7, "7a8a92"))]; [dick(d, (x + 8, y + 10), (x + 24, y - 2 + i * 6), HJ, 6) for i in range(4)]; el(d, x + 9, y + 10, 10, 11, HJ)      # ihre Hand an seiner Brust
    d.point((x + 17, y + 5), hx("33304a")); [d.point((x + 16 + a, y + 9 + b), hx("33304a")) for a, b in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2))]; [d.point((x + 17 + a, y + 15 + b), hx("33304a")) for a, b in ((0, -1), (0, 0), (0, 1), (0, 2), (-1, 0), (1, 0))]
    return im
s7_outro.kindwinkt = paar
