from core import *
from s3_strophe2 import *
@sc(45)
def s45(c): return lager(c, c.nach("Punkte", .4))
@sc(46)
def s46(c):
    im = grad(["8a93a8", "b8c0d0", "8a93a8"], n=5); d = D(im); [bx(d, x, 0, 2, H, "7a8398") for x in (90, 180, 300, 390)]; bx(d, 0, 0, W, 14, "5a6278"); tx(d, 240, 3, str(3 + c.q), AMB); bx(d, 0, 118, W, 4, "d8dfea"); bx(d, 0, 190, W, 12, "4a5268"); w = c.swing(2); m = max(c.m("1"), c.m("2"))
    for i in range(6): g = i == 4; q = -w if g else w; me = dict(WER["mann"], top=["5a6a9a", "6a6a7a", "4a5a7a", "7a6a8a", "eceaf6", "5a7a8a"][i], skin=HAUT[i % 5] if not g else "f1c7a0", hair=["2b1b2e", "8d8d99", "6b3b1f", "20202c", "4a3324", "c98f3a"][i]); person(im, 50 + i * 76, 198 - c.hop, 150, me, look=(0, 0) if not g else (.4 * w, 0), smile=1 if g else 0, auf=m if g else 0, pendel=q * .8, blink=blinz(c.t, i))
    return im
def kulisse(c, n):
    im = Image.new("RGBA", (W, H)); d = D(im)
    for i, (x, k) in enumerate(((60, .85), (420, .85), (150, 1.1), (330, 1.1), (240, 1.45))): thron(d, x, 176, min(8, max(0, n - i // 2 + 2)), k, ("d8982a", "d8982a", "ffb93a", "ffb93a", "ffd24a")[i])
    if n > 4: m = max(c.m("1"), c.m("2")); ball(im, 240, 108 - c.hop, 21, "ff5d73", auf=m, lh=(-1.2, .5), rh=(1.2, .5), beine=False); d = D(im); [d.polygon([(229 + j * 7.3, 90 - c.hop), (232.6 + j * 7.3, 79 - c.hop), (236.3 + j * 7.3, 90 - c.hop)], hx("fff3b0")) for j in range(3)]
    br = min(W, n * 74)
    for j in range(3): [bx(d, q * 24 - (j % 2) * 12, 201 - 13 * (j + 1), 24, 13, "7a4a48") or bx(d, q * 24 - (j % 2) * 12, 201 - 13 * (j + 1), 23, 12, "b87a70" if (q + j) % 3 else "a4665e") for q in range(int(br // 24) + 1)]
    x = min(440, br - 10); ball(im, x, 142 - c.hop, 15, "5aa9ff", lh=(-.6, -1.2), rh=(.6, -1.2), look=(.6, 0), auf=max(c.m("1"), c.m("2"))); bx(D(im), x - 13, 112 - c.hop, 26, 12, "b87a70"); return im
def abend47(c): return strahlen(grad(["2a1b57", "8a2e84", "ff7a6a"]), c, a=.05)
@sc(47)
def s47(c): im = abend47(c); k = kulisse(c, c.e + 1); im.paste(k, (0, 0), k); return im
@sc(48)
def s48(c):
    s, h = c.cue("Staub"), c.cue("Hand"); q = c.ab(s - .05, .45); k = kulisse(c, 12); im = dissolve(abend47(c), lager(c, 1.), c.ab(s - .12, .16)) if c.t > s - .12 else abend47(c)
    if q < 1:
        wa = max([math.sin((c.t - x) * 30) * max(0, 1 - (c.t - x) / .4) for x in (c.cue("oben"), c.cue("beide")) if c.t >= x] or [0]); hh = max(2, int(H * (math.cos(q * math.pi / 2) - .03 * abs(wa)))); k = k.resize((W, hh), 0); im.paste(k, (0, H - hh), k)
        if q > 0: bx(D(im), 0, H - 4, W, 4, "c98f58")
    if c.t > s + .25:
        u = min(1, (c.t - s - .25) / 1.0); d = D(im); r = rnd(48)
        for i in range(70): x, y = r.random() * W, 201 - r.random() * 50 * (1 - u) - 50 * u; rr = (6 + r.random() * 16) * (1 - u); el(d, x, y, rr, rr * .7, ("fff0d8", "e8d0b0")[i % 2]) if rr > 1 else None
    return im
@sc(49)
def s49(c):
    im = grad(NIGHT); sterne(im, c.t, 49, 120); d = D(im); bx(d, 90, 8, 300, 193, "1a1836"); bx(d, 90, 8, 300, 2, "4a4a80"); src = np.asarray(passt(duo(c, flat("20123a"), 1.25), 36, 17).convert("RGB"), float); r = rnd(49, c.q); n = 0
    for y in range(17):
        for x in range(36): v = src[y, x]; on = v.max() > 90; co = tuple(np.clip(v * 1.15, 0, 255).astype(int)) if on else ("ffcf70" if r.random() < .05 else "2c2a55"); bx(d, 96 + x * 8, 14 + y * 11, 6, 8, co)
    haeuser(im, 50, 201, 30, 90, False, 30) if False else None; [bx(d, x, 201 - h, 44, h, "100f26") for x, h in ((0, 90), (46, 60), (392, 74), (438, 110))]; [bx(d, x + 5 + (j * 11) % 34, 201 - h + 8 + (j * 17) % (h - 10), 3, 4, "ffcf70") for x, h in ((0, 90), (46, 60), (392, 74), (438, 110)) for j in range(8)]; return im
@sc(50)
def s50(c):
    im = bunt(c, 0); a = np.asarray(im, float).copy(); yy, xx = np.mgrid[0:H, 0:W]; n = min(4, c.q + 1); P_ = [(240, 100)] + [(240 + math.cos(k * 1.0472) * 74, 100 + math.sin(k * 1.0472) * 60) for k in range(6)] + [(240 + math.cos(k * .5236 + .26) * 160, 100 + math.sin(k * .5236 + .26) * 84) for k in range(12)]; Z = P_[:[1, 7, 13, 19][n - 1]]
    for i, (x, y) in enumerate(Z): d_ = np.hypot(xx - x, yy - y); R1 = 60 * (min(1, c.dq / .3 + .2) if i >= [0, 1, 7, 13][n - 1] else 1); f = (d_ < R1) * .13 + (np.abs(d_ - R1) < 1.3) * .75; a += f[..., None] * np.array(hx(BUNT[i % 8]))
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); m = max(c.m("1"), c.m("2")); [ball(im, x, y - c.hop, 12, BUNT[i % 8], auf=m, blink=blinz(c.t, i)) for i, (x, y) in enumerate(Z)]; return im
@sc(51)
def s51(c):
    im = ubahn(c); d = D(im); w = c.swing(2); L = [irgendwer(3), irgendwer(12), WER["frau"], irgendwer(21), irgendwer(33)]; p = c.nach("Punkt", .25)
    for i in range(8): x = 30 + i * 60; ln(d, (x, 10), (x + 9 * w, 34), "e8e0d0", 2); d.ellipse((x + 9 * w - 7, 33, x + 9 * w + 7, 47), None, hx("ffd24a"), 2)
    for i, m in enumerate(L):
        x = 56 + i * 92; f = i == 2; bueste(im, x, 104 + (3 * abs(w) if i % 2 else 3 - 3 * abs(w)), 28, m, neig=w * .8, look=(0, .9 * (1 - p)) if f else (0, 0), smile=1, zu=not f, licht="8fd0ff" if f else None, auf=0 if f else (max(c.m("1"), c.m("2")) if i % 2 else 0))
    d = D(im); d.rounded_rectangle((224, 164, 256, 204), 4, hx("0c0c16")); bx(d, 227, 168, 26, 36, "7a5aff"); glow(im, 240, 170, 40, "8a7aff", .5); return im
@sc(52)
def s52(c):
    a, m = c.a, c.cue("mehr"); T = [Q[c.q0 + i] for i in range(8)]; st = sum(c.t >= x - .02 for x in T) - 1
    if c.t < m - .02:
        if st < 1: return stadt(c, .7)
        im = weltall(c, 52, 180, dx=-c.l * 3); k = (c.t - a) / (m - a)
        if st < 3: erde(im, 240, 101, (88, 30)[st - 1] * (1 - .1 * c.dq), 14, licht=1); return im
        d = D(im); z = 1 if st == 3 else .62; sx = 96 if st == 3 else 150; glow(im, sx, 100, 90 * z, "ffb050", .9); el(d, sx, 100, 20 * z, 20 * z, "fff2c4")
        for i, (R1, col, r, an) in enumerate(((44, "c8a890", 1, 2.2), (68, "f0d8a0", 2, .9), (100, "8fc4ff", 2, .12), (134, "ff8a5a", 1, 5.6), (205, "e8c8a0", 6, .55), (275, "e8d8a0", 5, 6.0))): d.ellipse((sx - R1 * z, 100 - R1 * .42 * z, sx + R1 * z, 100 + R1 * .42 * z), None, hx("2a3a66")); x, y = sx + math.cos(an) * R1 * z, 100 + math.sin(an) * R1 * .42 * z; el(d, x, y, r * z, r * z, col) if i != 2 else punkt(im, x, y)
        return im
    im = weltall(c, 52, 180, dx=-20); u = max(0, 1 - (c.t - m) / .8); punkt(im, 240, 66, halo=1.3); glow(im, 240, 66, 9 + 20 * u, "5aa0ff", .35 + .55 * u); return im
def dunkelplatz(c, an, aus):                                                     # an: Leinwandinhalt oder None, aus: Zahl erloschener Lichter
    im = grad(["0a0b22", "17184a", "3a2a6c"]); d = D(im); sterne(im, c.t, 6, 90, hell=.4 if aus < 4 else .8, h=90); haeuser(im, 21, 150, 60, 128, False, 34); return im
@sc(53)
def s53(c):
    T = [152.50, 153.15, 153.80, 154.44, 155.09]; st = sum(c.t >= x - .02 for x in T) - 1; q = c.ab(c.a, .55); src = weltall(c, 52, 180, dx=-20); punkt(src, 240, 66, halo=1.3); d = D(src); el(d, 240, 66, 4, 4, "8fc4ff"); glow(src, 240, 66, 24, "5aa0ff", .6)
    im = platz(c, src, 1, 1); v = np.asarray(im, float).copy(); lw = v[10:122, 114:366].copy()    # Lichter gehen gruppenweise aus
    if st >= 1: v[:140, :114] *= .16
    if st >= 2: v[:140, 366:] *= .16
    if st >= 3: v[128:] *= .22
    v[10:122, 114:366] = lw; im = Image.fromarray(v.astype(np.uint8)); d = D(im); pl = ease((c.t - 154.72) / .22); bx(d, 352, 124, 13, 13, "c8c8d8"); [bx(d, 355 + j * 5, 128, 2, 4, "20202c") for j in (0, 1)]; px = 366 + 40 * pl; zx = 412 + 12 * pl
    [ln(d, (px + 10 + j * 3, 131 + 10 * math.sin(j / 16 * 3.14)), (px + 13 + j * 3, 131 + 10 * math.sin((j + 1) / 16 * 3.14)), "0a0a14", 3) for j in range(16)]; bx(d, px, 125, 13, 11, "f4f1ff"); [bx(d, px - 6, y, 6, 2, "c8c8d8") for y in (127, 132)] if pl > .1 else None
    ball(im, zx, 152, 25, TUE, look=(-.9, -.3), auf=c.m("2"), lh=((px + 8 - zx) / 25, (131 - 152) / 25), rh=(1.1, .3), smile=1); d = D(im)
    if q < 1: z = lerp(1.95, 1, q); w, h = W / z, H / z; im = im.resize((W, H), 0, (240 - w / 2, max(0, 66 - h / 2) if z > 1 else 0, 240 + w / 2, max(0, 66 - h / 2) + h if z > 1 else H))
    return im
@sc(54)
def s54(c):
    im = flat("000000")
    if c.t < 156.36: return im
    im = grad(["04050e", "0a1030", "141a4a"], n=6); im = dissolve(flat("000000"), im, c.ab(156.36, 1.4)); d = D(im); X, Y, b, g = __import__("core")._st(55, 130, 120)
    for i, T in enumerate((156.37, 157.02, 157.68)):
        for j in range(i * 43, (i + 1) * 43):
            if c.t > T - .02 + (j % 43) * .012: el(d, X[j], Y[j], (b[j] > .8) * 1.2, (b[j] > .8) * 1.2, mix("ffffff", "b5c8ff", b[j])); 
        if c.t > T - .02: x, y = ((140, 50), (330, 36), (236, 74))[i]; punkt(im, x, y, "ffffff"); glow(im, x, y, 7 + 12 * max(0, 1 - (c.t - T) / .4), "9ab8ff", .6)
    return im
