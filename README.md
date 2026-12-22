# ⏱️ Daily Taktgeber 🎲

Ein leichtgewichtiges, webbasiertes Tool für agile Teams, um Daily Stand-up Meetings fair, strukturiert und in der vorgegebenen Zeit durchzuführen. Der Taktgeber mischt die Reihenfolge der Teilnehmer zufällig und teilt die zur Verfügung stehende Gesamtzeit automatisch gerecht auf.

Da das Tool ohne Backend auskommt und Daten nur lokal speichert, ist es besonders schnell und datenschutzfreundlich.

## ✨ Features

- **Zufallsgenerator:** Bestimmt jeden Tag eine neue, faire Reihenfolge der Teammitglieder.
- **Abwesenheits-Checkliste:** Mit einem Klick können fehlende Teilnehmer (Urlaub/Krankheit) für das aktuelle Daily abgewählt werden.
- **Smart Timer:** Berechnet die Zeit pro Person automatisch (z.B. 15 Minuten Gesamtzeit / 5 aktive Personen = 3 Minuten pro Person).
- **Elf Anzeigemodi:** Klassische Liste, animierte Slotmaschine, Roadtrip-Ansicht mit E-Auto, das bunte Glücksrad, das Kartenspiel, die Abfahrtstafel, der Linienplan, der Saugroboter, das Pixel-Labyrinth, die Weihnachts-Bescherung oder die ruhige Fokus-Ansicht (siehe unten).
- **Visuelles Feedback:** Der Timer ändert seine Farbe bei nahendem Zeitende (Gelb &rarr; Orange &rarr; Rot) und zeigt bei Überziehung einen Overtime-Indikator an – mit für jede Ansicht passenden Symbolen neben der Uhr (z. B. abgefahrener Zug bei der Abfahrtstafel).
- **Freie Farbwahl:** Die gesamte Oberfläche wird aus **einem** Grundton berechnet. Neben dem klassischen Blau stehen vier Voreinstellungen (Waldgrün, Terrakotta, Pflaume, Petrol) und ein Farbwähler für jede beliebige Farbe bereit — Flächen, Verläufe, Ränder und Schatten passen sich automatisch an.
- **Barrierefrei bedienbar:** Bildschirmleser bekommen jeden Sprecherwechsel angesagt, die Dialoge lassen sich mit Tabulator und **Esc** bedienen, und wer im Betriebssystem reduzierte Bewegung eingestellt hat, sieht die Ergebnisse ohne Dreh- und Flug-Animationen.
- **Zweisprachig:** Die komplette Oberfläche ist auf Deutsch und Englisch verfügbar — umschaltbar in den Einstellungen, live und ohne Neuladen.
- **Saisonale Events:** Rund ums Jahr bekommen alle Ansichten automatisch ein passendes Thema – im Februar (Karneval 🎉), im April (Ostern 🥚), im Oktober (Halloween 🎃) und im Dezember (Winter ❄️).
- **Touch-tauglich:** Ein „Nächster Teilnehmer“-Button ersetzt die Leertaste auf Geräten ohne Tastatur.
- **Sounds (optional):** Jede Ansicht hat ihren eigenen Klang – das Ratschen des Glücksrads, der Hebel und die Walze der Slotmaschine, die Karte, die auf den Filz gelegt wird, das Klappern der Abfahrtstafel, der Bahnhofsgong des Linienplans, Motor, Reifen und Ladestecker des E-Autos und das leise Rieseln der Sanduhr. Dazu ein Warnton, wenn die letzten zehn Sekunden anbrechen, und eine Fanfare zum Schluss (im Roadtrip übernimmt beides das Auto selbst). **Standardmäßig aus** und in den Einstellungen einschaltbar. Alle Klänge werden im Browser erzeugt (Web Audio) – es werden keine Audiodateien geladen, die App bleibt eine einzelne Datei und offlinefähig.
- **Konfetti:** Wenn alle durch sind, wird das Daily mit grünem Haken und Konfettiregen beendet. 🎉
- **Installierbar & Offline (PWA):** Der Taktgeber ist eine Progressive Web App. Über den **„App installieren"**-Button in den Einstellungen (erscheint, sobald der Browser die Installation anbietet) landet das Tool als eigene App auf dem Homescreen und läuft danach auch ohne Internet. Neue Versionen werden im Hintergrund gefunden und über ein dezentes **„Neu laden"**-Banner angeboten – ohne das laufende Daily zu unterbrechen.
- **Privacy by Design:** Es gibt kein Backend. Die Team-Stammdaten und Einstellungen werden ausschließlich lokal in deinem Browser (`Local Storage`) gespeichert.
- **Tastatursteuerung:** Bequeme Navigation durch das Meeting ganz ohne Maus.

## 🖥️ Anzeigemodi

In den Einstellungen wählst du zwischen elf Darstellungen:

**Startseite:** Ein Zifferblatt teilt das Daily auf alle Anwesenden auf. Wer an- oder abgewählt wird (in der Liste oder direkt auf dem Ring), bekommt bzw. verliert seinen Abschnitt, und die Redezeit pro Person in der Mitte rechnet sofort mit.

Während einer Runde stehen Titel und Knöpfe in einer schmalen Zeile, und jede Ansicht passt sich der Fensterhöhe an, sodass auf Laptop und Monitor in üblichen Teamgrößen nicht gescrollt werden muss.

- **Klassische Ansicht:** Die gewürfelte Reihenfolge als Liste; wer dran ist, wird hervorgehoben, wer schon dran war, ist blasser und abgehakt.
- **Slotmaschinen-Ansicht:** Drei gegenläufige Walzen setzen den Namen des nächsten Sprechers wie bei einem echten Spielautomaten aus drei Teilen zusammen und rasten nacheinander ein – mit Hebel, wechselnden Lichtprogrammen, Münzausschüttung und Gewinner-Historie.
- **Roadtrip-Ansicht (E-Auto):** Pro Sprecher fährt ein graues Elektroauto gleichmäßig durch eine vorbeiziehende Landschaft. Die Batterieanzeige (SoC) zeigt die verbleibende Redezeit; bei knapper Zeit erscheinen nacheinander Warnsymbole (Batterie gelb &rarr; Schildkröte gelb &rarr; Schildkröte rot). In den letzten Sekunden kommt die Ladesäule in Sicht, das Auto bremst ab und steht genau bei null darunter; danach zählt die Uhr rot weiter. Die Reihenfolge mit den nächsten Teilnehmern wird darunter angezeigt.
- **Glücksrad-Ansicht:** Ein buntes Rad mit allen Namen dreht sich und lost per Klick auf „Drehen" (oder Leertaste) nacheinander den nächsten Sprecher aus. Bereits gezogene Namen werden abgedunkelt, der Timer pro Person läuft wie gewohnt, und eine Gewinner-Historie zeigt die bisherige Reihenfolge.
- **Kartenspiel-Ansicht:** Eine Hand legt für jeden Sprecher eine Karte auf den Filztisch (per Klick auf „Nächste Karte“ oder Leertaste); der Timer pro Person läuft wie in der klassischen Ansicht. Das Deck ist ein eigener Entwurf: vier Farben rund um die Zeit (Sonne, Mond, Stern, Sanduhr), zweifarbiger Druck auf Elfenbein und für jeden Namen ein eigenes, aus den Buchstaben berechnetes Linienmuster wie auf Banknoten. In der Ecke steht der Platz in der Reihenfolge. Lange Namen werden automatisch verkleinert. Unter dem Tisch steht „3 von 7“ und wer schon dran war. Dazwischen tauchen dunkle Sonderkarten mit Golddruck auf – „Aussetzen“ schiebt die betroffene Person ans Ende der Runde, „Plus zwei“, „Plus vier“ und „Kehrtwende“ sind reine Show.
- **Abfahrtstafel-Ansicht:** Eine Fallblatt-Anzeige wie am Bahnhof. Alles auf dem Brett ist eine Klappe – die Position, der Name, die Statusspalte und die Spaltenüberschriften. Pro Klick auf „Anzeige stellen" (oder Leertaste) klappert eine Zeile durch zufällige Zeichen und rastet auf dem nächsten Sprecher ein. Anders als bei der Slotmaschine bleibt die komplette Reihenfolge sichtbar: erledigte Zeilen sind abgedunkelt, die übrigen warten als leere Klappen. Die Klappen füllen die Zeile über die ganze Breite, nicht nur bis zum Namensende, und die Tafel hat von Anfang an ihre volle Höhe – sie wächst beim Aufdecken nicht nach. Gelb bedeutet: diese Person ist jetzt dran – während des Klapperns bleibt die Zeile grau, das Einrasten *ist* der Farbwechsel. Zieht die Person über ihre Redezeit, schlägt die ganze Zeile von Gelb auf **Rot** um und die Statusspalte wechselt von „jetzt“ auf **„verspätet“**.
- **Linienplan-Ansicht:** Die gewürfelte Reihenfolge als Strecke. Jede Person ist eine Haltestelle, am Ende liegt die Endstation. Das Schild zeigt groß, wer gerade spricht, und darunter den nächsten Halt. Der Zug fährt während der Redezeit von der aktuellen zur nächsten Haltestelle – die Position auf der Strecke zeigt damit gleichzeitig die Restzeit der Person und den Fortschritt des gesamten Dailys.
- **Saugroboter-Ansicht:** Das Team als Büro-Grundriss mit Räumen in unterschiedlichen Größen, Böden und Möbeln; jede Person ist ein Raum mit Namen. Der Roboter saugt den Raum während der Redezeit in Bahnen ab, fährt um die Möbel herum und dann durch die (sich öffnende) Tür in den nächsten Raum. Eine Leiste zeigt die gesaugten Quadratmeter live, am Ende fährt er zur Ladestation an der Wand.
- **Pixel-Labyrinth-Ansicht:** Eine klötzchenhafte Pixelwelt: Jede Person ist ein Level eines Labyrinths, die Level wechseln durch Wiese, Höhle, Wüste, Schneefeld, Wald, Glutkammer und Kristallgrotte. Ein Würfel-Mampfer in der Themenfarbe hüpft während der Redezeit durch die Gänge und futtert alle Kristalle; am Ende springt er die Treppe hinunter ins nächste Level. Alle, die noch warten, laufen als bunte Schleimgeister mit Namensschild durchs Labyrinth (die nächste Person mit gelbem Schild) und kommen ihm nahe, drehen aber ab, bevor sie ihn berühren. Gegen Ende des Levels frisst er eine Power-Perle: Die Geister werden verwundbar, und der Geist der Person, die als Nächstes dran ist, läuft ihm in die Arme. Beim Wechsel beginnt die nächste Welt. Ist die Zeit abgelaufen, holen die roten Geister ihn am Ausgang ein und er zerplatzt. Eine Level-Kette zeigt den Stand der Runde, eine feste Level-Liste (rechts, auf dem Handy unten) alle Namen: geschaffte Level ausgegraut mit „✓ geschafft“, das laufende markiert, die übrigen mit Countdown bis zu ihrem Einsatz. Bei Überziehung werden die Schleimlinge rot und nehmen die Verfolgung auf. Eigenständig gestaltet, angelehnt an das Genre der Labyrinth-Spiele, ohne Figuren oder Namen bekannter Spiele.
- **Weihnachts-Ansicht (Bescherung):** Jede Person ist ein Geschenk mit eigenem Geschenkpapier (derselbe Name bekommt jeden Tag dasselbe Papier). Während jemand redet, fliegt der Weihnachtsmann mit Schlitten und Rentieren eine Route über den Nachthimmel; die Route füllt sich golden, so wie die Redezeit vergeht. Unter dem Schlitten baumelt schon das Geschenk der Person, die als Nächstes dran ist, mit Namensschild. Beim Wechsel lässt er es über der Bühne fallen: Es landet im Schnee, der Deckel fliegt weg und ein großes Namensschild springt heraus. Ausgepackte Geschenke wandern unter den Weihnachtsbaum. Ist die Zeit um, bleibt der Schlitten ruhig schwebend über der Bühne stehen, die Route wird rot und die große Uhr im Kopf zählt rot weiter. Die ganze Ansicht passt auf Laptop und Monitor ohne Scrollen auf den Bildschirm: links das Bild, rechts die Geschenkliste mit allen Namen und dem Countdown bis zum eigenen Einsatz. Am Ende fliegt der Schlitten zum Mond und der Stern auf dem Baum leuchtet.
- *Im Dezember* startet die App einmal von selbst in der Weihnachts-Ansicht; wer umstellt, behält seine Wahl, und im Januar kommt die vorherige Ansicht zurück.
- **Fokus-Ansicht:** Bewusst ruhig: der Name des Sprechers groß und daneben eine Sanduhr aus Glas, Messing und Nussholz, deren Sand in Echtzeit rieselt. Wer als Nächstes dran ist, steht dezent graviert auf dem Messingschild am Sockel; kurz vor dem Wechsel läuft ein Lichtschein darüber. Bei Überziehung wird der Hintergrund rot. Am Ende steht „Alle waren dran“ neben der abgelaufenen Uhr.

## 🚀 Live Demo / Nutzung

Da das Projekt aus einer einzigen HTML-Datei besteht, kann es direkt im Browser ausgeführt werden.

👉 [Hier geht es zur Live-Version](https://etechnik3r.github.io/daily-shuffler/daily_timer.html)

## ⚙️ Einstellungen (Konfiguration)

Klicke im Tool auf **Einstellungen**, um deine Stammdaten anzupassen:

- **Sprache:** Deutsch oder Englisch.
- **Daily-Dauer:** Gib die Gesamtzeit deines Meetings in Minuten an (Standard: 15).
- **Team-Mitglieder:** Trage die Namen deines Teams ein, getrennt durch Kommas, Semikolons oder Zeilenumbrüche. Leerzeichen trennen *nicht*, mehrteilige Namen wie „Anna Maria“ bleiben also eine Person. Das Eingabefeld zeigt ein ganzes Team ohne Scrollen und lässt sich bei Bedarf nach unten aufziehen.
- **Erstes Mitglied der Liste kommt zum Schluss:** Ist diese Option aktiv, wird der zuerst eingetragene Name erst in den letzten 20 % der Reihenfolge gezogen – praktisch für alle, die das Daily abschließen (Moderation, Scrum Master). Die Regel gilt in allen Ansichten; bei kleinen Teams ist es schlicht der letzte Platz. Fehlt die Person heute, läuft die Runde ganz normal.
- **Farbthema:** Klassisch (Blau), Waldgrün, Terrakotta, Pflaume, Petrol — oder eine eigene Farbe über den Farbwähler. Aus der Wahl werden Farbton und Sättigung übernommen; die Helligkeitsabstufungen für Flächen, Text, Ränder und Schatten erzeugt die App selbst, sodass jede Farbe lesbar bleibt. Bewusst *nicht* eingefärbt werden die Glücksrad-Segmente, die Spielkarten, die saisonalen Verzierungen und die Warnsymbole des E-Autos — die sind absichtlich bunt bzw. tragen eine feste Bedeutung (Rot = Zeit vorbei).
- **Anzeigemodus:** Klassisch, Slotmaschine, Roadtrip (E-Auto), Glücksrad, Kartenspiel, Abfahrtstafel, Linienplan, Saugroboter, Pixel-Labyrinth, Weihnachten (Bescherung) oder Fokus.
- **Sounds:** Schaltet die Geräusche zu den Animationen an. Ab Werk **aus** – auf einem geteilten Bildschirm soll nichts unerwartet losklingeln. Die Einstellung greift sofort (ein kurzer Bestätigungston bestätigt das Einschalten) und wird lokal gespeichert.
- **Entwickler-Optionen** (ausklappbar): Saison-Override zum Testen der Karneval-, Oster-, Halloween- und Winter-Themes unabhängig vom Systemdatum sowie ein Schnelltest-Button, der den laufenden Timer auf 3 Sekunden setzt.

Diese Daten bleiben für deinen nächsten Besuch im Browser gespeichert.

## ⌨️ Tastenkürzel

Sobald das Daily gestartet wurde (Klick auf *„Würfeln“*), kannst du das Tool bequem mit der Tastatur bedienen:

- <kbd>Leertaste</kbd> (`Space`): Springt zum nächsten Teammitglied und setzt den Timer zurück.
- <kbd>Shift</kbd> + <kbd>Leertaste</kbd> (oder <kbd>Strg</kbd> + <kbd>Leertaste</kbd>): Springt zum vorherigen Teammitglied (Rückgängig-Funktion).
- <kbd>Esc</kbd>: Schließt Einstellungen und Anleitung.

Liegt der Fokus auf einer Schaltfläche, löst die Leertaste diese Schaltfläche aus — die Kürzel greifen also nur, wenn nichts anderes im Weg steht.

## 🛠️ Für Entwickler

- **[PROJECT.md](PROJECT.md):** Idee, Architektur und Dateistruktur des Projekts – der schnelle Einstieg, um den Taktgeber weiterzuentwickeln.
- **[THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md):** Lizenzhinweis zum Handmodell der Kartenspiel-Ansicht.
- **[CHANGELOG.md](CHANGELOG.md):** Versionshistorie. Die Version entspricht der `CACHE_VERSION` im Service Worker `sw.js`.
