from core import *
from s6_refrain3 import *
@sc(67)
def s67(c):
    T = [237.04, 238.24, 239.54, 240.92]; i = sum(c.t >= x - .02 for x in T)
    if i == 0: return figur(c, 1.0 - .02 * c.l, 1)
    dt = c.t - T[i - 1]; z = 1 + .25 * max(0, 1 - dt / .35) ** 2 - .02 * dt
    if i == 1: return figur(c, .30 * z, 1)
    if i == 2: return figur(c, .155 * z, 1)
    im = weltall(c, 12, 190)
    if i == 3: erde(im, 240, 101, 70 * z, 10 + c.t); return im
    punkt(im, 240, 73, halo=1.3); glow(im, 240, 73, 9 + 20 * max(0, 1 - dt / .5), "5aa0ff", .4); return im
def kindwinkt(c): im = grad(TAG, n=6); haeuser(im, 68, 160, 40, 90, True, 40); d = D(im); bx(d, 0, 160, W, 50, "a07a90"); w = math.sin(c.t * 13) * .08; person(im, 240, 210, 170, WER["kind"], look=(0, -.15), smile=1, auf=0, rh=(.18 + w, -.32), lh=(-.12, .26)); return im
@sc(68)
def s68(c):
    src = weltall(c, 12, 190); punkt(src, 240, 73, halo=1.3); glow(src, 240, 73, 9, "5aa0ff", .4); wi = c.cue("winkt"); im = bruecke(c, src, gross=False); q = c.ab(wi - .12, .22); d = D(im)
    gr = c.ab(wi + .55, .5) * (1 - c.ab(c.b - .55, .4)); vor = kindwinkt(c) if q > 0 else None
    if q > 0: r = int(56 * q); el(d, 240, 76, r + 4, r + 4, "f4f1ff"); s = Image.new("RGB", (260, 260), vor.getpixel((2, 0))); s.paste(vor.crop((115, 0, 375, 201)), (0, 59)); s = s.resize((2 * r + 1, 2 * r + 1), Image.BOX); m = Image.new("L", s.size); ImageDraw.Draw(m).ellipse((0, 0, 2 * r, 2 * r), 255); im.paste(s, (240 - r, 76 - r), m)
    w = math.sin(c.t * 13) * .22 if c.t > wi + .5 else 0; h = c.ab(wi + .3, .3); zwei(c, im, 372, 150, 34, look=(-.9, -.6), rh=(lerp(1.1, .8, h) + w, lerp(.4, -1.05, h)), beine=False, smile=1); eins(c, im, 112, 152, 34, look=(.9, -.6), beine=False, smile=1 if c.t > wi + 1 else 0)
    if gr > .8 and DOT: AUF.extend((x, y, 0, 1.15, HG_, HG_) for x, y in TINTE); AUF.extend((x, y, .5, 0, "1c2340", "") for x, y in TINTE)
    if gr > 0: R_ = lerp(56, 262, gr); cx, cy = 240, lerp(76, 100, gr); yy, xx = np.mgrid[0:H, 0:W]; m = np.hypot(xx - cx, yy - cy); a = np.asarray(im).copy(); a[m < R_ + 4] = hx("f4f1ff"); v = np.asarray(vor); a[m < R_] = v[m < R_]; im = Image.fromarray(a)
    return im
TINTE = []; HG_ = "efc9a4"
def buch(im, x, y, k, zu, c):
    d = D(im); w = 92 * k; h = 62 * k; u = math.cos(zu * math.pi / 2)
    if zu < 1: d.polygon([(x, y - h), (x + w, y - h - 4), (x + w, y + h - 4), (x, y + h)], hx("fff7e0")); d.polygon([(x, y - h), (x - w * u, y - h - 4 - 14 * (1 - u)), (x - w * u, y + h - 4 - 14 * (1 - u)), (x, y + h)], hx("f0e4c4")); ln(d, (x, y - h), (x, y + h), "a05a3a", 3); el(d, x + w / 2, y - 4, 6 * k, 6 * k, "2a3a8a")
    else: bx(d, x, y - h, w, 2 * h, "a03a4a"); bx(d, x + 5, y - h + 5, w - 10, 2 * h - 10, "b84a5a"); el(d, x + w / 2, y, 11 * k, 11 * k, "ffd98a"); bx(d, x, y - h, 6, 2 * h, "7a2a38")
@sc(69)
def s69(c):
    oe = c.cue("Ökosystem"); W_ = 248.37; q = c.ab(W_ + .62, .01)
    if c.t < W_: im = bruecke(c, sonnensystem(c), crew=False)
    else:
        u = (c.t - W_) / .64; im = weltall(c, 5, 120)
        if u < 1: warp(im, 1 - u, 8, 240, 100)
        else: galaxie(im, 240, 90, 262 - 5 * (c.t - W_), .7 + c.l * .02)
    zu = c.ab(oe - .12, .4); sink = c.ab(W_ - .1, .5); eins(c, im, 146, 112, 58, look=(.7, .7) if c.t < oe else (0, 0), lh=(-1.1, .4), rh=(1.36, .5) if sink < .5 else (1.1, .45), beine=sink > .5 and False)
    if sink < 1: buch(im, lerp(312, 222, zu), 118 + 170 * sink, .95, zu, c); el(D(im), 146 + 1.36 * 58, 112 + .5 * 58 + 170 * sink, 10, 10, mix(AMB, "ffffff", .18))
    if c.t > W_: v = c.nach("Eure", .4); zwei(c, im, lerp(560, 332, v), 112, 58, look=(-.2, 0), lh=(-1.1, .4), rh=(1.05, -.2), beine=False)
    return im
@sc(70)
def s70(c):
    K, A_, E = 254.44, 257.13, 257.75
    if c.t < K - .02:
        q = ease(c.l / 1.2); im = weltall(c, 2, 170); galaxie(im, lerp(240, 250, q), lerp(90, 92, q), lerp(250, 13, q ** .5), .8 - .3 * q, hell=1.2); ab = 230 * (c.l / .5) ** 2
        if c.l < .5: eins(c, im, 146, 112 + ab, 58, lh=(-1.1, .4), rh=(1.1, .45), beine=False); zwei(c, im, 332, 112 + ab, 58, look=(-.2, 0), lh=(-1.1, .4), rh=(1.05, -.2), beine=False)
        return im
    im = flat("000000"); dt = c.t - K; d = D(im)
    if dt < .1: k = passt(weltall(c, 2, 170), W, max(3, int(H * (1 - dt / .1)))); im.paste(k, (0, (H - k.height) // 2)); bx(d, 0, 99, W, 3, "dfe8ff")
    elif dt < .3: w = W * (1 - (dt - .1) / .2) ** 2; bx(d, 240 - w / 2, 99, max(2, w), 3, "ffffff"); glow(im, 240, 100, 60, "8fb0ff", .7)
    if c.t >= E: return dim(im, 0)
    if dt >= .1:
        z = max(0, 1 - (c.t - A_) / .55) if c.t >= A_ - .02 else 0; punkt(im, 240, 100, halo=1. + z); glow(im, 240, 100, 9 + 46 * z, "5aa0ff", .3 + .7 * z)
        if c.t > A_: im = dim(im, 1 - ease((c.t - A_ - .3) / .3))
    return im
