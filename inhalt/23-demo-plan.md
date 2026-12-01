---
titel: Der 14-Tage-Plan zur Demo
kurz: Jeder Tag mit Ziel, Aufgaben, Ergebnis und Prüfung. Was in die Demo kommt, was nicht, und wie sie verkauft wird.
gruppe: Produktion
---

# Der 14-Tage-Plan zur Demo

## Ziel der Demo

**Eine spielbare, verkaufbare Demo**, die zeigt, warum Siphunix besonders ist: **Schmieden, das sich echt anfühlt**, in einem schönen Dorf, mit einer kleinen Geschichte, einem Bergwerk und einem Boss. Spielzeit: **60–90 Minuten Hauptgeschichte**, danach freies Spielen. Mehrspieler als **Prototyp**.

## Was in der Demo ist

| Bereich | Inhalt |
|---|---|
| Welt | Esseldorf mit Werkstatt, Gasthaus, Markt, Brunnen, Mühle, Köhlerei, Raseneisenfeld; Waldrand des Dämmerforsts; Tiefe Zeche (Stollenmund + 2 Ebenen) |
| Schmieden | Esse, Blasebalg, Amboss, Löschtrog, Schleifstein, Werkbank, Rennofen. Ausrecken, Stauchen, Biegen, Lochen. Härten, Anlassen, Schleifen, Montage, Prüfen. 12 Rezepte. |
| Geschichte | Prolog „Die kalte Esse“ (18 Schritte), 7 Nebenaufträge, Auftragsbrett mit 10 täglichen Aufträgen |
| Figuren | 10 benannte NPCs, einige Dorfbewohner ohne Namen |
| Kampf | Kurzschwert, Langschwert, Streithammer; Gambeson, Leder, Kettenhemd; 3 Gegnerarten + Rostmutter |
| Welt-Systeme | Tag/Nacht, Wetter mit Regen und Nässe, Pfützen |
| Völker | 2 spielbar |
| Oberfläche | HUD, Rucksack, Charakter, Werkbuch, Tagebuch, Karte, Einstellungen |
| Sprache | Deutsch (Englisch, wenn Zeit bleibt) |
| Mehrspieler | Prototyp: 2–4 Spieler, Gastgeber, Bewegung, Aussehen, Chat, Werkstatt sehen |

## Was nicht in der Demo ist

Hauptstadt (nur Ausblick), andere Regionen, Spielermarkt, Gilden für Spieler, PvP, Glutsprache, Feuerschweißen/Damast (Ausblick), Pferde und Karren, echter Server.

## Regeln für die 14 Tage

1. **Jeden Tag ein sichtbares Ergebnis** (Bild, Video oder spielbarer Stand).
2. **Schmieden zuerst.** Wenn etwas knapp wird, wird an der Welt gekürzt, nie am Schmieden.
3. **Messen, nicht schätzen:** Am Ende jedes Tages FPS auf Mittel auf dem Entwickler-Laptop.
4. **Gebaut ist nicht geprüft.** Jeder Tag hat eine Prüfung.
5. **Jeden Abend:** Tagebuch auf der Website und im Vault, mit ehrlichem Stand.
6. **Keine Ausgaben** ohne Zustimmung.

## Voraussetzungen (Tag 0, vom Entwickler)

- [ ] Unreal Engine 5 installiert (Epic Games Launcher, kostenlos).
- [ ] Ordner für das Projekt freigegeben (Vorschlag: `Documents\siphunix-unreal`).
- [ ] GitHub-App für das Repository `siphunix` installiert.
- [ ] Antworten auf die wichtigsten offenen Fragen (siehe Kapitel „Offene Fragen“).

## Woche 1: Fundament und Schmieden

### Tag 1 – Projekt und Messung
- **Aufgaben:** Unreal-Projekt anlegen (C++), Ordnerstruktur, Git mit LFS, Grafikstufen-Voreinstellungen, Messwerkzeug (F11) und Rundgang (Umschalt+F11), leere Testkarte mit Licht.
- **Ergebnis:** Projekt startet, Messwerte werden geschrieben.
- **Prüfung:** FPS auf Mittel in leerer Karte ≥ 120 (Puffer für später).

### Tag 2 – Die Werkstatt (Grundgerüst)
- **Aufgaben:** Werkstatt-Raum (einfache Modelle), Esse mit Feuer (Niagara) und Licht, Blasebalg, Amboss, Löschtrog. Kamera in Ego-Sicht. Hände mit Hammer und Zange (einfaches Modell, Control Rig).
- **Ergebnis:** Man steht in einer Werkstatt, das Feuer brennt, der Blasebalg macht es heller.
- **Prüfung:** Feuer reagiert sichtbar auf den Blasebalg. Innenlicht ohne Himmelslicht.

### Tag 3 – Hitze und Werkstück
- **Aufgaben:** Werkstück-Klasse in C++ (Abschnitte, Temperatur), Glühfarben-Material, Abkühlung, Esse mit Hitzezonen, Werkstück mit der Zange greifen und bewegen.
- **Ergebnis:** Ein Eisenstab wird in der Esse heiß, glüht in der richtigen Farbe, kühlt am Amboss ab.
- **Prüfung:** Automatische Tests für Erwärmen und Abkühlen. Farben passen zur Tabelle.

### Tag 4 – Der Schlag
- **Aufgaben:** Hammerschlag (Ausholen, Kraft, Ziel), Verformung (Ausrecken, Stauchen, Biegen am Horn, Lochen), Sollform-Anzeige, Takt mit Glutserie, Funken, Zunder, Klänge.
- **Ergebnis:** Einen Nagel schmieden, von Anfang bis Ende.
- **Prüfung:** Der Entwickler schmiedet selbst einen Nagel und sagt, ob es sich gut anfühlt. **Das ist der wichtigste Test der ganzen Demo.**

### Tag 5 – Härten, Anlassen, Schleifen, Montage, Prüfen
- **Aufgaben:** Abschrecken (Dampf, Klang, Riss-Chance), Anlassen mit Anlauffarben, Schleifstein, Montage (Griff, Parierstange), Prüfstein, Qualitätsberechnung, Schmiedezeichen.
- **Ergebnis:** Ein Messer von Anfang bis Ende, mit Qualitätsstufe.
- **Prüfung:** Drei Messer schmieden: absichtlich schlecht, normal, sorgfältig. Die Qualität muss sich klar unterscheiden.

### Tag 6 – Rezepte und Rennofen
- **Aufgaben:** Alle 12 Rezepte als Daten (Sollformen, Materialien, Schritte), Werkbuch, Rennofen mit Luppe, Ausschmieden der Luppe zum Barren, Bronze-Legierung.
- **Ergebnis:** Kurzschwert, Langschwert und Streithammer lassen sich schmieden.
- **Prüfung:** Jedes Rezept einmal geschmiedet, alle Schritte ohne Fehler.

### Tag 7 – Dorf (Rohbau) und erste Prüfung durch den Entwickler
- **Aufgaben:** Gelände des Esseltals, Wege, Bach, Brücke, Platzhalter-Gebäude (Gasthaus, Markt, Brunnen, Mühle, Köhlerei), Werkstatt im Dorf platziert. Tag/Nacht mit Lichtkurven aus dem Kapitel Kunst.
- **Ergebnis:** Man kann vom Dorf in die Werkstatt laufen und schmieden.
- **Prüfung Woche 1:** Der Entwickler spielt 20–30 Minuten. **Fühlt sich das Schmieden gut an? Läuft Mittel mit 60 FPS?** Änderungswünsche werden in Woche 2 eingeplant.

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
- **Aufgaben:** Gastgeber/Beitreten (Steam oder lokal), Bewegung und Aussehen synchron, Sprechen-Chat, Werkstatt des anderen sehen, (wenn Zeit) Zuschläger. Fehlerliste abarbeiten. Balance (Preise, Gegnerwerte, Abkühlzeiten).
- **Ergebnis:** Zwei Spieler sehen sich im Dorf und in der Werkstatt.
- **Prüfung:** Test mit zwei Rechnern oder zwei Fenstern. Ehrlicher Hinweis im Menü, was der Prototyp kann.

### Tag 14 – Fertigstellung und Veröffentlichung
- **Aufgaben:** Hauptmenü, Abspann mit Lizenzliste, Einstellungen vollständig, Ladebildschirme mit Tipps, Build für Windows, Test des Builds auf dem Entwickler-PC (nicht nur im Editor), Seite auf itch.io (Texte, Bilder, Video), Website aktualisieren.
- **Ergebnis:** Die Demo ist hochgeladen (nach Zustimmung des Entwicklers).
- **Prüfung Woche 2:** Der Entwickler spielt die Demo komplett aus dem fertigen Build. **Erst nach seinem Ja wird veröffentlicht.**

## Was gekürzt wird, wenn die Zeit knapp wird (in dieser Reihenfolge)

1. Englische Sprache
2. Zuschläger im Mehrspieler
3. Zweites spielbares Volk
4. Wasserkammern (Boss dann in der Kupfersohle)
5. Waldrand (nur Kulisse)
6. Pfützen (nur Nässe)
7. Nebenaufträge (auf 3 reduzieren)

**Nie gekürzt:** Schmieden, die Prolog-Geschichte, Speichern, Leistung auf Mittel, ehrliche Kennzeichnung.

## Verkaufsseite der Demo (itch.io)

- **Titel:** Siphunix – Die Letzte Esse (Demo)
- **Kurztext:** „Schmiede in einer erkaltenden Welt. Feuer, Eisen, Rhythmus – und ein Dorf, das dich braucht.“
- **Bilder:** 6 eigene Bilder (Werkstatt mit Funken, Glühfarben, Dorf am Abend, Regen auf Pflaster, Zeche mit Laterne, Rostmutter).
- **Video:** 60 Sekunden (Schmieden, Dorf, Kampf, Boss).
- **Systemanforderungen:** werden am Tag 14 gemessen.
- **Preis:** nach Entscheidung des Entwicklers.

## Entscheidungen

- Tag 4 (der Schlag) ist der wichtigste Tag.
- Kürzungsliste ist festgelegt; Schmieden wird nie gekürzt.
- Veröffentlichung nur nach Ja des Entwicklers.

## Offene Fragen

1. Wann ist „Tag 1“? (Vorschlag: der Tag, an dem Unreal installiert ist.)
