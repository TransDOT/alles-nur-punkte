# Alles nur Punkte – Drehbuch

Stand: 30.12.2026, Endfassung. Der Renderer liest die Szenenzeiten direkt aus den Tabellen dieser Datei.

## Leitidee

Jeder Bildpunkt ist ein runder Punkt. Der Stil ist damit schon die Aussage: Zoomt man weit genug raus, ist jeder Mensch genau ein Punkt, der König genauso wie der Mann mit Krawatte.

Drei Regeln tragen den Film:

1. **Die Konföderation sendet, die Erde schaut zu.** In den Strophen läuft der Feldbericht auf den Bildschirmen der Erde. Wir wechseln zwischen dem, was gesendet wird, und den Menschen davor.
2. **Jeder Refrain endet in einem Rauszoom mit eigenem Ziel.** Refrain 1: die Nachtseite der Erde. Refrain 2: ein Pixel, der sich als Leinwandpixel entpuppt. Refrain 3: die Menge als Kugelwesen.
3. **In der Bridge sind die Bildschirme aus.** Zum ersten Mal schauen die Menschen nicht auf ein Display, sondern in den Himmel und zueinander.

## Rahmen

- **Audio:** 258,20 s, 48 kHz, nicht im Repo. SHA-256 `6ab0aacf97090d26cf83ee9c325903e114887f4e3491f4f20801b6baa8b066cc`.
- **Tempo:** kein starres Raster. Der Song läuft von etwa 95 auf 91 BPM herunter. Schnitte folgen `analysis/beats.json`. Regel: Schnitt auf das Viertel am Zeilenanfang, sonst auf die passende Achtel, nie ins letzte Wort der Vorzeile. Nach der Bridge ist das Muster aus Kick und Snare um einen Schlag verschoben. Welcher Schlag die Takt-Eins ist, ist nicht geprüft.
- **Raster:** 480 × 270, 25 Bilder pro Sekunde. Ganzzahlig mal 8 ergibt 3840 × 2160, mal 16 ergibt 8K.
- **Dotstyle (Vorgabe, gilt auch für Intro und Outro und für künftige Videos):** Keine Pixelart. Das ganze Bild besteht aus runden Punkten auf Schwarz, genau ein Punkt je Feld des Zeichenrasters, Abstand 4 Pixel in 1080p (8 in 4K). 10 Pixel wirkten im Test zu grob. Helle Punkte sind größer. Im Refrain springt jede Szene in 0,32 s aus riesigen Punkten in normale. Lyrics in Punktmatrix-Schrift, Titel mit einem Punkt je Schriftfeld, QR-Code mit einem runden Punkt je Feld. In 540p verschwimmen die Punkte, deshalb immer in 1080p oder 4K ansehen und verschicken. Umsetzung: `render/dotstyle.py`.
- **Licht im Takt:** Auf der Kick läuft eine Lichtwelle von der Mitte durchs Raster, auf den übrigen Vierteln leiser. Auf der Snare funkeln kleine Lichter (Sterne, Fenster, Lampen). In der Bridge und auf hellen Bildern zurückhaltend.
- **Kinoformat 2,39:1:** oberer Balken 20, Bild 201, unterer Balken 49 Rasterpixel. In 4K sind das 160, 1608 und 392 Pixel.
- **Schärfe:** alles wird im 480er Raster gezeichnet und nur mit nächstem Nachbarn vergrößert. Zooms laufen über neu gezeichnete Größenstufen, nie über ein weich skaliertes Bild.

## Was immer auf die Musik reagiert

- **Kick:** Lichter im Bild glühen kurz auf.
- **Snare:** Punkte und Kugelwesen hüpfen einen Rasterpixel hoch.
- **Hi-Hat:** Sterne, Fenster und Bildrauschen flimmern.
- **Bridge:** nichts davon. Nur langsames Atmen und Wind.

Die Spalte „Musik im Bild“ nennt zusätzlich das eine Ereignis, das in der Szene sitzen muss.

## Lyrics im unteren Balken

- Buchstabe für Buchstabe: Jeder Buchstabe leuchtet in dem Moment auf, in dem er gesungen wird. Die Zeiten stehen in `analysis/karaoke.json`.
- Zwei feste Reihen im Wechsel: Zeile 1 oben, Zeile 2 unten, Zeile 3 wieder oben. Die aktive leuchtet, die nächste steht schon gedimmt da. So springt nichts, und man kann vorauslesen.
- Farbe je Stimme: Stimme 1 Bernstein, Stimme 2 Türkis, beide zusammen Weiß. Die Verteilung kommt aus dem Songtext.
- Regieanweisungen in Klammern erscheinen nie im Bild.
- Punktmatrix-Schrift 5 × 7, höchstens 54 Zeichen pro Zeile.

## Figuren

- **Die Punkte:** Der ganze Körper ist eine Kugel. Kein Hals, kein Kopf-Absatz, Augen und Mund sitzen direkt auf der Kugel. Kleine Hände und Füße. Auf der Brücke etwa 40 Pixel groß.
- **Eins (Stimme 1, Bernstein):** trocken, führt das Notizbuch, zieht gern eine Augenbraue hoch.
- **Zwei (Stimme 2, Türkis):** warm, winkt zu viel, hält das Mikrofon.
- **Crew:** drei bis vier weitere Kugeln in gedeckten Farben an den Konsolen.
- **Vier Menschen, die wiederkehren,** jeder an Silhouette und Farbe erkennbar:
  - die Frau aus der U-Bahn, grüner Mantel, Handy
  - das Kind, gelbe Mütze, Wohnzimmer-Fernseher
  - der Krawattenmann, rote Krawatte, Büromonitor
  - die alte Frau, weißer Dutt, am Fenster über dem großen Platz

Brücke und Schiff bekommen eine eigene Form: rund, weil hier alles aus Kugeln und Punkten gebaut ist. Der große Frontbildschirm bleibt, aber keine Uniformen, Abzeichen oder Schiffsformen aus Star Trek.

---

## Intro: Anflug und Hack

| Nr. | Zeit | Text | Bild | Musik im Bild |
| --- | --- | --- | --- | --- |
| 1 | 0:00.00–0:04.48 | *Gitarre, Kontrabass, Knistern* | **Die Brücke.** Blick von hinten über die runden Köpfe der Crew auf den riesigen Frontbildschirm. Darauf fast nur Schwarz und ganz klein eine blaue Staubwolke. Ein Radarstrahl wandert über den Schirm, eine kleine Kugel trägt Kaffee vorbei. Auf dem Schirm sammeln sich Sterne zum Künstlernamen „DIENER OHNE TITEL“. | Konsolenlichter blinken auf die Gitarrentöne, das Knistern ist Bildrauschen. |
| 2 | 0:04.48–0:09.04 | Hier spricht die galaktische Dot-Konföderation. Feldbericht vier, Sektor | Eins dreht sich im Sessel zu uns und spricht. Dann zeigt die Hand auf die Staubwolke. | Zielkreis rastet auf „Sektor“ ein (0:08.54). |
| 3 | 0:09.04–0:09.71 | blauer Staub. | **Warp 1.** Die Sterne ziehen zu Streifen. | Vom Schlag 0:09.04 bis 0:09.71. |
| 4 | 0:09.71–0:11.58 | *Atempause*, Mikrofon an – | Die Staubwolke ist die **Milchstraße**, bildfüllend, schräg von oben: warmer gelblicher Kern, bläuliche Arme, dunkle Staubbänder, tausende Punkte. Langsame Drift. Zwei schiebt sich als Silhouette davor und tippt ans Mikrofon. | Das Bild steht auf 0:09.71. Tippen auf „Mikrofon“ (0:10.82). |
| 5 | 0:11.58–0:12.19 | hallo, | **Warp 2** ins Sonnensystem. | Ein Schlag lang. |
| 6 | 0:12.19–0:15.97 | Erde. Wir haben euch ziemlich gern. Trotzdem müssen wir reden. | Schwarz, die Sonne am Rand, und ein einzelner **blassblauer Punkt**. Zwei winkt ihm zu. Eins räuspert sich. | Der Punkt erscheint auf „Erde“. Winken in die Pause danach. |
| 7 | 0:15.97–0:17.87 | *Fast stumm, dann setzt der Beat ein* | Der Punkt bleibt stehen, die Crew hält die Luft an. Mit dem Beat **Zoom auf die Erde**: 1 Pixel, 8, 60, bildfüllend. Sterne sammeln sich zum Titel „ALLES NUR ...“, die drei Punkte sind Kugeln. | Stufen auf 0:16.93 (erster großer Schlag, der Titel steht), 0:17.25 und 0:17.87, je Schlag fällt ein Punkt. |
| 8 | 0:17.87–0:21.00 | *Instrumental* | **Planet Erde**, ganz, mit Wolken und Lichtern auf der Nachtseite. Dann hauen die Kugeln in die Tasten, eine Kette aus Punkten fliegt in die Satelliten. | Die drei Punkte schlagen auf der Snare 0:18.48 die Augen auf, der Titel fliegt auf 0:19.74 weg, Tasten auf den Snares 0:18.48 und 0:19.74, die Kette startet auf 0:20.38. |
| 9 | 0:21.00–0:23.52 | *Instrumental* | **Der Hack, Teil 1.** Ein Punkt springt von Schirm zu Schirm, immer an derselben Bildstelle: Handy der U-Bahn-Frau, Fernseher des Kindes, Monitor des Krawattenmanns, Kinoleinwand. Erst nur der Punkt, ab dem Monitor Rauschen. | Vier Schirme, vier Schläge. |
| 10 | 0:23.52–0:26.09 | *Instrumental* | **Der Hack, Teil 2.** Jetzt sind überall die beiden Kugeln drauf: Stadion, Abfahrtstafel, Geldautomat, Smartwatch in Großaufnahme. | Vier Schirme, vier Schläge. |
| 11 | 0:26.09–0:27.04 | *Instrumental* | Großer Platz bei Nacht, Riesenleinwand. Alle Köpfe gehen hoch. Oben öffnet die alte Frau ihr Fenster. | Die Leinwand springt auf 0:26.73 an. |

## Strophe 1: der Feldbericht

| Nr. | Zeit | Text | Bild | Musik im Bild |
| --- | --- | --- | --- | --- |
| 12 | 0:27.04–0:32.11 | Wir sitzen hier im Orbit, Notizbuch auf dem Knie, | Auf der Leinwand sitzen Eins und Zwei auf dem Rand ihres Schiffs, die Füße baumeln über der Erde. Eins schlägt das Notizbuch auf. | Füße baumeln im Takt, Buch klappt auf „Notizbuch“ auf (0:29.08). |
| 13 | 0:32.11–0:36.56 | studieren euer Chaos mit viel Sympathie. | Blick durchs Fernrohr: eine Kreuzung von oben, Autos und Menschen wuseln als Punkte. Zwei hält sich gerührt die Backen. Zuletzt sehen wir das Kind vor dem Fernseher, auf dem genau das läuft. | Ampel schaltet auf jeden Schlag. |
| 14 | 0:36.56–0:41.33 | Biologisch: ein Wunder aus Zellen im Takt, | Eine runde Zelle teilt sich. Die Zellen sehen den Kugelwesen verdächtig ähnlich. | Teilung auf jeden zweiten Schlag: 1, 2, 4, 8. |
| 15 | 0:41.33–0:46.39 | die sich teilen und tragen, verletzlich und nackt. | Die Zellen werden zu einem Baby, gehalten von zwei Händen. Rückfahrt: Es läuft auf dem Handy in der U-Bahn, die Frau lächelt. | Auf „tragen“ schließen sich die Hände (0:42.84). |
| 16 | 0:46.39–0:49.28 | Wirtschaftlich: seltsam – ihr verkauft eure Zeit | Stechuhr. Menschen werfen kleine Uhren in einen Schlitz, Münzen fallen heraus. Der Krawattenmann steht in der Reihe. Zuletzt sieht er sich selbst auf seinem Büromonitor. | Eine Münze auf jede Snare. |
| 17 | 0:49.28–0:51.84 | für glänzenden Plunder und heimlichen Neid. | Vorn wird ein glitzerndes Paket geöffnet, darin ein kleineres, darin noch eins. Hinter der Hecke steht schon der Nachbar. | Ein Paket pro Schlag, der Nachbar schielt auf „heimlichen“ (0:50.82). |
| 18 | 0:51.84–0:54.09 | Und sozial? Ein Theater aus Titeln und Rängen, | Vorhang auf. Bühne mit Treppchen, auf jeder Stufe eine Figur mit größerem Hut. | Vorhang auf „Theater“ (0:52.66). |
| 19 | 0:54.09–0:56.63 | wo sich Rollen bekriegen, die nur an Fäden noch hängen. | Die Figuren fechten. Die Kamera fährt hoch: Es sind Marionetten. | Säbelhiebe auf den Schlag, auf „Fäden“ blitzen die Schnüre auf (0:55.92). |
| 20 | 0:56.63–0:59.51 | Ihr zieht Striche durch Erde, nennt sie mein oder dein, | Zwei Leute ziehen mit Kreide einen Strich über eine Wiese. Eine Ameise läuft einfach drüber. | Finger zeigen auf „mein“ und „dein“. |
| 21 | 0:59.51–1:02.08 | und baut euch noch Zäune um ein Stückchen Schein. | Die Zaunstücke klappen hoch, bis beide in winzigen Kästchen stehen. Zuletzt sieht der ganze Platz auf der Leinwand zu. | Zwei Latten pro Sechzehntel, bis beide Kästchen zu sind. |
| 22 | 1:02.08–1:04.64 | Doch von hier durch die Linse, ganz ohne Gewicht: | Auf der Brücke dreht Eins das Fernrohr rückwärts. Der Zaun schrumpft: Stadt, Land, Kugel. | Drei Stufen, drei Schläge. Das Notizbuch schwebt auf „ohne Gewicht“ weg. |
| 23 | 1:04.64–1:07.49 | Euer ganzer Planet ist ein Punkt – mehr nicht. | Die Erde wird ein einziger Pixel. Dann ist alles schwarz bis auf ihn. | Pixel auf „Punkt“ (1:06.18), Schwarz auf „nicht“ (1:06.80). |

## Refrain 1: einzelne Menschen

Der letzte Pixel hüpft los. Das ist das Refrainmotiv.

| Nr. | Zeit | Text | Bild | Musik im Bild |
| --- | --- | --- | --- | --- |
| 24 | 1:07.49–1:09.63 | Alles nur Punkte, schaut doch mal hin: | Der Pixel teilt sich, das Bild füllt sich mit bunten hüpfenden Punkten. | Verdopplung auf jeden Schlag. |
| 25 | 1:09.63–1:12.18 | Ein Punkt mit Krawatte, ein Punkt ohne Sinn. | Ein Punkt bekommt eine rote Krawatte und ist unser Krawattenmann. Der daneben läuft fröhlich gegen eine Wand. | Krawatte sitzt auf 1:10.52, Aufprall auf „Sinn“ (1:11.96). |
| 26 | 1:12.18–1:14.72 | Ein Punkt baut 'nen Thron, ein Punkt baut 'ne Wand, | Geteiltes Bild: links stapelt sich ein Thron, rechts eine Mauer. | Block für Block auf die Achtel. |
| 27 | 1:14.72–1:17.72 | und von oben sind beide nur Staub auf der Hand. | **Das Riesenwesen** (Idee des Künstlers): Ein übergalaktisches Wesen aus Sternenhimmel untersucht den Staub auf seiner Hand. Fahrt hinein: Staubkorn, sichtbares Universum, Milchstraße, Erde. | Universum auf „Staub“, die Erde steht auf „Hand“ (1:17.06). |
| 28 | 1:17.72–1:20.25 | Alles nur Punkte – gleich groß, gleich klein, | Ein König und ein Straßenkehrer, groß im Bild. Krone und Besen fallen herunter, übrig bleiben zwei gleiche Kugeln. | Krone fällt auf „groß“, Besen auf „klein“. |
| 29 | 1:20.25–1:22.51 | keiner ist Mitte, keiner allein. | Punkte im Kreis. Einer rennt in die Mitte, der Kreis rückt weiter und nimmt ihn mit. | Der Kreis rückt auf jeden Schlag. |
| 30 | 1:22.51–1:25.07 | Macht mal 'nen Punkt, nehmt euch nicht so schwer – | Vierfach geteiltes Bild: U-Bahn-Frau, Kind, Krawattenmann, alte Frau. Alle wippen zum ersten Mal mit. | Je Schlag nickt einer. Der Krawattenmann lockert den Knoten auf „schwer“. |
| 31 | 1:25.07–1:31.44 | aus der Ferne betrachtet ist keiner hier viel mehr. | **Der Rauszoom:** Platz, Stadt, Nachtseite der Erde. Jeder Mensch ist ein leuchtender Pixel. | Eine Stufe pro Schlag, die Nachtseite steht gleich nach „mehr“ (1:28.5). |
| 32 | 1:31.44–1:37.25 | Ist keiner hier viel mehr. *(Echo)* | Die Lichter der Nachtseite pulsieren. Eins und Zwei summen am Bullauge mit. Am Ende Sturzflug in ein Badezimmer. | Lichter auf Kick und Snare, Sturzflug ab 1:34.99. |

## Strophe 2: das Ego

Schärfer und schneller. Vier Szenen laufen als Bild im Bild auf den Schirmen der vier Menschen.

| Nr. | Zeit | Text | Bild | Musik im Bild |
| --- | --- | --- | --- | --- |
| 33 | 1:37.25–1:39.81 | Süß, wie ihr poliert, was doch morgen vergeht, | Jemand poliert sein Spiegelbild. Mit jedem Wisch altert das Gesicht im Spiegel um zehn Jahre, er poliert weiter. | Ein Wisch pro Schlag. |
| 34 | 1:39.81–1:42.35 | wie ein Etikett plötzlich überm Menschen schon steht. | Straße. Über jedem Passanten ploppt ein leeres Preisschild auf, bis die Gesichter verdeckt sind. | Ein Schild pro Achtel ab „plötzlich“ (1:40.66). |
| 35 | 1:42.35–1:44.90 | Ich bin dies, ich bin das, ich bin besser als ihr – | **Büromonitor.** Eine Kugel steigt auf eine Kiste, dann noch eine, dann noch eine. | Je „ich bin“ eine Kiste: 1:42.36, 1:42.98, 1:43.62. |
| 36 | 1:44.90–1:47.42 | sagt der winzige Punkt zu dem Punkt neben mir. | Die Kisten brechen zusammen, beide stehen gleich hoch. Vor dem Monitor dreht der Krawattenmann ertappt seinen Stuhl tiefer. | Einsturz auf „Punkt“ (1:46.44). |
| 37 | 1:47.42–1:49.66 | Das Ego steht auf, zieht 'nen Graben im Sand: | Der Schatten der Kugel richtet sich riesig auf und zieht mit dem Finger einen Graben. | Schatten wächst auf „auf“ (1:48.36), Strich auf „Graben“. |
| 38 | 1:49.66–1:52.54 | Hier sind wir, dort der Rest – und schon brennt euch das Land. | Zwei Lager, gleiche Kugeln, verschiedene Fahnen. Feuer läuft den Graben entlang. Keine echten Flaggen, keine Opfer. | Das Feuer zündet auf „brennt“ (1:51.50). |
| 39 | 1:52.54–1:55.07 | Ihr verwechselt die Rolle mit dem, der sie spielt, | Garderobe: Jemand nimmt seine Maske ab. Darunter ist noch eine. | Masken auf 1:53.28, 1:53.78 und 1:54.38. |
| 40 | 1:55.07–1:57.61 | und verliert euren Gleichmut, weil jeder nur schielt: | **Kino.** Auf der Leinwand schielt eine Reihe Menschen nach links und rechts. Das Publikum davor schielt genauso. | Alle Augen wandern gemeinsam auf den Schlag. |
| 41 | 1:57.61–2:00.14 | Wer ist höher, wer klüger, wer glänzt im Vergleich? | **Wohnzimmer-Fernseher.** Spielshow mit drei Podesten. Das Kind springt vor dem Fernseher mit. | Bei jedem „wer“ springt ein anderes Podest hoch. |
| 42 | 2:00.14–2:02.69 | Auf 'nem winzigen Korn spielt ihr König im Reich. | **Fernseher der alten Frau.** Ein König auf seinem Schloss, das Schloss auf einem Sandkorn, das Korn auf der Fingerspitze von Eins. Sie lacht. | Korn sichtbar auf „Korn“ (2:00.82), Krone wackelt auf „König“. |
| 43 | 2:02.69–2:05.24 | Wir lächeln von hier, denn im Grunde seid ihr fein – | Beide Kugeln drücken ihre Gesichter ans Bullauge und lächeln. Zwei winkt. | Gesichter platt ans Glas auf „lächeln“ (2:02.96). |
| 44 | 2:05.24–2:08.39 | nur macht ihr euch groß, und genau das macht euch klein. | Ein Mensch bläst sich auf wie ein Ballon, zischt zusammen und steht als normale Kugel da. | Größte Größe auf „groß“ (2:06.08), Zischen auf „klein“ (2:07.88). |

## Refrain 2: Gruppen gegeneinander

Gleiche Motive, eine Stufe größer und dichter.

| Nr. | Zeit | Text | Bild | Musik im Bild |
| --- | --- | --- | --- | --- |
| 45 | 2:08.39–2:10.97 | Alles nur Punkte, schaut doch mal hin: | Die beiden Lager vom Graben. Die Fahnen fallen, darunter sehen alle gleich aus. | Fahnen fallen auf „Punkte“ (2:09.36). |
| 46 | 2:10.97–2:13.54 | Ein Punkt mit Krawatte, ein Punkt ohne Sinn. | Aufzug, sechs Männer. Fünf Krawatten pendeln gleich, eine im Gegentakt. Der Besitzer grinst. | Pendeln auf den Schlag. |
| 47 | 2:13.54–2:15.96 | Ein Punkt baut 'nen Thron, ein Punkt baut 'ne Wand, | Throne wie Hochhäuser, Mauern wie Labyrinthe. | Beides wächst auf die Achtel. |
| 48 | 2:15.96–2:19.01 | und von oben sind beide nur Staub auf der Hand. | Throne und Mauern kippen nach vorn: flache Pappkulissen. Dahinter stehen beide Lager und schauen sich verdutzt an. | Kippen auf „Staub“ (2:17.62), Staubwolke auf „Hand“. |
| 49 | 2:19.01–2:21.56 | Alles nur Punkte – gleich groß, gleich klein, | Hochhaus bei Nacht. Jedes Fenster ist ein Pixel, zusammen zeigen sie Eins und Zwei beim Singen. | Fenster schalten auf jeden Schlag. |
| 50 | 2:21.56–2:23.82 | keiner ist Mitte, keiner allein. | Jeder zieht einen Kreis um sich. Die Kreise überlappen, bis ein Muster aus allen entsteht. | Neue Kreise auf jeden Schlag. |
| 51 | 2:23.82–2:26.40 | Macht mal 'nen Punkt, nehmt euch nicht so schwer – | U-Bahn-Wagen, alle wippen. Die Frau hebt den Blick kurz vom Handy. | Haltegriffe schwingen im Takt, Blick auf „Punkt“ (2:24.76). |
| 52 | 2:26.40–2:32.50 | aus der Ferne betrachtet ist keiner hier viel mehr. | **Der Rauszoom,** diesmal weiter: Erde, Sonnensystem, der blaue Punkt. Ab 2:29.6 fallen Kick und Bass weg, der Punkt steht ganz ruhig. | Ankunft auf „mehr“ (2:29.24), genau auf dem letzten Basston. |
| 53 | 2:32.50–2:35.09 | Ist keiner hier viel mehr. *(Echo)* | Die Kamera fährt zurück: Der Punkt ist ein Pixel auf der Riesenleinwand am Platz. Daneben zieht Zwei den Stecker. Fassade, Schaufenster, Handys und zuletzt die Leinwand gehen aus. | Je Schlag geht etwas aus, die Leinwand auf 2:35.09. |
| 54 | 2:35.09–2:37.69 | *Gesangspause, die Band spielt leise weiter* | Schwarz für zwei Schläge, auch im Lyrics-Balken. Dann tauchen einzelne Sterne auf. | Sterne auf den leisen Anschlägen 2:36.37, 2:37.02 und 2:37.68. |

## Bridge: ohne Bildschirm

Vier lange Einstellungen, weiche Übergänge, keine Gags. Licht: blaue Stunde mit ersten Sternen, dann Nacht, zum Schluss Dämmerung.

| Nr. | Zeit | Text | Bild | Musik im Bild |
| --- | --- | --- | --- | --- |
| 55 | 2:37.69–2:48.68 | Ist keiner hier *(Echo)* / Stell dir vor, es ist Abend, die Welt wird ganz still, / keiner misst dich, keiner prüft dich, keiner sagt, was er will. | **A · Der Platz ohne Licht.** Das Kind hebt als Erstes den Kopf, dann alle: Man sieht wieder Sterne. Die alte Frau lehnt am offenen Fenster. Über den Menschen lösen sich die Preisschilder und schweben wie Blätter weg. | Bild ruht in der Pause nach „still“ (2:42.70). Je „keiner“ löst sich ein Schwung Schilder. |
| 56 | 2:48.68–2:59.21 | Du atmest einmal aus, deine Schultern sinken tief, / kein Gedanke, der dich antreibt, kein Mangel, der dich rief. | **B · Die Parkbank.** Der Krawattenmann atmet aus, ein sichtbarer Hauch, die Schultern sinken. Neben ihm liegt das Handy, Meldungen schweben um seinen Kopf. Mit dem Ausatmen lösen sie sich auf und werden zu Glühwürmchen. Das Handy klingelt noch einmal, er lässt es liegen, es wird dunkel, er schaut in den Himmel. | Atemzug auf „aus“ (2:50.40), letztes Klingeln auf „kein Mangel“ (2:56.56), dunkel auf „rief“. |
| 57 | 2:59.21–3:21.16 | Du schaust in den Himmel – und neben dir steht / ein Mensch, der denselben Abendwind spürt, der hier weht. / Kein Oben, kein Unten, kein Kampf um den Platz, / nur ruhiges Dasein – kein Titel, kein Satz. / Das ist Gleichmut. | **C · Der Hügel,** eine einzige Fahrt. Der Krawattenmann von hinten vor riesigem Himmel. Die Kamera gleitet zur Seite, da steht die Frau im grünen Mantel. Derselbe Wind bewegt Haare, Gras und Krawatte. Das Bild dreht sich langsam auf den Kopf und wieder zurück. Dann setzen sich beide ins Gras. Zwischen den Sternen stehen still nebeneinander ein bernsteinfarbener und ein türkiser Punkt. | Frau erscheint auf „Mensch“ (3:04.10). Drehung und Wind wachsen mit dem tiefen Puls von 3:11.36 bis 3:19.2. Hinsetzen und Ruhe auf „Das ist Gleichmut“, der Text steht allein im Balken. |
| 58 | 3:21.16–3:31.59 | Spür, wie der Körper sich löst, die Seele wird weit, / der Geist wird klar – und dein Spirit bereit. / Nimm dieses Gefühl mit, lass es nicht mehr gehn: / Erst darin könnt ihr wachsen und euch wirklich verstehn. | **D · Die Lichterblume.** Die beiden sitzen Hand in Hand in der Bildmitte. Aus den Fenstern steigen kleine Lichter, alle gleich groß, und ordnen sich zu Ringen um eine leere Mitte. Linien verbinden sie Ring für Ring zu einer spiegelgleichen Blume, dahinter wird es hell. Am Ende strahlen die Lichter über den ganzen Himmel. | Erste Lichter auf „löst“ (3:22.32), Linien auf „Nimm“, „mit“ und „gehn“, äußerer Ring auf „wachsen“ (3:30.24), ganzer Himmel auf „wirklich“ (3:30.92). |

## Refrain 3: alle zusammen

Volle Band, Bläser, Sonnenaufgang. Die Motive kommen zurück, diesmal aufgelöst.

| Nr. | Zeit | Text | Bild | Musik im Bild |
| --- | --- | --- | --- | --- |
| 59 | 3:31.59–3:34.55 | Alles nur Punkte, schaut doch mal hin: | Der Platz im Morgenlicht, alle tanzen. Die Schirme gehen wieder an und zeigen die Menschen selbst. | Sonne bricht auf „Alles“ durch (3:32.20). |
| 60 | 3:34.55–3:37.16 | Ein Punkt mit Krawatte, ein Punkt ohne Sinn. | Die Krawatte ist jetzt ein Stirnband. Der Punkt ohne Sinn tanzt vor, alle machen es nach. | Tanzschritt auf den Schlag. |
| 61 | 3:37.16–3:39.62 | Ein Punkt baut 'nen Thron, ein Punkt baut 'ne Wand, | Aus dem Thron wird eine Bank für alle, aus der Mauer ein langer Tisch. | Umbau auf die Achtel. |
| 62 | 3:39.62–3:42.71 | und von oben sind beide nur Staub auf der Hand. | Derselbe Weg zurück: Auf der Erde wird gefeiert, Milchstraße, Universum, Staubkorn. Das Riesenwesen lächelt. | Hand und Konfetti auf „Hand“ (3:42.06). |
| 63 | 3:42.71–3:45.32 | Alles nur Punkte – gleich groß, gleich klein, | Die Zäune von der Wiese klappen um, das Kind balanciert darüber. | Ein Zaunstück pro Achtel. |
| 64 | 3:45.32–3:47.62 | keiner ist Mitte, keiner allein. | Großer Kreistanz auf dem Platz, die Crew tanzt auf der Brücke denselben Kreis. | Beide Kreise drehen gleich, Schnitt zur Brücke auf „keiner allein“. |
| 65 | 3:47.62–3:50.23 | Macht mal 'nen Punkt, nehmt euch nicht so schwer – | Alle vier Menschen in einem Bild, lachend, Arm in Arm. | Gemeinsamer Sprung auf „Punkt“ (3:48.56). |
| 66 | 3:50.23–3:55.47 | aus der Ferne betrachtet ist keiner hier viel mehr. | **Der Rauszoom.** Die tanzende Menge bildet von oben eine Kugel mit Händen und Füßen. | Die Form rastet mit dem Bandstopp ein (3:53.13) und steht bis zum Outro. |

## Outro: Ende der Durchsage

| Nr. | Zeit | Text | Bild | Musik im Bild |
| --- | --- | --- | --- | --- |
| 67 | 3:55.47–4:01.73 | Zoom wieder raus. Noch ein Stück. Noch ein Stück. Noch ein Stück. | Vier Stufen: Platz, Stadt, Erde, blauer Punkt. | Je Ansage eine Stufe: 3:57.04, 3:58.24, 3:59.54, 4:00.92. |
| 68 | 4:01.73–4:06.04 | Schau mal – da winkt einer. Vielleicht begreifen sie's ja. | Zurück auf der Brücke. Auf dem Frontbildschirm geht eine runde Fernrohr-Lupe auf: die beiden, die da unten winken, mit Hörnern. Er im Schlafanzug, sie im schwarzen Hoodie mit Plüschohren und Controller. Die Lupe wächst kurz zum Vollbild. Zwei winkt zurück. | Lupe auf „winkt“ (4:02.68). |
| 69 | 4:06.04–4:13.07 | Wäre schade um das hübsche kleine Ökosystem. Eure Diener-ohne-Titel-Konföderation. | Eins klappt das Notizbuch zu, auf der letzten Seite steht nur ein Punkt. Rückwarp: Hinter ihm steht wieder die Milchstraße. | Buch zu auf „Ökosystem“ (4:07.66), Rückwarp auf dem Schlag 4:08.37. |
| 70 | 4:13.07–4:18.20 | Ende der Durchsage. | Die Milchstraße schrumpft zur blauen Staubwolke aus dem ersten Bild. Dann fällt das Bild wie bei einem alten Röhrenfernseher auf einen Punkt zusammen. Der Punkt leuchtet noch einmal auf und erlischt. | Zusammenfallen auf dem harten Schlag 4:14.44, Aufleuchten auf dem Schlussakkord 4:17.13, dunkel ab 4:17.75. |

---

## Aufbau der fertigen Datei

D.O.T.-Intro (7 s), dann der Film mit dem gemasterten Song (258,2 s), dann das D.O.T.-Outro (20 s). Alle Zeiten oben sind Songzeiten, in der fertigen Datei kommen 7 s dazu.
