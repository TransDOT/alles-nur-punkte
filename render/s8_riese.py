"""Ein uebergalaktisches Wesen untersucht den Staub auf seiner Hand. Refrain 1 faehrt hinein
(Hand, Staubkorn, Universum, Milchstrasse, Erde), Refrain 3 faehrt denselben Weg zurueck. Ersetzt Szene 27 und 62."""
from core import *
from s6_refrain3 import *
HD = ["150f38", "2a2068", "44349a", "6a55c8", "9d8cf0"]
@functools.lru_cache(1)
def _netz():
    g = rnd(88); K = [np.zeros(3)]
    while len(K) < 150:
        p = g.uniform(-1, 1, 3)
        if np.linalg.norm(p) < .97 and min(np.linalg.norm(p - q) for q in K) > .13: K.append(p)
    K = np.array(K); P_, C_ = [], []
    for i, a in enumerate(K):
        for j in np.argsort(np.linalg.norm(K - a, axis=1))[1:4]:
            n = 190; u = g.random(n)[:, None]; e = np.sin(np.pi * u) * .035 * g.normal(0, 1, 3); P_.append(a + (K[j] - a) * u + e + g.normal(0, .008, (n, 3))); C_.append(np.tile([.62, .30, .95], (n, 1)) * (.4 + g.random((n, 1)) * .8))
        n = 90; P_.append(a + g.normal(0, .02, (n, 3))); C_.append(np.tile([1.3, .85, .55], (n, 1)))
    return np.concatenate(P_), np.concatenate(C_)
def netz(im, cx, cy, R0, dreh, hell=1.):                         # sichtbares Universum: Galaxienfaeden in einer Kugel
    p, c = _netz(); ca, sa = math.cos(dreh), math.sin(dreh); x, z = p[:, 0] * ca + p[:, 2] * sa, p[:, 2] * ca - p[:, 0] * sa; w, h = im.size
    X, Y = np.round(cx + x * R0).astype(int), np.round(cy + p[:, 1] * R0).astype(int); ok = (X >= 0) & (X < w) & (Y >= 0) & (Y < h); idx = Y[ok] * w + X[ok]; f = c[ok] * (.65 + .35 * z[ok, None])
    acc = np.stack([np.bincount(idx, f[:, i], w * h) for i in range(3)], -1).reshape(h, w, 3) * min(1.4, max(.25, (R0 / 130) ** 1.1)); acc = acc * .8 + cv2.GaussianBlur(acc, (0, 0), 2.2) * 1.1; lu = acc.max(-1, keepdims=True); v = acc / np.maximum(lu, 1e-6) * (1 - np.exp(-lu)) * hell; v = np.floor(v * 14 + BT[:h, :w, None] * .9) / 14
    im.paste(Image.fromarray(np.clip(np.asarray(im, float) + v * 255, 0, 255).astype(np.uint8)))
def riese(c, s, froh=0., zu=0.):
    """Wesen beugt sich ueber die offene Hand. s = Massstab, Fixpunkt ist das Staubkorn in der Handmitte."""
    im = grad(["05040f", "0e0a2a", "1a1040"], n=7); sterne(im, c.t, 88, 150); fx, fy = 240, 138 - 38 * ease(math.log(max(1, s)) / 2.5); T = lambda x, y: (fx + (x - 240) * s, fy + (y - 138) * s); d = D(im); at = 1.5 * math.sin(c.t * 2)
    if s < 6:                                                    # Koerper: eine Kugel aus Sternenhimmel
        r = 104 * s; x, y = T(240, 34 + at); glow(im, x, y, r * 1.25, "6a4ae0", .55); d = D(im); dick(d, T(312, 70), T(392, 122), HD[1], 37 * s); dick(d, T(312, 70), T(392, 122), HD[2], 31 * s); el(d, x, y, r, r, HD[3]); el(d, x + r * .015, y + r * .02, r * .975, r * .975, HD[1]); el(d, x + r * .06, y + r * .08, r * .88, r * .88, HD[0]); g = rnd(89)
        for i in range(190):
            a, q = g.random() * 6.2832, math.sqrt(g.random()) * .93; p = (x + math.cos(a) * q * r, y + math.sin(a) * q * r); d.point((round(p[0]), round(p[1])), mix(HD[1], ("ffffff", "ffd8f0", "a8c8ff")[i % 3], .3 + .7 * g.random()))
        for i, (a, b, k) in enumerate(((-.62, .1, .13), (.60, -.02, .16), (.1, -.42, .1))): galaxie(im, x + a * r, y + b * r, max(6, k * r), i * 2., 1., i * 1.3 - .5, .9)
        d = D(im); bl = False
        for k in (-1, 1):
            ex, ey = x + k * r * .30, y + r * .30; glow(im, ex, ey, r * .34, "8fe8ff", .5); d = D(im)
            if bl or froh > .5: d.arc((ex - r * .15, ey - r * .12, ex + r * .15, ey + r * .16), 180, 360, hx("d8f8ff"), max(2, int(r * .04)))
            else: el(d, ex, ey, r * .15, r * .17, "d8f8ff"); el(d, ex - k * r * .03, ey + r * .07, r * .075, r * .085, "1a1040"); el(d, ex - k * r * .03 - r * .025, ey + r * .045, r * .022, r * .022, "ffffff")
        if froh > .3: d.arc((x - r * .17, y + r * .34, x + r * .17, y + r * .62), 20, 160, hx("d8f8ff"), max(2, int(r * .03)))
        else: el(d, x, y + r * .56, r * .05, r * .04 + r * .02 * max(c.m("1"), c.m("2")), "d8f8ff")
    w = lambda v: max(1, v * s); G_ = [((-26, 125), (-82, 116), 15), ((-32, 134), (-94, 131), 16), ((-32, 144), (-92, 147), 16), ((-25, 153), (-79, 162), 14), ((10, 158), (-20, 180), 16)]   # vier Finger nach links, Daumen nach vorn
    U, HG = (392, 122), (284, 140); x, y = T(240, 138); P = lambda q: T(240 + q[0], q[1])
    dick(d, T(*U), T(*HG), HD[1], w(37)); el(d, x, y, 50 * s, 32 * s, HD[1]); [dick(d, P(a), P(b), HD[1], w(br + 4)) for a, b, br in G_]        # erst alle Konturen, dann alle Flaechen: eine Hand aus einem Guss
    dick(d, T(*U), T(*HG), HD[3], w(31)); el(d, x, y, 47 * s, 29 * s, HD[3])
    for a, b, br in G_:
        p1, p2 = P(a), P(b); dick(d, p1, p2, HD[3], w(br)); q = math.hypot(p2[0] - p1[0], p2[1] - p1[1]); nx, ny = (p2[1] - p1[1]) / q * br * s * .34, (p1[0] - p2[0]) / q * br * s * .34
        for v in (.42, .72): m = lerp(p1[0], p2[0], v), lerp(p1[1], p2[1], v); ln(d, (m[0] - nx, m[1] - ny), (m[0] + nx, m[1] + ny), HD[2], max(1, int(s)))
        el(d, p2[0], p2[1], w(br * .27), w(br * .27), HD[4])
    el(d, x, y, 35 * s, 19 * s, mix(HD[3], HD[4], .35))
    for a0, a1, dx, dy, rx, ry in ((200, 330, 2, 12, 33, 15), (195, 300, 8, 20, 34, 17)): p = T(240 + dx, 138 + dy); d.arc((p[0] - rx * s, p[1] - ry * s, p[0] + rx * s, p[1] + ry * s), a0, a1, hx(HD[2]), max(1, int(1.2 * s)))
    g = rnd(90); glow(im, x, y - 2 * s, min(260, 30 * s), "ffd8a0", .5); d = D(im)   # der Staub
    for i in range(80):
        a, q = g.random() * 6.2832, abs(g.normal(0, 9)); px, py = 240 + math.cos(a) * q * 1.5, 137 + math.sin(a) * q * .7; k = .35 + g.random() * .55; f = .45 + .55 * abs(math.sin(c.t * (2 + g.random() * 4) + i)); p = T(px, py); col = mix(HD[3], ("fff0c0", "ffb0d8", "a8e0ff", "ffd24a", "e8785a")[i % 5], f)
        if math.hypot(px - 240, py - 138) > 2.2: el(d, *p, k * s, k * s, col)
    el(d, x, y, max(.7, 1.2 * s), max(.7, 1.2 * s), "1c1440"); [d.point((round(x + a), round(y + b)), (190, 225, 255)) for a, b in ((0, 0), (1, 0), (0, 1), (1, 1))] if s < 4 else None
    if zu >= .5: [finger(*q) for q in L + da]
    return im
def reise(c, L, froh=0., zu=0.):                                 # L = ln(Massstab): 0 Hand, 5.4 Universum, 8.4 Milchstrasse, 11.4 Erde
    s = math.exp(L); st = lambda a, b: ease((L - a) / (b - a)); im = riese(c, s, froh, zu) if L < 4.3 else flat("03020a"); f = st(2.3, 4.2)
    if f > 0: im = dim(im, 1 - f, hx("03020a"))
    if 1.5 < L < 8.6: R0 = 1.2 * s; netz(im, 240, 100 if L > 2.5 else 138 - 38 * ease(L / 2.5), min(R0, 6000), c.t * .25, st(1.5, 3.) * (1 - st(6.7, 8.4)))
    if L > 6.4: sterne(im, c.t, 12, int(190 * st(6.4, 9)))
    if 6. < L < 11: galaxie(im, 240 + .021 * s, 100 - .005 * s, .058 * s, .5 + c.t * .05, hell=st(6., 7.2) * (1 - st(9.3, 10.9)))
    if L > 9: r = .00092 * s; glow(im, 240, 100, 12 + r * 1.3, "5aa0ff", .7 * st(9, 10)); erde(im, 240, 100, r, 10 + (c.t - c.a) * 4) if r > 1.5 else punkt(im, 240, 100, halo=1.3)
    return im
def fahrt(t, K):                                                 # weich durch Stuetzpunkte (Zeit, L)
    for (a, x), (b, y) in zip(K, K[1:]):
        if t < b: return lerp(x, y, ease((t - a) / (b - a)))
    return K[-1][1]
def r27(c): st, h = c.cue("Staub"), c.cue("Hand"); return reise(c, fahrt(c.t, [(c.a, 0), (c.a + .95, .14), (st - .05, 5.2), (st + .2, 5.5), (h - .22, 8.25), (h - .08, 8.45), (h + .2, 11.3), (c.b, 11.42)]))
def r62(c):
    st, h = c.cue("Staub"), c.cue("Hand"); L = fahrt(c.t, [(c.a, 11.42), (c.a + .45, 11.3), (c.a + .85, 8.4), (c.a + 1.0, 8.25), (st - .1, 5.5), (st + .1, 5.2), (h - .05, .12), (c.b, 0)]); im = reise(c, L, 1. if c.t > h - .1 else 0)
    z = c.t - h
    if L > 10.5 or z > 0:                                         # Konfetti: erst um die Erde, dann aus der Hand
        d = D(im); g = rnd(62); y0 = 100 if z < 0 else 138; zz = c.l + .15 if z < 0 else z
        for i in range(130): a = g.random() * 6.2832 if z < 0 else -math.pi / 2 + g.normal(0, .8); v = g.uniform(60, 200); x, y = 240 + math.cos(a) * v * zz * 1.4, y0 + math.sin(a) * v * zz + (0 if z < 0 else 120 * zz * zz); bx(d, x, y, 2, 2, BUNT[i % 8])
    return im
SC[27], SC[62] = r27, r62
