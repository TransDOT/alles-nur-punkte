from core import *
from s0_intro import *
@sc(12)
def s12(c):                                                                     # Orbit, Notizbuch
    im = weltall(c, 21, 160); erde(im, 240, 544, 372, 10 + c.l * 1.2, tilt=.9); d = D(im); d.rounded_rectangle((-30, 118, 510, 140), 10, hx("31566a")); d.rounded_rectangle((-30, 122, 510, 146), 10, hx("1c3a4c")); [el(d, 20 + i * 40, 132, 3, 3, mix("2a5a66", "ffe08a", .3 + .7 * c.k)) for i in range(12)]
    w = c.swing(2); eins(c, im, 176, 82, 36, look=(.3, .6) if c.t > c.cue("Notizbuch") - .3 else (.7, 0), lh=(-.55, .75), rh=(.75, .7 + .08 * math.sin(c.t * 9)), beine=False); zwei(c, im, 304, 82, 36, look=(-.8, .3), smile=1, beine=False, lh=(-1.05, .7), rh=(1.05, .7)); d = D(im)
    for x, col in ((176, AMB), (304, TUE)):
        for s in (-1, 1): fx = x + s * 14 + w * s * 5; ln(d, (x + s * 13, 116), (fx, 141 - w * s * 3), dk(col, .62), 5); el(d, fx + 3, 143 - w * s * 3, 9, 5, mix(col, "ffffff", .18))
    q = c.nach("Notizbuch", .25); bw = 4 + 20 * q
    if q < .05: bx(d, 196, 92, 15, 21, "8a3a34"); bx(d, 196, 92, 3, 21, "5a2420"); bx(d, 201, 97, 7, 4, "ffd98a"); return im
    d.polygon([(182 - bw, 100), (182, 104), (182 + bw, 100), (182 + bw, 122), (182, 126), (182 - bw, 122)], hx("fff7e0")); ln(d, (182, 104), (182, 126), "a05a3a", 2); ln(d, (182 - bw, 123), (182, 127), "a05a3a", 2); ln(d, (182, 127), (182 + bw, 123), "a05a3a", 2)
    if q > .9: [ln(d, (182 + s * 5, 107 + i * 4), (182 + s * (5 + min(14, max(0, (c.t - c.cue("Notizbuch")) * 12 - i * 9 - (s > 0) * 27))), 106 + i * 4), "6a5a88") for i in range(3) for s in (-1, 1)]
    return im
@sc(13)
def s13(c):                                                                     # Kreuzung durchs Fernrohr
    im = flat("5c7a56"); d = D(im); bx(d, 0, 70, W, 60, "4b4c5e"); bx(d, 205, 0, 70, H, "4b4c5e"); [bx(d, x, 99, 14, 2, "e8dca0") for x in range(0, W, 26) if not 200 < x < 275]; [bx(d, 239, y, 2, 12, "e8dca0") for y in range(0, H, 22) if not 66 < y < 130]
    for x in range(208, 272, 10): bx(d, x, 60, 5, 8, "d8d8e0"); bx(d, x, 132, 5, 8, "d8d8e0")
    r = rnd(13); [(el(d, x, y, 11, 11, "3f6a42"), el(d, x - 2, y - 3, 7, 7, "5c9a55")) for x, y in [(r.integers(0, 480), r.integers(0, 201)) for _ in range(60)] if not (185 < x < 295 or 50 < y < 150)]
    g = c.q % 2
    for i in range(16):
        v = 60 + r.random() * 50; o = r.random() * 560; s = 1 if i % 2 else -1; x = (o + s * v * c.l) % 560 - 40; y = 84 if s < 0 else 116; bx(d, x, y - 5, 18, 10, BUNT[i % 8]); bx(d, x + 5, y - 4, 7, 8, dk(BUNT[i % 8], .5))
    for i in range(70): a = r.random() * 6.28; o = r.random() * 400; x = (o + math.cos(a) * 26 * c.l) % W; y = (r.random() * 201 + math.sin(a) * 20 * c.l) % H; el(d, x, y - (c.hop if i % 2 else 0), 2.6, 2.6, BUNT[i % 8]); d.point((x - 1, y - 1), (255, 255, 255))
    for x, y in ((198, 62), (282, 138)): bx(d, x - 5, y - 9, 10, 20, "16161e"); el(d, x, y - 4, 3, 3, "ff4a4a" if g else "4a1a1a"); el(d, x, y + 5, 3, 3, "1a4a2a" if g else "4aff7a")
    yy, xx = np.mgrid[0:H, 0:W]; cx = 210; m = np.hypot(xx - cx, yy - 100); a = np.asarray(im).copy(); a[m > 94] = (10, 12, 22); a[(m > 94) & (m < 100)] = (70, 90, 110); im = Image.fromarray(a); d = D(im); ln(d, (cx - 94, 100), (cx + 94, 100), "223040"); ln(d, (cx, 6), (cx, 194), "223040")
    q = c.nach("viel", .3) * .5; zwei(c, im, 406, 104, 42, look=(-1, 0), lh=(-.62, .3), rh=(.62, .3), brow=0, beine=True); return im
@sc(14)
def s14(c):
    im = grad(["3a1030", "6a1f48", "3a1030"], n=6); r = rnd(14); d = D(im); [el(d, (r.random() * 480 + c.l * 8) % 480, r.random() * 201, 1 + r.random() * 3, 1 + r.random() * 3, "8a3560") for _ in range(60)]
    st = min(3, c.q // 2); u = ease(min(1, (c.t - Q[min(len(Q) - 1, c.q0 + st * 2)]) / .4)); n = 2 ** st; pos = {1: [(0, 0)], 2: [(-1, 0), (1, 0)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 8: [(x, y) for x in (-3, -1, 1, 3) for y in (-1, 1)]}[n]; alt = {1: [(0, 0)], 2: [(0, 0)] * 2, 4: [(-1, 0), (1, 0)] * 2, 8: [(-1, -1), (-1, 1)] * 2 + [(1, -1), (1, 1)] * 2}[n]; R0 = {1: 62, 2: 52, 4: 40, 8: 34}[n]
    for i, (p, a) in enumerate(zip(pos, alt)):
        x = 240 + lerp(a[0], p[0], u) * R0 * 1.12; y = 100 + lerp(a[1], p[1], u) * R0 * 1.12; rr = R0 * (1 + .05 * c.k); el(d, x, y, rr + 4, rr + 4, "ffb7c9"); el(d, x, y, rr, rr, "f0809f"); kugel(im, x, y, rr * .55, "ffcf9a"); d = D(im); augen(d, x, y, rr * .55, blink=blinz(c.t, i)); mundz(d, x, y, rr * .55, 0, 1)
    return im
def baby(im, c, zu):
    d = D(im); y = 96 + 2 * math.sin(c.t * 2)
    for s in (-1, 1): hy = lerp(190, 126, zu); d.polygon([(240 + s * 240, 230), (240 + s * 210, 160), (240 + s * 96, hy + 6), (240 + s * 60, hy + 34), (240 + s * 170, 230)], hx("c98a62"))
    el(d, 240, y + 34, 74, 34, "e9e4ff"); el(d, 240, y + 40, 74, 30, "cfc6f2"); kopf(im, 240, y - 6, 36, dict(skin="ffd0a8", hair="a86a3a", kopf="x"), zu=False, blink=True, smile=1); d = D(im); d.arc((228, y - 52, 250, y - 34), 120, 380, hx("a86a3a"), 3); [el(d, 240 + s * 26, y + 26, 8, 7, "ffd0a8") for s in (-1, 1)]
    for s in (-1, 1): [(dick(d, (240 + s * 98, lerp(182, 122, zu) + i * 11), (240 + s * (50 + abs(i - 1) * 4), lerp(178, 112, zu) + i * 11), "8a5638", 13), dick(d, (240 + s * 98, lerp(182, 122, zu) + i * 11), (240 + s * (50 + abs(i - 1) * 4), lerp(178, 112, zu) + i * 11), "e0a87e", 9)) for i in range(4)]
@sc(15)
def s15(c):
    im = grad(["ffb98a", "e07a8a", "8a4a88"]); z = c.nach("tragen", .45); baby(im, c, z)
    if c.t < c.cue("verletzlich") - .1: return im
    return hand_handy(c, im, smile=1, auf=0)
@sc(16)
def s16(c):
    im = grad(["2a3148", "46506e"], n=6); d = D(im); bx(d, 0, 168, W, 40, "232a3e"); bx(d, 300, 22, 110, 146, "8a5a3c"); bx(d, 306, 28, 98, 134, "a8714a"); el(d, 355, 66, 36, 36, "f4ecd8"); el(d, 355, 66, 32, 32, "ffffff"); a = c.q * math.pi / 6 * 3; ln(d, (355, 66), (355 + math.sin(a) * 26, 66 - math.cos(a) * 26), "20202c", 3); ln(d, (355, 66), (355 + math.sin(a / 12) * 16, 66 - math.cos(a / 12) * 16), "20202c", 3); bx(d, 296, 104, 16, 30, "1a1420"); bx(d, 326, 118, 58, 24, "1a1420"); bx(d, 318, 146, 80, 12, "6a4028")
    adv = c.q // 2 + (ease(c.dq / .4) if c.q % 2 == 0 and c.q else 1 if c.q else 0) - (1 if c.q else 0); adv = max(0, adv)            # Schlange rueckt alle zwei Schlaege auf
    for k in range(7, -1, -1):
        x = 268 - (k - adv) * 58
        if not -40 < x < 320: continue
        w = WER["mann"] if k == 1 else irgendwer(k + 60); vorn = abs(x - 268) < 8; st = c.q % 2 == 1; ge = math.sin(c.t * 16) * (0 < adv % 1 < 1); person(im, x, 186 - (0 if vorn else 2 * abs(c.swing(2))), 104, w, look=(1, 0), rh=(.26, -.02) if vorn and st else (.26, .14), lh=(-.05, .28), geh=ge * .7, smile=0, blink=blinz(c.t, k)); d = D(im)
        if not vorn: el(d, x + 40, 134, 7, 7, "f4ecd8"); an = c.t * 3 + k; ln(d, (x + 40, 134), (x + 40 + 4 * math.sin(an), 134 - 4 * math.cos(an)), "20202c"); ln(d, (x + 40, 134), (x + 43, 134), "20202c")
    pe = 13 * c.swing(2); ln(d, (440, 40), (440 + pe, 104), "d8b060", 3); el(d, 440 + pe, 108, 9, 9, "ffd24a"); bx(d, 424, 34, 32, 8, "8a5a3c")
    for gx, gy, gr, s_ in ((36, 34, 24, 1), (76, 52, 17, -1.4)): [dick(d, (gx, gy), (gx + math.cos(c.t * s_ + q * math.pi / 5) * gr, gy + math.sin(c.t * s_ + q * math.pi / 5) * gr), "56688e", 5) for q in range(10)]; el(d, gx, gy, gr * .82, gr * .82, "56688e"); el(d, gx, gy, gr * .26, gr * .26, "2a3148")      # zehn kurze Zaehne: bleibt auch klein ein Zahnrad
    u = min(1, c.dq / .5); el(d, lerp(290, 304, u), 116, 6 * (1 - u) + 1, 6, "f4ecd8")
    for j in range(c.q + 1):
        tj = c.t - Q[c.q0 + j]
        if j % 2: y = min(150, 142 + tj * 90); el(d, 330 + j * 9, y if tj < .3 else 150, 5, 5 if tj < .3 else 2, "ffd24a"); glow(im, 330 + j * 9, y, 14, "ffd24a", max(0, .8 - tj * 2))
    return im
@sc(17)
def s17(c):
    im = grad(["7ec8f0", "bfe6f2"], n=6); d = D(im); bx(d, 0, 140, W, 70, "6fae5a"); bx(d, 30, 40, 150, 104, "f0d8b8"); d.polygon([(18, 44), (105, 0), (192, 44)], hx("b8574a")); bx(d, 60, 70, 34, 34, "8fc4e8"); bx(d, 122, 84, 34, 60, "8a5a3c"); n = min(3, c.q); w = [92, 66, 44, 28][n]; y = 184
    q = c.nach("heimlichen", .2); person(im, 400, 188 - 0 * q, 120, irgendwer(5), look=(-1, 0) if q > .5 else (1, -.2), smile=-1 if q > .5 else 0, brow=2 if q > .5 else 0); d = D(im); [el(d, 330 + i * 22, 150 + (i % 2) * 4, 18, 26, "3f7a42") for i in range(9)]; bx(d, 316, 150, 180, 60, "3f7a42"); [el(d, 330 + i * 17, 158 + (i % 3) * 14, 5, 5, "5c9a55") for i in range(9)]
    if q > .5: kopf(im, 400, 188 - 120 + 17, 17, irgendwer(5), look=(-1, .1), smile=-1, brow=2)
    person(im, 176, 190, 116, irgendwer(9), look=(.8, .6), auf=.8, lh=(.2, .08), rh=(.24, .02)); d = D(im)
    for j in range(n): ww = [92, 66, 44][j]; bx(d, 250 - ww / 2 - (n - j) * 3, y - ww * .3, ww, ww * .3, dk(BUNT[(j * 3 + 6) % 8], .75))
    x, yy = 250, y - 10 * n - w * .7; bx(d, x - w / 2, yy, w, w * .7, BUNT[(n * 3 + 6) % 8]); bx(d, x - w * .07, yy, w * .14, w * .7, "ffe066"); bx(d, x - w * .56, yy - 4, w * 1.12, max(4, w * .16), mix(BUNT[(n * 3 + 6) % 8], "ffffff", .25)); el(d, x - w * .14, yy - 7, w * .14, 5, "ffe066"); el(d, x + w * .14, yy - 7, w * .14, 5, "ffe066")
    p = max(0, 1 - c.dq / .4); r = rnd(17, n)
    for i in range(14): a = r.random() * 6.28; s = (1 - p) * 60 + 10; d.point((x + math.cos(a) * s, yy + math.sin(a) * s * .7), (255, 255, 255)); el(d, x + math.cos(a) * s, yy + math.sin(a) * s * .7, 2 * p, 2 * p, "fff3b0")
    return im
def buehne(c, auf=1.):
    im = grad(["1a0a1c", "3a1230"], n=5); d = D(im); bx(d, 0, 160, W, 50, "8a5434"); [ln(d, (240 + (x - 240) * .7, 160), (x * 1.0 + (x - 240) * .5, 201), "6a3e28") for x in range(-100, 600, 40)]; glow(im, 240, 90, 170, "ffb060", .5 + .2 * c.k); return im
def vorhang(im, q):
    d = D(im); w = lerp(242, 52, q)
    for s in (0, 1):
        for i in range(10): x = i * w / 10; xx = x if s == 0 else W - x - w / 10; bx(d, xx, 0, w / 10 + 1, 201, "a01c38" if i % 2 else "7c142c")
    bx(d, 0, 0, W, 16, "c02a46"); [el(d, 20 + i * 40, 16, 20, 10, "c02a46") for i in range(12)]; [el(d, 20 + i * 40, 26, 3, 3, "ffd24a") for i in range(12)]
@sc(18)
def s18(c):
    im = buehne(c); d = D(im); T = ["", "Dr.", "Prof.", "Chef"]
    for i, (x, h) in enumerate(((118, 10), (200, 22), (282, 34), (364, 46))):
        bx(d, x - 38, 172 - h, 76, h + 30, ("6a57b5", "8a6ad0", "a67bff", "ffd24a")[i]); bx(d, x - 38, 172 - h, 76, 4, "ffffff"); person(im, x, 172 - h, 56, irgendwer(i + 20), look=(1 if i < 3 else 0, -.7 if i < 3 else 0), smile=1 if i == 3 else -1, brow=1 if i == 3 else 0); d = D(im); hh = 6 + i * 9; ky = 172 - h - 56; bx(d, x - 7 - i * 2, ky + 4 - hh, 14 + i * 4, hh, "35489a"); bx(d, x - 13 - i * 2, ky + 3, 26 + i * 4, 3, "6a80d8"); bx(d, x - 7 - i * 2, ky - 1, 14 + i * 4, 2, "e02b3c")
    vorhang(im, c.nach("Theater", .55)); return im
@sc(19)
def s19(c):
    q = c.nach("Fäden", .5); im = buehne(c); d = D(im); hy = lerp(-90, 38, q); k = 1 - min(1, c.dq / .2)
    for s, i in ((-1, 31), (1, 34)):
        x = 240 + s * (62 - 10 * k); y = 184 + 18 * q; w = irgendwer(i); hand = (-s * (.16 + .08 * k), -.1 - .1 * k); person(im, x, y, 96, w, look=(-s, 0), smile=-1, brow=2, geh=k * s, lh=hand if s > 0 else (-.2, .1), rh=hand if s < 0 else (.2, .1)); d = D(im); sh = (x - s * (96 * .11 + 96 * abs(hand[0])), y - 62 + hand[1] * 96); ln(d, sh, (sh[0] - s * 44, sh[1] - 26 - 12 * k * (1 if c.q % 2 else -1)), "e8f0ff", 3)
        bx(d, x - 9, y - 106, 18, 9, "ffd24a"); [d.polygon([(x - 9 + j * 7, y - 106), (x - 6 + j * 7, y - 112), (x - 3 + j * 7, y - 106)], hx("ffd24a")) for j in range(3)]
        if q > 0:
            l2, r2 = (hand if s > 0 else (-.2, .1)), (hand if s < 0 else (.2, .1)); sy_ = y - 96 * .64
            for px, py, tx2 in ((x - 10.6 + l2[0] * 96, sy_ + l2[1] * 96, x - 40), (x + 10.6 + r2[0] * 96, sy_ + r2[1] * 96, x + 40), (x, y - 112, x)): ln(d, (px, py), (tx2, hy + 4), mix("c8b8e0", "ffffff", max(0, 1 - (c.t - c.cue("Fäden")) * 1.5)))
            bx(d, x - 46, hy, 92, 7, "b07a48"); bx(d, x - 4, hy - 9, 8, 24, "8a5a34")
    if k > .3: el(d, 240, 96, 9 * k, 9 * k, "fff3b0"); glow(im, 240, 96, 40, "ffd24a", k)
    vorhang(im, 1); return im
def wiese(c):
    im = grad(["7ec8f0", "cfeef0"], n=6, h=H); d = D(im); el(d, 60, 160, 260, 62, "7fb86a"); el(d, 430, 164, 260, 66, "74ad60"); bx(d, 0, 120, W, 90, "6aa856"); r = rnd(20)
    for i in range(4): cx = (i * 150 + 40 + c.t * (9 + i * 3)) % 580 - 50; cy = 22 + i % 3 * 20; [el(d, cx + a, cy + b, q, q * .62, "f6fcff") for a, b, q in ((-17, 3, 13), (0, -3, 17), (18, 3, 12))]
    bx(d, 0, 120, W, 90, "6aa856")
    for i in range(90): x, y = r.integers(0, W), 122 + int(r.random() ** .7 * 78); ln(d, (x, y), (x + 1 + math.sin(c.t * 2 + x) * 1.2, y - 4), "8cc878")
    return im
def streit(im, c, wer): 
    for s, i, wo in ((-1, 71, "l"), (1, 72, "r")):
        z = wer == wo; w1 = c.swing(2) * s; person(im, 240 + s * 110 - s * (5 * max(0, w1) + (8 if z else 0)), 172 - 3 * abs(w1), 104, irgendwer(i), look=(-s, 0), auf=.8 if z else .5 * max(0, w1), smile=-1, brow=2, lh=(-.3, .02) if s > 0 and z else (-.2, .1 - .16 * w1), rh=(.3, .02) if s < 0 and z else (.2, .1 + .16 * w1))
@sc(20)
def s20(c):
    im = wiese(c); d = D(im); q = c.ab(c.a, 1.25); d.polygon([(239, 122), (241, 122), (241 + 5 * q, 122 + 80 * q), (239 - 5 * q, 122 + 80 * q)], hx("ffffff")); [bx(d, 236 + 9 * math.sin(c.t * 30 + i), 118 + 78 * q + i * 2, 2, 2, "ffffff") for i in range(5)] if q < 1 else None; bx(d, 236, 112 + 78 * q, 8, 14, "ffe0f0") if q < 1 else None; m, dd = c.cue("mein"), c.cue("dein"); streit(im, c, "l" if m - .15 <= c.t < dd - .1 else "r" if c.t >= dd - .1 else ""); d = D(im)
    x = 150 + c.u * 190
    for i in range(3): el(d, x + i * 8, 191 - abs(math.sin(c.t * 16 + i)) , 5, 4, "3a1f1a")
    [ln(d, (x + i * 6 - 2, 194), (x + i * 6 - 4 + 3 * math.sin(c.t * 20 + i * 2), 199), "3a1f1a") for i in range(4)]; ln(d, (x + 19, 188), (x + 24, 183), "3a1f1a"); d.point((x + 18, 189), (255, 255, 255)); return im
def latte(d, x, y, h, col="f4ecd8", u=1.):
    h = h * u
    if h > 3: bx(d, x - 6, y - h, 13, h, col); d.polygon([(x - 6, y - h), (x, y - h - 7), (x + 6, y - h)], hx(col)); bx(d, x + 4, y - h, 3, h, dk(col, .8))
@sc(21)
def s21(c):
    im = wiese(c); D(im).polygon([(239, 122), (241, 122), (246, 201), (234, 201)], hx("ffffff")); streit(im, c, ""); d = D(im); L = []
    for s in (-1, 1): L += [(240 + s * 110 + k * 16, 190, s) for k in (-4, 4, -3, 3, -2, 2, -1, 1, 0)]
    L = [L[i // 2 + (i % 2) * 9] for i in range(18)]; s16 = c.e * 2 + (c.de > .163); n = (s16 + 1) * 2
    for i, (x, y, s) in enumerate(L):
        if i < n: u = ease(min(1, (c.de % .163) / .1 + .3)) if i >= n - 2 else 1; latte(d, x, y, 70, u=u)
    for s in (-1, 1):
        m_ = min(9, n // 2); X_ = 240 + s * 110; li, re_ = (m_ + 1) // 2, m_ // 2
        for y in (138, 168):
            if m_ >= 8: bx(d, X_ - 70, y, 141, 6, "d8ccb0")
            else: bx(d, X_ - 70, y, li * 16 - 3, 6, "d8ccb0") if li > 1 else None; bx(d, X_ + 71 - re_ * 16 + 3, y, re_ * 16 - 3, 6, "d8ccb0") if re_ > 1 else None
    return im
@sc(22)
def s22(c):
    st = min(3, c.q); g = [None, 1, 2, 3][st]
    if st == 0: src = szene(21, SPAN[21][1] - .06).crop((30, 0, 231, 201))
    elif st == 1: src = stadt(c, 1.5)
    else: src = weltall(c, 22, 120); erde(src, 240, 100, 150 if st == 2 else 70, 10)
    im = grad(["0b1524", "12283a", "0b1524"], n=8); d = D(im); cx, cy, rr = 330, 96, 88; el(d, cx, cy, rr + 9, rr + 9, "31566a"); el(d, cx, cy, rr + 4, rr + 4, "0a121c"); s = passt(src, 2 * rr, 2 * rr); m = Image.new("L", s.size); ImageDraw.Draw(m).ellipse((0, 0, 2 * rr - 1, 2 * rr - 1), 255); im.paste(s, (cx - rr, cy - rr), m); d = D(im)
    dick(d, (166, 112), (236, 100), "b8894a", 20); dick(d, (150, 114), (176, 110), "8a6434", 13); eins(c, im, 92, 118, 46, look=(1, -.1), rh=(1.5, -.05), lh=(-1.1, .4)); d = D(im)
    q = c.nach("ohne", 1.2); bxs = (40 + 16 * q * math.sin((c.t - c.cue('ohne')) * 1.5), 122 - 100 * q); w = 14; d.polygon([(bxs[0] - w, bxs[1] - 6), (bxs[0], bxs[1] - 2), (bxs[0] + w, bxs[1] - 8), (bxs[0] + w, bxs[1] + 10), (bxs[0], bxs[1] + 15), (bxs[0] - w, bxs[1] + 11)], hx("fff7e0")); ln(d, (bxs[0], bxs[1] - 2), (bxs[0], bxs[1] + 15), "a05a3a", 2); return im
@sc(23)
def s23(c):
    p, n = c.cue("Punkt"), c.cue("nicht"); x, y = 240, 100
    if c.t < p: im = weltall(c, 22, 190); r = 70 * (1 - ease((c.t - c.a) / (p - c.a))) + 1.6; erde(im, x, y, r, 10); return im
    im = dim(weltall(c, 22, 190), 1 - c.ab(n - .05, .2)); punkt(im, x, y, halo=1.3); glow(im, x, y, 9 + 16 * max(0, 1 - (c.t - p) / .4), "5aa0ff", .3 + .6 * max(0, 1 - (c.t - p) / .4)); return im

def _platzblick(c, im): return platz(c, im, 1, 1)
ZUS[13] = (1.30, lambda c, im: wohnzimmer(c, im, hopp=5 * abs(c.swing(2))))
ZUS[16] = (1.30, lambda c, im: buero(c, im, look=(1, .1), auf=.5, smile=-1, brow=2, neig=.3 * c.swing(2)))
ZUS[21] = (1.10, _platzblick)
