# Making-of

So ist das Musikvideo entstanden, Schritt für Schritt und zum Nachmachen.

## Werkzeuge

| Aufgabe | Werkzeug |
| --- | --- |
| Song | [Suno](https://suno.com), Mastering mit [LANDR](https://www.landr.com) |
| Regie, Ideen, Auswahl | Diener ohne Titel |
| Drehbuch, Code, Messungen | Claude Opus 5.6 in Claude Code (Anthropic), im Gespräch mit dem Künstler |
| Schläge finden | [librosa](https://librosa.org) |
| Gesang vom Rest trennen | [Demucs](https://pypi.org/project/demucs/), Modell `htdemucs` |
| Zeit je Buchstabe | [torchaudio](https://pytorch.org/audio/), Modell `MMS_FA` |
| Gegenprobe des Textes | faster-whisper, Modell `small` |
| Zeichnen | Python mit NumPy, Pillow und OpenCV |
| Video und Ton | ffmpeg (H.264, AAC) |

Im Film stecken keine KI-Bilder und keine KI-Videos. Die KI hat den Code geschrieben, und der Code zeichnet jedes Bild.

## Der Weg

### 1. Die Idee festlegen

Der Song sagt, dass von weit weg jeder nur ein Punkt ist. Daraus kam der Stil: Das ganze Bild besteht aus Punkten. Danach entstand das Drehbuch, Zeile für Zeile am Songtext entlang. Jede Szene hat dort eine Zeit, ein Bild und ein Ereignis, das auf einem bestimmten Wort oder Schlag sitzen muss.

### 2. Den Takt messen

Der Song hat kein festes Tempo, er läuft von etwa 95 auf 91 BPM. Ein starres Raster läge am Ende hörbar daneben. `analysis/beatmap.py` verfolgt deshalb jede Achtel einzeln und misst dort die Stärke von Kick und Snare. Das Ergebnis ist `beats.json`.

### 3. Jeden Buchstaben messen

1. Demucs trennt den Gesang von der Musik.
2. `MMS_FA` bekommt den fertigen Text und sucht zu jedem Buchstaben die Stelle im Gesang („forced alignment“). Das Modell muss den Text also nicht erraten, nur zuordnen.
3. Jeder Songteil wird für sich ausgerichtet, damit sich ein Fehler nicht durch das ganze Lied zieht.
4. Wo zwei Stimmen gleichzeitig singen, lag das Modell an zwei Stellen daneben. Sie sind von Hand gesetzt und stehen unter `HAND` in `align.py`.

`timeline.py` macht daraus die Anzeigezeilen (`karaoke.json`) und schlägt für jede Zeile einen Schnitt auf einem nahen Schlag vor (`timeline.md`).

### 4. Klein zeichnen

Jede Szene ist eine Funktion, die zu einer Zeit ein Bild von 480 × 201 Feldern malt: Kreise, Linien, Rechtecke, Verläufe. Darüber liegt ein schmaler schwarzer Balken, darunter ein breiterer für die Lyrics. Das ergibt das Kinoformat 2,39:1.

So sieht eine Szene im Prinzip aus:

```python
@sc(25)                                             # Szene 25 aus dem Drehbuch
def krawatte(c):
    im = grad(["10163a", "1d5a6e"])                 # Verlauf als Hintergrund
    d = D(im)
    u = c.nach("Krawatte")                          # läuft von 0 auf 1, sobald das Wort gesungen wird
    el(d, 240, 100 - 3 * c.hop, 30, 30, "ffb03b")   # Kugel, hüpft auf der Snare
    bx(d, 236, 130, 8, 30 * u, "d8202c")            # Krawatte wächst auf das Wort
    return im
```

`c.nach("Wort")` ist der wichtigste Trick: Die Animation hängt am gesungenen Wort, nicht an einer Sekundenzahl.

### 5. Punkte daraus machen

![Ausschnitt aus der Nähe](docs/punkte_nah.png)

`dotstyle.raster` ersetzt jedes Feld durch genau einen runden Punkt. Der Abstand ist 4 Pixel in 1080p und 8 in 4K. Helle Punkte sind größer, dunkle kleiner. Weil erst hier vergrößert wird, ist jede Ausgabegröße scharf.

Wir haben auch 10 Pixel probiert. Das war dem Künstler zu grob. Die Lyrics haben eine eigene Schrift aus 5 × 7 Punkten.

### 6. Licht im Takt

- **Kick:** Eine Lichtwelle läuft von der Mitte durchs Raster, die Punkte wachsen kurz.
- **Snare:** Kleine Lichter wie Sterne, Fenster und Lampen funkeln.
- **Refrain:** Jede Szene springt in 0,32 Sekunden aus riesigen Punkten in feine (8, 4, 2, 1).
- **Bridge:** Alles ist stark zurückgenommen, denn dort geht es um Ruhe.

### 7. Rendern und zusammensetzen

Der Film wird in 24 unabhängigen Teilen gerendert und dann ohne neues Komprimieren aneinandergehängt.

**Eine Falle, in die wir getappt sind:** Der Logo-Clip am Anfang hat eine Tonspur mit etwas Vorlauf. Beim Aneinanderhängen schob das alle Bilder um 21 Millisekunden nach hinten, und die Lyrics kamen einen Hauch zu spät. Lösung: nur die Bildspuren aneinanderhängen und den Ton getrennt bauen.

### 8. Messen statt glauben

Geprüft wird die fertige Videodatei, nicht nur der Code:

- Leuchtet jeder der 2668 Buchstaben im richtigen Bild auf? In der Endfassung sind es 2667, einer kommt etwas weicher.
- Liegt der Ton ohne Versatz zum Original?
- Sitzen die Szenenwechsel dort, wo sie im Drehbuch stehen? Bei 61 von 69 ist das messbar, die übrigen sind weich oder sehr dunkel.
- Lässt sich der QR-Code im fertigen Video lesen?

Und dann ansehen. Neun Entwürfe hat es gebraucht. Manches hat keine Messung gefunden, sondern der Künstler: ein schiefes Sternbild, eine verwirrende Tür, zu grobe Punkte.

## Mit deinem eigenen Song

1. Den Song als `source/Alles nur Punkte.wav` ablegen (so heißt die Datei in `beatmap.py`, dort kannst du den Namen ändern) und den Text in `source/lyrics.txt` schreiben. `[Verse 1]` nennt den Songteil, `<1>`, `<2>` und `<1+2>` die Stimme.
2. Eine zweite Umgebung für die Messung anlegen:

   ```
   python -m venv venv-messen
   venv-messen\Scripts\activate          (Linux und macOS: source venv-messen/bin/activate)
   pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu
   pip install -r requirements-messen.txt
   ```

3. Die Stellen anpassen, die zu diesem Song gehören:

   | Datei | Stelle | Was |
   | --- | --- | --- |
   | `analysis/align.py` | `WINDOWS` | Anfang und Ende je Songteil in Sekunden |
   | `analysis/align.py` | `HAND` | leeren |
   | `analysis/align.py` | `"Ist keiner hier"` | Sonderfall für das Echo, entfernen |
   | `analysis/timeline.py` | `NICHT_VOR` | leeren |
   | `render/core.py` | `DUR`, `LEISE` | Songlänge und ruhige Stellen |

4. Messen:

   ```
   python analysis/beatmap.py
   python -m demucs --two-stems vocals -o getrennt "source/Alles nur Punkte.wav"
   mkdir em
   python analysis/align.py emission "getrennt/htdemucs/Alles nur Punkte/vocals.wav" em 0 1
   python analysis/align.py align em
   python analysis/timeline.py
   ```

   Die letzten beiden Skripte überschreiben die mitgelieferten Messdaten.

5. `plan/DREHBUCH.md` umschreiben. Jede Szenenzeile muss so anfangen: `| 1 | 0:00.00–0:04.48 |`. Zwischen den Zeiten steht ein Halbgeviertstrich (–), kein Minus.
6. Die Szenen in `render/s0…s9` durch deine eigenen ersetzen. Fang mit einer an und sieh sie dir mit `sheet` an.

Die Schritte 3 und 6 sind die eigentliche Arbeit. Mit einer Programmier-KI geht das im Gespräch: Beschreibe eine Szene, lass sie zeichnen, sieh sie dir an und sag, was stört.

## Was hier fehlt

- **Der Song und der fertige Film.** Beides erscheint auf dem Kanal.
- **Das Logo-Intro und -Outro** von D.O.T. Productions.

Für einen möglichst genauen Nachbau nimm die Versionen aus `requirements.txt`. Andere Versionen von Pillow oder OpenCV können einzelne Punkte anders setzen.
