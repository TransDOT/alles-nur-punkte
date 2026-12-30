"""Beat-Karte fuer "Alles nur Punkte".

Der Song hat kein starres Tempo (ca. 95 -> 91 BPM). Deshalb kein festes Raster,
sondern verfolgte Achtel; die Viertel sind jede zweite Achtel, die Paritaet wird
je Abschnitt ueber die Kick-Energie bestimmt.

Aufruf: python beatmap.py   (schreibt beats.json neben diese Datei)
"""
import json
from pathlib import Path

import librosa
import numpy as np
import scipy.signal as ss
import soundfile as sf

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "source" / "Alles nur Punkte.wav"
SR, HOP = 22050, 128
FR = SR / HOP

y, sr = sf.read(str(SRC), always_2d=True)
dur = len(y) / sr
y = librosa.resample(y.mean(1).astype(np.float32), orig_sr=sr, target_sr=SR)
onset = librosa.onset.onset_strength(y=y, sr=SR, hop_length=HOP)


def band(lo, hi):
    env = np.abs(ss.sosfilt(ss.butter(4, [lo, hi], btype="bandpass", fs=SR, output="sos"), y))
    env = np.convolve(env, np.ones(HOP * 4) / (HOP * 4), "same")[::HOP][: len(onset)]
    return np.maximum(0, np.diff(env, prepend=env[0]))


kick, snare = band(40, 120), band(1500, 5000)

# Achtel verfolgen (Tempo darf wandern)
_, e = librosa.beat.beat_track(onset_envelope=onset, sr=SR, hop_length=HOP, bpm=187, tightness=300, trim=False)
eighth = e / FR


def at(env, t, w=0.05):
    a, b = int(max(0, (t - w) * FR)), int((t + w) * FR) + 1
    return float(env[a:b].max()) if b <= len(env) else 0.0


K = np.array([at(kick, t) for t in eighth]) / np.percentile(kick, 99)
S = np.array([at(snare, t) for t in eighth]) / np.percentile(snare, 99)

print(f"Dauer {dur:.2f}s, {len(eighth)} Achtel")
print(" Zeit      BPM   Kick gerade/ungerade   Snare je Position (mod 4)")
for a in range(0, int(dur), 15):
    i = np.where((eighth >= a) & (eighth < a + 15))[0]
    if len(i) < 8:
        continue
    bpm = 30 / np.median(np.diff(eighth[i]))
    jit = np.std(np.diff(eighth[i])) * 1000
    kp = [K[i[i % 4 == p]].mean() for p in range(4)]
    sp = [S[i[i % 4 == p]].mean() for p in range(4)]
    print(f"{a:4d}s  {bpm:6.2f}  jitter {jit:4.0f}ms  kick {np.round(kp, 2)}  snare {np.round(sp, 2)}")

(HERE / "beats.json").write_text(json.dumps({
    "dauer_s": round(dur, 3),
    "achtel_s": [round(float(t), 3) for t in eighth],
    "kick": [round(float(v), 3) for v in K],
    "snare": [round(float(v), 3) for v in S],
}))
