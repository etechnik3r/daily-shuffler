# Changelog

Alle nennenswerten Änderungen am **Daily Taktgeber** werden in dieser Datei
festgehalten.

Das Format orientiert sich an [Keep a Changelog](https://keepachangelog.com/de/1.0.0/).
Als Versionsnummer dient die `CACHE_VERSION` aus dem Service Worker
[`sw.js`](sw.js): Sie wird bei jeder Veröffentlichung erhöht, wechselt dadurch
den Cache-Namen und löst im laufenden Betrieb das „Neue Version verfügbar“-Banner
aus. **Merkregel:** Bei jeder Änderung, die ausgeliefert wird, `CACHE_VERSION`
hochzählen *und* hier einen Eintrag ergänzen.

## [v44] – 2026-12-22

### Geändert
- **Kartenspiel:** eigenes, gedruckt wirkendes Deck mit vier Farben (Sonne,
  Mond, Stern, Sanduhr) und einem Linienmuster je Name. Eine realistische Hand
  legt die Karten auf einen Filztisch; links liegt der restliche Stapel.
- **Roadtrip:** Das Auto fährt durchgehend flüssig durch eine vorbeiziehende
  Landschaft und rollt genau bei null an die Ladesäule. Der Schlitten ist jetzt
  gezeichnet und auf Dachträgern festgezurrt.
- **Klänge des E-Autos** neu: Motor, Abrollgeräusch, Ladestecker und
  Verriegelung statt Piep- und Klingeltönen.
- **Fokus:** Sanduhr aus Glas, Messing und Nussholz mit Spiegelungen und
  rieselndem Sand. Wer als Nächstes dran ist, steht auf dem Messingschild.

### Hinzugefügt
- `THIRD-PARTY-NOTICES.md` mit der MIT-Lizenz des Handmodells sowie die
  Render-Skripte unter `scripts/`.

## [v43] – 2026-12-22

### Geändert
- **Einstellungen ohne Scrollen:** breites Fenster mit fester Kopf- und
  Fußzeile, „Speichern“ ist immer sichtbar. Die elf Ansichten stehen als
  gezeichnete Kacheln nebeneinander statt als lange Liste. Farbe, Sprache und
  Ton liegen in einer Zeile, die Texte sind kürzer.
- **Anleitung zum Blättern:** links die Bedienung, rechts die Ansichten; ein
  Klick auf eine Kachel zeigt ihre Beschreibung.
- Die Entwickler-Optionen klappen über dem Fenster auf, statt es zu verlängern.

## [v42] – 2026-12-22

### Behoben
- Einstellungen, Anleitung und Hinweisbanner waren von der Startseite aus auf
  breiten Fenstern in eine schmale, verschobene Spalte gequetscht.
- Titel und Knöpfe erschienen unter Windows in „Arial Black“, der Titel brach
  dadurch um.

## [v41] – 2026-12-22

### Neu
- **Startseite mit Zifferblatt:** Eine große Uhr mit Stahllünette und
  Lackring in der Themenfarbe zeigt das ganze Daily. Jede anwesende Person hat
  ihren Abschnitt; beim An- und Abwählen verschieben sich die Abschnitte
  fließend, und die Redezeit pro Person rechnet sofort mit. Die Abschnitte
  lassen sich auch direkt anklicken. Der Sekundenzeiger läuft echt mit.

### Geändert
- Namensliste in zwei Spalten ohne Kästen, „Würfeln“ auf Laptop und Monitor
  ohne Scrollen erreichbar, auf dem Handy bleibt der Knopf immer sichtbar.
- Der Titel kommt ohne Emojis aus.

## [v40] – 2026-12-22

> **Stand nach der automatisierten Verbesserung.** Der Stand davor ist v39,
> Commit `512c798`.

### Geändert
- **Alle Ansichten ohne Scrollen:** Während der Runde stehen Titel und Knöpfe
  in einer Zeile, und jede Ansicht richtet sich nach der Fensterhöhe. Auf dem
  Handy bleibt der Weiter-Knopf sichtbar. Die Seite ist nicht mehr grundsätzlich
  40 px zu hoch. Nur bei sehr großen Teams in niedrigen Fenstern wird in der
  klassischen Liste und auf der Abfahrtstafel noch gescrollt.
- **Klassisch:** Wer dran war, ist blasser und abgehakt; am Ende sind es alle.
- **Slotmaschine und Glücksrad:** „Letzte Gewinner“ steht neben der Maschine;
  das Rad nutzt die ganze Fensterhöhe.
- **Kartenspiel:** Lange Namen bleiben im weißen Feld. Neue Zeile „3 von 7“ mit
  allen, die schon dran waren.
- **Abfahrtstafel:** Deutlich größere Schrift auf Monitor und Handy.
- **Linienplan:** Das Schild zeigt groß, wer spricht, darunter den nächsten
  Halt. Querformat auf breiten Fenstern.
- **Saugroboter:** Grundriss im Querformat, passt samt Kopf auf den Bildschirm.
- **Pixel-Labyrinth:** Level-Liste rechts neben dem Labyrinth; größere,
  ausgeschriebene Namensschilder, die einander ausweichen.
- **Roadtrip:** Größere Straße, Uhr neben der Batterie (rot mit Plus bei
  Überziehung), Reihenfolge als Leiste, keine Lücke mehr über der Szene.
- **Fokus:** Ruhiges Schlussbild „Alle waren dran“ mit durchgelaufenem Sand.

### Behoben
- Abfahrtstafel: Die letzte Zeile blieb am Ende gelb auf „JETZT“.
- Linienplan: Der Zug wurde in der Kurve am Rand abgeschnitten.
- Glücksrad: Auf dem Handy ließ sich die Seite je nach Stellung des Rads
  seitlich verschieben.

## [v39] – 2026-12-22

### Geändert
- **Bescherung ohne Scrollen:** Titel und Knöpfe stehen während der Runde in
  einer Zeile, die Geschenkliste sitzt rechts neben dem Bild, und das Bild
  richtet sich nach der Fensterhöhe. Auf dem Handy bleibt der Weiter-Knopf
  immer sichtbar.
- **Eine große Uhr statt zwei:** Die Timer-Pille über der Ansicht entfällt,
  dafür steht der Countdown groß auf der blauen Fläche im Kopf. Unter 20 und
  10 Sekunden wechselt er die Farbe, bei Überziehung zählt er rot weiter.
- **Ruhe bei Überziehung:** Der Schlitten pendelt nicht mehr hin und her,
  sondern schwebt über der Bühne und wartet. Rudolphs Nase und der
  winkende Schneemann sind ebenfalls ruhiger.
- **Realistischerer Flug:** Rentiere und Schlitten fahren die Kurve
  nacheinander wie ein Gespann, statt als starres Bild umzuklappen. In der
  Ferne sind sie kleiner. Nach dem Abwurf fliegt der Schlitten vorwärts nach
  links weiter und kommt von links wieder. Das Geschenk am Seil schwingt
  beim Beschleunigen und Bremsen gedämpft nach, die Rentiere galoppieren je
  nach Tempo.

## [v38] – 2026-12-17

### Neu
- **Im Dezember startet die Bescherung:** Beim ersten Öffnen im Dezember
  schaltet die App einmal auf die Weihnachts-Ansicht und merkt sich die
  bisherige Ansicht. Wer im Dezember auf eine andere umstellt, behält sie.
  Im Januar kommt die gemerkte Ansicht von selbst zurück, sofern noch die
  Weihnachts-Ansicht eingestellt ist.

## [v37] – 2026-12-17

### Behoben (nach Prüfrunde 4)
- **Bescherung:** Ein sehr breites Namensschild federt beim Herausspringen
  nicht mehr über den Bildrand hinaus.

## [v36] – 2026-12-17

### Behoben (nach Prüfrunde 3)
- **Bescherung:** Auch wenn die Ansicht erst in den Einstellungen gewählt wird,
  rückt die Seite nach dem Würfeln so, dass die ganze Bühne im Bild ist.
- Sehr lange Namen passen aufs Bühnenschild (Schrift wird kleiner und zur Not
  etwas gestaucht); am Schlitten werden sie nach 18 Zeichen gekürzt.
- Bei reduzierter Bewegung schaut der Schlitten immer in Flugrichtung und
  ragt nicht mehr aus dem Bild.
- Text bei der letzten Person: „Im Schlitten: nichts mehr, das ist das
  letzte Geschenk“.

## [v35] – 2026-12-17

### Geändert (nach Prüfrunde 2)
- **Bescherung – alles Wichtige im Bild:** Nach dem Würfeln springt die Seite
  nicht mehr nach unten zum Weiter-Knopf, sondern legt den Kopf der Ansicht
  an den oberen Rand. Kopf mit Restzeit, Himmel und Schlitten sind so auch
  auf Laptop-Fenstern zu sehen; bei niedrigen Fenstern wird die Ansicht
  etwas schmaler.
- Die Flugroute liegt tiefer, die Rentiere stoßen nicht mehr oben an.
  Geschenk und Namensschild am Schlitten erscheinen erst, wenn der Schlitten
  im Bild ist, und das kleine Schild verschwindet beim Fallen, bevor es das
  große Schild berührt. Der Abwurf-Ring ist im Schlussbild weg.

## [v34] – 2026-12-17

### Geändert (nach Prüfrunde 1)
- **Bescherung – besser lesbar aus der Ferne:** Die Ansicht wird ab 900 px
  Fensterbreite bis 620 px breit, das Namensschild auf der Bühne ist größer,
  der Name im Kopf bricht bei Bedarf in eine zweite Zeile um statt
  abgeschnitten zu werden.
- **Restzeit im Kopf:** Rechts oben steht die verbleibende Redezeit; „1 von 7“
  wandert in die Zeile darüber.
- **Schluss:** Das Banner sitzt im freien Himmel rechts vom Baum, der Flug zum
  Mond dauert länger und der Schlitten bleibt als kleine Silhouette vor dem
  Mond. „Das Geschenk ist ausgepackt“ bei nur einer Person.
- Größerer, geordneter Geschenkehaufen; Route und Namensschild des
  Schlittens bleiben ganz im Bild; kompaktere Liste ab zehn Personen.

## [v33] – 2026-12-17

### Neu
- **Weihnachts-Ansicht „Bescherung“:** Jede Person ist ein Geschenk mit
  eigenem Papier; derselbe Name bekommt jeden Tag dasselbe. Während jemand
  redet, fliegt der Weihnachtsmann mit Schlitten und zwei Rentieren eine
  Route über den Nachthimmel. Die Route füllt sich golden, so wie die
  Redezeit vergeht. Unter dem Schlitten hängt das Geschenk der Person, die
  als Nächstes dran ist, mit Namensschild. Beim Wechsel lässt er es fallen:
  Es landet im Schnee, der Deckel fliegt weg, und das große Namensschild
  springt heraus. Ausgepackte Geschenke wandern unter den Baum.
- Bei Überziehung dreht der Schlitten Schleifen über der Bühne („Zeit um!“),
  die Route wird rot, Rudolphs Nase blinkt.
- Oben „Im Schlitten: …“ mit der nächsten Person, unten die Geschenkliste mit
  allen Namen, Status und Countdown.
- Am Ende fliegt der Schlitten zum Mond, der Stern auf dem Baum leuchtet,
  ein Banner wünscht frohe Weihnachten.
- Eigene Klänge (Schlittenglocken, Landung im Schnee, Auspacken), wie immer
  nur bei eingeschalteten Sounds. Bei reduzierter Bewegung fallen Flug,
  Schneefall und Funkeln weg; Stand und Namen bleiben vollständig sichtbar.

## [v32] – 2026-12-03

### Geändert
- **Pixel-Labyrinth – gleichmäßiges Tempo:** Der Mampfer läuft vom ersten
  Schritt bis zur Treppe immer gleich schnell (Weglänge ÷ Redezeit). Er wartet
  nicht mehr hinter Geistern und holt danach auch nicht mehr auf.
- **Pixel-Labyrinth – Geister machen Platz:** Jeder Geist hat ein festes
  Tempo, etwas schneller als der Mampfer, sodass er nie zu einem vor ihm
  aufschließt. Die Geister biegen mit genügend Vorlauf ab, meiden seinen
  nächsten Wegabschnitt und drehen nur um, wenn sie dadurch wirklich Abstand
  gewinnen – so kommt es nie zur Berührung.
- **Pixel-Labyrinth – vorzeitig weiter:** Wird ein Level vor Ablauf der Zeit
  beendet, frisst der Mampfer den Rest im Schnelldurchlauf weg (die Geister
  sind dabei verwundbar) und springt dann in die nächste Welt.

## [v31] – 2026-12-03

### Geändert
- **Pixel-Labyrinth – Geister ohne Fluchtsprints:** Die Geister laufen in
  ihrem eigenen, gleichmäßigen Tempo und halten keinen großen Abstand mehr.
  Sie dürfen bis auf wenige Pixel herankommen; bevor sie den Mampfer berühren
  würden, drehen sie ab. Läuft ein Geist direkt vor ihm her, wartet der
  Mampfer kurz und holt die Zeit danach wieder auf. Die Geister machen seinen
  nächsten Wegabschnitt nach Möglichkeit frei.
- **Pixel-Labyrinth – Zeit abgelaufen:** Bei Überziehung werden die Geister
  rot, laufen zum Mampfer am Ausgang und erwischen ihn – er zerplatzt („Zeit
  um!“), zurück bleibt ein Fleck. Mit der nächsten Person startet die neue
  Welt wieder mit einem heilen Mampfer.
- **Pixel-Labyrinth – Level-Liste:** Wer schon dran war, wird nur noch
  ausgegraut, nicht mehr durchgestrichen.

## [v30] – 2026-12-03

### Geändert
- **Pixel-Labyrinth – Spielregeln durchgängig schlüssig:**
  - Normale Geister berühren den Mampfer nie. Sie halten sich in den
    Rundgängen des Labyrinths auf (nie in Sackgassen, wo er sie in die Enge
    treiben könnte), bleiben mindestens zwei Felder entfernt und fliehen
    schneller, als er läuft. Auch bei Überziehung rücken sie nur bis auf zwei
    Felder heran.
  - Pro Level liegt genau eine pinke Power-Perle auf seinem Weg, etwa bei 80 %
    der Redezeit. Erst danach sind die Geister blau und verwundbar: Sie
    fliehen, nur der Geist der Person, die als Nächstes dran ist, läuft ihm
    durch die Gänge entgegen und wird gefressen. Andere Geister, die er dabei
    erwischt, kehren später an ihren Platz zurück.
  - Der Wechsel zur nächsten Person startet einfach die nächste Welt
    (Pixel-Überblendung, Mampfer fällt am Start herein). Kein Schnelldurchlauf
    mehr und kein Geist, der quer durch Wände fliegt.
  - Große Kristalle geben nur noch Punkte.
- **Pixel-Labyrinth – Level-Liste:** Nur noch die Person, die gerade dran ist,
  ist hervorgehoben.

## [v29] – 2026-12-03

### Geändert
- **Pixel-Labyrinth – das Team spukt mit:** Alle, die noch warten, laufen als
  Schleimgeister mit eigener Farbe und Namensschild durchs Labyrinth; die
  nächste Person trägt ein gelbes Schild. Sie weichen dem Mampfer aus und
  erwischen ihn nie – auch bei Überziehung kommen sie höchstens bis auf zwei
  Felder heran.
- **Pixel-Labyrinth – Power-Perle beim Wechsel:** Auf der Treppe liegt eine
  pulsierende Power-Perle. Beim Wechsel frisst der Mampfer sie, alle Geister
  werden blau und fliehen, und der Geist der Person, die jetzt dran ist, wird
  zu ihm gesaugt und verschluckt (+200 Punkte, Name als Einblendung). Danach
  geht es die Treppe hinunter.
- Große Kristalle lassen die Geister nur noch kurz erschrecken; gefressen wird
  nur noch beim Wechsel.

## [v28] – 2026-12-03

### Geändert
- **Pixel-Labyrinth – Zauberkristalle wirken:** Frisst der Mampfer einen großen
  Kristall, leuchtet er acht Sekunden lang, die Schleimlinge werden blau,
  langsam und torkeln auf ihn zu (kurz vor Ende blinken sie weiß). Berührt er
  einen, wird er gefressen: +200 Punkte, Pixelspritzer, eigener Ton. Nach ein
  paar Sekunden setzt sich der Schleimling an seinem Startplatz neu zusammen.
- **Pixel-Labyrinth – Level-Liste statt Warteschlange:** Alle Namen bleiben die
  ganze Runde über stehen, die Ansicht ändert ihre Höhe nicht mehr. Geschaffte
  Level sind ausgegraut, durchgestrichen und mit „✓ geschafft“ markiert, das
  laufende trägt „▶ läuft“ (bei Überziehung „⚠ Überzeit“), die übrigen zeigen
  den Countdown bis zu ihrem Einsatz. Die doppelte Uhrzeit-Spalte ist entfallen.

## [v27] – 2026-12-03

### Neu
- **Pixel-Labyrinth-Ansicht:** Zehnte Ansicht in klötzchenhafter Pixel-Optik.
  Jede Person ist ein Level eines Labyrinths, die Level wechseln durch
  verschiedene Welten (Wiese, Höhle, Wüste, Schneefeld, Wald, Glutkammer,
  Kristallgrotte). Ein kleiner Würfel-Mampfer in der Themenfarbe hüpft Feld für
  Feld durch die Gänge und futtert dabei alle Kristalle – sein Weg durch das
  Level ist die Redezeit, am Ende springt er die Treppe hinunter, ein
  Pixel-Wischeffekt blendet ins nächste Level über.
  - **Level-Kette** oben wie eine Weltkarte: erledigte Level mit Haken, das
    aktuelle mit der Figur darauf, am Ende die Schatzkammer.
  - **Warteschlange** unten: alle, die noch warten, mit „in m:ss“ und der
    voraussichtlichen Uhrzeit – so sieht jede Person, wann sie dran ist.
  - **Kristall- und Punktezähler**, große Edelsteine zählen mehr.
  - **Schleimlinge** laufen durchs Labyrinth und halten Abstand; bei
    Überziehung werden sie rot und verfolgen den Mampfer, der Rahmen blinkt
    rot und die Verspätung erscheint im Kopf.
  - Eigene 8-Bit-Klänge, Pixelschnee im Winter, Kürbis-Schleimlinge zu
    Halloween; bei reduzierter Bewegung ohne Hüpfen und Übergänge.
  - Bewusst eigenständig gestaltet: eigene Figuren, eigene Welten, keine
    Namen oder Grafiken bekannter Spiele.

## [v26] – 2026-11-26

### Geändert
- **Saugroboter – Route erst beim Abfahren:** Die gestrichelte Route eines
  Raums erscheint erst, wenn der Roboter dort losfährt; noch nicht gesaugte
  Räume bleiben sauber ohne Linien.

## [v25] – 2026-11-26

### Geändert
- **Saugroboter – Grundriss komplett neu:** Statt eines gleichmäßigen Rasters
  gibt es jetzt Räume in unterschiedlichen Größen (2–3 pro Reihe, mal ein
  breiter Besprechungsraum, mal ein kleines Büro), jeweils mit eigenem Boden
  (Parkett, Teppich, Fliesen) und Möbeln: Schreibtisch mit Stuhl, Besprechungs-
  tisch, Sofa mit Teppich, Kücheninsel, Regale, Pflanzen. Der Grundriss ist für
  dieselbe Mannschaft stabil.
- **Saugroboter – fährt um Hindernisse herum:** Die Möbel sind echte
  Hindernisse. Der Roboter saugt den freien Boden in Bahnen, hält Abstand zu
  den Möbeln und fährt rechtwinklig um sie herum zur nächsten Fläche.
- **Saugroboter – Türen:** Wände mit Türrahmen, Schwenkbogen und Türblatt. Das
  Türblatt öffnet sich, wenn der Roboter hindurchfährt; die nächste Tür steht
  einen Spalt offen und leuchtet orange.
- **Saugroboter – Ladestation:** Sie steht jetzt bündig an der Wand
  gegenüber der Tür, mit Rampe, Kontakten, LED und markierter Andockzone; der
  Roboter fährt gerade darauf zu und lädt am Ende (grüne LED).
- **Saugroboter – gesaugte Fläche:** Neue Kennzahlenleiste mit gesaugten m²
  (zählen live hoch), Fortschrittsbalken und Prozent. Der Boden ist vorher
  matt und staubig mit Flecken; hinter dem Roboter wird er sauber und
  glänzend. Ist ein Raum fertig, blenden Plan und Spur aus, der Boden glänzt
  und Glitzersterne poppen auf. Die Kopfzeile zeigt jetzt den Raum („4 / 8“).

## [v24] – 2026-11-25

### Behoben
- **„Daily beendet“ bricht nicht mehr um:** Die Schlussmeldung in der
  Timer-Pille war in der großen Ziffernschrift zweizeilig und lief aus dem
  Kasten. Sie nutzt jetzt eine kleinere, mitskalierende Schrift ohne
  Zeilenumbruch und bleibt in allen Ansichten und Sprachen einzeilig.

## [v23] – 2026-11-25

### Geändert
- **Saugroboter – realistischerer Roboter:** Draufsicht statt Kugel, mit
  Stoßstange, Lidar-Turm, Tasten und Seitenbürste vorne rechts. Der Roboter
  dreht sich in Fahrtrichtung und schwenkt an den Bahnenden und Türen sanft
  um; die Seitenbürste dreht sich dabei mit.
- **Saugroboter – kein Rauschen mehr:** Beim Teilnehmerwechsel gibt es nur
  noch die beiden Piepstöne, kein Puffgeräusch.
- **Saugroboter – keine Umrandung des nächsten Raums:** Der nächste Raum ist
  weiter am orangen Namensschild, den Türpfeilen und in der Kopfzeile zu
  erkennen.

## [v22] – 2026-11-25

### Hinzugefügt
- **Neue Ansicht „Saugroboter“:** Das Team als Büro-Grundriss – jede Person
  ist ein Raum mit ihrem Namen (alle Namen bleiben sichtbar, lange Namen
  werden gestaucht). Ein Saugroboter saugt pro Sprecher einen Raum in
  S-förmigen Bahnen wie bei Roborock; die Position in den Bahnen ist die
  verbrauchte Redezeit. Die geplante Strecke ist gestrichelt eingezeichnet,
  der gesaugte Bereich färbt sich, der Staub verschwindet hinter dem
  Roboter. Der nächste Raum ist orange markiert, Pfeile an den Türen zeigen
  den Weg; Kopfzeile mit „Saugt gerade“, „Als Nächstes“, Fortschritt in
  Prozent und Verspätungs-Chip. Am Ende fährt der Roboter zur Ladestation.
  Mit eigenem Sound, Überzieh-Symbolen, Anleitung und Einstellungsoption
  (de/en).

## [v21] – 2026-11-13

### Geändert
- **Slotmaschine – alle Namen bleiben drauf:** Gezogene Namen verschwinden
  nicht mehr von den Walzen. Gegen Ende der Runde zeigt der Automat deshalb
  nicht mehr dreimal denselben Namen.
- **Slotmaschine – nur die Gewinnlinie ist lesbar:** Jede Walze bekommt für
  jede Drehung ihre eigene Zufallsfolge. Über und unter der Gewinnlinie
  stehen nur noch Bruchstücke verschiedener Namen; es wird geprüft, dass
  dort nie zufällig ein ganzer Name entsteht. Sehr kleine Teams (bis drei
  Personen) bekommen zusätzlich Symbolfelder (★, 7). Die Walzen starten
  genau mit dem Bild, das gerade zu sehen ist – kein Sprung beim Drehen.
- **Glücksrad – klassisch und größer:** Der Lampenring und der umlaufende
  Lichtstrahl nach dem Gewinn sind entfernt. Das Rad ist deutlich größer
  (bis 420 px). Es steht jetzt in Schrägprojektion auf einem Ständer: Die
  Raddicke ist als Kante nach hinten sichtbar (Chromlippen, lackierter
  Mantel), die Säule hat eine Seitenfläche, der Sockel Deck- und
  Seitenfläche mit Chromkanten und Bodenschatten. Der Zeiger sitzt auf
  einem Chrom-Halter, die Nabe hat ebenfalls Tiefe.

## [v20] – 2026-11-13

### Geändert
- **Slotmaschine – Name als ein Wort:** Statt den Namen in Silben zu
  zerschneiden (BA·STI·AN), liegt über allen drei Walzen ein gemeinsames
  Buchstabenraster mit gleichem Abstand. Jede Walze hat gleich viele Zellen,
  die Walzengrenzen fallen immer zwischen zwei Buchstaben und der Name steht
  zentriert – er liest sich als ein gleichmäßig gesetztes Wort. Die
  Schriftgröße richtet sich nach dem breitesten Buchstaben im Spiel.
- **Glücksrad – aufgewertet auf Automaten-Niveau:** Leuchtring im
  Markenfarbton mit Chromrand und 24 Glühbirnen, die dieselben
  Lichtprogramme wie die Slotmaschine fahren (Rasen beim Drehen,
  Jackpot-Blinken beim Gewinn). Die Scheibe sitzt in einer Chromfassung, die
  Segmente sind plastisch schattiert (hell an der Nabe, dunkler zum Rand),
  Chrom-Pins am Rand, Beschriftung mit leichtem Schatten. Darüber liegt eine
  feststehende Glaskuppel-Spiegelung, beim Gewinn läuft ein Lichtstrahl
  einmal herum und der Stern in der Chrom-Nabe glüht. Der Zeiger ist ein
  3D-Tropfen auf Chromlager, der von den Pins tatsächlich ausgelenkt wird und
  zurückschnappt. Dazu ein Standfuß. Bereits gezogene Segmente werden
  entsättigt statt durchsichtig. Saisonale Farben für Zeiger, Ring und Nabe.

## [v19] – 2026-11-13

### Geändert
- **Slotmaschine – drei Walzen statt einer:** Jeder Name wird in drei Teile
  zerlegt (z. B. BA·STI·AN), jede Walze trägt einen Teil. Die äußeren Walzen
  laufen nach unten, die mittlere nach oben; sie rasten nacheinander von links
  nach rechts ein, jede mit eigenem „Klonk“ und Aufleuchten ihres Teils – erst
  mit der dritten Walze steht der Name. In Ruhe zeigt die Gewinnlinie einen
  bunten Mix aus verschiedenen Namen.
- **Größere Buchstaben:** Die Schriftgröße wird automatisch an den längsten
  Namensteil angepasst (bis 34 px) und bei Größenänderung des Fensters neu
  berechnet – kurze Teams bekommen große Lettern, lange Namen werden nie
  abgeschnitten. Die Walzen sind etwas höher (3 × 64 px).
- **Lichter mit mehr Abwechslung:** Glühbirnen in drei Farben (Gold, Rot,
  Warmweiß, saisonal angepasst) und eine zusätzliche Lichterreihe unter den
  Walzen. Im Leerlauf wechseln alle sechs Sekunden die Programme Lauflicht,
  Welle, Wechselblinken, Auffüllen und Funkeln; beim Drehen rasen die Lichter,
  beim Gewinn blinken sie im Jackpot-Takt.
  Die Bewegungsanimation (Abbremsen mit leichtem Nachfedern) ist unverändert.

## [v18] – 2026-11-12

### Geändert
- **Linienplan – komplett neu als bunter Stadtplan:** Die Linie schlängelt
  sich in Serpentinen (drei Stationen pro Reihe, Kehren an den Rändern) durch
  eine kleine Stadt mit Straßenraster, Häuserblöcken, Fluss mit glitzernder
  Strömung und Parks. Zwei weitere Linien (Orange, Magenta) kreuzen das Netz,
  auf ihnen fahren eigene kleine Züge.
- **Der Zug:** zwei Wagen mit Scheinwerfern, die einzeln der Strecke folgen
  und sich in die Kurven legen; er gleitet flüssig statt in Sekunden-
  sprüngen. Die gefahrene Strecke leuchtet in der Linienfarbe mit
  durchlaufenden Lichtpunkten, die Strecke voraus ist blass.
- **Stationen:** Die aktuelle Person bekommt ein Namensschild und poppt beim
  Wechsel auf, die nächste Station pulsiert orange, erledigte sind gefüllt.
- **Stationsschild oben:** in der Linienfarbe mit Glanz-Effekt, „Nächster
  Halt“ mit hereinspringendem Namen, Uhr und blinkende rote Verspätung bei
  Überziehung – dann glüht auch der Zug rot.
  Ablauf (Redezeit = Fahrt zur nächsten Station) unverändert.

## [v17] – 2026-11-12

### Geändert
- **Linienplan – neu als Fahrgastanzeige:** Die Ansicht sieht jetzt aus wie
  der Bildschirm in einer modernen U-Bahn: dunkles Display im Rahmen mit
  Glasspiegelung. Kopfzeile mit Liniensymbol, **„Nächster Halt“** (wer als
  Nächstes dran ist, der Name gleitet beim Wechsel herein), Uhrzeit mit
  blinkendem Doppelpunkt und bei Überziehung einer roten **Verspätung**
  („+0:12“). Am Ende steht dort „Endstation“.
- **Strecke:** Gefahrener Abschnitt grau, die Strecke voraus in der
  Linienfarbe mit durchlaufendem Lichtimpuls; Zug in Draufsicht mit
  Lichtschweif; aktuelle Station leuchtet mit Lichtband, die nächste pulsiert.
  Ablauf und Zugbewegung (Redezeit = Fahrt zur nächsten Station) unverändert.

## [v16] – 2026-11-12

### Geändert
- **Roadtrip-Ansicht – Auto nach Vorlage:** Seitenprofil nach dem echten ID.3
  neu gezeichnet: flache, weit nach vorn gezogene Frontscheibe, sehr kurze
  Haube, Dach mit Spoiler, schräge Heckklappe, Fensterband mit Knick am
  hinteren Seitenfenster, ums Eck laufendes Rücklicht, langer Radstand und
  große Räder mit Fünf-V-Speichen-Alus. Hellgrau, ohne Herstellerlogo.
- **Räder rollen realistisch:** Der Drehwinkel folgt der tatsächlich
  gefahrenen Strecke (Weg / Radradius) und läuft über alle Sprecher weiter
  vorwärts; nur beim Boost wirbeln sie kurz. Die Fahrtwind-Linien erscheinen
  nur noch beim Boost.

## [v15] – 2026-11-12

### Geändert
- **Roadtrip-Ansicht – feste Landschaft:** Hügel und Mittellinie laufen nicht
  mehr mit. Das Auto fährt über die stehende Straße auf Zielflagge und
  Ladesäule zu, so passt die Bewegung zur Szene. Nur die Wolken ziehen.
- **Roadtrip-Ansicht – neues Auto:** Grauer Kompakt-Stromer im Stil eines
  ID.3 – kurze Front, lang geneigte Frontscheibe, schwarzes Dach mit
  Glasband, silberne C-Säule mit Wabenmuster, schwarze Beplankung, LED-Licht.
  Felgen als Fünf-Doppelspeichen-Alus mit Felgenhorn, Bremsscheibe und
  Nabendeckel. Ohne Herstellerlogo.

## [v14] – 2026-11-12

### Geändert
- **Roadtrip-Ansicht – neue Szene:** Himmel mit Sonne und ziehenden Wolken,
  zwei Hügel-Ebenen, die beim Fahren mit Parallaxe vorbeiziehen, Straße mit
  Randlinien, Grünstreifen und laufender Mittellinie sowie eine Ladesäule
  neben der Zielflagge.
- **Roadtrip-Ansicht – neues Auto:** Lack im Grundton mit Verlauf, getönte
  Scheiben mit Spiegelung, LED-Scheinwerfer, Rücklicht, Alufelgen,
  Bodenschatten und leichtes Federn beim Fahren; beim Wechsel Fahrtwind-Linien
  und ein dynamischerer Boost.
- **Roadtrip-Ansicht – Akku:** Dunkles Gehäuse mit zehn Segmenten, glänzender
  Ladebalken mit Energie-Schimmer; die Farbstufen (grün/gelb/rot) und
  Schwellen bleiben gleich.
- **Saison:** Halloween als Nachtfahrt unter der Mondsichel mit Scheinwerfer-
  kegel, Winter mit verschneiten Hügeln.
- Die Warnsymbole (Akku, Schildkröte) sind unverändert.

## [v13] – 2026-11-12

### Geändert
- **Slotmaschine:** Das Marquee zeigt nur noch Lichter – zwei Reihen, die
  gegenläufig laufen; das „777“-Schild entfällt.
- **Slotmaschine – Hebel:** Ein Klick auf den Hebel dreht die Walze, genau wie
  der Drehen-Button (nur wenn dieser aktiv ist, also nicht während einer
  Drehung oder nach Rundenende).
- **Winter-Saison:** Die Schneehaube auf dem Automaten ist jetzt wellig mit
  kleinen Tropfen statt eines glatten Balkens.

## [v12] – 2026-11-12

### Geändert
- **Slotmaschine – neues Gehäuse:** Die Ansicht ist jetzt als echter
  Spielautomat gebaut: verchromtes Gehäuse im Grundton, Marquee mit
  Lauflichtern und „777“, gewölbte Walze hinter Glas mit Payline-Pfeilen,
  seitlicher Hebel, der sich zum Betrachter hin nach unten zieht und
  zurückfedert, sowie eine Münzschale. Effekte: rasende Lichter und
  Bewegungsunschärfe beim Drehen, beim Einrasten blinkende Lichter, leuchtende
  Payline, Glanz über das Glas und Münzen in der Schale. Die Walze ruht mit
  einem Namen auf der Payline statt am oberen Rand.
  Ablauf, Ziehung, Timer, Sounds und angezeigte Inhalte sind unverändert; bei
  „reduzierte Bewegung“ entfallen Lauflicht, Unschärfe und Münzen.

## [v11] – 2026-09-08

### Hinzugefügt
- **Abfahrtstafel – Verspätung:** Zieht die aktuelle Person über ihre Redezeit,
  färbt sich ihre komplette Zeile von Gelb auf **Rot** und die Statusspalte
  wechselt von „jetzt“ auf **„verspätet“**. Die Statusspalte reserviert dafür
  von Anfang an die nötige Breite, damit das Brett beim Umschlagen nicht neu
  umbricht; die Tafel selbst darf dafür etwas breiter werden.
- **Ansichts-spezifische Overtime-Icons:** Die beiden Symbole neben der Uhr, die
  eine Überziehung anzeigen, passen sich jetzt der jeweiligen Ansicht an
  (Abfahrtstafel: abgefahrener Zug 🚆💨, Slotmaschine 🎰💸, Glücksrad 🎡😵,
  Kartenspiel 🃏✋, Linienplan 🚇💨, Fokus ⌛⏳). Die klassische Ansicht behält
  den explodierenden Kopf und den Wecker 🤯⏰; die Roadtrip-Ansicht signalisiert
  die Überziehung weiterhin über ihre Schildkröte.
- **Projekt-Dokumentation:** Neue Datei [`PROJECT.md`](PROJECT.md) beschreibt
  Idee, Architektur und Dateistruktur des Projekts, damit sich Menschen (und
  andere KI-Werkzeuge) schnell einlesen und die App weiterentwickeln können.
- **Changelog:** Diese Datei. Ab jetzt wird jede Auslieferung hier dokumentiert.

## [v10] – 2026-08-21

### Hinzugefügt
- **Drei neue Ansichten:** Abfahrtstafel (Fallblatt-Tafel), Linienplan und die
  ruhige Fokus-Ansicht mit Sanduhr.
- **Sounds für alle Ansichten** (optional, ab Werk aus): jede Ansicht mit ihrem
  eigenen, im Browser erzeugten Klang, plus Warnton und Schluss-Fanfare.
- **Einstellung „Erstes Mitglied der Liste kommt zum Schluss“** und ein
  breiteres Einstellungs-Overlay.

### Geändert
- Diverse Designanpassungen und Feinschliff über alle Ansichten hinweg.

## Frühere Versionen

Vor Einführung dieses Changelogs; rekonstruiert aus der Git-Historie.

- **2026-07-07 – PWA-Unterstützung:** Progressive Web App mit Offline-Caching,
  „App installieren“-Button und „Neu laden“-Banner (Einführung von `sw.js` und
  der `CACHE_VERSION`-Versionierung).
- **2026-06-16 – Kartenspiel & Saison-Events:** Verbessertes Karten-Layout,
  saisonale Themes (u. a. Karneval, Ostern).
- **2026-06-15 – Kartenspiel-Ansicht** als 5. Visualisierung, inkl.
  „Aussetzen“-Automatik und „Nochmal spielen“.
- **2026-06-15 – Glücksrad-Ansicht** als 4. Visualisierung, mit Hervorhebung des
  aktuellen Ziehens und Timer pro Person.
- **2026-06-11 – Roadtrip-Ansicht (E-Auto)** mit Batterieanzeige, Warn­symbolen,
  saisonalen Events und Entwickler-Optionen.
- **2026-06-10 – Slotmaschinen-Ansicht** und zweisprachige Oberfläche
  (Deutsch/Englisch, i18n-System).
- **2026-05-27 – Erste Veröffentlichung:** klassische Ansicht mit Zufalls­reihen­folge,
  Anwesenheits-Checkliste und Smart Timer; GPL-v3-Lizenz.
