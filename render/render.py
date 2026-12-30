"""Alles nur Punkte, Entwurf.  render.py frames <ordner> t1 t2 ... | sheet <png> <spalten> t1 ... | chunk <i> <n> <ordner> | encode <n> <ordner> <ziel.mp4> | branding <Intro|Outro> <ziel.mp4> (Dotstyle, mit SKALA=8) | kino <n> <ordner> <ziel.mp4> (4K-Endfassung) | final <film.mp4> <ziel.mp4> (D.O.T.-Intro + Film + D.O.T.-Outro)"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
import importlib
for m in ("s0_intro", "s1_strophe1", "s2_refrain1", "s3_strophe2", "s4_refrain2", "s5_bridge", "s6_refrain3", "s7_outro", "s8_riese", "s9_paar"):
    if os.path.exists(f"{R}/{m}.py"): importlib.import_module(m)
SONG = os.environ.get("SONG") or next((x for x in (f"{P}/source/LANDR-Alles nur Punkte-Balanced-Medium.mp3", f"{P}/source/song.wav") if os.path.exists(x)), f"{P}/source/song.wav")      # eigene Datei: Umgebungsvariable SONG; Master fuer den Film, zeitgleich mit der WAV, nach der Schnitte und Lyrics gemessen sind
NF = round(DUR * FPS); K = int(os.environ.get("SKALA", "2")); A = sys.argv
def rohr(ziel, *extra): return ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W*K}x{270*K}", "-r", str(FPS), "-i", "-", *extra, "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", ziel]
if __name__ == "__main__":
    if A[1] == "sheet":
        ts = [float(x) for x in A[4:]]; sp = int(A[3]); z = -(-len(ts) // sp); o = Image.new("RGB", (sp * 484, z * 274), (90, 0, 90))
        for i, t in enumerate(ts):
            try: f = frame(round(t * FPS), 1)
            except Exception as e: import traceback; print(t, repr(e), traceback.extract_tb(e.__traceback__)[-1][:3], [x.name for x in traceback.extract_tb(e.__traceback__)][-4:]); f = Image.new("RGB", (W, 270), (120, 0, 0))
            D(f).text((3, 5), f"{next((n for n,a,b in SCENES if a-.001<=t<b-.001),70)}  {t:.2f}", (255, 255, 0), FN(8)); o.paste(f, (i % sp * 484, i // sp * 274))
        o.save(A[2])
    elif A[1] == "chunk":
        i, n = int(A[2]), int(A[3]); a, b = NF * i // n, NF * (i + 1) // n; p = subprocess.Popen(rohr(f"{A[4]}/c{i:02d}.mp4"), stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f, K).tobytes())
        p.stdin.close(); assert p.wait() == 0
    elif A[1] == "clip":
        a, b = round(float(A[2]) * FPS), round(float(A[3]) * FPS); p = subprocess.Popen(rohr(A[4], "-ss", A[2], "-t", str((b - a) / FPS), "-i", SONG, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart"), stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f, K).tobytes())
        p.stdin.close(); assert p.wait() == 0
    elif A[1] == "encode":
        n, o = int(A[2]), A[3]; open(f"{o}/list.txt", "w").write("".join(f"file 'c{i:02d}.mp4'\n" for i in range(n)))
        subprocess.check_call(["ffmpeg", "-v", "error", "-n", "-f", "concat", "-safe", "0", "-i", f"{o}/list.txt", "-i", SONG, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", A[4]])
    elif A[1] == "final":                                         # Branding im Dotstyle, der Song dazwischen unveraendert
        M = os.path.join(P, "..", "..", "Medien", "dot-branding"); i, o = (A[4 + n] if len(A) > 5 else os.path.join(M, f"DOT Productions {x} Dotstyle 4K.mp4") for n, x in enumerate(("Intro", "Outro"))); song = SONG
        rate = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate", "-of", "csv=p=0", song], text=True).strip().strip(",")
        bild = lambda n, d: f"[{n}:v]fps={FPS},scale={W*K}:{270*K}:flags=area,setsar=1,format=yuv420p,trim=duration={d},setpts=PTS-STARTPTS"
        ton = lambda n, d: f"[{n}:a]aresample={rate},aformat=sample_fmts=fltp:channel_layouts=stereo,apad,atrim=duration={d},asetpts=PTS-STARTPTS"
        L = NF / FPS; fg = f"{bild(0, 7)}[a];[1:v]setsar=1,format=yuv420p[b];{bild(2, 20)}[c];{ton(0, 7)}[x];{ton(3, L)}[y];{ton(2, 20)}[z];[a][x][b][y][c][z]concat=n=3:v=1:a=1[v][t]"
        subprocess.check_call(["ffmpeg", "-v", "error", "-n", "-i", i, "-i", A[2], "-i", o, "-i", song, "-filter_complex", fg, "-map", "[v]", "-map", "[t]", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", A[3]])
    elif A[1] == "kino":                                          # kino <n> <ordner> <ziel.mp4>: Endfassung ohne zweites Komprimieren; Intro und Outro muessen dieselbe Groesse haben (SKALA=8)
        n, o = int(A[2]), A[3]; i, u = (os.path.abspath(os.path.join(P, "..", "..", "Medien", "dot-branding", f"DOT Productions {x} Dotstyle 4K.mp4")).replace("\\", "/") for x in ("Intro", "Outro"))
        for q, x in ((i, "intro"), (u, "outro")): subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", q, "-map", "0:v", "-c", "copy", f"{o}/{x}_bild.mp4"])      # nur Bild: der Vorlauf der Tonspur wuerde das ganze Bild um 21 ms verschieben
        open(f"{o}/kino.txt", "w", encoding="utf-8").write("".join(f"file '{x}'\n" for x in ["intro_bild.mp4"] + [f"c{k:02d}.mp4" for k in range(n)] + ["outro_bild.mp4"]))
        ton = lambda k, d: f"[{k}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,apad,atrim=duration={d},asetpts=PTS-STARTPTS"
        subprocess.check_call(["ffmpeg", "-v", "error", "-n", "-f", "concat", "-safe", "0", "-i", f"{o}/kino.txt", "-i", i, "-i", SONG, "-i", u, "-filter_complex", f"{ton(1, 7)}[x];{ton(2, NF / FPS)}[y];{ton(3, 20)}[z];[x][y][z]concat=n=3:v=0:a=1[t]", "-map", "0:v", "-map", "[t]", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", A[4]])
    elif A[1] == "branding":                                      # Original lesen, im Dotstyle neu zeichnen; Ton bleibt unveraendert
        q = os.path.join(P, "..", "..", "Medien", "dot-branding", f"DOT Productions {A[2]} 4K.mp4"); lies = subprocess.Popen(["ffmpeg", "-v", "error", "-i", q, "-vf", f"fps={FPS},scale=960:540:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        p = subprocess.Popen(rohr(A[3], "-i", q, "-map", "0:v", "-map", "1:a", "-c:a", "copy", "-movflags", "+faststart"), stdin=subprocess.PIPE); n = 0
        while len(b := lies.stdout.read(960 * 540 * 3)) == 960 * 540 * 3: p.stdin.write(dotstyle.branding(Image.frombytes("RGB", (960, 540), b), A[2], n / FPS, W * K).tobytes()); n += 1
        p.stdin.close(); assert p.wait() == 0 and lies.wait() == 0
