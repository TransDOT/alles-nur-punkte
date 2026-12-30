from core import *
from s2_refrain1 import *
@sc(33)
def s33(c):
    im = flat("9fd0d8"); d = D(im); [(ln(d, (x, 0), (x, H), "c2e6ea"),) for x in range(0, W, 24)]; [ln(d, (0, y), (W, y), "c2e6ea") for y in range(0, H, 24)]; bx(d, 150, 8, 180, 164, "e0b050"); sp = grad(["dff4fa", "b0d8e8"], 168, 152, 5); al = min(1, (c.q + ease(c.dq / .3)) / 4); al = max(0, al - .2) * 1.25
    w = dict(skin=mix("f1c7a0", "d8c0ac", al), hair=mix("4a3324", "eeeef4", al), top="6a57b5", legs="2c2f48", kopf="kurz"); bueste(sp, 84, 62, 32, w, smile=1, look=(.3, 0)); dd = D(sp)
    if al > .25: [ln(dd, (84 + s * 15 - 7, 44 + j * 3 - 6), (84 + s * 15 + 7, 44 + j * 3 - 6), dk(w["skin"], .75)) for s in (-1, 1) for j in range(1 + (al > .6))]; [ln(dd, (84 + s * 22, 74), (84 + s * 15, 86), dk(w["skin"], .75)) for s in (-1, 1)]
    if al > .7: el(dd, 84, 104, 22, 16, "eeeef4"); mundz(dd, 84, 70, 27, 0, 1)
    im.paste(sp, (156, 14)); d = D(im); w = c.swing(2); hxx, hy = 240 + 62 * w, 70 + 26 * math.sin(c.t * 5); [ln(d, (hxx - 34 + i * 12, hy - 22), (hxx - 46 + i * 12, hy - 2), "ffffff", 2) for i in range(2)]; bx(d, hxx - 13, hy - 9, 28, 19, "ff8ad8"); dick(d, (hxx + 6, hy + 12), (380, 190), "6a57b5", 24); el(d, hxx + 2, hy + 6, 12, 10, "f1c7a0"); kopf(im, 396, 158, 42, dict(skin="f1c7a0", hair="4a3324", kopf="kurz"), back=True); el(D(im), 396, 226, 78, 34, "6a57b5"); bx(D(im), 150, 172, 180, 8, "f4f4fa"); return im
@sc(34)
def s34(c):
    im = grad(["ffb98a", "f7d9b0"], n=5); haeuser(im, 34, 150, 50, 120, True, 40); d = D(im); bx(d, 0, 146, W, 60, "8a8496"); bx(d, 0, 146, W, 4, "b0aabc"); p = c.cue("plötzlich"); n = 2 * int(np.sum((E8 >= p - .08) & (E8 <= c.t + .02))); L = []
    for i in range(9):
        s = 1 if i % 2 else -1; x = (i * 57 + 20 + s * 10 * c.l) % 520 - 20; w = [WER["frau"], WER["alte"]][i // 4] if i in (3, 5) else irgendwer(i + 80); y = 178 + (i % 3) * 9; L.append((y, x, w, s, i))
    for y, x, w, s, i in sorted(L, key=lambda z: z[0]):
        person(im, x, y, 92, w, look=(s, 0), geh=math.sin(c.t * 7 + i), smile=1 if i % 3 else 0); d = D(im); o = [6, 4, 2, 8, 0, 1, 5, 3, 7][i]
        if o < n: z = c.de if o >= n - 2 else 9; k = 1.3 - .3 * min(1, z / .12); yy = y - 77 + (-9, 5, -2)[i % 3]; ww, hh = 15 * k, 10 * k; ln(d, (x + ww - 7, yy), (x + ww + 3, yy - hh - 9), "ffffff", 2); d.polygon([(x - ww - 3, yy - hh - 3), (x + ww - 5, yy - hh - 3), (x + ww + 4, yy), (x + ww - 5, yy + hh + 3), (x - ww - 3, yy + hh + 3)], hx("3a2418")); ln(d, (x, yy - hh - 12), (x + 5, yy - hh - 2), "ffffff"); d.polygon([(x - ww, yy - hh), (x + ww - 6, yy - hh), (x + ww, yy), (x + ww - 6, yy + hh), (x - ww, yy + hh)], hx("fff7d8")); el(d, x + ww - 7, yy, 2.5, 2.5, "3a2418"); [ln(d, (x - ww + 5, yy - 3 + j * 6), (x + ww - 14, yy - 3 + j * 6), "c0392b" if j == 0 else "9a8258", 2) for j in range(2)]
    return im
def kisten(c, fall=0.):
    im = strahlen(grad(["ffe3a8", "ffb98a"], n=5), c, a=.05, cy=172); d = D(im); bx(d, 0, 172, W, 40, "c9765a"); n = sum(c.t >= x - .02 for x in (102.36, 102.98, 103.62)); y0 = 172 - 27 * n * (1 - fall); r = rnd(35)
    for i in range(n): x = 200 + (r.random() - .5) * 90 * fall; y = 172 - 27 * (i + 1) * (1 - fall) - 12 * fall * (i % 2) - 0; h = 27 * (1 - .55 * fall); bx(d, x - 34, y - (0 if not fall else h * .3), 68, h, ("b07a48", "c98f58", "a06a3c")[i]); bx(d, x - 34, y - (0 if not fall else h * .3), 68, 3, "e8b878"); ln(d, (x - 30, y + h - 3), (x + 30, y + 4), "8a5a34", 2)
    m = max(c.m("1"), c.m("2")); ball(im, 200, y0 - 33 - 6 * fall, 25, "ff5d73", smile=1 if not fall else 0, auf=m if not fall else .7, look=(1, .7 if n else 0) if not fall else (1, 0), lh=(-1.0, .6) if n < 3 else (-1.1, -.6), rh=(1.0, .6) if n < 3 else (1.1, -.6), brow=2); ball(im, 320, 139, 25, "5aa9ff", look=(-1, -.9 + .9 * fall), smile=0 if not fall else 1); d = D(im)
    if 0 < fall < 1: [el(d, 200 + math.cos(a) * 70 * fall, 160 + math.sin(a) * 16, 9 * (1 - fall) + 2, 7 * (1 - fall) + 2, "fff0d8") for a in np.linspace(0, 6.28, 10)]
    return im
@sc(35)
def s35(c):
    T = [102.36, 102.98, 103.62]; n = sum(c.t >= x - .02 for x in T); dt = c.t - T[n - 1] if n else 9; pop = math.sin(min(1, dt / .3) * math.pi) * 7 if dt < .3 else 0; k = kisten(c)
    if n and dt < .16: k = k.transform(k.size, Image.AFFINE, (1, 0, 0, 0, 1, (3 if c.f % 2 else -3)))
    return buero(c, k, tief=26 - 11 * n - pop, look=(1, -.1), smile=1, brow=2 if n > 1 else 1, neig=.5 * c.swing(2), auf=c.m("2") * .8)
@sc(36)
def s36(c):
    q = c.nach("Punkt", .3); im = kisten(c, q)
    return im if c.t < c.cue("Punkt") + .62 else buero(c, im, tief=-7 + 36 * c.ab(c.cue("Punkt") + .75, .5), look=(-.7, .3), smile=-1, brow=0)
@sc(37)
def s37(c):
    im = grad(["ff9a6a", "ffcf90", "ffe3b0"], n=7); d = D(im); el(d, 400, 60, 22, 22, "fff7d8"); bx(d, 0, 128, W, 80, "e8b878"); [ln(d, (x * 37 % 480, 134 + x * 13 % 62), (x * 37 % 480 + 14, 134 + x * 13 % 62), "d8a060") for x in range(40)]; q = c.nach("auf", .7); s = 14 + 74 * q; x, y = lerp(104, 150, q), lerp(184, 128 - s * .55, q); sx = lerp(38, s, q); sy2 = lerp(5, s, q); g = c.nach("Graben", .8)
    el(d, x, y, sx, sy2, "3a1f4a")
    if q > .4: [el(d, x + k * s * .34 - 2, y - s * .2, s * .12, s * .2, "ff5a4a") for k in (-1, 1)]; d.arc((x - s * .4, y - s * .1, x + s * .4, y + s * .4), 10, 170, hx("ff5a4a"), max(1, int(s // 12)))
    gx = lerp(200, 470, g); gy = 158
    if g > 0: d.polygon([(200, gy), (gx, gy - 3), (gx, gy + 9), (200, gy + 12)], hx("7a4a34")); ln(d, (200, gy), (gx, gy - 3), "b07a48", 2)
    if q > .5: dick(d, (x + s * .8, y + s * .2), (gx, gy - 6), "3a1f4a", 16)
    ball(im, 150, 170, 17, "ff5d73", look=(.8, -.8), smile=0, brow=2); return im
def fahne(d, x, y, col, t, h=40, fall=0.):
    if abs(fall) >= .98: return
    a = fall * 1.5; y += 14 * abs(fall); tx_, ty = x + math.sin(a) * h, y - math.cos(a) * h; ln(d, (x, y), (tx_, ty), "e8e0d0", 2); [ln(d, (tx_ + i, ty + 2 * math.sin(t * 8 + i * .35)), (tx_ + i, ty + 13 + 2 * math.sin(t * 8 + i * .35)), col) for i in range(1, 22)]
def lager(c, fall=0., feuer=0.):
    im = grad(["ff9a6a", "ffcf90", "ffe3b0"] if not feuer else ["6a2038", "e0603a", "ffb060"], n=7); d = D(im); bx(d, 0, 118, W, 90, "e8b878" if not feuer else "a85a3c"); d.polygon([(226, 118), (252, 118), (276, 201), (202, 201)], hx("6a3a2c"))
    for j in range(3):
        for i in range(4):
            for s, col in ((-1, "ff5d73"), (1, "5aa9ff")):
                x = 240 + s * (62 + i * 48 + j * 9); y = 124 + j * 25; col2 = mix(col, AMB, fall); d = D(im)
                if i % 2 == 0 and j == 0: fahne(d, x + s * 15, y + 12, col, c.t + i, 46, fall * s)
                ball(im, x, y - c.hop * ((i + j) % 2) * 2, 13 + j * 2, col2, look=(-s, 0), smile=-1 if fall < .5 else 1, brow=2 if fall < .5 else 0, auf=0 if fall < .5 else max(c.m("1"), c.m("2")), blink=blinz(c.t, i * 3 + j), lh=(-1.1, -.3 if fall > .5 else .4), rh=(1.1, -.3 if fall > .5 else .4))
    d = D(im)
    if feuer:
        for i in range(int(26 * feuer)):
            y = 120 + i * 3.2; w = 12 + i; fl = 10 + i * .9 + 8 * abs(math.sin(c.t * 11 + i * 2.1)) + 8 * c.k; xx = 240 + math.sin(i * 2.4) * w * .6; d.polygon([(xx - 9, y), (xx + 3 * math.sin(c.t * 9 + i), y - fl * 1.7), (xx + 9, y)], hx("ff6a2a")); d.polygon([(xx - 5, y), (xx + 2 * math.sin(c.t * 9 + i), y - fl), (xx + 5, y)], hx("ffd24a"))
        glow(im, 240, 150, 150, "ff7a2a", .45 * feuer)
    return im
@sc(38)
def s38(c): return lager(c, feuer=c.nach("brennt", .45))
@sc(39)
def s39(c):
    im = grad(["3a1a3c", "5a2a50"], n=5); d = D(im); d.rounded_rectangle((110, 4, 370, 196), 14, hx("6a4030")); d.rounded_rectangle((122, 14, 358, 190), 10, hx("8ab0c0")); [(el(d, x, y, 6, 6, mix("a07a40", "fff3c0", .45 + .55 * (c.k if i % 2 else c.s))), glow(im, x, y, 20, "ffd890", .35)) for i, (x, y) in enumerate([(x, y) for x in (116, 364) for y in range(20, 200, 32)])]
    T = [112.54, 113.28, 113.78, 114.38]; n = max(0, sum(c.t >= x - .02 for x in T) - 1); u = ease((c.t - T[n]) / .3) if n else 1; G = ["ff5d73", "ffe066", "5ee08a", "a67bff"]; bueste(im, 240, 92, 44, dict(skin="d9b0a0", hair="2b1b2e", top="8a2a4a", legs="000000", kopf="kurz"))
    def maske(x, y, i, r=46): d = D(im); el(d, x, y, r, r * 1.12, dk(G[i], .75)); el(d, x - 2, y - 2, r * .94, r * 1.06, G[i]); [el(d, x + s * r * .38, y - r * .1, r * .2, r * (.16 if i % 2 else .24), "2a1038") for s in (-1, 1)]; d.arc((x - r * .5, y - (r * .1 if i % 2 == 0 else -r * .3), x + r * .5, y + r * (.6 if i % 2 == 0 else .8)), 20 if i % 2 == 0 else 200, 160 if i % 2 == 0 else 340, hx("2a1038"), 5); [el(d, x + s * r * .6, y + r * .3, r * .14, r * .12, dk(G[i], .85)) for s in (-1, 1)]
    maske(240, 92, n)
    if n and u < 1: x = 240 + 190 * u; y = 92 + 60 * u - 40 * math.sin(3.14 * u); maske(x, y, n - 1, 46 * (1 - .2 * u)); el(D(im), x + 34, y + 30, 13, 11, "d9b0a0")
    for i in range(n - (1 if u < 1 else 0)): maske(420, 150 - i * 6, i, 24)
    return im
def reihe(c, schiel):
    im = grad(["7a4a9a", "c06a8a"], n=5); [bueste(im, 48 + i * 96, 82, 32, [irgendwer(3), WER["frau"], irgendwer(11), WER["mann"], irgendwer(19)][i], look=(schiel, 0), smile=0, brow=1 if i % 2 else 0) for i in range(5)]; return im
@sc(40)
def s40(c): s = (1 if c.q % 2 else -1) * min(1, c.dq / .12); return kino(c, reihe(c, s), schiel=s * 1.6)
def punktschrift(s, x, y, p, col, hof):                        # Schrift mit einem Punkt je Schriftfeld ueber dem Punktraster, x = Mitte
    from dotstyle import _F; x -= (len(s) * 6 - 1) * p / 2; AUF.extend((x + (n * 6 + i + .5) * p, y + (j + .5) * p, p * .47, p * 1.25, col, hof) for n, ch in enumerate(s) for i in range(5) for j in range(8) if int(_F[ch][2 * i:2 * i + 2], 16) >> j & 1)
def show(c):
    im = strahlen(grad(["3a1a8a", "c03a8a"], n=6), c, a=.07); d = D(im); W3 = [c.cue("Wer", 0), c.cue("wer", 1), c.cue("wer", 2)]; i0 = sum(c.t >= x - .05 for x in W3) - 1; punktschrift("WER IST HÖHER?", 341, 34, 2.05, "ffe066", "2a1038")
    for i in range(3): on = i == i0; h = (74 if on else 34) if not on else lerp(34, 74, c.ab(W3[i] - .05, .14)); x = 110 + i * 130; bx(d, x - 44, 201 - h, 88, h, BUNT[(i * 2 + 1) % 8]); bx(d, x - 44, 201 - h, 88, 5, "ffffff"); punktschrift("123"[i], 341 + (x - 240) * .557, 26 + (201 - h + 7) * .557, 1.5, "2a1038", BUNT[(i * 2 + 1) % 8]); ball(im, x, 201 - h - 34, 25, ("ff5d73", "5aa9ff", "5ee08a")[i], smile=1 if on else -1, look=(0, 0) if on else ((i0 - i) * .8, -.6), lh=(-1.05, -.7) if on else (-1.1, .5), rh=(1.05, -.7) if on else (1.1, .5), brow=1 if on else 0); d = D(im)
    [el(d, 8 + i * 24, 4, 3, 3, "ffe066" if (c.e + i) % 2 else "8a5a2a") for i in range(20)]; return im
@sc(41)
def s41(c): W3 = [c.cue("Wer", 0), c.cue("wer", 1), c.cue("wer", 2)]; d = min([c.t - x for x in W3 if c.t >= x - .02] or [9]); return wohnzimmer(c, show(c), hopp=20 * math.sin(math.pi * min(1, max(0, d) / .4)))
@sc(42)
def s42(c):
    q = c.nach("Korn", .5); im = weltall(c, 42, 110); k = lerp(1, .42, q); d = D(im); cy = lerp(150, 128, q)
    if q > .02: ex = lerp(570, 384, q); o_ = ex - 384; eins(c, im, ex, 92, 60, look=(-1, .3), beine=False, lh=None, rh=(1.1, .5), brow=1); d = D(im); h_ = mix(AMB, "ffffff", .18); arm_ = dk(AMB, .5); rand = "3a2408"; dick(d, (330 + o_, 112), (304 + o_, 176), rand, 20); dick(d, (330 + o_, 112), (304 + o_, 176), arm_, 14); el(d, 264 + o_, 180, 46, 15, rand); el(d, 264 + o_, 179, 43, 12, h_); [(dick(d, (232 + o_ + i * 2, 178 + i * 4), (200 + o_ + i * 5, 164 + i * 8), rand, 11), dick(d, (232 + o_ + i * 2, 178 + i * 4), (200 + o_ + i * 5, 164 + i * 8), h_, 7)) for i in range(3)]; dick(d, (292 + o_, 172), (300 + o_, 152), rand, 13); dick(d, (292 + o_, 172), (300 + o_, 152), h_, 9)
    x = lerp(240, 238, q); el(d, x, cy + 40 * k, 120 * k, 44 * k, "c98f58"); el(d, x - 8 * k, cy + 34 * k, 104 * k, 34 * k, "f0c884"); [el(d, x + a * k, cy + (26 + b) * k, 4 * k, 3 * k, "ffe8b0") for a, b in ((-70, 6), (60, 10), (20, 26), (-30, 24))]
    for i, (a, h) in enumerate(((-54, 54), (54, 54), (-26, 74), (26, 74))): bx(d, x + (a - 11) * k, cy + (16 - h) * k, 22 * k, h * k, "b8a8d8" if i > 1 else "9a88c0"); d.polygon([(x + (a - 14) * k, cy + (16 - h) * k), (x + a * k, cy + (-8 - h) * k), (x + (a + 14) * k, cy + (16 - h) * k)], hx("e0506a")); bx(d, x + (a - 2) * k, cy + (30 - h) * k, 5 * k, 9 * k, "3a2a5a")
    bx(d, x - 44 * k, cy - 14 * k, 88 * k, 30 * k, "c8b8e8"); r = 19 * k; kn = c.nach("König", .1) - c.nach("König", .1, 0) * c.ab(c.cue("König") + .1, .5); w = 7 * kn * math.sin(c.t * 40); ball(im, x, cy - 32 * k, r, "ffd0a8", brow=2, smile=1, beine=False, auf=.4 * (c.e % 2)); d = D(im); d.polygon([(x - 15 * k + w * k, cy - 48 * k), (x - 17 * k + w * k, cy - 64 * k), (x - 7 * k + w * k, cy - 56 * k), (x + w * k, cy - 68 * k), (x + 7 * k + w * k, cy - 56 * k), (x + 17 * k + w * k, cy - 64 * k), (x + 15 * k + w * k, cy - 48 * k)], hx("ffd24a"))
    if c.t < c.cue("König") + .35: return im
    o = grad(["4a2a5a", "7a4a80"], n=5); d = D(o); [bx(d, x, 0, 3, 160, "5a3668") for x in range(10, W, 30)]; bx(d, 0, 158, W, 50, "5a3040"); schirm(o, im, 226, 24, 212, 114, 9, "6a4030", gl=.5); bx(D(o), 240, 148, 184, 10, "6a4030"); la = .5 + .4 * (c.e % 2); el(D(o), 112, 170, 88, 60, "b05a6a"); bueste(o, 112, 86 - 2 * (c.e % 2), 32, WER["alte"], look=(.8, 0), auf=la, smile=1, licht="ffd0a0", blink=blinz(c.t)); return o
@sc(43)
def s43(c):
    q = c.nach("lächeln", .2); im = grad(["1c3a4c", "28506a"], n=5); d = D(im); w = math.sin(c.t * 12) * .25
    for x, y in [(20 + i * 63, yy) for i in range(8) for yy in (8, 193)]: el(d, x, y, 3, 3, "4a7a90")
    for x, col, wer in ((132, AMB, "1"), (348, TUE, "2")):
        el(d, x, 100, 94, 94, "5a8aa0"); el(d, x, 100, 86, 86, "0a1424"); m = Image.new("RGB", (W, H), (10, 20, 36)); sterne(m, c.t, 43, 80); r = lerp(48, 70, q); ball(m, x, 104, r, col, auf=c.m(wer) * .8, smile=1, blink=blinz(c.t, int(wer)), beine=False, lh=(-.95, .75), rh=(.85, -.75 + w) if wer == "2" else (.95, .75), brow=1 if wer == "1" else 0); dd = D(m)
        if q > .5: [el(dd, x + s * r * .55, 104 + r * .22, r * .15, r * .1, mix(col, "ff5a7a", .45)) for s in (-1, 1)]; el(dd, x, 104 + r * .06, r * .13, r * .09, mix(col, "ffffff", .5))
        k = Image.new("L", (W, H)); ImageDraw.Draw(k).ellipse((x - 86, 14, x + 86, 186), 255); im.paste(m, (0, 0), k); d = D(im); ln(d, (x - 58, 60), (x - 36, 36), "d8f0ff", 4); ln(d, (x - 62, 76), (x - 56, 66), "d8f0ff", 3)
    return im
@sc(44)
def s44(c):
    g, k = c.cue("groß"), c.cue("macht", 1) + .05; im = grad(["7ec8f0", "cfeef0"], n=6); haeuser(im, 44, 150, 20, 60, True, 30); d = D(im); bx(d, 0, 160, W, 50, "8a8496"); a = ease((c.t - c.a) / (g - c.a)); z = min(1, max(0, (c.t - k) / .5)); r = 26 + 62 * a * (1 - ease(z)) + 2 * math.sin(c.t * 14) * a * (z == 0); x = 240 + (90 * math.sin(z * 9) * (1 - z) if 0 < z < 1 else 0); y = 166 - r * 1.27 - (50 * math.sin(3.14 * z) if z else 0)
    for i, px in enumerate((60, 420)): person(im, px, 188, 88, WER["kind"] if i == 0 else irgendwer(4), look=((240 - px) / 200, -.6 + z), auf=.6 * (z == 0) * a, smile=1)
    ball(im, x, y, r, mix("ffcf9a", "ff6a5a", a * (1 - z)), look=(0, -.5) if not z else (0, 0), smile=1 if z == 0 else 0 if z < 1 else 1, brow=2 if z == 0 else 0, auf=.7 if 0 < z < 1 else 0, lh=(-1.1, .2), rh=(1.1, .2)); d = D(im); krawatte(d, x, y, r, 0)
    if 0 < z < 1: [ln(d, (x + r + 4 + i * 7, y - 6 + i * 3), (x + r + 16 + i * 7, y - 9 + i * 5), "ffffff", 2) for i in range(3)]
    return im
