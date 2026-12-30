# Alles nur …

Quellcode, Drehbuch und Making-of zum Musikvideo „Alles nur …“ von **Diener ohne Titel**, produziert von **D.O.T. Productions**.

![Zwölf Bilder aus dem Film](docs/ueberblick.jpg)

Der Film wird vollständig von Python gezeichnet: 6455 Bilder, 70 Szenen, keine Videoaufnahmen, keine Bilddateien. Das Bild besteht aus runden Punkten, und die Lyrics leuchten Buchstabe für Buchstabe im Moment des Gesangs auf.

- **Wie es gemacht ist:** [MAKING-OF.md](MAKING-OF.md)
- **Was in jeder Szene passiert:** [plan/DREHBUCH.md](plan/DREHBUCH.md)
- **Kanal:** https://youtube.com/@d.o.t.productions

## Zum ersten Bild

Du brauchst Python 3.12 und [ffmpeg](https://ffmpeg.org) im Suchpfad.

```
python -m venv venv
venv\Scripts\activate          (Linux und macOS: source venv/bin/activate)
pip install -r requirements.txt
python render/render.py sheet probe.png 3 20 30 70 125 210 240
```

`probe.png` zeigt sechs Szenen als Kontaktbogen. Die Zahlen sind Sekunden im Song. Der Song selbst wird dafür nicht gebraucht.

## Den ganzen Film rendern

Song und Logo-Clips liegen nicht im Repo. Lege den Song als `source/song.wav` ab oder zeige mit der Umgebungsvariable `SONG` auf die Datei.

`SKALA` bestimmt die Größe: `4` ist 1080p, `8` ist 4K. Mit `2` (540p) sind die Punkte nicht mehr zu erkennen.

Linux, macOS oder Git Bash:

```
mkdir -p teile
export SKALA=4
for i in $(seq 0 23); do python render/render.py chunk $i 24 teile; done
python render/render.py encode 24 teile film.mp4
```

PowerShell:

```
mkdir teile
$env:SKALA = "4"
0..23 | ForEach-Object { python render/render.py chunk $_ 24 teile }
python render/render.py encode 24 teile film.mp4
```

Die 24 Teile sind unabhängig, du kannst mehrere gleichzeitig rechnen. In 4K hat der ganze Film bei uns mit vier parallelen Prozessen auf einem Windows-PC gut eine Stunde gedauert.

| Aufruf von `render/render.py` | Ergebnis |
| --- | --- |
| `sheet <bild.png> <spalten> <sekunden …>` | Kontaktbogen, immer klein |
| `clip <von> <bis> <ziel.mp4>` | Ausschnitt mit Ton, braucht den Song |
| `chunk <i> <n> <ordner>` | Teil i von n, ohne Ton |
| `encode <n> <ordner> <ziel.mp4>` | Teile zusammensetzen und Song dazulegen |
| `final`, `kino`, `branding` | hängen das D.O.T.-Intro und -Outro an. Sie brauchen die Logo-Clips und laufen hier deshalb nicht. |

`PUNKT=pixel` zeigt das nackte Zeichenraster ohne Punkte.

## Ordner

| Pfad | Inhalt |
| --- | --- |
| `plan/DREHBUCH.md` | Drehbuch. Der Renderer liest die Szenenzeiten aus diesen Tabellen. |
| `analysis/` | Skripte und Messdaten: Schläge, Zeit je Buchstabe, Anzeigezeilen |
| `render/core.py` | Zeichenwerkzeug, Figuren, Planeten, Licht im Takt |
| `render/dotstyle.py` | macht aus dem Zeichenraster das Punktbild, dazu die Punktschrift |
| `render/s0…s9` | die Szenen |
| `source/lyrics.txt` | Songtext mit Stimmen |

## Lizenz

[Creative Commons BY-NC-SA 4.0](LICENSE.md): teilen und bearbeiten ja, verkaufen nein. Kommerzielle Vorhaben bitte vorher bei D.O.T. Productions anfragen, die Kontaktdaten stehen in den Kanalinfos. Schrift, Logo und Rechte Dritter sind ausgenommen, Einzelheiten stehen in der Lizenzdatei.

## In short

Source code, script and making-of of the music video “Alles nur …” by Diener ohne Titel. The film is drawn entirely by Python code: about 6,500 frames made of round dots, cut to the measured beats, with lyrics lighting up letter by letter. The docs are in German. Free to share and adapt for non-commercial use with credit (CC BY-NC-SA 4.0). For commercial use, please ask first.
