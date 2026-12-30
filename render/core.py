"""Zeichenbasis: Zeitdaten, Farben, Figuren, Planeten, Buehnenbilder. Alles im Raster 480 x 201 (Bild) + Balken."""
import json, math, os, re, functools
import numpy as np, cv2, dotstyle
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageColor
_gr = ImageColor.getrgb; ImageColor.getrgb = lambda c: _gr('#' + c if re.fullmatch('[0-9a-f]{6}', c) else c)   # Farben ohne Raute
R = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(R)
W, H, FPS, DUR = 480, 201, 25, 258.2
J = lambda n: json.load(open(f"{P}/analysis/{n}", encoding="utf-8"))
KAR, B = J("karaoke.json"), J("beats.json")
E8 = np.array(B["achtel_s"]); Q = E8[::2]
norm = lambda s: re.sub(r"[\W_]+", "", s).lower()
WORDS = [(norm(w), t) for _, _, _, ws in J("schnitte.json") for w, t in ws]
def _scenes():
    out = []
    for l in open(f"{P}/plan/DREHBUCH.md", encoding="utf-8"):
        m = re.match(r"\| (\d+) \| (\d+):([\d.]+)–(\d+):([\d.]+) \|", l)
        if m: g = m.groups(); out.append((int(g[0]), int(g[1]) * 60 + float(g[2]), int(g[3]) * 60 + float(g[4])))
    return out
SCENES = _scenes(); SPAN = {n: (a, b) for n, a, b in SCENES}
# ---- Musik ----
LEISE = [(0, 16.9), (149.6, 211.5), (254.6, 999)]
def _env(name):
    v = np.array(B[name]); v = v / np.percentile(v, 95); v[v < .45] = 0
    return [(t, min(1, x)) for t, x in zip(E8, v) if x and not any(a <= t < b for a, b in LEISE)]
_K, _S = _env("kick"), _env("snare")
def _p(L, t, dec):
    return max([x * math.exp(-(t - q) / dec) for q, x in L if 0 <= t - q + .02 < .6] or [0])
@functools.lru_cache(64)
def puls(t): return _p(_K, t, .13), _p(_S, t, .11)
def seit(t, arr=Q):
    i = int(np.searchsorted(arr, t + .02)) - 1
    return i, (t - arr[i] if i >= 0 else 9)
def mund(t, wer):
    for z in KAR:
        if z["start"] - .1 <= t <= z["t"][-1] + .4 and wer in z["stimme"]:
            i = int(np.searchsorted(z["t"], t + .02)) - 1
            if i < 0: return 0
            a = z["text"][max(0, i - 2):i + 1].lower(); d = t - z["t"][i]
            if d > .35: return 0
            return .95 if any(c in "aäoö" for c in a) else .6 if any(c in "eiuü" for c in a) else .2
    return 0
class C:
    def __init__(s, n, t):
        s.n, s.t = n, t; s.a, s.b = SPAN[n]; s.u = min(1, max(0, (t - s.a) / (s.b - s.a))); s.l = t - s.a
        s.k, s.s = puls(round(t, 3)); s.q0 = int(np.searchsorted(Q, s.a - .05)); i, s.dq = seit(t); s.q = max(0, i - s.q0)
        s.e0 = int(np.searchsorted(E8, s.a - .05)); s.e = max(0, seit(t, E8)[0] - s.e0); s.de = seit(t, E8)[1]
        s.f = int(round(t * FPS)); s.hop = 1 if s.s > .35 else 0
    def cue(s, w, nth=0):
        L = [t for x, t in WORDS if x.startswith(norm(w)) and s.a - .4 <= t < s.b + .1]
        if len(L) <= nth: raise KeyError(f"Szene {s.n}: Wort {w!r} #{nth} nicht gefunden")
        return L[nth]
    def ab(s, x, dur=.3): return ease((s.t - x) / dur)          # 0..1 ab Zeitpunkt x
    def nach(s, w, dur=.3, nth=0): return s.ab(s.cue(w, nth), dur)
    def m(s, wer): return mund(s.t, wer)
    def swing(s, per=2):                                        # -1..1, eine Pendelbewegung je `per` Viertel
        i, d = seit(s.t); L = Q[min(i + 1, len(Q) - 1)] - Q[i] if i >= 0 else .64
        return math.sin(math.pi * 2 * ((i + min(1, d / max(L, .1))) / per))
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, u): return a + (b - a) * u
# ---- Farbe / Raster ----
def _bay(n):
    if n == 1: return np.zeros((1, 1))
    b = _bay(n // 2); return np.block([[4 * b, 4 * b + 2], [4 * b + 3, 4 * b + 1]])
BAY = (_bay(8) + .5) / 64; BT = np.tile(BAY, (70, 70))
hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)) if isinstance(s, str) else tuple(int(v) for v in s)
def mix(a, b, u): a, b = hx(a), hx(b); return tuple(int(round(lerp(x, y, min(1, max(0, u))))) for x, y in zip(a, b))
def dk(c, f): return tuple(min(255, int(v * f)) for v in hx(c))
AMB, TUE, WEI = hx("ffb03b"), hx("3fdccb"), hx("f4f1ff")
NIGHT = [hx(x) for x in ("070713", "0d1030", "1b1a4a", "33276a")]
@functools.lru_cache(256)
def _grad(cols, w, h, n):
    cols = np.array([hx(c) for c in cols], float); y = np.linspace(0, 1, h)[:, None] * np.ones((1, w))
    pal = np.stack([np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(cols)), cols[:, i]) for i in range(3)], -1)
    return pal[np.clip((y * (n - 1) + BT[:h, :w]).astype(int), 0, n - 1)].astype(np.uint8)
def grad(cols, w=W, h=H, n=10): return Image.fromarray(_grad(tuple(cols), w, h, n))
def flat(c, w=W, h=H): return Image.new("RGB", (w, h), hx(c))
def D(im): d = ImageDraw.Draw(im); d.fontmode = "1"; return d
def glow(im, x, y, r, col, a=.7, st=6):
    x0, y0, x1, y1 = [int(v) for v in (max(0, x - r), max(0, y - r), min(im.width, x + r + 1), min(im.height, y + r + 1))]
    if x1 <= x0 or y1 <= y0 or a <= 0: return
    yy, xx = np.mgrid[y0:y1, x0:x1]; g = np.clip(1 - np.hypot(xx - x, yy - y) / r, 0, 1) ** 1.6 * a
    g = np.floor(g * st + BT[y0:y1, x0:x1]) / st
    p = np.asarray(im.crop((x0, y0, x1, y1)), float) + g[..., None] * np.array(hx(col))
    im.paste(Image.fromarray(np.clip(p, 0, 255).astype(np.uint8)), (x0, y0))
def dim(im, f, col=(0, 0, 0)): return im if f >= 1 else Image.blend(flat(col, im.width, im.height), im, max(0, f))
def dissolve(a, b, u):
    m = BT[:a.height, :a.width] < u; return Image.fromarray(np.where(m[..., None], np.asarray(b), np.asarray(a)).astype(np.uint8))
def el(d, x, y, rx, ry, c, **k):
    if rx < .6 or ry < .6: d.point((round(x), round(y)), hx(c)); return
    d.ellipse((round(x - rx), round(y - ry), round(x + rx), round(y + ry)), hx(c), **k)
def bx(d, x, y, w, h, c, **k):
    if w >= 1 and h >= 1: d.rectangle((round(x), round(y), round(x + w - 1), round(y + h - 1)), hx(c) if c is not None else None, **k)
def ln(d, a, b, c, w=1): d.line((round(a[0]), round(a[1]), round(b[0]), round(b[1])), hx(c), int(max(1, w)))
def dick(d, a, b, c, w):                                        # Linie mit runden Enden
    ln(d, a, b, c, w)
    if w >= 3: el(d, *a, w / 2 - .5, w / 2 - .5, c); el(d, *b, w / 2 - .5, w / 2 - .5, c)
FN = functools.lru_cache(16)(lambda s=8: ImageFont.truetype(f"{R}/font/PressStart2P.ttf", s))
def tx(d, x, y, s, c=WEI, z=8, mid=True):
    if mid: x -= len(s) * z / 2
    for i, ch in enumerate(s): zeichen(d, round(x) + i * z, round(y), ch, hx(c), z)
def zeichen(d, x, y, ch, c, z):                                 # Schrift hat verkleinerte Umlaut-Versalien: Punkte selbst setzen
    if ch in "ÄÖÜ": e = z // 8; d.text((x, y), {"Ä": "A", "Ö": "O", "Ü": "U"}[ch], c, FN(z)); [d.rectangle((x + a * e, y - 2 * e, x + (a + 2) * e - 1, y - e - 1), c) for a in (1, 4)]
    else: d.text((x, y), ch, c, FN(z))
def rnd(*k): return np.random.default_rng(abs(sum(int(v) * p for v, p in zip(k, (7919, 104729, 1299709, 15485863)))) + 11)
# ---- Sterne, Warp, Milchstrasse ----
@functools.lru_cache(16)
def _st(seed, n, h): r = rnd(seed); return r.integers(0, W, n), r.integers(0, h, n), r.random(n), r.integers(0, 4, n)
def sterne(im, t, seed=1, n=170, dx=0, dy=0, hell=1., h=H):
    d = D(im); X, Y, b, g = _st(seed, n, h)
    for x, y, v, k in zip(X, Y, b, g):
        z = v ** 3 * .85 + .15; f = z * hell * (1 if math.sin(t * (1.1 + v) * 2 + k * 9) > -.6 else .55)
        p = (int(x + dx * z) % im.width, int(y + dy * z) % min(h, im.height)); d.point(p, mix(im.getpixel(p), ("ffe9c4", "cfe0ff", "ffffff", "b5c8ff")[k], f))
def warp(im, u, seed=3, cx=240, cy=100, col="bcd4ff"):
    r = rnd(seed); d = D(im); s = math.sin(math.pi * min(1, max(0, u)))
    for i in range(330):
        a = r.random() * 6.2832; v = r.random(); q = ((v + u * 1.6) % 1) ** 2 * 300 + 6; L = 2 + q * .55 * s
        c = mix("0a1030", ("ffffff", col, "7fa0ff")[i % 3], .25 + q / 260)
        ln(d, (cx + math.cos(a) * q, cy + math.sin(a) * q * .8), (cx + math.cos(a) * (q + L), cy + math.sin(a) * (q + L) * .8), c)
@functools.lru_cache(1)
def _gal():
    g = rnd(77); n = 95000; r = g.exponential(.27, n); r = r[r < 1.05]; n = len(r); arm = g.integers(0, 4, n) * math.pi / 2
    sp = g.normal(0, 1, n) * (.13 + .22 * np.exp(-r * 6)) / np.maximum(r, .12) * .55; inarm = g.random(n) < .66
    th = np.where(inarm, arm + 3.1 * np.log(r + .07) + sp, g.random(n) * 6.2832)
    nb = 26000; rb = np.abs(g.normal(0, .085, nb)); tb = g.random(nb) * 6.2832; zb = g.normal(0, .045, nb)
    x = np.r_[r * np.cos(th), rb * np.cos(tb) * 1.7]; y = np.r_[r * np.sin(th), rb * np.sin(tb)]; z = np.r_[g.normal(0, .012, n), zb]
    blue = np.array([.50, .68, 1.0]); warm = np.array([1., .80, .50]); mixu = np.clip(r / .42, 0, 1)[:, None]
    col = warm * (1 - mixu) + blue * mixu; hii = (g.random(n) < .018) & inarm & (r > .2); col[hii] = [1.5, .45, .75]
    ph = np.mod(th - 3.1 * np.log(r + .07) + .30, math.pi / 2); dust = (ph < .22) & (r > .13) & (r < .8); w = np.where(dust, .10, 1.) * (.55 + g.random(n) * .9)
    return np.c_[x, y, z], np.r_[col * w[:, None], np.tile(warm, (nb, 1)) * .85]
def galaxie(im, cx, cy, R0, dreh=0., kipp=1.08, roll=-.38, hell=1.):
    p, c = _gal(); ca, sa = math.cos(dreh), math.sin(dreh); x = p[:, 0] * ca - p[:, 1] * sa; y = p[:, 0] * sa + p[:, 1] * ca
    y = y * math.cos(kipp) - p[:, 2] * math.sin(kipp); X = (cx + R0 * (x * math.cos(roll) - y * math.sin(roll))); Y = (cy + R0 * (x * math.sin(roll) + y * math.cos(roll)))
    w, h = im.size; xi, yi = np.round(X).astype(int), np.round(Y).astype(int); ok = (xi >= 0) & (xi < w) & (yi >= 0) & (yi < h); idx = yi[ok] * w + xi[ok]
    acc = np.stack([np.bincount(idx, c[ok, i], w * h) for i in range(3)], -1).reshape(h, w, 3) * hell * min(1.6, (R0 / 210) ** 2 * .62 if R0 > 60 else .055 * (R0 / 60) ** .9)
    if R0 > 60: # weicher Sternnebel unter den Einzelsternen
        acc = acc * .8 + cv2.GaussianBlur(acc, (0, 0), 3) * .75
    else: acc = acc * lerp(np.array([.42, .72, 1.25]), np.ones(3), max(0, min(1, (R0 - 18) / 42)))
    lu = acc.max(-1, keepdims=True); g = 1 - np.exp(-lu * .62); v = acc / np.maximum(lu, 1e-6) * g + np.clip(g - .9, 0, 1) * 2.2; v = np.floor(v * 16 + BT[:h, :w, None] * .9) / 16
    im.paste(Image.fromarray(np.clip(np.asarray(im, float) + v * 255, 0, 255).astype(np.uint8)))
def punkt(im, x, y, col="8fc4ff", halo=1., r=0):               # der eine Pixel, mit schwachem Hof, damit er die Kompression ueberlebt
    x, y = round(x), round(y); d = D(im)
    if halo > 0:
        for dx, dy, f in ((1, 0, .62), (-1, 0, .62), (0, 1, .62), (0, -1, .62), (1, 1, .22), (-1, 1, .22), (1, -1, .22), (-1, -1, .22), (2, 0, .3), (-2, 0, .3), (0, 2, .3), (0, -2, .3)):
            d.point((x + dx, y + dy), dk(col, f * halo))
    if r: el(d, x, y, r, r, col)
    else: d.point((x, y), mix(col, "ffffff", .6))
# ---- Erde ----
_LAND = [[(-168,66),(-156,71),(-128,70),(-95,72),(-82,68),(-78,62),(-92,59),(-82,53),(-79,52),(-77,61),(-70,60),(-64,58),(-56,52),(-66,45),(-70,42),(-76,36),(-81,31),(-80,25),(-84,30),(-97,27),(-97,20),(-88,21),(-88,16),(-83,10),(-78,8),(-86,11),(-95,15),(-106,21),(-113,31),(-124,41),(-125,49),(-135,58),(-150,60),(-165,55)],
 [(-55,60),(-20,70),(-20,82),(-60,82),(-70,77),(-55,70)], [(-78,8),(-62,11),(-50,2),(-35,-6),(-39,-16),(-48,-27),(-58,-37),(-65,-45),(-70,-54),(-75,-48),(-72,-30),(-71,-18),(-81,-5)],
 [(-17,15),(-10,30),(-5,36),(10,37),(20,32),(32,31),(37,20),(43,11),(51,11),(40,-5),(40,-15),(33,-27),(26,-34),(18,-34),(12,-17),(9,0),(5,5),(-8,5)],
 [(-9,37),(-9,43),(-2,44),(2,51),(8,54),(12,56),(18,55),(28,60),(22,63),(24,66),(17,60),(11,59),(5,60),(14,68),(28,71),(45,67),(70,73),(105,77),(140,73),(180,69),(178,63),(162,58),(156,52),(155,60),(138,54),(140,47),(130,42),(127,35),(122,39),(121,31),(115,22),(106,19),(109,12),(103,10),(104,2),(98,9),(94,17),(88,22),(80,15),(77,8),(72,20),(62,25),(52,29),(58,22),(45,13),(36,27),(35,36),(27,37),(23,37),(19,42),(13,45),(18,40),(9,44),(3,42),(-1,37)],
 [(-6,50),(1,51),(-2,57),(-5,58)], [(-10,52),(-6,52),(-6,55),(-10,54)], [(131,32),(141,36),(142,44),(138,37)], [(44,-25),(50,-16),(47,-13),(44,-18)], [(114,-22),(130,-12),(136,-12),(142,-11),(153,-26),(149,-38),(138,-34),(129,-32),(115,-34)],
 [(95,5),(106,-6),(104,-2)], [(109,1),(118,6),(116,-3),(110,-2)], [(131,-1),(150,-9),(140,-8)], [(119,0),(124,-4),(120,-5)], [(120,18),(126,7),(121,12)], [(173,-35),(178,-38),(167,-46),(172,-41)], [(-24,64),(-14,65),(-18,67)], [(-180,-72),(-60,-73),(-57,-64),(-40,-78),(0,-70),(60,-67),(120,-66),(180,-72),(180,-90),(-180,-90)]]
@functools.lru_cache(1)
def _erde():
    im = Image.new("L", (720, 360)); d = ImageDraw.Draw(im)
    for p in _LAND: d.polygon([((x + 180) * 2, (90 - y) * 2) for x, y in p], 255)
    land = np.asarray(im) > 0; g = rnd(5)
    def nz(o, sx=1):
        a = np.zeros((360, 720))
        for k in range(o):
            n = 6 * 2 ** k; b = g.random((n, n * 2 // sx)); b[:, -1] = b[:, 0]; a += np.asarray(Image.fromarray((b * 255).astype(np.uint8)).resize((720, 360), Image.BICUBIC), float) / 255 / 2 ** k
        return a / a.max()
    n1, cl = nz(5), nz(5, 2); lat = np.abs(np.linspace(90, -90, 360))[:, None] * np.ones((1, 720)); lon = np.linspace(-180, 180, 720)[None] * np.ones((360, 1)); la = np.linspace(90, -90, 360)[:, None] * np.ones((1, 720))
    col = np.zeros((360, 720, 3)); col[:] = [18, 62, 138]; coast = np.asarray(im.filter(ImageFilter.GaussianBlur(5)), float) / 255
    col += np.clip(coast * 2, 0, 1)[..., None] * np.array([8, 50, 46]); G = np.array([58, 122, 58]); S = np.array([198, 164, 98]); F = np.array([30, 88, 50]); T = np.array([120, 128, 92])
    des = np.exp(-((lat - 23) / 9) ** 2) * ((lon > -18) & (lon < 75) | (lon > 112) | (lon < -100)); lc = G + (n1[..., None] - .5) * 60; lc = lc * (1 - des[..., None]) + S * des[..., None]
    tr = np.exp(-(lat / 11) ** 2)[..., None]; lc = lc * (1 - tr) + F * tr; hi = np.clip((lat - 50) / 14, 0, 1)[..., None]; lc = lc * (1 - hi) + T * hi; col[land] = lc[land]
    ice = (lat > 74 - 0 * n1) & (land | (lat > 79)) | (la < -66) & land; col[ice] = [226, 236, 246]
    ci = np.zeros((360, 720)); w = np.exp(-((la - 40) / 17) ** 2) + .35 * np.exp(-((la + 15) / 25) ** 2)
    for _ in range(420):
        y, x = g.integers(40, 260), g.integers(0, 720)
        if land[y, x] and g.random() < w[y, x]:
            m = g.integers(3, 26); yy = np.clip((y + g.normal(0, 2.6, m)).astype(int), 0, 359); xx = (x + g.normal(0, 3.4, m)).astype(int) % 720; ci[yy, xx] = np.where(land[yy, xx], .5 + g.random(m) * .5, 0)
    return col, np.clip((cl - .63) * 5, 0, 1), ci
@functools.lru_cache(12)
def _kug(cx, cy, r, w, h, tilt):
    yy, xx = np.mgrid[0:h, 0:w]; x, y = (xx - cx) / r, (yy - cy) / r; q = x * x + y * y; m = q <= 1; z = np.sqrt(np.clip(1 - q, 0, 1)); ys, zs = -y * math.cos(tilt) + z * math.sin(tilt), z * math.cos(tilt) + y * math.sin(tilt)
    return m, x, y, z, np.arcsin(np.clip(ys, -1, 1)), np.arctan2(x, zs), q
def erde(im, cx, cy, r, lon=10., sonne=(-.55, -.45, .7), tilt=.35, licht=1., wolk=0.):
    if r < 1.5: punkt(im, cx, cy, r=0); return
    w, h = im.size; m, x, y, z, la, lo, q = _kug(round(cx), round(cy), round(r, 1), w, h, tilt); col, cl, ci = _erde()
    iy = np.clip(((math.pi / 2 - la) / math.pi * 360).astype(int), 0, 359); ix = ((np.degrees(lo) + lon + 180) * 2).astype(int) % 720; s = np.array(sonne); s = s / np.linalg.norm(s)
    L = x * s[0] + y * s[1] + z * s[2]; tag = np.clip(L * 1.6 + .12, 0, 1); c = cl[iy, (ix + int(wolk * 2)) % 720]
    v = col[iy, ix] * (1 - c[..., None]) + np.array([238, 243, 250]) * c[..., None]; v = v * (.05 + tag[..., None] * 1.02) + np.array([6, 10, 34]) * (1 - tag[..., None])
    n = ci[iy, ix] * np.clip(1 - tag * 4, 0, 1) * licht; v = v + n[..., None] * np.array([255, 196, 92]); rim = np.clip(1 - z * 2.6, 0, 1) * (tag * .8 + .12); v = v + rim[..., None] * np.array([60, 130, 220])
    v = np.floor(np.clip(v, 0, 255) / 255 * 15 + BT[:h, :w, None] * .95) / 15 * 255; a = np.asarray(im, float).copy(); halo = (q > 1) & (q < (1 + 5 / r) ** 2)
    a[halo] += np.array([40, 92, 170]) * (np.clip(1 - (np.sqrt(q[halo]) - 1) * r / 5, 0, 1) * np.clip(x[halo] * s[0] + y[halo] * s[1] + .5, .15, 1))[:, None]
    a[m] = v[m]; im.paste(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
# ---- Kugelwesen ----
@functools.lru_cache(600)
def _sph(r, col, soft=0):
    n = 2 * r + 1; yy, xx = np.mgrid[-r:r + 1, -r:r + 1]; q = (xx ** 2 + yy ** 2) / (r + .35) ** 2; m = q <= 1; z = np.sqrt(np.clip(1 - q, 0, 1)); L = np.clip((-xx * .5 - yy * .62) / r + z * .62, -.2, 1)
    c = hx(col); pal = np.array([mix(dk(c, .30), "1a1040", .35), dk(c, .55), dk(c, .8), c, mix(c, "ffffff", .32), mix(c, "ffffff", .7)]); i = np.clip(((L + .2) / 1.2 * 5.1 + (BT[:n, :n] - .5) * .75), 0, 5).astype(int)
    return Image.fromarray(np.dstack([pal[i], m * 255]).astype(np.uint8), "RGBA")
def kugel(im, x, y, r, col): r = max(1, int(round(r))); s = _sph(r, hx(col)); im.paste(s, (round(x) - r, round(y) - r), s)
def augen(d, x, y, r, look=(0, 0), blink=False, brow=0, ab=.36, zu=False):
    for s in (-1, 1):
        ex, ey = x + s * r * ab + look[0] * r * .12, y - r * .18 + look[1] * r * .1
        if r < 7: d.point((round(ex), round(ey)), (16, 10, 30)); continue
        if blink or zu: d.arc((ex - r * .2, ey - r * .12, ex + r * .2, ey + r * .16), 0 if blink else 180, 180 if blink else 360, (22, 12, 40), max(1, int(r // 14)))
        else:
            el(d, ex, ey, r * .20, r * .25, "fbfaff"); el(d, ex + look[0] * r * .09, ey + look[1] * r * .1, max(1, r * .105), max(1, r * .13), "140c28")
            if r > 14: d.point((round(ex + look[0] * r * .09 - r * .04), round(ey + look[1] * r * .1 - r * .06)), (255, 255, 255))
        if brow and (brow == 2 or s == 1): ln(d, (ex - r * .2, ey - r * .38), (ex + r * .2, ey - r * (.52 if s == 1 else .38)), "2a1838", max(1, int(r // 11)))
def mundz(d, x, y, r, auf=0, smile=1, look=(0, 0)):
    mx, my = x + look[0] * r * .12, y + r * .30 + look[1] * r * .08
    if r < 5: return
    if auf > .12:
        el(d, mx, my, r * (.16 + .08 * smile), r * (.05 + .20 * auf), "3a0f2c")
        if r > 14: el(d, mx, my + r * .11 * auf, r * .11, r * .07 * auf, "e0607c")
    elif smile > 0: d.arc((mx - r * .24, my - r * .2, mx + r * .24, my + r * .1), 15, 165, (40, 16, 44), max(1, int(r // 13)))
    elif smile < 0: d.arc((mx - r * .2, my, mx + r * .2, my + r * .24), 195, 345, (40, 16, 44), max(1, int(r // 13)))
    else: ln(d, (mx - r * .15, my), (mx + r * .15, my), "28102c", max(1, int(r // 13)))
def ball(im, x, y, r, col, lh=(-1.15, .45), rh=(1.15, .45), look=(0, 0), auf=0, smile=1, blink=False, brow=0, beine=True, geh=0., sitz=0., ruecken=False, zu=False, back=False):
    """Kugelwesen: (x, y) = Mitte, Haende in Einheiten von r. sitz: Beine baumeln nach vorn unten."""
    d = D(im); arm, hand = dk(col, .62), mix(col, "ffffff", .18); w = max(1, round(r * .15))
    if beine:
        for s in (-1, 1):
            sw = geh * s * r * .3; fx, fy = x + s * r * .42 + (sw if not sitz else 0), y + r * 1.27 - (max(0, geh * s) * r * .12) + (sitz + s * geh * .6) * r * .12
            ln(d, (x + s * r * .38, y + r * .8), (fx, fy), arm, w); el(d, fx + s * r * .08, fy, r * .24, r * .13, hand)
    def armz(h, s):
        a = math.atan2(h[1], h[0]); ln(d, (x + math.cos(a) * r * .8, y + math.sin(a) * r * .8), (x + h[0] * r, y + h[1] * r), arm, w); el(d, x + h[0] * r, y + h[1] * r, r * .17, r * .17, hand)
    arme = [(h, s) for h, s in ((lh, -1), (rh, 1)) if h is not None]
    if back: [armz(*q) for q in arme]
    kugel(im, x, y, r, col)
    if not ruecken: augen(d, x, y, r, look, blink, brow, zu=zu); mundz(d, x, y, r, auf, smile, look)
    if not back: [armz(*q) for q in arme]
def blinz(t, s=0): return (t * 1.0 + s * 1.37) % 3.3 < .12
def eins(c, im, x, y, r, **k):
    k.setdefault("brow", 1); k.setdefault("auf", c.m("1")); k.setdefault("blink", blinz(c.t, 1)); ball(im, x, y - c.hop, r, AMB, **k)
def zwei(c, im, x, y, r, **k): k.setdefault("auf", c.m("2")); k.setdefault("blink", blinz(c.t, 2)); ball(im, x, y - c.hop, r, TUE, **k)
CREW = ["b86bd6", "e0685e", "6f8be8", "86bf5a", "d78fb0"]
BUNT = ["ff5d73", "ffb03b", "ffe066", "5ee08a", "3fdccb", "5aa9ff", "a67bff", "ff8ad8"]
# ---- Menschen ----
HAUT = ["f1c7a0", "d99e73", "a96d47", "7a4a31", "f7d9bd"]
WER = dict(frau=dict(skin="d99e73", hair="2b1b2e", top="2f9e5b", legs="1f2b4d", kopf="lang", mantel=1), kind=dict(skin="f1c7a0", hair="6b3b1f", top="4a7fe0", legs="3b3560", kopf="muetze"),
           mann=dict(skin="f1c7a0", hair="4a3324", top="eceaf6", legs="2c2f48", kopf="kurz", krawatte=1), alte=dict(skin="f7d9bd", hair="f6f4fa", top="8c5a9e", legs="5a3c6a", kopf="dutt"))
PARTY = dict(WER["mann"], krawatte=0, band=1)
def irgendwer(i): r = rnd(i, 3); return dict(skin=HAUT[r.integers(5)], hair=["2b1b2e", "6b3b1f", "c98f3a", "20202c", "8d8d99", "a3402c"][r.integers(6)], top=["c9515c", "4a7fe0", "d9a441", "6a57b5", "3f9c8f", "d77fae", "8a8fa8"][r.integers(7)], legs=["2c2f48", "3b3560", "4b3a34", "1f3b4d"][r.integers(4)], kopf=["kurz", "lang", "kurz", "dutt"][r.integers(4)])
def kopf(im, x, y, r, w, look=(0, 0), auf=0, smile=1, blink=False, back=False, zu=False, licht=None, brow=0):
    d = D(im); k = w.get("kopf"); hr = w["hair"]
    if k == "lang": el(d, x, y + r * .1, r * 1.18, r * 1.2, dk(hr, .8)); bx(d, x - r * 1.17, y + r * .2, r * 2.34, r * 1.0, dk(hr, .8)); bx(d, x - r * .36, y + r * .8, r * .72, r * .6, dk(w["skin"], .78))
    if k == "dutt": el(d, x, y - r * .1, r * 1.1, r * 1.08, dk(hr, .8)); el(d, x, y - r * 1.28, r * .5, r * .42, hr); bx(d, x - r * .42, y - r * 1.02, r * .84, max(1, r * .14), dk(hr, .5))
    el(d, x, y, r, r * 1.06, hr if back else w["skin"])
    if licht and not back and r > 9: el(d, x - r * .3, y + r * .1, r * .62, r * .8, mix(w["skin"], licht, .16))
    if not back and r >= 4:
        if r > 9:
            for s in (-1, 1): el(d, x + s * r * .55, y + r * .38, r * .16, r * .1, mix(w["skin"], "ff5a5a", .35))
            ln(d, (x + look[0] * r * .16, y + r * .02), (x + look[0] * r * .16, y + r * .2), dk(w["skin"], .72), max(1, int(r // 11)))
        augen(d, x, y + r * .06, r * .95, look, blink, brow, zu=zu, ab=.38); mundz(d, x, y + r * .22, r * .85, auf, smile, look)
    if not back:
        if k == "kurz": d.pieslice((x - r * 1.05, y - r * 1.16, x + r * 1.05, y + r * .75), 188, 352, hx(hr))
        elif k == "lang": d.chord((x - r * 1.1, y - r * 1.2, x + r * 1.1, y + r * .55), 190, 350, hx(hr)); bx(d, x - r * 1.12, y - r * .4, r * .3, r * 1.5, hr); bx(d, x + r * .85, y - r * .4, r * .3, r * 1.5, hr)
        elif k == "dutt": d.chord((x - r * 1.05, y - r * 1.12, x + r * 1.05, y + r * .5), 195, 345, hx(hr))
    if back and k != "lang" and r > 6: [el(d, x + s * r * .98, y + r * .22, r * .2, r * .28, w["skin"]) for s in (-1, 1)]; d.chord((x - r * .72, y - r * .1, x + r * .72, y + r * 1.08), 35, 145, hx(w["skin"]))
    if k == "muetze":
        d.pieslice((x - r * 1.14, y - r * 1.3, x + r * 1.14, y + r * .7), 180, 360, hx("ffd53d")); bx(d, x - r * 1.18, y - r * .46, r * 2.36, max(1, r * .3), "e8a91e"); el(d, x, y - r * 1.36, r * .3, r * .28, "fff3b8")
def _band(d, x, y, r): bx(d, x - r * 1.06, y - r * .62, r * 2.12, max(2, r * .36), "e02b3c"); d.polygon([(x + r, y - r * .5), (x + r * 2, y - r * .3), (x + r * 1.8, y + r * .3), (x + r, y - r * .3)], hx("e02b3c"))
def person(im, x, y, h, w, lh=(-.16, .30), rh=(.16, .30), geh=0., back=False, sitz=False, **k):
    """Mensch: (x, y) = Fusspunkt, Haende relativ zur Schulter in Einheiten von h."""
    d = D(im); r = max(1, h * .145); ky = y - h + r * 1.1; sy = y - h * .66; hy = y - h * .36; bw = h * .13; lw = max(1, round(h * .085)); aw = max(1, round(h * .07))
    for s in (-1, 1):
        if sitz: ln(d, (x + s * bw * .5, hy), (x + s * bw * .6 + h * .13, hy + h * .06), w["legs"], lw); ln(d, (x + s * bw * .6 + h * .13, hy + h * .06), (x + s * bw * .6 + h * .14, y), w["legs"], lw)
        else: ln(d, (x + s * bw * .5, hy), (x + s * bw * .6 + geh * s * h * .13, y - 1 - max(0, geh * s) * h * .04), w["legs"], lw); 
        if not sitz and h > 26: bx(d, x + s * bw * .6 + geh * s * h * .13 - h * .05, y - h * .035 - max(0, geh * s) * h * .04, h * .11, max(1, h * .035), "181424")
    lo = hy + (h * .16 if w.get("mantel") else 0); d.polygon([(x - bw * .85, sy), (x + bw * .85, sy), (x + bw * (1.25 if w.get("mantel") else .95), lo), (x - bw * (1.25 if w.get("mantel") else .95), lo)], hx(w["top"]))
    bx(d, x + bw * .35, sy + 1, max(1, bw * .5), lo - sy - 1, dk(w["top"], .82)); el(d, x, sy + h * .01, bw * .85, h * .035, w["top"])
    if h > 14: bx(d, x - r * .3, ky + r * .8, max(1, r * .6), r * .6, dk(w["skin"], .85))
    if w.get("krawatte") and not back and h > 10: tw = max(1, h * .035); p = k.get("pendel", 0); d.polygon([(x - tw, sy), (x + tw, sy), (x + p * h * .1 + tw * 1.5, sy + h * .2), (x + p * h * .1, sy + h * .26), (x + p * h * .1 - tw * 1.5, sy + h * .2)], hx("e02b3c"))
    k.pop("pendel", 0); kopf(im, x, ky, r, w, back=back, **k)
    if w.get("band"): _band(d, x, ky, r)
    for s, q in ((-1, lh), (1, rh)):
        a = (x + s * bw * .85, sy + h * .02); b = (a[0] + q[0] * h, a[1] + q[1] * h); L = math.hypot(b[0] - a[0], b[1] - a[1]); m = ((a[0] + b[0]) / 2 + s * max(0, h * .33 - L) * .5, (a[1] + b[1]) / 2 + max(0, h * .33 - L) * .35)
        ln(d, a, m, dk(w["top"], .9), aw); ln(d, m, b, dk(w["top"], .9), aw); el(d, *b, h * .035, h * .035, w["skin"])
def bueste(im, x, y, r, w, neig=0, **k):                       # Grossaufnahme: (x, y) = Kopfmitte
    d = D(im); el(d, x, y + r * 2.75, r * 1.95, r * 1.45, dk(w["top"], .9)); el(d, x - r * .15, y + r * 2.8, r * 1.7, r * 1.4, w["top"]); bx(d, x - r * .38, y + r * .7, r * .76, r * .8, dk(w["skin"], .78))
    if w.get("krawatte"): d.polygon([(x - r * .45, y + r * 1.32), (x, y + r * 1.62), (x + r * .45, y + r * 1.32), (x + r * .6, y + r * 1.6), (x, y + r * 1.85), (x - r * .6, y + r * 1.6)], hx("ffffff")); q = k.pop("locker", 0) * r * .25; d.polygon([(x - r * .16, y + r * 1.62 + q), (x + r * .16, y + r * 1.62 + q), (x + r * .28 + q, y + r * 3), (x - r * .28 + q, y + r * 3)], hx("e02b3c")); bx(d, x - r * .2, y + r * 1.5 + q, r * .4, r * .28, "b81f30")
    if w.get("mantel"): d.polygon([(x - r * .5, y + r * 1.3), (x, y + r * 2.1), (x + r * .5, y + r * 1.3), (x + r * .9, y + r * 1.5), (x, y + r * 2.7), (x - r * .9, y + r * 1.5)], dk(w["top"], .7))
    k.pop("locker", 0); kopf(im, x + neig * r * .2, y, r, w, **k)
# ---- Schirme und Buehnen ----
def passt(src, w, h, fy=.5):
    w, h = int(w), int(h); s = max(w / src.width, h / src.height); cw, ch = w / s, h / s; x0 = (src.width - cw) / 2; y0 = (src.height - ch) * fy
    return src.resize((w, h), Image.BOX, (max(0, x0), max(0, y0), min(src.width, x0 + cw), min(src.height, y0 + ch)))
def rausch(w, h, f, a=1.): r = rnd(f, 9); v = (r.random((int(h), int(w))) * 190 * a + 20).astype(np.uint8); v[::3] //= 2; return Image.fromarray(np.dstack([v, v, np.minimum(255, v.astype(int) + 22).astype(np.uint8)]))
def schirm(im, src, x, y, w, h, rahmen=3, col="1c1c2a", zeil=True, gl=.35):
    x, y, w, h = [int(round(v)) for v in (x, y, w, h)]; d = D(im)
    if rahmen: bx(d, x - rahmen, y - rahmen, w + 2 * rahmen, h + 2 * rahmen, col); bx(d, x - rahmen, y - rahmen, w + 2 * rahmen, 1, dk(col, 1.9))
    s = passt(src, w, h)
    if zeil and h > 30: a = np.asarray(s).copy(); a[1::3] = (a[1::3] * .86).astype(np.uint8); s = Image.fromarray(a)
    if gl:
        col = np.asarray(s.resize((1, 1), Image.BOX))[0, 0]; glow(im, x + w / 2, y + h / 2, max(w, h) * .85, col, gl)
        if rahmen: bx(d, x - rahmen, y - rahmen, w + 2 * rahmen, h + 2 * rahmen, "1c1c2a")
    im.paste(s, (x, y))
def duo(c, bg=None, gross=1.):                                  # Sendebild: Eins und Zwei singen
    im = bg.copy() if bg else grad(["1b1147", "3b1d6e", "7a2e84"]); sterne(im, c.t, 4, 60) if not bg else None; s = c.swing(4) * .12; r = 50 * gross
    w = .15 * c.swing(2); eins(c, im, 160, 104, r, look=(.6, 0), lh=(-1.15, .4 + w), rh=(1.1, .5 - w)); zwei(c, im, 322, 104, r, look=(-.6, 0), rh=(1.15, -.5 + w * 2), lh=(-1.1, .5)); return im
def bruecke(c, inhalt, crew=True, gross=False):
    im = grad(["0b1524", "12283a", "0b1524"], n=8); d = D(im)
    for i in range(9): x = 240 + (i - 4) * 64; ln(d, (240 + (i - 4) * 40, 0), (x + (i - 4) * 14, 201), "1d3c50", 3)
    for i in range(13): px = 20 + i * 36.6; el(d, px, 6, 3, 3, mix("2a5a66", "ffd98a", .4 + .6 * c.k if i % 2 else .3 + .6 * c.s))
    x, y, w, h = (40, 12, 400, 132) if not gross else (24, 8, 432, 160)
    d.rounded_rectangle((x - 7, y - 7, x + w + 6, y + h + 6), 26, hx("31566a")); d.rounded_rectangle((x - 4, y - 4, x + w + 3, y + h + 3), 23, hx("0a121c")); s = passt(inhalt, w, h); m = Image.new("L", (w, h)); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 19, 255); im.paste(s, (x, y), m)
    if c.n in (1, 2):
        rx = x + 8 + ((c.t * 92) % (w - 16)); v = np.asarray(im, float).copy(); b0 = int(max(x + 8, rx - 60)); ramp = np.linspace(0, .5, int(rx) - b0) if rx > b0 + 1 else None
        if ramp is not None: v[y + 10:y + h - 10, b0:int(rx)] += (np.floor(ramp * 6 + BT[y + 10:y + h - 10, b0:int(rx)]) / 6)[..., None] * np.array([20, 70, 80]); im = Image.fromarray(np.clip(v, 0, 255).astype(np.uint8))
    if c.n == 1:
        px = -24 + 122 * c.t; py = 141 - 3 * abs(math.sin(c.t * 7)); ball(im, px, py, 13, "f0c05a", look=(1, 0), geh=math.sin(c.t * 7), lh=(-1.1, .3), rh=(1.25, -.1), smile=1); d = D(im); bx(d, px + 14, py - 8, 8, 8, "f4f1ff"); d.arc((px + 19, py - 7, px + 25, py - 1), 270, 90, hx("f4f1ff")); [d.point((round(px + 17 + 2 * math.sin(c.t * 6 + i)), round(py - 11 - i * 2)), (190, 200, 220)) for i in range(4)]
    d = D(im)
    if crew:
        g = rnd(8); by = 158; d.rounded_rectangle((-20, by, 500, 230), 30, hx("1c3a4c")); d.rounded_rectangle((-20, by + 3, 500, 230), 30, hx("142a3a"))
        for i in range(76):
            on = (seit(c.t, E8)[0] * 7 + i * 5) % 11 < 4; bx(d, 12 + (i % 38) * 12, by + 6 + (i // 38) * 7, 7, 3, BUNT[(i * 3) % 8] if on else dk(BUNT[(i * 3) % 8], .3))
        for i, (cx, r) in enumerate(((52, 17), (128, 15), (352, 15), (430, 17))): 
            um = c.n == 1 and ((i == 1 and 1.7 < c.t < 3.1) or (i == 0 and 2.2 < c.t < 3.6)); ball(im, cx, 178 - c.hop, r, CREW[i], ruecken=not um, look=((-1.6, 0), (1.6, 0))[i == 0], beine=False, lh=(-1.15, -.25 + .25 * math.sin(c.t * 5 + i)), rh=(1.15, -.25 + .25 * math.sin(c.t * 6 + i * 2))); d = D(im)
            d.arc((cx - r - 1, 178 - r - 3, cx + r + 1, 178 + r), 200, 340, hx("e8eef8"), 2); [el(d, cx + s * r, 176, 3, 4, "e8eef8") for s in (-1, 1)]; d.rounded_rectangle((cx - r * .8, 184, cx + r * .8, 215), 5, hx("4a6a80")); d.rounded_rectangle((cx - r * .8 + 2, 186, cx + r * .8 - 2, 215), 4, hx("2c475a"))
    return im
@functools.lru_cache(8)
def _haeuser(seed, y0, hmin, hmax, tag, bw, dunkel=False):
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); r = rnd(seed); x = -6
    while x < W:
        w = int(r.integers(bw, bw * 2)); h = int(r.integers(hmin, hmax)); b = mix("141531", "2b2550", r.random()) if not tag else mix("7a5a8a", "c98a8a", r.random()); d.rectangle((x, y0 - h, x + w, H), b); d.line((x, y0 - h, x, H), dk(b, 1.5))
        for wy in range(y0 - h + 4, H, 7):
            for wx in range(x + 4, x + w - 3, 6):
                if r.random() < (.42 if not tag else .3) and not dunkel: d.rectangle((wx, wy, wx + 2, wy + 3), ("ffcf70", "ffe6ad", "8fb6ff", "e79a55")[r.integers(4)] if not tag else "ffe9c0")
        x += w + 1
    return im
def haeuser(im, seed=1, y0=150, hmin=30, hmax=90, tag=False, bw=26, dunkel=False): h = _haeuser(seed, y0, hmin, hmax, tag, bw, dunkel); im.paste(h, (0, 0), h)
def menge(im, c, y=150, reihen=5, seed=2, licht="8fb0ff", arme=0., hoch=1., tag=False, aus=False):
    r = rnd(seed)
    d = D(im)
    for j in range(reihen):
        rr = 4 + j * 2; yy = y + j * 11
        for i in range(int(W / (rr * 2.3)) + 2):
            x = i * rr * 2.3 + r.random() * rr * 1.5 - rr; p = r.random(); hh = r.integers(0, 6); cl = irgendwer(int(r.integers(999))); f = .30 + .05 * j if not tag else .8
            v = yy + r.random() * 5 - (rr * .5 * abs(math.sin(math.pi * (c.dq / .65 + p * .15))) * arme if arme else c.hop * (p > .4)); kc = dk(cl["hair"], f + .1); el(d, x, v + rr * 2.0, rr * 1.35, rr * 1.3, dk(cl["top"], f)); el(d, x, v + (1 - hoch) * rr * .5, rr * .85, rr * .95, kc)
            if arme and p > .45: ln(d, (x - rr, v + rr), (x - rr * 1.3, v - rr * 1.5), dk(cl["skin"], f + .1), max(1, int(rr // 3))); ln(d, (x + rr, v + rr), (x + rr * 1.3, v - rr * 1.5), dk(cl["skin"], f + .1), max(1, int(rr // 3)))
            if not aus: d.arc((x - rr * .85, v - rr * .95, x + rr * .85, v + rr * .95), 210, 330, mix(kc, licht, .65))
def platz(c, inhalt, an=1., alte=0., tag=False, arme=0., himmel=None, hoch=1., reihen=5, sterneh=.7):
    im = grad(himmel or (["0a0b22", "17184a", "3a2a6c"] if not tag else ["4a6fc0", "f08a7a", "ffd28a"])); d = D(im)
    if not tag: sterne(im, c.t, 6, 90, hell=sterneh, h=90)
    haeuser(im, 21, 150, 60, 128, tag, 34); bx(d, 0, 146, W, 60, "1a1836" if not tag else "8a6a86"); sx, sy, sw, sh = 118, 14, 244, 104
    bx(d, sx + 40, sy + sh, 12, 40, "0e0e1c"); bx(d, sx + sw - 52, sy + sh, 12, 40, "0e0e1c")
    if an > 0: schirm(im, dim(inhalt, an), sx, sy, sw, sh, 4, gl=.45 * an if not tag else .1)
    else: bx(d, sx - 4, sy - 4, sw + 8, sh + 8, "1c1c2a"); bx(d, sx, sy, sw, sh, "05050c")
    if alte: # alte Frau am Fenster
        bx(d, 398, 34, 50, 56, "2e2140"); bx(d, 402, 38, 42, 48, "ffcf70" if an > 0 or tag else "3a3050"); bueste(im, 423, 58, 9, WER["alte"], look=(-1, .3), auf=.0); bx(d, 396, 86, 54, 5, "6b4a78"); o = alte * 20; bx(d, 398 - o, 36, 4 + o * .5, 50, "8d6a9c"); bx(d, 444 + o * .5, 36, 4 + o * .5, 50, "8d6a9c")
    menge(im, c, 142, reihen, licht="8fb0ff" if not tag else "fff0c0", arme=arme, hoch=hoch, tag=tag, aus=an <= 0 and not tag); return im
def vonoben(c, z=1., tag=False, form=0., seed=9, n=900):         # Platz senkrecht von oben: jeder Mensch ein Punkt
    im = stadt(c, 4 * z, tag=tag, leute=False); d = D(im); r = rnd(seed)
    if tag and z < .5: glow(im, 240, 100, 90 * z + 8, AMB, .5); d = D(im)
    for i in range(n):
        x, y = r.normal(0, 74), r.normal(0, 42); q = i / n; R0 = 62
        if form > 0:
            a = r.random() * 6.2832; s = math.sqrt(r.random()) * R0; k = i % 20
            tx_, ty = (math.cos(a) * s, math.sin(a) * s) if k < 15 else ((-88 + r.normal(0, 4), 18 + r.normal(0, 4)) if k == 15 else (88 + r.normal(0, 4), -28 + r.normal(0, 4)) if k == 16 else (-26 + r.normal(0, 7), 78 + r.normal(0, 3)) if k == 17 else (26 + r.normal(0, 7), 78 + r.normal(0, 3)) if k == 18 else ((-1) ** (i // 20) * 22 + r.normal(0, 3.4), -16 + r.normal(0, 5)) if i % 60 < 40 else (r.uniform(-17, 17), 0))
            if k == 19 and i % 60 >= 40: ty = 26 - (tx_ / 17) ** 2 * 9 + r.normal(0, 1)
            x, y = lerp(x, tx_, form), lerp(y, ty, form); 
            cl = mix(BUNT[i % 8], "2a1038" if k == 19 else AMB, (form - .4) / .5)
        else: cl = BUNT[i % 8]
        h = c.hop if i % 2 else 0; px, py = 240 + x * z, 100 + y * z - h
        if z > 1.6: el(d, px, py, z * .9, z * .9, cl)
        elif z > .7: bx(d, px, py, 2, 2, cl)
        elif hash_(i) < z * 1.6: d.point((round(px), round(py)), cl)
    if form > .85 and z > .2:                                        # Gesicht der Menschenkugel als klare Luecke in der Menge
        [el(d, 240 + q * 22 * z, 100 - 16 * z, 6 * z, 9 * z, "2a1038") for q in (-1, 1)]; d.arc((240 - 20 * z, 100 + 2 * z, 240 + 20 * z, 100 + 30 * z), 25, 155, hx("2a1038"), max(1, round(5 * z)))
    return im
def hash_(i): return ((i * 2654435761) % 4294967296) / 4294967296
def stadt(c, z=1., seed=31, hell=1., tag=False, leute=True):                 # Stadt senkrecht von oben: Haeuserbloecke, Strassen mit Autos, Fluss, Platz
    im = flat("0b0c1e" if not tag else "8a7a9c"); d = D(im); G = 30; nx, ny = int(240 / (G * z)) + 3, int(101 / (G * z)) + 2; X = lambda x: 240 + (x - 14.5) * z; Y = lambda y: 100 + (y + .5) * z
    fluss = lambda x: 74 + 34 * math.sin(x / 95) + x * .10; rand = lambda i, j: math.hypot(i * G / 330, j * G / 230) + hash_(abs(i * 31 + j * 57) + 5) * .28 < 1.05
    if tag: bx(d, 0, 0, W, H, "7fae78")
    for j in range(-ny, ny + 1):
        for i in range(-nx, nx + 1):
            if not rand(i, j) or (abs(i) <= 1 and j in (-1, 0)): continue
            h = hash_(abs(i * 7919 + j * 104729 + 13)); x0, y0 = X(i * G + 3.5), Y(j * G + 3.5); w = (G - 7) * z; park = h < .09
            if x0 > W or y0 > H or x0 + w < 0 or y0 + w < 0: continue
            if tag: bx(d, X(i * G - .5) , Y(j * G - .5), G * z + 1, G * z + 1, "6b6484")
            else: bx(d, X(i * G - .5), Y(j * G - .5), G * z + 1, G * z + 1, "14152c")
            if park: bx(d, x0, y0, w, w, "1c3a30" if not tag else "8ac070"); [el(d, x0 + w * a, y0 + w * b, w * .13, w * .13, "2f5a44" if not tag else "5c9a55") for a, b in ((.25, .3), (.7, .25), (.5, .7), (.2, .8), (.82, .75))]; continue
            for k, (a, b, ww, hh) in enumerate(((0, 0, .56, .47), (.62, 0, .38, .47), (0, .54, .38, .46), (.45, .54, .55, .46))):
                hk = hash_(abs(i * 191 + j * 733 + k * 17) + 3); co = mix("2b2d58", "4a4684", hk) if not tag else mix("c98a8a", "f0c8a0", hk); bx(d, x0 + a * w, y0 + b * w, ww * w, hh * w, co)
                if w * hh > 4: bx(d, x0 + a * w, y0 + b * w, ww * w, max(1, z * .7), dk(co, 1.35))
                if tag and z > 2: bx(d, x0 + (a + ww * .2) * w, y0 + (b + hh * .22) * w, ww * w * .22, hh * w * .24, dk(co, .78)); bx(d, x0 + (a + ww * .62) * w, y0 + (b + hh * .55) * w, ww * w * .16, hh * w * .22, dk(co, .68)); bx(d, x0 + a * w, y0 + (b + hh) * w - z * .8, ww * w, z * .8, dk(co, .8))
                for q in range(2 if z < .9 else 5):
                    u, v = hash_(q * 13 + k * 7 + abs(i * 91 + j * 17)), hash_(q * 29 + k * 11 + abs(i * 37 + j * 71) + 1)
                    if u + v > .55 and not tag: s_ = max(1, z * 1.2); bx(d, x0 + (a + ww * (.12 + .7 * u)) * w, y0 + (b + hh * (.15 + .6 * v)) * w, s_, s_, dk(("ffcf70", "ffe6ad", "ffb45a", "a8c4ff")[q % 4], hell * (.75 + .5 * c.k * (q % 2))))
    st = 6 if z > .5 else 3; pts = [(x, fluss((x - 240) / z + 14.5)) for x in range(-st, W + 2 * st, st)]; br = 13                    # Fluss mit Bruecken
    d.polygon([(x, Y(y - br)) for x, y in pts] + [(x, Y(y + br)) for x, y in pts[::-1]], hx("16306a" if not tag else "4a90d0"))
    for q in range(60): u = hash_(q) * W; v = fluss((u - 240) / z + 14.5) + (hash_(q + 99) - .5) * 20; ln(d, (u + 3 * math.sin(c.t + q), Y(v)), (u + 3 * math.sin(c.t + q) + 3 + 2 * z, Y(v)), "3f6ab8" if not tag else "a8d8f8")
    for i in range(-nx, nx + 1):
        if i % 3 == 0: y = fluss(i * G); bx(d, X(i * G - 3), Y(y - br - 2), 6 * z, (2 * br + 4) * z, "3a3c62" if not tag else "b0a8c0")
    au = ("fff2c0", "ff5a4a")
    for wa in (0, 1):                                            # Autos: Lichter in beiden Richtungen
        for i in range(-(ny if wa else nx), (ny if wa else nx) + 1):
            for q in range(7 if z < 2 else 12):
                r_ = -1 if q % 2 else 1; sp = 26 + 30 * hash_(q + abs(i) * 7 + wa * 3); o = (hash_(q * 5 + abs(i * 3) + wa * 11 + (i < 0) * 50) * 620 + r_ * sp * c.t) % 620 - 310; e = i * G + r_ * 1.3; p = (o, e) if wa else (e, o)
                if math.hypot(p[0] / 330, p[1] / 230) > .95 or (abs(p[0]) < G and -G < p[1] < G) or (abs(p[1] - fluss(p[0])) < br and (wa or i % 3)): continue
                s_ = max(1, 1.5 * z); bx(d, X(p[0]) - s_ / 2, Y(p[1]) - s_ / 2, s_ * (1.8 if wa else 1), s_ * (1 if wa else 1.8), (au[q % 2] if not tag else BUNT[q % 8]))
    bx(d, X(-G - .5), Y(-G - .5), 3 * G * z, 2 * G * z, "2c2452" if not tag else "4a3a6a"); g = rnd(66)     # der Platz mit Leinwand und Menschen
    for q in range(150 if leute else 0): x, y = np.clip(g.normal(15, 14), -26, 56), np.clip(g.normal(3, 10), -20, 27); d.point((round(X(x)), round(Y(y))), hx(BUNT[q % 8]))
    if not tag: glow(im, X(15), Y(-18), min(300, 50 * z + 8), "c06aff", .8); bx(D(im), X(-8), Y(-27), 46 * z, max(2, 3 * z), "ffb0f0")
    return im
def weltall(c, seed=2, n=190, **k): im = grad(["04050e", "080a1e", "05060f"], n=5); sterne(im, c.t, seed, n, **k); return im
# ---- Mitsing-Balken ----
VOICE = {"1": AMB, "2": TUE, "1+2": WEI}
def balken(t, k=1):
    im = Image.new("RGB", (W * k, 49 * k)); d = D(im)
    for z in KAR:
        if not z["zeigen"] <= t < z["weg"]: continue
        s = z["text"]; x0 = (W - len(s) * 8) // 2; y = 11 if z["reihe"] == 0 else 29; col = VOICE[z["stimme"]]; akt = t >= z["start"] - .02
        f = min(1, (t - z["zeigen"]) / .2) * min(1, (z["weg"] - t) / .15 + .01)
        for i, ch in enumerate(s):
            dt = t - z["t"][i]; c = mix(col, "ffffff", max(0, .75 - dt * 3)) if dt >= -.02 else dk(col, .42 if akt else .32); y1 = y - (1 if 0 <= dt < .1 else 0)
            zeichen(d, (x0 + i * 8) * k, y1 * k, ch, dk(c, f), 8 * k)
    return im
SC = {}; ZUS = {}; AUF = []                                       # AUF: Einzelpunkte ueber dem Punktraster (Schrift, Tattoo): x, y, Radius, Hof, Farbe, Hoffarbe
DOT = os.environ.get("PUNKT") != "pixel"
def sc(*n):
    def g(f):
        for i in n: assert i not in SC, i; SC[i] = f
        return f
    return g
def szene(n, t): return SC[n](C(n, t))
WEICH = {56: 1.0, 57: 1.0, 58: 1.0, 55: .5}
def bild(t):
    n = next((n for n, a, b in SCENES if a - .001 <= t < b - .001), 70); a = SPAN[n][0]; im = szene(n, t)
    if n in WEICH and t - a < WEICH[n]:
        u = (t - a) / WEICH[n]
        if n in (56, 57): hi = grad(["060a24", "101c48", "1a2a62"], n=12); sterne(hi, t, 57, 130, h=150); im = dissolve(szene(n - 1, t), hi, u * 2) if u < .5 else dissolve(hi, im, u * 2 - 1)
        else: im = dissolve(szene(n - 1, t), im, u)
    if n in ZUS and t >= SPAN[n][1] - ZUS[n][0]: im = ZUS[n][1](C(n, t), im)       # Blick auf die Zuschauer, dieselbe Sendung auf ihrem Schirm
    k = puls(round(t, 3))[0]
    if k > .1: v = np.asarray(im, float); k *= min(1, max(0, 1 - (v.mean() - 60) / 70)); L = v.max(-1, keepdims=True); im = Image.fromarray(np.clip(v * (1 + .16 * k * np.clip((L - 110) / 100, 0, 1)), 0, 255).astype(np.uint8))
    assert im.size == (W, H), n
    return im
def _leise():
    v = np.array(B["snare"]); v = v / np.percentile(v, 95); return [(t, .7 * min(1, x)) for t, x in zip(E8, v) if x > .5 and any(a <= t < b for a, b in LEISE)]
_WELLE = sorted([(t, x) for t, x in _K] + [(t, .4) for t in Q if not any(a <= t < b for a, b in LEISE) and all(abs(t - q) > .12 for q, _ in _K)])      # Kick kraeftig, uebrige Viertel leise
_FUNK = sorted([(t, x) for t, x in _S] + _leise()); _YY, _XX = np.mgrid[0:H, 0:W]; _RAD = np.hypot(_XX - 240, (_YY - 100) * 1.25)
def takt(im, t):                                                 # Kick: Lichtwelle laeuft von der Mitte durchs Raster. Snare: einzelne Lichter funkeln. Rueckgabe: Bild, Zuschlag auf die Punktgroesse
    n = next((n for n, a, b in SCENES if a - .001 <= t < b - .001), 70); st = 1. if n in REFRAIN else .4 if 54 <= n <= 58 else .75; v = np.asarray(im, np.float32); L = v.max(-1) / 255; g = np.zeros(L.shape, np.float32)
    st *= 1 - .6 * min(1, max(0, (L.mean() - .3) / .35))          # helle Bilder: Welle zurueckhaltender
    for q, x in _WELLE:
        z = t - q + .02
        if 0 <= z < .6: g += st * x * math.exp(-z / .3) * np.exp(-((_RAD - 30 - z * 560) / 30) ** 2)
    v = v * np.minimum(1 + .42 * np.clip(g, 0, 1) * np.clip((L - .06) / .25, 0, 1), 1 / np.maximum(L, 1 / 255))[..., None]; fk = np.zeros(L.shape, np.float32); spitz = None
    for i, (q, x) in enumerate(_FUNK):
        z = t - q + .02
        if 0 <= z < .5:
            if spitz is None: spitz = np.clip((L - cv2.morphologyEx(L, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)) - .12) / .15, 0, 1)      # nur kleine Lichter: Sterne, Fenster, Lampen; keine Kanten
            fk = np.maximum(fk, st * x * min(1, z / .04) * math.exp(-z / .15) * (cv2.resize(rnd(i, 77).random((51, 120)), (W, 204), interpolation=0)[:H] < .4) * spitz)
    v = v + (255 - v) * (.75 * fk)[..., None]; return Image.fromarray(np.clip(v, 0, 255).astype(np.uint8)), np.clip(.28 * g + .4 * fk, 0, .5)
REFRAIN = set(range(24, 32)) | set(range(44, 53)) | set(range(60, 67))
def stufe(t):                                                    # Refrain: jede Szene springt aus riesigen Punkten in normale
    n = next((n for n, a, b in SCENES if a - .001 <= t < b - .001), 70); l = t - SPAN[n][0]; return (8 if l < .1 else 4 if l < .2 else 2 if l < .32 else 1) if n in REFRAIN else 1
def lyrics(a, t, k):                                             # Punktmatrix-Schrift, Buchstabe fuer Buchstabe
    p = 1.375 * k
    for z in KAR:
        if not z["zeigen"] <= t < z["weg"]: continue
        s = z["text"]; col = VOICE[z["stimme"]]; akt = t >= z["start"] - .02; f = min(1, (t - z["zeigen"]) / .2) * min(1, (z["weg"] - t) / .15 + .01)
        def farbe(i): dt = t - z["t"][i]; c = mix(col, "ffffff", max(0, .75 - dt * 3)) if dt >= -.02 else dk(col, .5 if akt else .4); return hx(dk(c, f)), (p if 0 <= dt < .1 else 0)
        dotstyle.schreibe(a, s, (W * k - len(s) * 6 * p + p) / 2, (221 + (9 if z["reihe"] == 0 else 28)) * k, p, farbe)
def frame(f, k=2):                                               # PUNKT=pixel zeigt das nackte Raster, sonst immer Dotstyle
    t = f / FPS; AUF.clear(); b = bild(t)
    if os.environ.get("PUNKT") == "pixel": o = Image.new("RGB", (W * k, 270 * k)); o.paste(b.resize((W * k, H * k), 0), (0, 20 * k)); o.paste(balken(t, k), (0, 221 * k)); return o
    auf = list(AUF); b, gr = takt(b, t); a = np.zeros((270 * k, W * k, 3), np.uint8); q = stufe(t); v = a[20 * k:221 * k]; g = dotstyle.raster(b, k, gr) if q == 1 else dotstyle.raster(b.crop((0, 0, W, 200)).resize((W // q, 200 // q), Image.BOX), q * k); v[:g.shape[0]] = g
    for x, y, r, hof, c, hc in sorted(auf, key=lambda q: q[3] == 0):
        if hof: dotstyle.kreis(v, x * k, y * k, hof * k, hx(hc))
    for x, y, r, hof, c, hc in auf: dotstyle.kreis(v, x * k, y * k, r * k, hx(c))
    lyrics(a, t, k); return Image.fromarray(a)
