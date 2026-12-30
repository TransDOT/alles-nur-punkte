"""Baut aus lyrics_timing.json und beats.json die Karaoke-Zeilen und die Schnittpunkte.

- karaoke.json: Anzeigezeilen (max. 54 Zeichen = 432 von 480 Rasterpixeln bei 8-px-Schrift),
  mit Einschaltzeit je Buchstabe. Satzzeichen und Leerzeichen erben die Zeit des Buchstabens davor.
- timeline.md: jede Zeile mit Anfang, Ende und dem naechsten Viertel fuer den Schnitt.

Aufruf: python timeline.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAXLEN = 54
PREVIEW, TAIL = 2.5, 0.3       # hoechste Vorschau (gedimmt) / so lange steht eine gesungene Zeile nach
# Hier darf keine Vorschau stehen: Schwarzbild vor der Bridge, "Das ist Gleichmut." allein
NICHT_VOR = {"Ist keiner hier": 157.04, "Spür,": 200.95, "Das ist Gleichmut.": 199.55}

lines = json.loads((HERE / "lyrics_timing.json").read_text(encoding="utf-8"))
eighths = json.loads((HERE / "beats.json").read_text())["achtel_s"]   # gerade Nummern = Viertel


def split(text):
    """Teilt an Satzzeichen, sonst an Leerzeichen, moeglichst mittig."""
    if len(text) <= MAXLEN:
        return [(0, len(text))]
    def best(a, b):
        if b - a <= MAXLEN:
            return [(a, b)]
        mid = (a + b) / 2
        spaces = [i for i in range(a + 1, b) if text[i] == " "]
        # Satzende ist die beste Stelle, dann Komma/Doppelpunkt/Gedankenstrich
        def cost(i):
            p = text[i - 1]
            return abs(i - mid) - (30 if p in ".?!" else 14 if p in ",:–" else 0)
        i = min(spaces, key=cost)
        return best(a, i) + best(i + 1, b)
    return best(0, len(text))


out = []
for ln in lines:
    t, last = [], ln["start"]
    for c in ln["zeichen"]:
        last = last if c is None else max(last, c)
        t.append(last)
    for a, b in split(ln["text"]):
        out.append({"abschnitt": ln["abschnitt"], "stimme": ln["stimme"], "text": ln["text"][a:b], "t": t[a:b], "start": t[a]})
# Zwei feste Reihen im Wechsel: nichts springt, die naechste Zeile steht schon gedimmt da.
for i, o in enumerate(out):
    o["reihe"] = i % 2
    o["weg"] = round(o["t"][-1] + 0.35 + TAIL, 2)
for i, o in enumerate(out):
    frei = max(out[i - 2]["weg"] if i > 1 else 0, next((v for k, v in NICHT_VOR.items() if o["text"].startswith(k)
               and (k != "Ist keiner hier" or o["abschnitt"] == "Bridge Echo")), 0))
    if frei > o["start"]:                      # Reihe noch belegt: alte Zeile frueher raus
        out[i - 2]["weg"] = frei = round(o["start"] - 0.05, 2)
    o["zeigen"] = round(max(o["start"] - PREVIEW, frei), 2)

(HERE / "karaoke.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")

fmt = lambda s: f"{int(s // 60)}:{s % 60:05.2f}"
md = ["# Zeitleiste", "", "Automatisch erzeugt von `timeline.py`. Schnitt = Viertel nahe am Einsatz, sonst die passende Achtel.", ""]
sec, prev = None, None
for n, ln in enumerate(lines):
    if ln["abschnitt"] != sec:
        sec = ln["abschnitt"]
        md += ["", f"## {sec}", "", "| Schnitt | Gesang | Stimme | Text |", "| --- | --- | --- | --- |"]
    # Nicht ins letzte Wort der Vorzeile schneiden und nicht hoerbar nach dem Einsatz.
    lo = max(ln["start"] - 0.35, prev["woerter"][-1][1] + 0.15 if prev else 0)
    cand = [(b, k % 2) for k, b in enumerate(eighths) if lo <= b <= ln["start"] + 0.12]
    cut = min(cand, key=lambda c: abs(c[0] - ln["start"]) + 0.12 * c[1])[0] if cand else ln["start"]
    ln["schnitt"], prev = round(cut, 2), ln
    md.append(f"| {fmt(cut)}{'' if cand else ' (frei)'} | {fmt(ln['start'])}–{fmt(ln['ende'])} | {ln['stimme']} | {ln['text']} |")
(HERE / "schnitte.json").write_text(json.dumps([[l["abschnitt"], l["text"], l["schnitt"], l["woerter"]] for l in lines], ensure_ascii=False), encoding="utf-8")
(HERE / "timeline.md").write_text("\n".join(md) + "\n", encoding="utf-8")

assert all(len(o["text"]) <= MAXLEN and len(o["t"]) == len(o["text"]) for o in out)
assert all(x <= y for o in out for x, y in zip(o["t"], o["t"][1:]))
assert all(o["zeigen"] <= o["start"] < o["weg"] for o in out)
print(len(out), "Karaoke-Zeilen, laengste", max(len(o["text"]) for o in out))
print("kuerzeste Vorschau:", sorted((round(o["start"] - o["zeigen"], 2), o["text"][:30]) for o in out)[:6])
for r in (0, 1):
    row = [o for o in out if o["reihe"] == r]
    assert all(a["weg"] <= b["zeigen"] for a, b in zip(row, row[1:]))
