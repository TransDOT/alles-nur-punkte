"""Richtet source/lyrics.txt zeichenweise am getrennten Gesang aus (MMS_FA, CTC forced alignment).

Ueber den ganzen Song in einem Zug, mit Zeit je Buchstabe.

Aufruf:
  python align.py emission <vocals.wav> <arbeitsordner> <teil> <teile>   (Teile sind unabhaengig)
  python align.py align <arbeitsordner>                                  (schreibt lyrics_timing.json)
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import torch
import torchaudio

HERE = Path(__file__).resolve().parent
LYRICS = HERE.parent / "source" / "lyrics.txt"
SR, STRIDE = 16000, 320            # 20 ms je Frame
CHUNK, PAD = 20 * SR, 2 * SR       # 20-s-Fenster mit 2 s Rand
UML = str.maketrans({"ä": "a", "ö": "o", "ü": "u", "ß": "s"})  # MMS-Alphabet kennt nur a-z

# Zeitfenster je Block (Sekunden); jeder Block wird fuer sich ausgerichtet, damit nichts ueber
# Abschnittsgrenzen wandert. Echo-Zeilen ("Ist keiner hier ...") sind eigene Bloecke.
WINDOWS = [("Intro", 3.5, 17), ("Verse 1", 26, 67.4), ("Chorus 1", 67.2, 89.5), ("Chorus 1 Echo", 89.5, 96.7),
           ("Verse 2", 96.6, 128.5), ("Chorus 2", 128.2, 150.5), ("Chorus 2 Echo", 151.5, 155.5),
           ("Bridge Echo", 157.4, 159.0), ("Bridge", 158.9, 212.0), ("Chorus 3", 211.7, 234.8), ("Outro", 235, 255.5)]

# Von Hand gesetzte Wortanfaenge, wo die Ausrichtung nachweislich danebenlag (zweistimmiger Refrain,
# geprueft gegen Refrain 1/2 und die Einsaetze in der Gesangsspur): (Abschnitt, Zeilenanfang) -> {Wortnummer: Zeit}
HAND = {("Chorus 3", "Alles nur Punkte, schaut"): {0: 212.20},
        ("Chorus 3", "Ein Punkt baut"): {0: 217.16, 1: 217.32, 2: 217.62, 3: 217.97, 4: 218.10,
                                         5: 218.50, 6: 218.66, 7: 218.95, 8: 219.28, 9: 219.42}}

bundle = torchaudio.pipelines.MMS_FA


def emission(wav, work, part, parts):
    import librosa
    y, _ = librosa.load(wav, sr=SR, mono=True)
    y = y / (np.abs(y).max() + 1e-6) * 0.9
    n = len(y) // STRIDE
    starts = list(range(0, len(y), CHUNK))
    model = bundle.get_model(with_star=True).eval()
    for i, s in enumerate(starts):
        out = Path(work) / f"em_{i:03d}.npy"
        if i % parts != part or out.exists():
            continue
        a, b = max(0, s - PAD), min(len(y), s + CHUNK + PAD)
        with torch.inference_mode():
            em, _ = model(torch.tensor(y[a:b])[None])
        em = torch.log_softmax(em[0], -1).numpy()
        f0 = (s - a) // STRIDE
        want = min(CHUNK // STRIDE, n - s // STRIDE)
        np.save(out, em[f0:f0 + want])
        print(i, len(starts), em.shape, flush=True)


def align(work):
    lab = {c: i for i, c in enumerate(bundle.get_labels(star="*"))}
    em = np.concatenate([np.load(p) for p in sorted(Path(work).glob("em_*.npy"))])
    lines, section, voice = [], "", ""
    for raw in LYRICS.read_text(encoding="utf-8").splitlines():
        raw = raw.strip()
        if raw.startswith("["):
            section = raw.strip("[]")
        elif raw.startswith("<"):
            voice = raw.strip("<>")
        elif raw:
            name = section + (" Echo" if raw.startswith("Ist keiner hier") else "")
            lines.append({"abschnitt": name, "stimme": voice, "text": raw, "zeichen": [None] * len(raw), "score": []})
    assert {ln["abschnitt"] for ln in lines} == {w[0] for w in WINDOWS}
    dt = STRIDE / SR
    for name, t0, t1 in WINDOWS:
        toks, where = [lab["*"]], [None]
        for ln in (x for x in lines if x["abschnitt"] == name):
            for ci, c in enumerate(ln["text"]):
                t = c.lower().translate(UML)
                if re.fullmatch("[a-z]", t):
                    toks.append(lab[t])
                    where.append((ln, ci))
            toks.append(lab["*"])      # Pausen und Zwischenrufe zwischen den Zeilen
            where.append(None)
        seg = em[int(t0 / dt):int(t1 / dt)]
        path, sc = torchaudio.functional.forced_align(
            torch.tensor(seg)[None], torch.tensor([toks], dtype=torch.int32), blank=0)
        spans = torchaudio.functional.merge_tokens(path[0], sc[0].exp())
        assert len(spans) == len(toks), (name, len(spans), len(toks))
        for sp, w in zip(spans, where):
            if w:
                ln, ci = w
                ln["zeichen"][ci] = round(t0 + sp.start * dt, 2)
                ln["ende"] = round(t0 + sp.end * dt, 2)
                ln["score"].append(sp.score)
    for (name, head), fix in HAND.items():
        ln = next(x for x in lines if x["abschnitt"] == name and x["text"].startswith(head))
        words = list(re.finditer(r"\S+", ln["text"]))
        for k, t in fix.items():
            nxt = fix.get(k + 1)
            idx = [i for i in range(words[k].start(), words[k].end()) if ln["zeichen"][i] is not None]
            if nxt is None:
                after = [z for z in ln["zeichen"][words[k].end():] if z is not None]
                nxt = after[0] if after else t + 0.25
            for j, i in enumerate(idx):
                ln["zeichen"][i] = round(t + (nxt - t) * 0.8 * j / len(idx), 2)
    for ln in lines:
        ln["start"] = next(t for t in ln["zeichen"] if t is not None)
        ln["score"] = round(float(np.mean(ln["score"])), 2)
        ln["woerter"] = []
        for m in re.finditer(r"\S+", ln["text"]):
            ts = [t for t in ln["zeichen"][m.start():m.end()] if t is not None]
            if ts:
                ln["woerter"].append([m.group(), ts[0]])
    (HERE / "lyrics_timing.json").write_text(json.dumps(lines, ensure_ascii=False, indent=1), encoding="utf-8")
    last = None
    for ln in lines:
        if ln["abschnitt"] != last:
            last = ln["abschnitt"]
            print(f"[{last}]")
        print(f"  {ln['start']:7.2f}-{ln['ende']:7.2f}  {ln['score']:.2f}  {ln['text'][:70]}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "emission":
        torch.set_num_threads(2)
        emission(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
    else:
        align(sys.argv[2])
