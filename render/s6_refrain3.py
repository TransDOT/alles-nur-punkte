from core import *
from s5_bridge import *
TAG = ["5a8ae0", "ffa08a", "ffd890"]
def tanzpaar(im, c, L, y=196, h=96, abst=88, x0=64):
    p = c.q % 4; u = min(1, c.dq / .22); A_ = [((-.24, -.26), (.24, -.26)), ((-.3, .02), (.3, .02)), ((-.24, -.28), (.28, .1)), ((-.28, .1), (.24, -.28))]; a, b = A_[(p - 1) % 4], A_[p]; f = lambda i: tuple(lerp(a[i][k], b[i][k], ease(u)) for k in (0, 1)); j = 9 * math.sin(math.pi * min(1, c.dq / .5))
    for i, w in enumerate(L):
        if w: person(im, x0 + i * abst, y - j * (1 if i % 2 == c.q % 2 else .3), h * (.8 if w is WER["kind"] else 1), w, lh=f(0), rh=f(1), geh=.6 * c.swing(2), smile=1, auf=max(c.m("1"), c.m("2")), look=(.3 * c.swing(4), 0), blink=blinz(c.t, i))
def selbst(c): im = strahlen(grad(["ff7a9a", "ffb060"], n=5), c, a=.1); tanzpaar(im, c, [WER["frau"], WER["kind"], PARTY, WER["alte"]], 200, 150, 104, 84); return im
@sc(59)
def s59(c):
    a = c.cue("Alles"); q = c.ab(a - .03, .35); im = platz(c, selbst(c) if q > 0 else flat("05050c"), 1 if q > 0 else .1, 1, tag=True, arme=1. if q > 0 else 0, himmel=[mix(x, y, q) for x, y in zip(("2a3a8a", "b86a9a", "ffb48a"), TAG)]); 
    if q > 0: glow(im, 70, 70, 60 + 60 * q, "fff0b0", .9 * q); z = max(0, 1 - (c.t - a) / .5); im = Image.blend(im, flat("fff4d0"), .55 * z)
    return im
@sc(60)
def s60(c):
    im = grad(TAG, n=8); haeuser(im, 60, 150, 50, 110, True, 40); d = D(im); bx(d, 0, 150, W, 60, "a07a90"); L = [irgendwer(12), PARTY, None, irgendwer(33), WER["frau"]]; tanzpaar(im, c, L, 184, 92, 92, 56); j = 9 * math.sin(math.pi * min(1, c.dq / .5)) * (1 if 1 == c.q % 2 else .3)
    u = c.q % 4; H_ = [((-1.1, -.9), (1.1, -.9)), ((-1.35, .1), (1.35, .1)), ((-1.1, -.9), (1.2, .5)), ((-1.2, .5), (1.1, -.9))][u]; ball(im, 240, 160 - 1.6 * j, 27, "5ee08a", lh=H_[0], rh=H_[1], geh=c.swing(2), auf=max(c.m("1"), c.m("2")), blink=False, look=(.5 * c.swing(4), 0)); return im
@sc(61)
def s61(c):
    im = grad(TAG, n=8); d = D(im); el(d, 240, 210, 380, 74, "8ac070"); T1 = c.cue("Thron"); T2 = c.cue("baut", 1); m = max(c.m("1"), c.m("2")); n1 = (c.t - T1) / .5; n2 = (c.t - T2) / .55; k = 1.2
    for i in range(20):                                                            # Mauer wird Tisch
        r, q = divmod(i, 5); u = ease((n2 - (19 - i) * .02) / .62); a = (352 + (q * 22 - 55 + (r % 2) * 8) * 1.1, 182 - (r + 1) * 14, 23, 13); b = (196 + (i % 10) * 26, 150 + (i // 10) * 8, 26, 8); x, y, w, h = [lerp(p, s, u) for p, s in zip(a, b)]; y -= 34 * math.sin(math.pi * u); bx(d, x, y, w - 1, h - (u < .9), mix("b87a70" if i % 3 else "a4665e", "e8c8a0", u))
    if n2 > .9: [bx(d, x, 166, 7, 24, "a4765e") for x in (206, 440)]
    if n1 <= 0: thron(d, 96, 184, 8, k); ball(im, 96, 126 - c.hop, 19, "e8a0c0", auf=m, beine=False, lh=(-1.2, .5), rh=(1.2, .5)); d = D(im); [d.polygon([(86 + j * 6.6, 110 - c.hop), (89.3 + j * 6.6, 100 - c.hop), (92.6 + j * 6.6, 110 - c.hop)], hx("fff3b0")) for j in range(3)]
    else:
        A_ = [(-38, -12, 76, 12), (-32, -22, 64, 10), (-28, -34, 56, 12), (-38, -52, 13, 30), (25, -52, 13, 30), (-24, -66, 48, 32), (-24, -96, 48, 30)]; B_ = [(14, 164, 160, 9), (22, 173, 8, 18), (158, 173, 8, 18), (14, 150, 160, 6), (14, 140, 160, 6), (14, 130, 160, 6), (90, 173, 8, 18)]
        for i in (6, 5, 4, 3, 2, 1, 0): u = ease((n1 - (6 - i) * .05) / .7); a = (96 + A_[i][0] * k, 184 + A_[i][1] * k, A_[i][2] * k, A_[i][3] * k); x, y, w, h = [lerp(p, s, u) for p, s in zip(a, B_[i])]; y -= 24 * math.sin(math.pi * u); bx(d, x, y, w, h, mix("d8304a" if i in (2, 5, 6) else "ffd24a", "ffd24a", u)); bx(d, x, y, w, 1, "fff3b0")
        ball(im, 73, lerp(126, 146, ease(n1)) - 30 * math.sin(math.pi * min(1, n1)) - c.hop, 17, "e8a0c0", auf=m, lh=(-1.1, -.3), rh=(1.1, -.3))
        for i, col in ((0, "ff5d73"), (2, "5aa9ff"), (3, "8fb0c8")): z = ease((n1 - .9 - i * .15) / .5); ball(im, 34 + i * 39, lerp(-20, 146, z) - c.hop, 17, col, auf=m, look=(.6, 0), lh=(-1.1, -.3 + .4 * (c.e % 2)), rh=(1.1, -.3 + .4 * (c.e % 2))) if z > 0 else None
    if n2 < .6: ball(im, 440, 158 - c.hop, 22, "5aa9ff" if n1 < 0 else "5ee08a", look=(-1, -.2), auf=m, lh=(-1.2, -.4), rh=(1.1, .4))
    else:
        for i in range(5): z = ease((n2 - .6 - .08 * abs(4 - i)) / .4); ball(im, lerp(440, 222 + i * 46, z), lerp(158, 128, z) - c.hop * (i % 2), 15, BUNT[(i * 3 + 2) % 8], beine=False, auf=m)
        d = D(im); [bx(d, 196 + (i % 10) * 26, 150 + (i // 10) * 8, 25, 8, "e8c8a0" if i % 3 else "dab48c") for i in range(20)] if n2 > 1 else None
        if n2 > 1: [(bx(d, 214 + i * 50, 142, 7, 8, "8fd0ff"), el(d, 234 + i * 50, 149, 9, 3, "ffffff"), el(d, 234 + i * 50, 146, 5, 3, "e8785a")) for i in range(5)]
    return im
@sc(62)
def s62(c):
    im = weltall(c, 62, 150); glow(im, 240, 90, 170, "3a5aff", .5); b = 3 * abs(c.swing(2)); zwei(c, im, 240, 78 - b, 62, look=(0, .85), beine=False, lh=None, rh=(1.15, .1), smile=1, blink=False); grosse_hand(im, 0, dy=-b * .3); g = rnd(62); h = c.cue("Hand")
    for i in range(16): x, y = 178 + (i % 8) * 18 + (i // 8) * 7, 146 + (i // 8) * 11; ball(im, x, y - 6 * abs(math.sin(math.pi * (min(1, c.dq / .62) + (i % 2) * .5))), 5, BUNT[i % 8], lh=(-1.2, -.9), rh=(1.2, -.9))
    if c.t > h - .05:
        d = D(im); z = c.t - h + .05
        for i in range(150): a = -math.pi / 2 + g.normal(0, .7); v = g.uniform(90, 260); x = 240 + math.cos(a) * v * z * 1.4; y = 146 + math.sin(a) * v * z + 190 * z * z; bx(d, x, y, 3, 2 + (i + c.f // 3) % 2, BUNT[i % 8])
    return im
@sc(63)
def s63(c):
    im = wiese(c); d = D(im); el(d, 60, 34, 17, 17, "fff6c8"); w = c.swing(2); fr = 20.5 * min(1, c.l / (c.b - c.a - .3)); kx = 50 + max(0, fr - 1.6) * 20   # Klappfront, Kind laeuft auf dem liegenden Teil
    for x, i in ((150, 71), (340, 72)): el(d, x, 168, 17, 4, "4f8a48"); person(im, x, 168 - 3 * abs(w), 74, irgendwer(i), smile=1, lh=(-.24, -.24 + .05 * w), rh=(.24, -.24 - .05 * w), look=((kx - x) / 200, .3))
    d = D(im)
    for i in range(20):
        u = min(1, max(0, fr - i)); x = 44 + i * 20; an = u * math.pi / 2; h = 46; co = "f4ecd8" if i % 2 else "e0d4b8"
        if u >= 1: bx(d, x - 6, 176, 22, 7, co)
        else: d.polygon([(x - 6, 182), (x + 7, 182), (x + 7 + math.sin(an) * h, 182 - math.cos(an) * h), (x - 6 + math.sin(an) * h, 182 - math.cos(an) * h)], hx(co))
    person(im, kx, 177 - 2 * abs(w), 74, WER["kind"], lh=(-.32, -.02 + .12 * w), rh=(.32, -.02 - .12 * w), geh=w, smile=1, auf=max(c.m("1"), c.m("2")), look=(.6, 0)); return im
@sc(64)
def s64(c):
    m = max(c.m("1"), c.m("2")); dr = (seit(c.t)[0] + ease(c.dq / .3)) * .16
    if c.t < c.cue("keiner", 1) - .03:
        im = grad(TAG, n=8); haeuser(im, 64, 110, 40, 90, True, 34); d = D(im); bx(d, 0, 104, W, 100, "a07a90"); el(d, 240, 146, 214, 60, "c09aa0"); L = [WER["frau"], irgendwer(3), PARTY, irgendwer(12), WER["kind"], irgendwer(21), WER["alte"], irgendwer(33), irgendwer(41), irgendwer(5)]; P_ = sorted(((138 + math.sin(i / 10 * 6.2832 + dr) * 46, 240 + math.cos(i / 10 * 6.2832 + dr) * 176, i) for i in range(10)))
        for y, x, i in P_: person(im, x, y + 14 - 6 * abs(c.swing(2)), 62 + (y - 100) * .32, L[i], lh=(-.3, -.03), rh=(.3, -.03), smile=1, auf=m, geh=c.swing(2) * .7, back=y < 100 and False)
        return im
    im = bruecke(c, sonnenerde(c), crew=False); d = D(im); el(d, 240, 172, 220, 40, "28475a"); P_ = sorted(((146 + math.sin(i / 8 * 6.2832 + dr) * 28, 240 + math.cos(i / 8 * 6.2832 + dr) * 170, i) for i in range(8)))
    for y, x, i in P_: ball(im, x, y - 6 * abs(c.swing(2)), 19 + (y - 118) * .1, [AMB, CREW[0], CREW[1], CREW[2], TUE, CREW[3], CREW[4], "ffe066"][i], lh=(-1.3, 0), rh=(1.3, 0), auf=m, blink=blinz(c.t, i))
    return im
def sonnenerde(c): im = weltall(c, 12, 150); erde(im, 240, 90, 70, 10 + c.t, wolk=c.t); return im
@sc(65)
def s65(c):
    p = c.cue("Punkt"); im = strahlen(grad(TAG, n=8), c, a=.09); haeuser(im, 65, 201, 30, 70, True, 40); z = c.t - p + .1; j = 34 * math.sin(math.pi * z / .62) if 0 < z < .62 else 4 * abs(c.swing(2)); m = max(c.m("1"), c.m("2")); y = 208 - j; up = ease(z / .12) * (1 - ease((z - .5) / .12))
    for x, w, h, l, r in ((96, WER["frau"], 170, (-.2, .22), (.376, .12)), (292, PARTY, 176, (-.33, .14), (.32, .07)), (386, WER["alte"], 158, (-.36, -.08), (.2, .22)), (196, WER["kind"], 134, (-.2, .2), (.2, .2))):
        f = lambda a, b: (lerp(a[0], b[0], up), lerp(a[1], b[1], up)); person(im, x, y, h, w, lh=f(l, (-.26, -.22)), rh=f(r, (.26, -.22)), smile=1, auf=max(m if m > .5 else 0, .8 * up), geh=.5 * up, blink=blinz(c.t, x))
    return im
BS = 233.13
def figur(c, z, form): c2 = C(66, min(c.t, BS)) if c.t > BS else c; c2.hop = 0 if c.t > BS - .3 else c.hop; return vonoben(c2, z, True, form, 66, 2600)
@sc(66)
def s66(c):
    if c.q < 1: return platz(c, selbst(c), 1, 1, tag=True, arme=1., himmel=TAG)
    if c.q < 2: return figur(c, lerp(2.6, 1.0, ease((c.t - SPAN[66][0] - .5) / (BS - SPAN[66][0] - .5))), 0)
    return figur(c, lerp(2.6, 1.0, ease((c.t - SPAN[66][0] - .5) / (BS - SPAN[66][0] - .5))), ease((c.t - 231.6) / (BS - 231.6)))
