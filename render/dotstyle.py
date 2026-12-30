"""Dotstyle: jedes Bild besteht aus runden, versetzt angeordneten Punkten auf Schwarz. Gilt fuer Film, Lyrics, Intro und Outro.
Masse in 1080p (4K doppelt): Bildpunkte Abstand 4 (Vorgabe vom 30.12.2026, Vorbild probe_lichterblume_1080p.mp4), Schrift 5,5, kleine Schrift im Branding 6, QR-Feld 18."""
import functools, numpy as np, cv2
from PIL import Image
@functools.lru_cache(12)
def netz(w, h, p):                                               # je Ausgabepixel: naechster Punkt im versetzten Raster und Abstand; dazu die Punktmitten
    ry = p * .866; ny, nx = int(h / ry) + 3, int(w / p) + 3; y, x = np.mgrid[0:h, 0:w].astype(np.float32) + .5; best = np.full((h, w), 9e9, np.float32); idx = np.zeros((h, w), np.int32); r0 = np.floor(y / ry).astype(np.int32)
    for dr in (-1, 0, 1):
        r = np.clip(r0 + dr, 0, ny - 1); off = (r % 2) * p / 2; c = np.clip(np.round((x - off) / p), 0, nx - 1).astype(np.int32); d = np.hypot(x - (c * p + off), y - (r + .5) * ry).astype(np.float32); m = d < best; best[m] = d[m]; idx[m] = (r * nx + c)[m]
    rr, cc = np.mgrid[0:ny, 0:nx]; return best, idx, (cc * p + (rr % 2) * p / 2).astype(np.float32), ((rr + .5) * ry).astype(np.float32)
def punktbild(im, w, h, p, gross=None):                          # im: kleines Quellbild, Ergebnis w x h mit Punktabstand p; gross: Zuschlag auf die Punktgroesse (0..0.5) im Quellraster
    best, idx, cx, cy = netz(w, h, p); v = np.asarray(im, np.float32); s = w / v.shape[1]; q = p / s; L = v.max(-1)
    b = cv2.GaussianBlur(v, (0, 0), max(.35, q * .3)); g = cv2.GaussianBlur(v, (0, 0), max(.6, q * .9)); K3 = np.ones((3, 3), np.uint8); b = np.clip(b + .8 * (b - g), cv2.erode(v, K3), cv2.dilate(v, K3))      # geschaerft, aber ohne helle Raender
    O = cv2.morphologyEx(L, cv2.MORPH_OPEN, K3); klein = (np.clip((L - O - 25) / 40, 0, 1) * np.clip((62 - O) / 25, 0, 1))[..., None]; hell = cv2.dilate(v * klein, K3) * (q < 3.2); b = np.clip(np.maximum(b, .8 * hell), 0, 255)       # Sterne und feine Lichter gehen nicht verloren (bei Riesenpunkten aus, sonst rauscht der Verlauf)
    hol = lambda a: cv2.remap(a, cx / s - .5, cy / s - .5, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); col = hol(b).reshape(-1, 3); L = col.max(-1) / 255
    if gross is not None: L = np.clip(L + hol(gross.astype(np.float32)).reshape(-1), 0, 1)
    r = p * (.2 + .26 * np.sqrt(L)); col = col * np.minimum(1.25, 255 / np.maximum(col.max(-1), 1))[:, None]; a = np.clip(r[idx] - best + .5, 0, 1)[..., None]
    return (col[idx] * a).astype(np.uint8)
@functools.lru_cache(8)
def _maske(p, st=16):                                            # je Helligkeitsstufe eine Kachel mit rundem Punkt, weich gerechnet
    n = 8; g = (np.arange(p * n) + .5) / n - p / 2; r = np.hypot(*np.meshgrid(g, g)); return np.stack([np.clip((p * (.30 + .23 * (q / (st - 1)) ** .6) - r) * n + .5, 0, 1).reshape(p, n, p, n).mean((1, 3)) for q in range(st)])
def raster(im, p, gross=0, grund=.16, plus=1.22):                # Filmbild: jedes Feld des Zeichenrasters wird genau ein runder Punkt mit Abstand p; helle Punkte sind groesser
    v = np.asarray(im, np.float32); h, w = v.shape[:2]; L = np.clip(v.max(-1) / 255 + gross, 0, 1); m = _maske(p)[(L * 15).round().astype(int)].transpose(0, 2, 1, 3).reshape(h * p, w * p)[..., None]
    v = v * np.minimum(plus, 255 / np.maximum(v.max(-1, keepdims=True), 1)); g = np.repeat(np.repeat(v, p, 0), p, 1); return np.clip(g * (grund + (1 - grund) * m), 0, 255).astype(np.uint8)
def kreis(a, x, y, r, col, deck=1.):                             # weich gerechneter Punkt in ein Bildfeld
    h, w = a.shape[:2]; x0, y0, x1, y1 = max(0, int(x - r - 1)), max(0, int(y - r - 1)), min(w, int(x + r + 2)), min(h, int(y + r + 2))
    if x1 <= x0 or y1 <= y0: return
    yy, xx = np.ogrid[y0:y1, x0:x1]; m = (np.clip(r - np.hypot(xx + .5 - x, yy + .5 - y) + .5, 0, 1) * deck)[..., None]; a[y0:y1, x0:x1] = (a[y0:y1, x0:x1] * (1 - m) + np.array(col, np.float32) * m).astype(np.uint8)
# ---- Punktmatrix-Schrift 5 x 7 (Spalten, unterstes Bit = oberste Zeile, 8. Zeile fuer Unterlaengen) ----
_F = {" ": "0000000000", "'": "0005030000", ",": "0050300000", "-": "0808080808", "–": "0808080808", ".": "0060600000", ":": "0036360000", "?": "0201510906", "!": "00005F0000", "&": "3649552250", "Ö": "3D4242423D", "Ä": "7D1212127D", "Ü": "3D4040403D", "ß": "7E01494E30", "ä": "2055545578", "ö": "3845444538", "ü": "3C4140217C",
      **dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "7E1111117E 7F49494936 3E41414122 7F4141221C 7F49494941 7F09090901 3E4149497A 7F0808087F 00417F4100 2040413F01 7F08142241 7F40404040 7F020C027F 7F0408107F 3E4141413E 7F09090906 3E4151215E 7F09192946 4649494931 01017F0101 3F4040403F 1F2040201F 3F4038403F 6314081463 0708700807 6151494543".split())),
      **dict(zip("abcdefghijklmnopqrstuvwxyz", "2054545478 7F48444438 3844444420 384444487F 3854545418 087E090102 18A4A4A47C 7F08040478 00447D4000 2040443D00 7F10284400 00417F4000 7C04180478 7C08040478 3844444438 FC24242418 081414187C 7C08040408 4854545420 043F444020 3C4040207C 1C2040201C 3C4030403C 4428102844 1CA0A0A07C 4464544C44".split())),
      **dict(zip("0123456789", "3E5149453E 00427F4000 4261514946 2141454B31 1814127F10 2745454539 3C4A494930 0171090503 3649494936 064949291E".split()))}
@functools.lru_cache(400)
def zeichen(ch, p):                                              # Deckmaske eines Zeichens bei Punktabstand p
    q = _F[ch]; a = np.zeros((int(p * 8) + 2, int(p * 5) + 2, 3), np.uint8)
    for i in range(5):
        v = int(q[2 * i:2 * i + 2], 16)
        for j in range(8):
            if v >> j & 1: kreis(a, (i + .5) * p, (j + .5) * p, p * .5, (255,) * 3)
    return a[..., :1].astype(np.float32) / 255
def schreibe(a, txt, x, y, p, farbe):                            # farbe: Tupel oder Funktion(i) -> (Farbe, Hub)
    for i, ch in enumerate(txt):
        c, dy = farbe(i) if callable(farbe) else (farbe, 0); m = zeichen(ch, p); xx, yy = round(x + i * 6 * p), round(y - dy); t = a[yy:yy + m.shape[0], xx:xx + m.shape[1]]; m = m[:t.shape[0], :t.shape[1]]; t[:] = np.maximum(t, m * np.array(c, np.float32)).astype(np.uint8)
# ---- Intro und Outro ----
PUNKTE = 480                                                     # Punkte je Bildbreite, wie im Film
KLEIN = {"Intro": (5.2, [(116, 64, 298, 87), (147, 89, 268, 102), (165, 132, 248, 145)]), "Outro": (5.5, [(88, 50, 188, 65), (36, 90, 159, 105), (55, 133, 138, 148), (41, 149, 152, 174), (194, 17, 316, 47)])}      # kleine Schrift: Zeit ab, Felder im 320er Raster
def branding(im, art, t, w=1920):                                # im: 960 x 540; das Branding selbst liegt auf einem 320er Raster
    h = w * 9 // 16; e = w / 320; a = punktbild(im, w, h, w / PUNKTE); v = np.asarray(im.resize((320, 180), Image.BOX)); ab, F = KLEIN[art]
    if t >= ab:
        for x0, y0, x1, y1 in F:
            q = (v[y0:y1, x0:x1].max(-1) > 62).astype(np.uint8); m = cv2.resize(cv2.dilate(q, np.ones((3, 3), np.uint8)), (round((x1 - x0) * e), round((y1 - y0) * e)), interpolation=0)[..., None]; t_ = a[round(y0 * e):round(y0 * e) + m.shape[0], round(x0 * e):round(x0 * e) + m.shape[1]]; t_ *= 1 - m      # nur um die Buchstaben herum frei raeumen
            for y in range(y0, y1):
                for x in range(x0, x1): c = v[y, x].astype(np.float32); L = c.max() / 255; kreis(a, (x + .5) * e, (y + .5) * e, e * (.26 + .22 * np.sqrt(L)), np.clip(c * 1.1, 0, 255)) if L > .243 else None
    if art == "Outro" and v[48:52, 200:309].min() > 200:                   # QR-Code (erst wenn die Tafel wirklich da ist): helle Tafel, je Feld ein runder Punkt
        a[round(47 * e):round(158 * e), round(199 * e):round(310 * e)] = v[48:52, 200:309].mean((0, 1)); T = a.copy(); q = 1 - v[53:152, 205:304].max(-1).reshape(33, 3, 33, 3).mean((1, 3)) / 255
        for j in range(33):
            for i in range(33):
                if q[j, i] > .15 and not any(x <= i < x + 7 and y <= j < y + 7 for x, y in ((0, 0), (26, 0), (0, 26))) and not (24 <= i < 29 and 24 <= j < 29): kreis(a, (205 + 3 * i + 1.5) * e, (53 + 3 * j + 1.5) * e, 3 * e * .55 * min(1, q[j, i] + .05), (10, 10, 16))
        for x, y in ((0, 0), (26, 0), (0, 26)):                  # Suchmarken als runde Ringe
            X, Y = (205 + 3 * x + 10.5) * e, (53 + 3 * y + 10.5) * e; hg = v[48:52, 200:309].mean((0, 1)); yy, xx = np.mgrid[int(Y - 11 * e):int(Y + 11 * e), int(X - 11 * e):int(X + 11 * e)]
            def rund(s, c): d = np.hypot(np.maximum(np.abs(xx + .5 - X) - s * .45, 0), np.maximum(np.abs(yy + .5 - Y) - s * .45, 0)); m = np.clip(s * .55 - d + .5, 0, 1)[..., None]; t = a[yy[0, 0]:yy[-1, 0] + 1, xx[0, 0]:xx[0, -1] + 1]; t[:] = (t * (1 - m) + np.array(c) * m).astype(np.uint8)
            rund(10.5 * e, (10, 10, 16)); rund(7.5 * e, hg); rund(4.5 * e, (10, 10, 16))
        X, Y = (205 + 79.5) * e, (53 + 79.5) * e; [kreis(a, X + dx * 3 * e, Y + dy * 3 * e, 1.65 * e, (10, 10, 16)) for dx in range(-2, 3) for dy in range(-2, 3) if max(abs(dx), abs(dy)) != 1]
    return a
