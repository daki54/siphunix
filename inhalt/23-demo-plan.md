---
titel: Der 14-Tage-Plan zur Demo
kurz: Jeder Tag mit Ziel, Aufgaben, Ergebnis und Prüfung. Was in die Demo kommt, was nicht, und wie sie verkauft wird.
gruppe: Produktion
---

# Der 14-Tage-Plan zur Demo

## Ziel der Demo

**Eine spielbare, verkaufbare Demo**, die zeigt, warum Siphunix besonders ist: **die Glutesse** – Materialien sammeln, nach Hause bringen und auf das große Glück hoffen –, in einem schönen Dorf, mit einer kleinen Geschichte, einem Bergwerk und einem Boss. Spielzeit: **60–90 Minuten Hauptgeschichte**, danach freies Spielen. Mehrspieler als **Prototyp**.

## Was in der Demo ist

| Bereich | Inhalt |
|---|---|
| Welt | Esseldorf mit Werkstatt, Gasthaus, Markt, Brunnen, Mühle, Köhlerei, Raseneisenfeld; Waldrand des Dämmerforsts; Tiefe Zeche (Stollenmund + 2 Ebenen) |
| Glutesse | Magischer Schmiedeofen mit Glückstabelle (Stufe 1–3), Einschmelzen, Reparatur, Rennofen für Barren, 4 Metalle, 10 Gegenstände im Vorrat, Werkbuch-Sammlung |
| Geschichte | Prolog „Die kalte Esse“ (18 Schritte), 7 Nebenaufträge, Auftragsbrett mit 10 täglichen Aufträgen |
| Figuren | 10 benannte NPCs, einige Dorfbewohner ohne Namen |
| Kampf | Kurzschwert, Langschwert, Streithammer; Gambeson, Leder, Kettenhemd; 3 Gegnerarten + Rostmutter |
| Welt-Systeme | Tag/Nacht, Wetter mit Regen und Nässe, Pfützen |
| Völker | 2 spielbar |
| Oberfläche | HUD, Rucksack, Charakter, Werkbuch, Tagebuch, Karte, Einstellungen |
| Sprache | Deutsch (Englisch, wenn Zeit bleibt) |
| Mehrspieler | Prototyp: 2–4 Spieler, Gastgeber, Bewegung, Aussehen, Chat, Werkstatt sehen |

## Was nicht in der Demo ist

Hauptstadt (nur Ausblick), andere Regionen, Spielermarkt, Gilden für Spieler, PvP, Glutsprache, Pferde und Karren, echter Server.

## Regeln für die 14 Tage

1. **Jeden Tag ein sichtbares Ergebnis** (Bild, Video oder spielbarer Stand).
2. **Die Enthüllung zuerst.** Der Moment, in dem die Glutesse aufgeht, muss perfekt sein (Licht, Klang, Funken). Daran wird nie gekürzt.
3. **Messen, nicht schätzen:** Am Ende jedes Tages FPS auf Mittel auf dem Entwickler-Laptop.
4. **Gebaut ist nicht geprüft.** Jeder Tag hat eine Prüfung.
5. **Jeden Abend:** Tagebuch auf der Website und im Vault, mit ehrlichem Stand.
6. **Keine Ausgaben** ohne Zustimmung.

## Voraussetzungen (Tag 0, vom Entwickler)

- [ ] Unreal Engine 5 installiert (Epic Games Launcher, kostenlos).
- [ ] Ordner für das Projekt freigegeben (Vorschlag: `Documents\siphunix-unreal`).
- [ ] GitHub-App für das Repository `siphunix` installiert.
- [ ] Antworten auf die wichtigsten offenen Fragen (siehe Kapitel „Offene Fragen“).

## Woche 1: Fundament und Glutesse

### Tag 1 – Projekt und Messung
- **Aufgaben:** Unreal-Projekt anlegen (C++), Ordnerstruktur, Git mit LFS, Grafikstufen-Voreinstellungen, Messwerkzeug (F11) und Rundgang (Umschalt+F11), leere Testkarte mit Licht.
- **Ergebnis:** Projekt startet, Messwerte werden geschrieben.
- **Prüfung:** FPS auf Mittel in leerer Karte ≥ 120 (Puffer für später).

### Tag 2 – Die Werkstatt und die Glutesse (Modell)
- **Aufgaben:** Werkstatt-Raum, Glutesse als Modell (schwarzer Stein, Kupferrunen, Tür wie ein Mund), Feuer (Niagara) und Licht, Amboss davor. Kamera in dritter Person mit Nahansicht am Ofen.
- **Ergebnis:** Man steht in der Werkstatt, die Glutesse glüht.
- **Prüfung:** Innenlicht ohne Himmelslicht; der Ofen ist der Blickfang des Raums.

### Tag 3 – Gegenstände, Rucksack, Glückstabelle
- **Aufgaben:** Gegenstands-System in C++ (Art, Material, Qualität, Werte, Haltbarkeit, eindeutige Nummer), Rucksack nach Gewicht, Datentabellen für Metalle, Vorrat je Metall, Glückstabelle mit Zufallsgenerator.
- **Ergebnis:** Ein Brand erzeugt im Test korrekte Gegenstände.
- **Prüfung:** Automatischer Test mit 100 000 Bränden: Die Verteilung trifft die Tabelle (±0,3 %).

### Tag 4 – Die Enthüllung
- **Aufgaben:** Fächer-Oberfläche (Metall, Brennstoff, Zusatz), Ablauf Tür zu → Runen → Lichtwechsel durch die Ritzen → Tür springt auf → Gegenstand schwebt im Licht. Lichtfarbe je Qualität, Funken, Klang, Kamerafahrt, bei Legendär Beben und Glocke.
- **Ergebnis:** Ein kompletter Brand mit Enthüllung.
- **Prüfung:** Der Entwickler macht zehn Brände und sagt, ob die Spannung trägt. **Das ist der wichtigste Test der ganzen Demo.**

### Tag 5 – Einschmelzen, Reparatur, Ausbau, Werkbuch
- **Aufgaben:** Einschmelzen (30 % Metall zurück), Reparatur (gelingt immer), Ausbaustufen 1–3 mit Serienbrand, Werkbuch mit Sammlung und sichtbarer Glückstabelle, Zusätze mit Eigenschaften.
- **Ergebnis:** Die ganze Glutesse funktioniert.
- **Prüfung:** Jede Funktion einmal benutzt, Speichern und Laden mitten im Serienbrand.

### Tag 6 – Sammeln: Rennofen, Köhlerei, Bergbau-Grundlage
- **Aufgaben:** Raseneisen stechen, Rennofen (Erz + Kohle → Barren), Meiler (Holz → Kohle), Bronze aus Kupfer und Zinn, Modelle für alle 10 Gegenstände des Vorrats.
- **Ergebnis:** Der ganze Kreislauf Sammeln → Barren → Glutesse läuft.
- **Prüfung:** Ein frischer Spielstand kommt ohne Hilfe zum ersten Brand mit Eisenbarren.

### Tag 7 – Dorf (Rohbau) und erste Prüfung durch den Entwickler
- **Aufgaben:** Gelände des Esseltals, Wege, Bach, Brücke, Platzhalter-Gebäude (Gasthaus, Markt, Brunnen, Mühle, Köhlerei), Werkstatt im Dorf platziert. Tag/Nacht mit Lichtkurven aus dem Kapitel Kunst.
- **Ergebnis:** Man kann vom Dorf in die Werkstatt laufen und die Glutesse benutzen.
- **Prüfung Woche 1:** Der Entwickler spielt 20–30 Minuten. **Macht die Glutesse Lust auf mehr? Läuft Mittel mit 60 FPS?** Änderungswünsche werden in Woche 2 eingeplant.

## Woche 2: Welt, Geschichte, Kampf, Mehrspieler

### Tag 8 – Dorf schön machen
- **Aufgaben:** Gebäude mit echten Modellen (frei lizenziert oder eigene aus Blender), Fachwerk-Materialien, Requisiten (Fässer, Kisten, Karren), Vegetation mit PCG, Licht für Morgen, Mittag, Abend, Nacht.
- **Ergebnis:** Esseldorf sieht aus wie ein Ort, an dem Menschen leben.
- **Prüfung:** Vergleichsbilder zu 4 Uhrzeiten von 5 festen Punkten.

### Tag 9 – Figuren und Gespräche
- **Aufgaben:** 10 NPCs (Modelle, Kleidung, Animation, Tagesabläufe), Dialogsystem mit Antworten, Händler Gerd (kaufen, verkaufen), Auftragsbrett mit täglichen Aufträgen, Tagebuch.
- **Ergebnis:** Man kann mit allen sprechen, kaufen, verkaufen, Aufträge annehmen und abgeben.
- **Prüfung:** Jeder Dialog einmal durchgespielt, kein toter Knopf.

### Tag 10 – Geschichte und Nebenaufträge
- **Aufgaben:** Prolog „Die kalte Esse“ Schritte 1–11 und 14, 17, 18; 7 Nebenaufträge; Speichern und Laden.
- **Ergebnis:** Die Geschichte ist bis zur Zeche spielbar.
- **Prüfung:** Durchspielen bis Schritt 11 ohne Hilfe, Speichern und Laden an drei Stellen.

### Tag 11 – Die Zeche und der Kampf
- **Aufgaben:** Stollenmund, Kupfersohle, Wasserkammern; Bergbau (Erzadern, Spitzhacke); Kampfsystem (Angriffe, Blocken, Ausweichen, Fähigkeiten); Rostratte, Rostkriecher, Grauwolf, Holzdieb.
- **Ergebnis:** Man kann in der Zeche Erz abbauen und kämpfen.
- **Prüfung:** Kampf gegen jede Gegnerart; FPS in der Zeche auf Mittel.

### Tag 12 – Die Rostmutter, Wetter, Wald
- **Aufgaben:** Bosskampf mit 3 Phasen (Pumpen aus der Werkstatt!), Prolog Schritte 12–16; Wetter (Regen, Nässe, Pfützen); Waldrand des Dämmerforsts (dichter Wald mit Detailstufen).
- **Ergebnis:** Die ganze Geschichte ist durchspielbar.
- **Prüfung:** Ganzer Durchlauf (60–90 Minuten) ohne Abbruchfehler.

### Tag 13 – Mehrspieler-Prototyp und Feinschliff
- **Aufgaben:** Gastgeber/Beitreten (Steam oder lokal), Bewegung und Aussehen synchron, Sprechen-Chat, die Enthüllung des anderen an seiner Glutesse mitsehen, Gegenstände tauschen. Fehlerliste abarbeiten. Balance (Preise, Gegnerwerte, Materialmengen).
- **Ergebnis:** Zwei Spieler sehen sich im Dorf und in der Werkstatt.
- **Prüfung:** Test mit zwei Rechnern oder zwei Fenstern. Ehrlicher Hinweis im Menü, was der Prototyp kann.

### Tag 14 – Fertigstellung und Veröffentlichung
- **Aufgaben:** Hauptmenü, Abspann mit Lizenzliste, Einstellungen vollständig, Ladebildschirme mit Tipps, Build für Windows, Test des Builds auf dem Entwickler-PC (nicht nur im Editor), Seite auf itch.io (Texte, Bilder, Video), Website aktualisieren.
- **Ergebnis:** Die Demo ist hochgeladen (nach Zustimmung des Entwicklers).
- **Prüfung Woche 2:** Der Entwickler spielt die Demo komplett aus dem fertigen Build. **Erst nach seinem Ja wird veröffentlicht.**

## Was gekürzt wird, wenn die Zeit knapp wird (in dieser Reihenfolge)

1. Englische Sprache
2. Zuschauen bei fremden Enthüllungen im Mehrspieler
3. Zweites spielbares Volk
4. Wasserkammern (Boss dann in der Kupfersohle)
5. Waldrand (nur Kulisse)
6. Pfützen (nur Nässe)
7. Nebenaufträge (auf 3 reduzieren)

**Nie gekürzt:** Die Glutesse mit Enthüllung, die Prolog-Geschichte, Speichern, Leistung auf Mittel, ehrliche Kennzeichnung.

## Verkaufsseite der Demo (itch.io)

- **Titel:** Siphunix – Die Letzte Esse (Demo)
- **Kurztext:** „Sammle in einer erkaltenden Welt, bring es heim in die Glutesse – und hoffe auf das große Glück.“
- **Bilder:** 6 eigene Bilder (Glutesse bei einer goldenen Enthüllung, Werkstatt, Dorf am Abend, Regen auf Pflaster, Zeche mit Laterne, Rostmutter).
- **Video:** 60 Sekunden (Enthüllungen, Dorf, Kampf, Boss).
- **Systemanforderungen:** werden am Tag 14 gemessen.
- **Preis:** nach Entscheidung des Entwicklers.

## Entscheidungen

- Tag 4 (die Enthüllung) ist der wichtigste Tag.
- Kürzungsliste ist festgelegt; die Glutesse wird nie gekürzt.
- Veröffentlichung nur nach Ja des Entwicklers.

## Offene Fragen

1. Wann ist „Tag 1“? (Vorschlag: der Tag, an dem Unreal installiert ist.)
