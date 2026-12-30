from core import *
from s4_refrain2 import *
def schild(d, x, y, k=1., dr=0.):
    ww, hh = 15 * k, 9 * k; ca, sa = math.cos(dr), math.sin(dr); P_ = [(-ww, -hh), (ww - 5, -hh), (ww, 0), (ww - 5, hh), (-ww, hh)]; d.polygon([(x + a * ca - b * sa, y + a * sa + b * ca) for a, b in P_], hx("e8dcc0")); d.point((round(x + (ww - 6) * ca), round(y + (ww - 6) * sa)), (138, 90, 60)); ln(d, (x - 9 * k * ca, y - 9 * k * sa), (x + 5 * k * ca, y + 5 * k * sa), "b8a47c")
def milch(im, t, h=H, w=W, seed=57, cx=None, hell=1.):                           # Milchstrassenband am Nachthimmel
    d = D(im); g = rnd(seed); cx = cx or w / 2
    for i in range(1500): a = g.uniform(-1, 1) * w * .75; b = g.normal(0, 15 + 9 * math.sin(a / 60)); x, y = cx + a * .86 - b * .5, h * .42 - a * .42 + b * .86; v = g.random() ** 2; d.point((x, y), mix("1b2450", ("cfd8ff", "ffe2c0")[i % 2], v * hell)) if 0 <= y < h else None
@sc(55)
def s55(c):
    im = grad(["070a22", "152050", "3a3f86", "8a6a9c"], n=12); sterne(im, c.t, 55, 130, h=120, hell=1.5); [(punkt(im, x, y, "ffffff"), glow(im, x, y, 8, "9ab8ff", .6)) for x, y in ((140, 50), (330, 36), (236, 74))]; d = D(im); pan = 10 * (1 - ease(c.l / 5)); haeuser(im, 55, 158, 40, 84, False, 44, dunkel=True); d = D(im); bx(d, 0, 158, W, 50, "191a38")
    bx(d, 384, 26, 78, 132, "211e44"); bx(d, 404, 40, 38, 46, "2e2140"); glow(im, 423, 62, 46, "ffb060", .4); d = D(im); bx(d, 407, 43, 32, 40, "c98a4a"); el(d, 423, 82, 14, 12, WER["alte"]["top"]); kopf(im, 423, 62, 9, WER["alte"], look=(-.4, -1), smile=1); d = D(im); bx(d, 401, 82, 44, 5, "6b4a78"); bx(d, 392, 42, 11, 42, "5d466c"); bx(d, 443, 42, 11, 42, "5d466c"); K = [c.cue("keiner", i) for i in (1, 2, 3)]; hebt = c.cue("Stell")
    L = [(34, irgendwer(3), 104), (84, irgendwer(12), 98), (134, WER["mann"], 108), (184, irgendwer(21), 100), (238, WER["kind"], 78), (290, irgendwer(33), 106), (340, WER["frau"], 104), (392, irgendwer(41), 98), (444, irgendwer(5), 106)]
    for i, (x, w, h) in enumerate(L):
        q = c.ab(hebt + (0 if i == 4 else 1.3 + abs(i - 4) * .28), .8); br = .6 * math.sin(c.t * 1.5 + i); person(im, x, 206 + (i % 2) * 3 + pan * .4, h + br, w, look=(0, lerp(.9, -1, q)), smile=1 if q > .6 else 0, blink=blinz(c.t * .8, i)); d = D(im)
        if i != 4: j = i % 3; z = max(0, c.t - K[j] - .05 * i); y0 = 206 - h - 10; schild(d, x + 8 * math.sin(z * 1.3 + i) * min(1, z) + z * (5 * (1 if i % 2 else -1) if i < 6 else -26), y0 + (0 if i % 2 else -3) - z * 17 - z * z * 1.5, 1, .5 * math.sin(z * 1.7 + i) * min(1, z)) if y0 - z * 17 > -20 else None
    return im
@sc(56)
def s56(c):
    im = grad(["060a22", "101c48", "28346c"], n=10); sterne(im, c.t, 56, 130, h=120); d = D(im); aus, ma = c.cue("aus"), c.cue("Mangel")
    for x, r in ((30, 46), (110, 34), (410, 50), (470, 40)): el(d, x, 92, r, r * .9, "0f2036"); bx(d, x - 4, 100, 8, 60, "0c1828")
    bx(d, 0, 148, W, 60, "142a34"); [ln(d, (x * 11 % 480, 152 + x * 7 % 46), (x * 11 % 480 + 1 + math.sin(c.t * 1.2 + x) * 1.4, 148 + x * 7 % 46), "1f3f46") for x in range(90)]
    ln(d, (380, 176), (380, 40), "2a3350", 4); el(d, 380, 36, 9, 9, "ffe2a0"); glow(im, 380, 40, 120, "ffb860", .5 + .03 * math.sin(c.t * 1.4)); d = D(im)
    d.ellipse((-40, 158, 132, 196), hx("0c1a38")); d.ellipse((-34, 160, 126, 193), hx("16285a")); g = rnd(561)          # stiller Teich, die Sterne spiegeln sich
    for i in range(26): px, py = g.uniform(-10, 112), g.uniform(166, 188); px += .8 * math.sin(c.t * 1.1 + i); (ln(d, (px, py), (px + 1 + i % 3, py), mix("16285a", ("cfe0ff", "ffe2b0")[i % 2], .35 + .4 * abs(math.sin(c.t * .9 + i * 2))))) if ((px - 46) / 78) ** 2 + ((py - 176) / 15) ** 2 < .9 else None
    [bx(d, 150, y, 180, 7, "7a5038") for y in (112, 124, 146)]; [bx(d, x, 110, 5, 72, "2c2430") for x in (160, 315)]; at = 1.5 * math.sin((c.t - aus) * 1.35); si = 13 * c.ab(aus, 1.6) - 4 * c.ab(aus - .9, .8) * (1 - c.ab(aus, 1.6)); w = WER["mann"]; x, y = 240, 58 + si * .5 - at * .5
    be, bl, to = w["legs"], c.cue("Mangel"), w["top"]; sy = 96 + si; at2 = .5 * at             # sy = Schulterhoehe, das Becken bleibt fest auf der Sitzflaeche
    for s in (-1, 1): dick(d, (x + s * 21, 160), (x + s * 22, 190), dk(be, .82), 13); el(d, x + s * 24, 194, 13, 6, "14101e")
    dick(d, (x - 24, sy), (x + 24, sy), to, 21); d.polygon([(x - 34, sy), (x + 34, sy), (x + 26, 148), (x - 26, 148)], hx(to))
    bx(d, x - 27, 141, 54, 11, be); [dick(d, (x + s * 14, 148), (x + s * 21, 158), be, 20) for s in (-1, 1)]; [el(d, x + s * 21, 157, 8, 6, dk(be, 1.18)) for s in (-1, 1)]
    bx(d, x - 9, y + 22, 18, max(4, sy - y - 24), dk(w["skin"], .8)); d.polygon([(x - 14, sy - 10), (x, sy + 2), (x + 14, sy - 10)], hx("ffffff")); d.polygon([(x - 4, sy - 2), (x + 4, sy - 2), (x + 7, sy + 28), (x, sy + 35), (x - 7, sy + 28)], hx("e02b3c"))
    for s in (-1, 1): dick(d, (x + s * 30, sy + 3), (x + s * 39, 127 + si * .25), dk(to, .88), 14); dick(d, (x + s * 39, 127 + si * .25), (x + s * 22, 146), dk(to, .88), 12); el(d, x + s * 19, 148, 8, 6, w["skin"])
    hau = c.ab(aus - .1, .3) * (1 - c.ab(aus + 1.7, .5)); rf = c.cue("rief")
    kopf(im, x, y, 25, w, blink=aus - .4 < c.t < aus + 3.4 or (c.t < rf and blinz(c.t * .7)), smile=1 if c.t > aus + 1.8 else 0, auf=.35 if 0 < c.t - aus < 1.6 else 0, look=(.9 * hau + .9 * c.ab(bl - .1, .25) * (1 - c.ab(rf + .15, .4)), lerp(-.3 * c.ab(aus + 3.4, 1), -.62, c.ab(rf + .15, .5))), licht="ffc070"); d = D(im)
    z = c.t - aus
    if 0 < z < 3.6:                                                                      # Atemhauch: duenn am Mund, dichter erst neben dem Gesicht
        for i in range(12):
            u = z - i * .12
            if u > 0: xx, yy = x + 9 + u * 44, y + 13 - u * 7 + 5 * u * math.sin(i * 2.3); glow(im, xx, yy, 2 + u * 13, "c8d8ff", .6 * min(1, .25 + u * 1.6) * max(0, 1 - u / 2.4))
    ruf = c.cue("rief"); lebt = c.t < ruf + .12; d = D(im); klingel = lebt and (c.t < aus or ma - .1 < c.t < ruf); zt = math.sin(c.t * 60) * 1.2 if klingel and c.t % .8 < .45 else 0
    if lebt: glow(im, 300, 128, 36 if klingel else 20, "8fc0ff", .7 if klingel else .3); d = D(im)
    hx_ = 300 + zt; d.rounded_rectangle((hx_ - 11, 109, hx_ + 10, 146), 3, hx("4a5270")); d.rounded_rectangle((hx_ - 10, 110, hx_ + 9, 145), 2, hx("10101c")); bx(d, hx_ - 8, 114, 16, 27, "a8d0ff" if klingel else "4a6a9c" if lebt else "181c30"); bx(d, hx_ - 11, 146, 22, 1, "3a2418")   # Handy steht auf der Sitzflaeche an der Lehne
    if lebt: el(d, hx_, 125, 4, 4, "ff5d73"); bx(d, hx_ - 5, 134, 10, 2, "f4f1ff")
    ge = c.cue("Gedanke")
    for i, (bxx, by, col, tl) in enumerate(((196, 44, "ff5d73", aus + .25), (290, 34, "ffb03b", aus + .55), (176, 84, "5aa9ff", aus + .9), (322, 74, "5ee08a", aus + 1.15), (212, 16, "ff8ad8", ge), (268, 14, "ffe066", ge + .4))):
        an = c.ab(c.a - .5 + i * .16, .3); z = c.t - tl
        if z < 0:                                                 # Meldung: Sprechblase mit Zeichen
            wx, wy = bxx + 2 * math.sin(c.t * 3 + i), by + 2 * math.sin(c.t * 4 + i * 2); w2, h2 = 12 * an, 9 * an
            if an > .2:
                d = D(im); d.rounded_rectangle((wx - w2, wy - h2, wx + w2, wy + h2), 3, hx("f4f1ff")); d.polygon([(wx - 4, wy + h2 - 1), (wx + 4, wy + h2 - 1), (wx + (3 if wx < 300 else -3), wy + h2 + 5)], hx("f4f1ff"))
                if i % 3 == 0: bx(d, wx - 1, wy - 6, 3, 7, col); bx(d, wx - 1, wy + 3, 3, 3, col)
                elif i % 3 == 1: d.rectangle((wx - 7, wy - 4, wx + 7, wy + 5), hx(col)); ln(d, (wx - 7, wy - 4), (wx, wy + 1), "f4f1ff"); ln(d, (wx, wy + 1), (wx + 7, wy - 4), "f4f1ff")
                else: [bx(d, wx + q * 5 - 1, wy - 1, 3, 3, col) for q in (-1, 0, 1)]
        else:                                                     # loest sich auf und wird zum Gluehwuermchen
            v = ease(z / 1.4); wx = bxx + (22 + 8 * i) * v * (1 if i % 2 else -1) + 13 * math.sin(c.t * .7 + i * 1.9) * v; wy = by + (30 - 4 * i) * v + 8 * math.sin(c.t * .9 + i * 1.3) * v
            if z < .35: d = D(im); rr = 9 * (1 - z / .35); el(d, wx, wy, rr * 1.2, rr, "fff6d8")
            hell = .45 + .55 * abs(math.sin(c.t * 1.3 + i * 1.1)); glow(im, wx, wy, 11, "ffe08a", hell); bx(D(im), wx - 1, wy - 1, 2, 2, "fff6c8")
    return im
S_ = 530
@sc(57)
def s57(c):
    me = c.cue("Mensch"); im = Image.fromarray(_grad(("0a1238", "070b26", "0b1438", "1d2c66", "3a4a8c"), S_, S_, 16)) if False else Image.fromarray(np.asarray(grad(["060a24", "0a1238", "1a2a62", "37478a"], S_, S_, 16))); w = .25 + .75 * c.ab(191.36, 7) * (1 - .75 * c.ab(198.6, 1.4)); pan = 74 * c.ab(me - 1.7, 1.9); d = D(im)
    X, Y, b, g = (lambda r: (r.integers(0, S_, 420), r.integers(0, S_, 420), r.random(420), r.integers(0, 4, 420)))(rnd(571)); milch(im, c.t, S_, S_, 57, 265 - pan * .15)
    for x, y, v, k in zip(X, Y, b, g): z = v ** 3 * .85 + .15; d.point((int(x - pan * .1) % S_, int(y)), mix("0a1238", ("ffe9c4", "cfe0ff", "ffffff", "b5c8ff")[k], z * (1 if math.sin(c.t * (1 + v) + k * 9) > -.5 else .6)))
    s2 = c.ab(181, 3)
    for x, col in ((296, AMB), (308, TUE)): punkt(im, x, 196, col, halo=1.1 * s2 + .01) if s2 > .1 else None; glow(im, x, 196, 10, col, .5 * s2)
    d = D(im); hy = lambda x: 322 + ((x + pan - 300) / 300) ** 2 * 46; d.polygon([(0, S_)] + [(x, hy(x)) for x in range(0, S_ + 10, 10)] + [(S_, S_)], hx("0f2a30")); r = rnd(572); bo = lambda x: math.sin(c.t * 2.1 - x * .035) * w
    for i in range(520): x = r.random() * S_; y = hy(x) + r.random() ** 2 * 70; L = 4 + r.random() * 5; ln(d, (x, y), (x + (1.2 + 3.4 * bo(x)) + 2 * w, y - L), mix("173c40", "2f6a5c", r.random()))
    sit = c.ab(199.5, .9); mx, fx = 265 - pan, 265 - pan + 128 + 190 * (1 - min(1, max(0, (c.t - me + 2.6) / 2.7)))
    for x, wer, da in ((mx, WER["mann"], 1), (fx, WER["frau"], 1)):
        y = hy(x) + 6; h = 92; sk = 24 * sit; person(im, x, y + sk, h, wer, back=True, lh=(lerp(-.16, -.27, sit), lerp(.3, .22, sit)), rh=(lerp(.16, .27, sit), lerp(.3, .22, sit)), geh=.5 * math.sin(c.t * 7) if wer is WER['frau'] and me - 2.6 < c.t < me + .1 else 0); d = D(im); ky = y + sk - h + 14; bw = h * .13; wd = (6 + 9 * w) + 4 * bo(x)
        if wer is WER["mann"]: ln(d, (x - 7, ky + 15), (x + 7, ky + 16), "e02b3c", 3); d.polygon([(x + 3, ky + 15), (x + 9, ky + 14), (x + 12, ky + 20), (x + 6, ky + 22)], hx("e02b3c")); d.polygon([(x + 6, ky + 20), (x + 8 + wd * .6, ky + 17 + 2 * bo(x + 30)), (x + 10 + wd * 1.5, ky + 20 + 5 * bo(x + 60)), (x + 9 + wd * .6, ky + 23 + 2 * bo(x + 30))], hx("e02b3c")); [ln(d, (x + k * 3, ky - 13), (x + k * 3 + 3 + 3 * bo(x) + 3 * w, ky - 17), wer["hair"], 2) for k in (-2, -1, 0, 1, 2)]
        else: [ln(d, (x + 6, ky + 2 + k * 3), (x + 14 + wd * 1.1, ky + 4 + k * 4 + 4 * bo(x + k * 9)), wer["hair"], 4) for k in range(6)]; d.polygon([(x + bw, y + sk - h * .4), (x + bw + wd, y + sk - h * .24 + 3 * bo(x)), (x - bw, y + sk - h * .2)], hx(dk(wer["top"], .85)))
        if sit > 0: [dick(d, (x + s * 6, y - 4), (x + s * (6 + 17 * sit), y - 5 * sit), wer["legs"], 12) for s in (-1, 1)]; d.polygon([(x - 40, y + 3)] + [(x - 40 + k * 8, hy(x - 40 + k * 8) + 7) for k in range(11)] + [(x + 40, y + 40), (x - 40, y + 40)], hx("0f2a30")); [ln(d, (x - 38 + k * 5, hy(x - 38 + k * 5) + 12), (x - 38 + k * 5 + 1 + 3 * bo(x + k * 5), hy(x - 38 + k * 5) + 2), mix("173c40", "2f6a5c", (k * 7 % 10) / 10)) for k in range(16)]
    a = 180 * (.5 - .5 * math.cos(2 * math.pi * ease((c.t - 191.36) / 7.84))) if 191.36 < c.t < 199.2 else 0
    if a > .2: im = im.rotate(a, Image.NEAREST)
    return im.crop((25, 164, 505, 365))
# Lichterblume: Fenster und Menschen geben je ein Licht ab. Fuenf Ringe um die Mitte ueber der Stadt, genau spiegelgleich, alle Punkte gleich gross.
_RING = (30, 51, 72, 93, 115); _MY = 134                         # Radien; Mitte liegt hinter den Haeusern
_BL = [(k, a) for k in range(5) for a in range(9 if k % 2 else 18, 91, 18)]          # nur die linke Haelfte, 90 = Achse; rechts wird gespiegelt
def _ort(r, a): w = math.radians(a); return 239.5 - r * math.cos(w), _MY - r * math.sin(w)
@functools.lru_cache(1)
def _spiegelstadt():                                             # Umrisse spiegelgleich, Fenster links und rechts verschieden
    h = Image.new("RGBA", (W, H), (0, 0, 0, 0)); haeuser(h, 354, 176, 24, 60, False, 24); v = np.array(h); v[:, 240:] = v[:, :240][:, ::-1]; n, L = cv2.connectedComponents((v[..., :3].max(-1) > 140).astype(np.uint8)); g = rnd(5)
    for i in range(1, n):
        if g.random() < .38: y, x = np.where(L == i); v[y, x] = v[max(0, y.min() - 1), x.min()]
    return Image.fromarray(v)
def licht(im, x, y, col, gross=True): d = D(im); el(d, x, y, 2 if gross else 1, 2 if gross else 1, col); d.rectangle((x - 1, y, x + 1, y), hx("ffffff")); d.rectangle((x, y - 1, x, y + 1), hx("ffffff"))
@sc(58)
def s58(c):
    q = ease(c.l / 9.5); A_ = ["060a24", "0e1a4a", "2a3a7c"]; Z = ["2a3a8a", "b86a9a", "ffb48a"]; im = grad([mix(a, z, q) for a, z in zip(A_, Z)], n=14); sterne(im, c.t, 58, 130, h=120, hell=1 - .8 * q)
    lo, wa, ve = c.cue("löst"), c.cue("wachsen"), c.cue("wirklich"); auf = [c.cue("Nimm"), c.cue("mit"), c.cue("gehn"), wa]; atem = 1 + .012 * c.swing(4); we = c.ab(wa - .04, .4)
    welle = lambda r: max([math.exp(-((r - (c.t - z) * 260) / 26) ** 2) for z in (wa, ve) if c.t > z] or [0])                                  # Licht laeuft von innen nach aussen
    glow(im, 240, _MY, 60 + 70 * q, "ffb070", .5 * q); rad = [r * atem for r in _RING]; rad[4] = lerp(rad[3], rad[4], we)
    m = Image.new("L", (W, H), 0); d = D(m)
    for k in range(4):
        u = c.ab(auf[k] - .04, .5)
        if u > 0:
            for a in range(9 if k % 2 else 18, 181, 18):
                for b in (a - 9, a + 9):
                    if 0 < b < 180: x, y = _ort(rad[k], a), _ort(rad[k + 1], b); v = .42 + .14 * c.ab(wa, .4) + .4 * welle(rad[k] + 10); d.line((round(x[0]), round(x[1]), round(lerp(x[0], y[0], u)), round(lerp(x[1], y[1], u))), int(255 * min(1, v)))
    v = np.array(m); v[:, 240:] = v[:, :240][:, ::-1]; im.paste(flat("fff0d0"), (0, 0), Image.fromarray(v)); vorn = []                       # Linien exakt gespiegelt
    if c.t > ve:                                                 # am Ende strahlt es ueber den ganzen Himmel weiter
        for r in range(137, 300, 22):
            f = c.ab(ve + (r - 115) / 420, .18)
            for a in range(9 if (r - 137) // 22 % 2 else 18, 90, 9 if r > 200 else 18):
                x, y = _ort(r, a)
                if f > 0 and x > 3 and y > 3: [(glow(im, xx, round(y), 5, "fff0d0", .5 * f), licht(im, xx, round(y), ("fff0d0", AMB, TUE)[r // 22 % 3], f > .5)) for xx in (round(x), 479 - round(x))]
    for k, a in _BL:
        s = lo + .62 * min(k, 3) + .012 * (90 - a) + (.35 if k == 4 else 0); x, y = _ort(rad[k], a); u = ease((c.t - s) / 1.9)
        if c.t < s or (k == 4 and we <= 0): continue
        if k < 4: x0 = 239.5 - (239.5 - x) * 1.7 - 26 * (a < 90); x = lerp(max(12, x0), x, u); y = lerp(158 + (k * 13 + a) % 30, y, u) + 3 * math.sin(c.t * 2 + k) * (1 - u)
        w = welle(rad[k]); col = (AMB, "fff0d0", TUE)[k % 3]
        for xx in {round(x), 479 - round(x)}: vorn.append((u < .8, xx, round(y), col, w, 6 + 5 * w))
    def lichter(L): [(glow(im, x, y, r, col, .5 + .4 * w), licht(im, x, y, col)) for _, x, y, col, w, r in L]
    lichter([z for z in vorn if not z[0]]); h = _spiegelstadt(); im.paste(h, (0, 0), h); lichter([z for z in vorn if z[0]])
    H_ = hx(mix("0c2026", "2a3a4a", q)); d = D(im); d.polygon([(70, 201), (130, 188), (190, 177), (240, 174), (290, 177), (350, 188), (410, 201)], H_)
    for x, w in ((222, WER["mann"]), (258, WER["frau"])): person(im, x, 201, 44, w, back=True, lh=(-.27, .22), rh=(.27, .22)); d = D(im); [el(d, x + s * 6, 188, 5, 3, w["legs"]) for s in (-1, 1)]
    D(im).polygon([(70, 201), (140, 193), (205, 189), (275, 189), (340, 193), (410, 201)], H_)
    return im
