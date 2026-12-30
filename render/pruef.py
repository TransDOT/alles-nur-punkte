"""Zeichnet jedes n-te Bild ohne Ausgabe und meldet Abstuerze: pruef.py <teil> <teile> <schritt>"""
import render, sys, traceback
from core import *
i, n, s = map(int, sys.argv[1:4]); seen = set()
for f in range(i * s, render.NF, n * s):
    try: bild(f / FPS)
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__); k = [x for x in tb if "/s" in x.filename.replace("\\", "/")[-20:]][-1]; key = (k.name, k.lineno, str(e)[:60])
        if key not in seen: seen.add(key); print(f / FPS, key, tb[-1].name, flush=True)
