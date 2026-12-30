from core import *
from s0_intro import *
from s1_strophe1 import *
def bunt(c, tag=0): return grad((["1b1147", "3b1d6e", "7a2e84"], ["10204a", "1d4a7a", "2a8a8a"], ["ff9a5a", "ff6f7d", "a04a9a"])[tag])
def strahlen(im, c, col="ffffff", a=.06, cy=100):
    v = np.asarray(im, float); yy, xx = np.mgrid[0:H, 0:W]; w = np.floor((np.arctan2(yy - cy, xx - 240) + c.t * .15) / (math.pi / 10)) % 2; return Image.fromarray(np.clip(v + w[..., None] * np.array(hx(col)) * (a + .06 * c.k), 0, 255).astype(np.uint8))
def huepfpunkte(im, c, n, r0, n0=0, seed=24):
    g = rnd(seed); P_ = [(240, 104), (140, 104), (340, 104), (44, 104), (436, 104)]
    for i in range(5, n): P_.append(max(((g.uniform(24, 456), g.uniform(34, 170)) for _ in range(24)), key=lambda p: min(math.hypot(p[0] - q[0], (p[1] - q[1]) * 1.3) for q in P_)))
    f = ease(c.dq / .25)
    for i in range(min(n, len(P_)) - 1, -1, -1):
        x, y = P_[i]; u = f if i >= n0 else 1; sx, sy = P_[i % max(1, n0)] if n0 else (240, 100); x, y = lerp(sx, x, u), lerp(sy, y, u); j = abs(math.sin(math.pi * (min(1, c.dq / .62) + (i % 3) * .12))) * r0 * .55; ball(im, x, y - j, r0 * (.8 + .4 * hash_(i + 3) if n > 5 else 1), AMB if i == 0 else BUNT[i % 8], smile=1, blink=blinz(c.t, i), beine=r0 > 7, auf=max(c.m("1"), c.m("2")) if r0 > 7 else 0, lh=(-1.1, -.4), rh=(1.1, -.4))
@sc(24)
def s24(c):
    N = [1, 5, 14, 44, 90]; i = min(4, c.q); im = strahlen(bunt(c), c, a=.05 * min(1, c.l)); im = dissolve(flat("000000"), im, c.ab(c.a, .5)); g = max(.03, c.ab(c.a, .2)); huepfpunkte(im, c, N[i], [44, 34, 20, 13, 11][i] * (g if i == 0 else 1), N[i - 1] if i and c.q == i else 0 if not i else N[i]); return im
def krawatte(d, x, y, r, p=0):
    y += r * .84; [d.polygon([(x, y - r * .02), (x + s * r * .5, y - r * .2), (x + s * r * .44, y + r * .2)], hx("ffffff")) for s in (-1, 1)]; d.polygon([(x - r * .13, y), (x + r * .13, y), (x + p * r * .4 + r * .22, y + r * .75), (x + p * r * .45, y + r), (x + p * r * .4 - r * .22, y + r * .75)], hx("e02b3c")); bx(d, x - r * .15, y - r * .08, r * .3, r * .22, "8e1226")
@sc(25)
def s25(c):
    im = bunt(c, 1); d = D(im); bx(d, 0, 168, W, 40, "123a5a"); si = c.cue("Sinn"); kr = c.cue("Krawatte"); m = max(c.m("1"), c.m("2"))
    ball(im, 130, 118 - c.hop * 2, 42, "f1c7a0", look=(0, .6 if c.t < kr + .3 else 0), auf=m if c.t > kr + .4 else 0, lh=(-1.1, .4), rh=(.25, .85) if c.t < kr + .3 else (1.1, .4), brow=1); d = D(im)
    if c.t >= kr - .15: krawatte(d, 130, lerp(20, 118, c.ab(kr - .15, .15)), 42, c.swing(2) * .5)
    d.pieslice((130 - 44, 118 - 46, 130 + 44, 118 + 26), 200, 340, hx("4a3324")); bx(d, 430, 60, 50, 110, "8a5a5a"); [bx(d, 430 + (j % 2) * 12 + i * 25 - 12, 60 + j * 14, 23, 12, "b87a70") for i in range(3) for j in range(8)]
    bump = c.t - si; x = lerp(230, 401, min(1, (c.t - c.a) / (si - c.a))) if bump < 0 else 401 - 16 * min(1, bump / .2); sq = bump >= 0
    ball(im, x, 132 + (0 if sq else -5 * abs(math.sin(c.t * 9))), 28, "5ee08a", look=(1, 0), geh=0 if sq else math.sin(c.t * 14), smile=1, auf=.6 if sq else .2, lh=(-1.1, .1), rh=(1.1, .1), blink=sq); d = D(im)
    if sq: [el(d, x + math.cos(a + c.t * 5) * 36, 100 + math.sin(a + c.t * 5) * 9, 2.6, 2.6, "ffe066") for a in (0, 1.57, 3.14, 4.71)]
    return im
def thron(d, x, y, n, k=1., col="ffd24a"):                      # Sockel, rotes Polster, Armlehnen, hohe Lehne, Zacken: waechst in 8 Schritten
    T = [(-38, -12, 76, 12, .8), (-32, -22, 64, 10, .9), (-28, -34, 56, 12, 0), (-38, -52, 13, 30, 1), (25, -52, 13, 30, 1), (-24, -66, 48, 32, .85), (-24, -96, 48, 30, .85)]
    def teil(i):
        a, b, w, h, f = T[i]; bx(d, x + a * k, y + b * k, w * k, h * k, dk(col, f) if f else "d8304a"); bx(d, x + a * k, y + b * k, w * k, max(1, 2 * k), "fff3b0" if f else "ff7a8a")
        if i in (5, 6): bx(d, x + (a + 7) * k, y + (b + (7 if i == 6 else 0)) * k, (w - 14) * k, (h - (7 if i == 6 else 0)) * k, "b81f3c")
    [teil(i) for i in (5, 6, 0, 1, 2, 3, 4) if i < n]
    if n > 7: [d.polygon([(x + (j * 16 - 8) * k, y - 96 * k), (x + j * 16 * k, y - 112 * k), (x + (j * 16 + 8) * k, y - 96 * k)], hx(col)) for j in (-1, 0, 1)]; [el(d, x + j * 16 * k, y - 112 * k, 2.5 * k, 2.5 * k, "fff3b0") for j in (-1, 0, 1)]
def mauer(d, x, y, n, k=1., br=5):
    for i in range(n): r, q = divmod(i, br); bx(d, x + (q * 22 - br * 11 + (r % 2) * 8) * k, y - (r + 1) * 13 * k, 21 * k, 12 * k, "b87a70" if i % 3 else "a4665e")
@sc(26)
def s26(c):
    im = Image.new("RGB", (W, H)); im.paste(grad(["4a1b6e", "7a2e84"], 240, H, 6), (0, 0)); im.paste(grad(["10304a", "2a6a8a"], 240, H, 6), (240, 0)); d = D(im); bx(d, 0, 170, 240, 40, "2e1147"); bx(d, 240, 170, 240, 40, "0e2438"); n = c.e + 1; thron(d, 150, 170, n, 1.3); mauer(d, 330, 170, n * 4, 1.15); bx(d, 238, 0, 4, H, "ffffff")
    m = max(c.m("1"), c.m("2")); s = (c.e % 2) * .5; ball(im, 56, 140 - c.hop, 24, "ff5d73", look=(1, -.3), auf=m, rh=(1.2, -.5 + s), lh=(-1.1, .3)); ball(im, 436, 140 - c.hop, 24, "5aa9ff", look=(-1, -.3), auf=m, lh=(-1.2, -.5 + s), rh=(1.1, .3)); return im
def grosse_hand(im, zu=0., col=TUE, dy=0.):                     # Arm kommt aus dem Koerper von Zwei (Mitte 240/82, r 62)
    d = D(im); h = mix(col, "ffffff", .18); s = dk(col, .72); Y = lambda v: v + dy
    dick(d, (184, Y(98)), (126, Y(132)), dk(col, .8), 24); dick(d, (126, Y(132)), (188, Y(162)), h, 26); el(d, 240, Y(166), 76, 21, s); el(d, 240, Y(160), 76, 20, h)
    for i in range(4):
        y = 150 + i * 6; k = (300 + 8 * (1.5 - abs(i - 1.5)), Y(y)); tip = (lerp(k[0] + 58 - 5 * abs(i - 1.5), k[0] - 2, zu), lerp(k[1] - 5, k[1] - 46 + i * 5, zu)); dick(d, (282, k[1] + 1), k, h, 12); dick(d, k, tip, h, 11); ln(d, (k[0], k[1] + 5), (tip[0] - 4, tip[1] + 5), s)
    dick(d, (182, Y(160)), (lerp(158, 176, zu), Y(lerp(132, 116, zu))), h, 14)
@sc(27)
def s27(c):
    st = c.cue("Staub"); q = ease((c.t - c.a) / (st - c.a)); im = weltall(c, 27, 130); k = lerp(1.1, .16, q); d = D(im); v = ease((q - .30) / .35); el(d, 240, 180 + 130 * v, 330 * k + 60 * v, 70 * k, "4a3a78"); z = c.nach("Hand", .4)
    if v > 0: off = 150 * (1 - v); zwei(c, im, 240, 82 + off, 62, look=(0, .9), beine=False, lh=None, rh=(1.1, .3)); grosse_hand(im, z, dy=off)
    d = D(im); y = lerp(180, 156, v); thron(d, 240 - 100 * k - 6, y, 8, k); mauer(d, 240 + 100 * k + 6, y, 32, k); return im
@sc(28)
def s28(c):
    g, k = c.cue("gleich", 0), c.cue("klein"); im = strahlen(bunt(c), c, a=.04); d = D(im); bx(d, 0, 170, W, 40, "2e1147"); m = max(c.m("1"), c.m("2")); a, b = c.ab(g + .1, .4), c.ab(k, .35)
    ball(im, 160, 116, 42, "ffb03b" if a > .5 else "e8a0c0", auf=m, look=(0, -.7) if a < .2 else (.6, 0), lh=(-1.1, .4), rh=(1.1, .4)); ball(im, 320, 116, 42, "ffb03b" if a > .5 else "8fb0c8", auf=m, look=(-.6, 0), lh=(-1.1, .4), rh=(1.1, .1)); d = D(im)
    if a < 1: d.polygon([(116 - 6, 172), (124, 100), (196, 100), (210, 172)], hx("b81f4a")) if a < .1 else None; ball(im, 160, 116, 42, "e8a0c0", auf=m, look=(0, -.7), lh=(-1.1, .4), rh=(1.1, .4), beine=False) if a < .1 else None; d = D(im)
    cx, cy = 160 - 66 * a, 72 + 96 * a * a - 30 * math.sin(math.pi * a); [d.polygon([(cx - 26 + j * 17.3, cy), (cx - 26 + j * 17.3 + 8.7, cy - 24), (cx - 26 + (j + 1) * 17.3, cy)], hx("ffd24a")) for j in range(3)]; bx(d, cx - 26, cy - 2, 53, 10, "ffd24a"); [el(d, cx - 16 + j * 16, cy + 3, 2.5, 2.5, "ff5d73") for j in range(3)]
    an = math.pi / 2 * b; bxx, by = 370, 172; tip = (bxx + math.sin(an) * 110, by - math.cos(an) * 110); ln(d, (bxx, by), tip, "a0703c", 4); d.polygon([(bxx - 12 * math.cos(an) , by - 12 * math.sin(an)), (bxx + 12 * math.cos(an), by + 12 * math.sin(an)), (bxx + 9 + math.sin(an) * 28, by - math.cos(an) * 28 + 9 * math.sin(an)), (bxx - 9 + math.sin(an) * 28, by - math.cos(an) * 28 - 9 * math.sin(an))], hx("e8c060")); return im
def kreis(im, c, n, R1, r, dreh, cy=104, m=0, extra=None, fl=.45, platz_=0.):    # platz_: 0 = n gleiche Plaetze, 1 = Luecke fuer einen mehr
    P_ = []
    for i in range(n): a = math.pi / 2 + lerp((i + .5) / n, (i + 1) / (n + 1), platz_) * 6.2832 + dreh; P_.append((cy + math.sin(a) * R1 * fl, 240 + math.cos(a) * R1, i))
    if extra: P_.append((extra[1], extra[0], 99))
    for y, x, i in sorted(P_): ball(im, x, y - abs(math.sin(math.pi * min(1, c.dq / .62))) * 5, r, "ffffff" if i == 99 else BUNT[i % 8], auf=m, blink=blinz(c.t, i), lh=(-1.25, .0), rh=(1.25, .0), look=((240 - x) / 150, 0))
@sc(29)
def s29(c):
    im = bunt(c, 1); el(D(im), 240, 118, 210, 70, "1a5a80"); q = c.ab(c.a + .1, .7); w = c.ab(c.cue("keiner", 1) - .3, .5); m = max(c.m("1"), c.m("2")); D_ = (c.q + ease(c.dq / .3)) * .10 - .2; a = math.pi / 2 + D_; R1 = 160
    ex = (lerp(490, 240, q), lerp(150, 100, q)) if w == 0 else (lerp(240, 240 + math.cos(a) * R1, w), lerp(100, 100 + math.sin(a) * R1 * .45, w)); kreis(im, c, 9, R1, 17, D_, cy=100, m=m, extra=ex, platz_=w); return im
def vier(c, kn, lo=0):
    im = Image.new("RGB", (W, H)); B_ = [(["20283c", "2c4a50"], "frau"), (["2b1d3c", "6a2f5c"], "kind"), (["22304a", "3d5a80"], "mann"), (["3a2a6c", "8a5a9e"], "alte")]
    for i, (g, w) in enumerate(B_): p = grad(g, 120, H, 6); n = 5 * math.sin(math.pi * min(1, c.dq / .5)) if kn == i or kn < 0 else 0; sterne(p, c.t, 30 + i, 14); bueste(p, 60, 84 + n, 30, WER[w], smile=1, look=(0, .3 if n else 0), blink=n > 3, licht="ffb0e0", neig=c.swing(4) * (-1) ** i * .7, **({"locker": lo} if w == "mann" else {})); im.paste(p, (i * 120, 0))
    d = D(im); [bx(d, i * 120 - 2, 0, 4, H, "ffffff") for i in (1, 2, 3)]; return im
@sc(30)
def s30(c): return vier(c, c.q % 4 if c.q < 4 else -1, c.nach("schwer", .3))
def rauszoom_nacht(c, st):
    if st < 3: return platz(c, duo(c), 1, 1, arme=1.) if st == 0 else vonoben(c, (1.9, .8)[st - 1] * (1.12 - .18 * min(1, c.dq / .6)))
    if st < 5: return stadt(c, (1.7, .6)[st - 3] * (1.08 - .1 * min(1, c.dq / .6)))
    im = weltall(c, 31, 160); erde(im, 240, 101 if st > 5 else 160, 88 if st > 5 else 190, 18 + c.t * .8, sonne=(.75, -.25, -.75), licht=1.5 + .8 * c.k + .5 * c.s); return im
@sc(31)
def s31(c): return rauszoom_nacht(c, c.q)
@sc(32)
def s32(c):
    q = max(0, (c.t - 94.99) / (c.b - 94.99)); im = weltall(c, 31, 160)
    if c.t < 94.99:
        erde(im, 240, 101, 88, 18 + c.t * .8, sonne=(.75, -.25, -.75), licht=1.5 + .9 * c.k + .7 * c.s); a = np.asarray(im).copy(); yy, xx = np.mgrid[0:H, 0:W]; m = np.hypot((xx - 240) / 1.0, yy - 100); a[m > 98] = (20, 42, 58); a[(m > 98) & (m < 106)] = (70, 110, 130); im = Image.fromarray(a); m = max(c.m("1"), c.m("2")); s = c.swing(4) * 6
        eins(c, im, 74 + s, 128, 48, look=(1, -.2), auf=m, rh=(1.1, .1), zu=c.t > 92.8); zwei(c, im, 406 - s, 128, 48, look=(-1, -.2), auf=m, lh=(-1.1, .1), zu=c.t > 92.8); return im
    if q < .42: r = 88 * (1 + (q / .42) ** 2 * 9); erde(im, 240 - r * .10, 101 + r * .55, r, 18, sonne=(.75, -.25, -.75), licht=1.6); return im
    if q < .72: return stadt(c, .6 + ((q - .42) / .3) ** 2 * 9)
    return dissolve(stadt(c, 10), szene(33, SPAN[33][0] + .02), ease((q - .72) / .2))
