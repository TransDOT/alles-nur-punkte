from core import *
def ferne(c, gx=250, gy=92, R0=13, stern=170):
    im = weltall(c, 2, stern); galaxie(im, gx, gy, R0, .5, hell=1.25); return im
@functools.lru_cache(4)
def _sterntext(txt, x0, y0, k, seed):
    m = Image.new("1", (len(txt) * 8, 8)); ImageDraw.Draw(m).text((0, 0), txt, 1, FN(8)); ys, xs = np.nonzero(np.asarray(m)); g = rnd(seed); return [(x0 + int(x) * k, y0 + int(y) * k, g.uniform(0, W), g.uniform(0, 190), g.random(), g.uniform(0, 6.283)) for x, y in zip(xs, ys)]
def sternschrift(im, t, txt, x0, y0, k, an, sitzt, weg, col, seed=717, box=None):      # Sterne sammeln sich zu Schrift (fertig bei sitzt) und stieben bei weg auseinander
    if not an < t < weg + .62: return im
    d = D(im); aus = max(0, t - weg); S = []; n = sitzt - an
    for x, y, sx, sy, r, a in _sterntext(txt, x0, y0, k, seed): u = ease((t - an - r * n * .33) / (n * .67)); S.append((lerp(sx, x, u) + math.cos(a) * aus * 420 * (.4 + r), lerp(sy, y, u) + math.sin(a) * aus * 300 * (.4 + r), u))
    if box: S = [p for p in S if box[0] < p[0] < box[2] and box[1] < p[1] < box[3]]
    if DOT: f = 1 - aus / .62; bl = sitzt - .02 < t < sitzt + .12; AUF.extend((x + k / 2, y + k / 2, k * .47, k * 1.1 if u > .95 and not aus else 0, mix("16204a", "ffffff" if bl else col, f * (.45 + .55 * u)), "04050e") for x, y, u in S); return im      # je Schriftpixel ein runder Punkt
    if not aus: ra = 1 if box else 2; [bx(d, x - ra, y - ra, k + 2 * ra, k + 2 * ra, "080a1e") for x, y, u in S if u > .95]
    q = k if sitzt - .02 < t < weg else max(1, k - 1); f = 1 - aus / .62; blitz = sitzt - .02 < t < sitzt + .12
    for x, y, u in S: bx(d, x, y, q, q, mix("16204a", "ffffff" if blitz else col, f * (.45 + .55 * u)))
    return im
PKT = ((16.93, AMB), (17.25, "5aa9ff"), (17.87, TUE)); WEG = 19.72
def titel(c, im):                                                # ALLES NUR ... : je Schlag faellt ein Punkt, auf der Snare 18.48 schlagen sie die Augen auf, auf der Snare 19.74 fliegt alles weg
    t = c.t; im = sternschrift(im, t, "ALLES NUR", 82, 126, 3, 16.0, 16.93, WEG, "e8f0ff"); d = D(im)
    for i, (z, col) in enumerate(PKT):
        u = min(1, (t - z + .24) / .24); aus = max(0, t - WEG)
        if u <= 0 or aus > .6: continue
        x = 318 + i * 30 + (i - 1) * 380 * aus; y = lerp(-20, 137, u * u) - (7 * abs(math.sin((t - z) * 9)) * max(0, 1 - (t - z) / .5) if u == 1 else 0) - 620 * aus + 500 * aus * aus
        el(d, x, y, 12, 12, "080a1e"); kugel(im, x, y, 10, col); d = D(im)
        if t > 18.46: augen(d, x, y, 10, look=(0, .1), blink=18.46 < t < 18.54)
        if 0 <= t - z < .16: r = 12 + 42 * (t - z); d.ellipse((x - r, y - r, x + r, y + r), None, hx(col))
    return im
@sc(1)
def s1(c):
    im = ferne(c, 250, 92, R0=11 + c.u * 3); return sternschrift(bruecke(c, im), c.t, "DIENER OHNE TITEL", 104, 98, 2, .35, 1.35, 3.86, "ffc65e", 101, (42, 12, 438, 142))
@sc(2)
def s2(c):
    im = bruecke(c, ferne(c, R0=14 + c.u * 2)); z = c.ab(c.cue("Sektor") - .35, .3)
    if c.t >= c.cue("Sektor"):                                                 # Zielkreis rastet ein
        d = D(im); q = c.ab(c.cue("Sektor"), .2); r = lerp(60, 20, q); x, y = 248, 73
        d.ellipse((x - r, y - r, x + r, y + r), None, AMB); [ln(d, (x + a * r * .8, y + b * r * .8), (x + a * r * 1.35, y + b * r * 1.35), AMB) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    d = D(im); el(d, 240, 176, 58, 54, "0b1622"); el(d, 240, 174, 54, 50, "28475a"); el(d, 240, 172, 48, 44, "1c3444")
    dr = c.ab(c.a, .45); eins(c, im, 240, 146 - 2 * abs(math.sin(c.t * 4.8)), 36, ruecken=dr < .3, look=(lerp(1.7, .25 * math.sin(c.t * 1.7), dr), -.9 * z), rh=(lerp(1.1, .55, z), lerp(.5, -1.45, z)), lh=(-1.15, .15 + .45 * math.sin(c.t * 4.8)), beine=False); return im
@sc(3)
def s3(c): im = weltall(c, 2, 60); galaxie(im, 250, 92, 16 + 260 * c.u ** 3, .5, hell=1.1); warp(im, c.u, 3, 250, 92); return im
@sc(4)
def s4(c):
    im = weltall(c, 5, 120); galaxie(im, 240, 98, 262 + 10 * c.l, .5 + c.l * .02); q = c.ab(c.a + .55, .4); tip = c.cue("Mikrofon"); k = max(0, 1 - abs(c.t - tip - .04) / .14)
    x, y = lerp(560, 392, q), 146; ball(im, x, y, 50, TUE, look=(-.9, .1), auf=c.m("2"), lh=(-.72 - .15 * k, .1), rh=(1.1, .5), beine=False); d = D(im)
    dick(d, (x - 62, y + 60), (x - 62, y + 8), "3a4256", 5); el(d, x - 62, y - 2, 10, 12, "8b93ad"); [ln(d, (x - 70, y - 8 + i * 4), (x - 54, y - 8 + i * 4), "5a627a") for i in range(4)]
    if 0 <= c.t - tip < .3: [d.arc((x - 62 - r, y - 2 - r, x - 62 + r, y - 2 + r), 140, 220, hx("ffffff")) for r in (16 + 40 * (c.t - tip), 24 + 40 * (c.t - tip))]
    return im
@sc(5)
def s5(c): im = weltall(c, 5, 60); warp(im, c.u, 8, 240, 100, "ffd9a0"); glow(im, 240 - 300 * c.u ** 2, 100, 30 + 120 * c.u, "ffd890", .9); return im
def sonnensystem(c, px=300, py=88, halo=1.):
    im = weltall(c, 12, 190); glow(im, -34, 60, 210, "ffb050", .75, 9); D(im).ellipse((-150, -28, 20, 142), hx("fff2c4")); D(im).arc((-151, -29, 21, 143), 270, 90, hx("ffc45a")); punkt(im, px, py, halo=halo); return im
@sc(6)
def s6(c):
    im = sonnensystem(c, halo=1.3); glow(im, 300, 88, 9 + 14 * max(0, 1 - c.l / .6), "5aa0ff", .35 + .6 * max(0, 1 - c.l / .6)); q = c.ab(c.a + .25, .35) ; w = math.sin(c.t * 13) * .22 if c.t < c.cue("Wir") + .2 else 0
    zwei(c, im, 408, 260 - 88 * q, 42, look=(-.8, -.7), lh=(-.95 + w, -1.0), rh=(1.1, .4), beine=False); e = c.ab(c.cue("Trotzdem") - .25, .3)
    eins(c, im, 132, 270 - 96 * e, 42, look=(.7, -.6), rh=(.25, .62) if c.t < c.cue("Trotzdem") else (1.1, .1), lh=(-1.1, .5), beine=False, brow=2); return im
@sc(7)
def s7(c): return titel(c, s7a(c))
def s7a(c):
    st = [16.93, 17.25]; i = sum(c.t >= x - .02 for x in st)
    
    if i == 0:
        im = sonnensystem(c, halo=1.3); glow(im, 300, 88, 9, "5aa0ff", .35); q = c.ab(c.a, .35) * 96
        if q < 95: zwei(c, im, 408, 172 + q, 42, look=(-.8, -.7), lh=(-.95, -1.0), rh=(1.1, .4), beine=False, auf=0); eins(c, im, 132, 174 + q, 42, look=(.7, -.6), rh=(1.1, .1), lh=(-1.1, .5), beine=False, brow=2)
        return im
    im = weltall(c, 12, 190, dx=-40 * i); x, y = ((285, 92), (262, 96))[i - 1]; r = (5, 34)[i - 1]; r *= 1 + .06 * (c.t - st[i - 1]); erde(im, x, y, r, 12); return im
ERDT = 19.74
@sc(8)
def s8(c): return titel(c, s8a(c))
def s8a(c):
    im = weltall(c, 12, 150, dx=-120); r = 84 + 3 * c.l; erde(im, 240, 101, r, 8 + c.l * 5, wolk=c.l * 3); g = rnd(4); d = D(im)
    sat = [(240 + math.cos(a) * 122 * 1.25, 98 + math.sin(a) * 88) for a in np.linspace(.4, 6.0, 7)]
    for x, y in sat: bx(d, x - 1, y - 1, 3, 3, "cfd6ea"); bx(d, x - 7, y - 1, 5, 2, "4a7fe0"); bx(d, x + 3, y - 1, 5, 2, "4a7fe0")
    if c.t > 18.48:                                                            # Haende auf den Tasten
        h = c.ab(18.46, .2); y0 = 201 - 34 * h; bx(d, 0, y0, W, 40, "142a3a"); bx(d, 0, y0, W, 2, "31566a")
        for i in range(26): on = (c.e * 5 + i * 3) % 7 < 2; bx(d, 14 + i * 18, y0 + 8, 12, 7, BUNT[i % 8] if on else dk(BUNT[i % 8], .35)); bx(d, 14 + i * 18, y0 + 20, 12, 7, dk(BUNT[(i + 3) % 8], .35 if (c.e + i) % 5 else 1))
        for i, x in enumerate((90, 150, 320, 390)): dn = 0 if (c.e + i) % 2 else 9; col = (AMB, AMB, TUE, TUE)[i]; ln(d, (x, y0 + 60), (x, y0 + dn), dk(col, .6), 5); el(d, x, y0 + 2 + dn, 8, 7, col)
    if c.t > 20.36:                                                            # Punktkette von Satellit zu Satellit
        q = (c.t - 20.36) / .52 * 5; pts = [(240, 176)] + sorted([p for p in sat if p[1] < 150], key=lambda p: math.atan2(p[0] - 240, -(p[1] - 98)))
        for i in range(int(q * 9)):
            a = i / 9; j = int(a)
            if j < len(pts) - 1: u = a - j; x, y = lerp(pts[j][0], pts[j + 1][0], u), lerp(pts[j][1], pts[j + 1][1], u); el(d, x, y, 2.6, 2.6, (AMB, TUE)[i % 2])
        for j, p in enumerate(pts[1:]):
            if q > j + 1: glow(im, *p, 20, "fff0b0", max(.35, 1.2 - (q - j - 1) * .5))
    return im
# ---- Bildschirme der Erde ----
def sendung(c, st):                                                             # 0 Punkt, 1 Rauschen, 2 Kugeln
    if st == 0: im = flat("0a0c1c"); el(D(im), 240, 100, 13, 13, "8fd0ff"); glow(im, 240, 100, 60, "5aa9ff", .6); return im
    if st == 1: im = rausch(240, 100, c.f).resize((W, H), 0); el(D(im), 240, 100, 26, 26, "8fd0ff"); return im
    return duo(c)
def hand_handy(c, inh, im=None, smile=0, auf=.35):
    im = im or ubahn(c); bueste(im, 128, 66, 33, WER["frau"], look=(1, .5), auf=auf, smile=smile, licht="8fd0ff", blink=blinz(c.t)); d = D(im)
    el(d, 312, 196, 62, 46, WER["frau"]["top"]); d.rounded_rectangle((246, 22, 366, 190), 9, hx("0c0c16")); schirm(im, inh, 252, 34, 108, 142, 0, gl=.4); el(D(im), 306, 183, 4, 3, "3a3a50")
    for i in range(4): d2 = D(im); d2.rounded_rectangle((358, 78 + i * 22, 382, 94 + i * 22), 7, hx(dk(WER["frau"]["skin"], 1 - i * .04)))
    D(im).rounded_rectangle((234, 108, 256, 158), 9, hx(WER["frau"]["skin"])); return im
def ubahn(c):
    im = grad(["20283c", "2c3a50", "1a2233"], n=6); d = D(im)
    for i in range(4): x = i * 130 - 14; bx(d, x, 26, 108, 84, "3e4f68"); bx(d, x + 4, 30, 100, 76, "0a0e1c"); [bx(d, x + 4 + ((c.t * 420 + k * 55 + i * 130) % 100), 40 + k * 23, 22, 2, "ffcf70") for k in range(3)]
    bx(d, 0, 8, W, 3, "b8c0d0"); bx(d, 0, 150, W, 60, "141b2a"); return im
def wohnzimmer(c, inh, kind=True, hopp=0):
    im = grad(["2b1d3c", "44294c"], n=5); d = D(im); bx(d, 0, 152, W, 50, "573048"); [bx(d, x, 0, 2, 152, "3a2546") for x in range(20, W, 46)]
    bx(d, 236, 146, 210, 12, "7a4a38"); bx(d, 250, 158, 8, 20, "5a3428"); bx(d, 424, 158, 8, 20, "5a3428"); schirm(im, inh, 246, 26, 190, 112, 7, "2a2230", gl=.55)
    bx(d, 26, 40, 40, 30, "8a5a48"); bx(d, 30, 44, 32, 22, "ffd98a"); el(d, 128, 186, 92, 12, "7a3f5a")
    if kind: person(im, 128, 184 - hopp, 108, WER["kind"], back=True, lh=(-.24, .1 - hopp * .02), rh=(.24, .1 - hopp * .02))
    return im
def buero(c, inh, tief=0, mann=True, links=False, **k):
    im = grad(["22304a", "2d4560"], n=5); d = D(im)
    for i in range(5): bx(d, 8 + i * 98, 10, 84, 70, "16243c"); [bx(d, 14 + i * 98 + (j * 13) % 70, 18 + (j * 17) % 54, 3, 4, "ffcf70") for j in range(9)]
    bx(d, 0, 160, W, 50, "8a6a50"); bx(d, 0, 160, W, 3, "b08a66"); bx(d, 322, 140, 20, 22, "1a1a28"); bx(d, 296, 158, 72, 5, "1a1a28"); schirm(im, inh, 226, 24, 212, 114, 6, gl=.45)
    if mann: bueste(im, 116, 82 + tief, 32, WER["mann"], licht="8fd0ff", **{**dict(look=(1, .1), auf=.3, smile=0, blink=blinz(c.t)), **k}); d = D(im); bx(d, 0, 186, 236, 20, "6a4c3a")
    return im
def kino(c, inh, koepfe=True, schiel=0):
    im = grad(["12060e", "2a0d1c", "16080f"], n=5); d = D(im); [bx(d, x, 0, 10, 160, "5a1226" if i % 2 else "7a1a30") for i, x in enumerate(list(range(0, 50, 10)) + list(range(430, 480, 10)))]
    schirm(im, inh, 64, 10, 352, 128, 3, gl=.5)
    for j in range(3):
        rr = 11 + j * 3; y = 146 + j * 20
        for i in range(-1, 18 - j * 3): x = i * rr * 2.5 + (j % 2) * rr; bx(d, x - rr, y + rr * .6, rr * 2, 40, dk("6a1a30", 1 - .2 * j)); w = irgendwer(i * 7 + j * 31 + 3); el(d, x + schiel * 3, y - c.hop, rr * .75, rr * .85, dk(w["hair"], .5)); d.arc((x + schiel * 3 - rr * .75, y - rr * .85 - c.hop, x + schiel * 3 + rr * .75, y + rr * .85 - c.hop), 215, 325, mix(w["hair"], "ffd0e0", .5))
    return im
@sc(9)
def s9(c): i = min(3, c.q); s = sendung(c, 0 if i < 2 else 1); return (hand_handy, wohnzimmer, buero, kino)[i](c, s)
def stadion(c, inh):
    im = grad(["080a1c", "141b40"], n=5); r = rnd(6); d = D(im); schirm(im, inh, 130, 14, 220, 94, 5, gl=.4)
    for i in range(6000): x, y = r.integers(0, W), r.integers(0, 90); q = 112 + y - abs(x - 240) * .12 * (1 - y / 90); d.point((x, q), dk(BUNT[i % 8], .5 + .5 * r.random())); d.point((x, q + 1), dk(BUNT[i % 8], .3))
    for x in (40, 440): bx(d, x - 2, 30, 4, 90, "39415e"); bx(d, x - 16, 18, 32, 14, "fff6d8"); glow(im, x, 25, 60, "cfd8ff", .3 + .5 * c.k)
    return im
def tafel(c, inh):
    im = grad(["2a3350", "3c4868"], n=5); d = D(im); schirm(im, inh, 60, 22, 360, 100, 6, "10131f", gl=.3); bx(d, 60, 128, 360, 14, "10131f"); tx(d, 240, 131, "GLEIS 4   DOT-KONFÖDERATION", AMB); bx(d, 0, 176, W, 30, "20273c")
    for i in range(9): person(im, 30 + i * 54, 203, 40 + i % 3 * 5, irgendwer(i + 40), back=True)
    return im
def automat(c, inh):
    im = flat("30527a"); d = D(im); bx(d, 90, 0, 300, 201, "9fb4cc"); bx(d, 90, 0, 5, 201, "d6e2f0"); tx(d, 240, 1, "GELDAUTOMAT", "14233a", 24); schirm(im, inh, 126, 33, 228, 98, 6, gl=.2); bx(d, 126, 142, 100, 44, "6f86a4"); [bx(d, 134 + a * 22, 146 + b * 13, 16, 9, "e8eef8") for a in range(4) for b in range(3)]; bx(d, 250, 150, 104, 8, "1c2434"); bx(d, 262, 158, 80, 5 + (c.f % 12), "7fc48a"); return im
def uhr(c, inh):
    im = grad(["4a6a58", "6a8f70"], n=5); d = D(im); dick(d, (-20, 150), (500, 60), "d99e73", 84); d.polygon([(168, 0), (300, 0), (322, 201), (190, 201)], hx("22222e")); d.rounded_rectangle((146, 22, 334, 180), 26, hx("0c0c16")); schirm(im, inh, 158, 34, 164, 134, 0, gl=.2); bx(D(im), 336, 84, 7, 26, "9a9ab0"); return im
@sc(10)
def s10(c): i = min(3, c.q); return (stadion, tafel, automat, uhr)[i](c, duo(c))
@sc(11)
def s11(c): an = c.t > 26.71; return platz(c, duo(c) if an else sendung(c, 1), 1 if an else .35, c.ab(26.4, .4), hoch=c.ab(26.6, .25))
