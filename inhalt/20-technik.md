---
titel: Technik mit Unreal Engine
kurz: Projektaufbau, Rendering, Welt, Glutesse, Animation, Physik, Wetter, Wald, Speicher, Leistung und Werkzeuge.
gruppe: Technik
---

# Technik mit Unreal Engine

## Grundlagen

- **Engine:** Unreal Engine 5, neueste stabile Version am ersten Arbeitstag. Die Version wird festgehalten und während der Demo **nicht** gewechselt.
- **Sprache:** C++ für Kernsysteme (Schmieden, Gegenstände, Speichern, Netzwerk), Blueprints für Inhalte (Aufträge, Dialoge, Ereignisse, einfache Abläufe).
- **Versionskontrolle:** Git mit Git LFS für große Dateien (Modelle, Texturen, Klänge).
- **Zielrechner:** Der Laptop des Entwicklers mit RTX 4060 Laptop-Grafik. **Mittlere Einstellungen müssen dort 60 Bilder pro Sekunde halten.** Das wird gemessen, nicht geschätzt.

## Projektstruktur

```
Siphunix/
  Source/Siphunix/          C++: Kernsysteme
    Glutesse/               Magischer Ofen (Glückstabelle, Vorrat, Enthüllung)
    Items/                  Gegenstände, Rucksack, Ausrüstung
    Economy/                Geld, Händler, Aufträge
    World/                  Tageszeit, Wetter, Wärmekarte
    Save/                   Speichern und Laden
    Net/                    Mehrspieler (Prototyp)
  Content/
    Core/                   Spielmodus, Spieler, Kamera
    Glutesse/               Ofen-Blueprints, Enthüllungs-Effekte, Lichtfarben
    Characters/             Spieler, NPCs, Gegner
    World/Esseltal/         Karte, Gelände, Gebäude
    World/Zeche/            Bergwerk
    Items/                  Datentabellen der Gegenstände
    UI/                     Oberfläche
    Audio/                  Klänge, Musik
    Data/                   Vorrat, Glückstabelle, Aufträge, Dialoge (Datentabellen)
  Docs/                     Dieses Dokument, Lizenzliste
```

**Daten statt Code:** Glückstabelle, Vorrat je Metall, Gegenstände, Aufträge, Dialoge und Gegnerwerte liegen in **Datentabellen** (CSV/JSON importiert). So lassen sie sich ändern, ohne Code anzufassen.

## Rendering

| Funktion | Wofür | Hinweis |
|---|---|---|
| **Lumen** | Globale Beleuchtung und Spiegelungen in Echtzeit (Licht der Esse fällt auf Wände, Licht wechselt mit der Tageszeit) | Teuerste Funktion. Auf Niedrig aus oder vereinfacht. |
| **Nanite** | Sehr detaillierte Geometrie (Felsen, Gebäude, Baumstämme) ohne Handarbeit an Detailstufen | Für Felsen und Architektur. Vegetation: je nach Version prüfen. |
| **Virtual Shadow Maps** | Scharfe, saubere Schatten auch weit weg | Auf Niedrig durch einfache Schatten ersetzen. |
| **Volumetrische Wolken und Nebel** | Himmel, Dunst, Lichtstrahlen | Lichtstrahlen nur ab Hoch. |
| **Post-Processing** | Farbkorrektur über Farbtabelle (LUT), leichte Vignette, Belichtung | Keine übertriebene Sättigung. |
| **Hochskalierung** | TSR, DLSS oder FSR | Hilft auf dem Laptop stark. |

**Grafikstufen (Zielwerte, in Woche 1 messen und anpassen):**
| Stufe | Globale Beleuchtung | Schatten | Volumetrie | Vegetation | Ziel |
|---|---|---|---|---|---|
| Niedrig | Aus/einfach | Einfach | Aus | 50 % | Schwache Rechner |
| **Mittel** | Lumen (Software, niedrig) | VSM niedrig | Nebel ohne Strahlen | 75 % | **60 FPS auf dem Entwickler-Laptop** |
| Hoch | Lumen mittel | VSM | Strahlen | 100 % | 45–60 FPS |
| Episch | Lumen hoch | VSM hoch | Volle Strahlen | 120 % | Starke Rechner |

## Welt

- **World Partition:** Die Welt wird in Zellen geteilt und nur geladen, was in der Nähe ist. Ermöglicht große Gebiete ohne Ladebildschirm.
- **Gelände:** Landscape mit Material in Schichten (Gras, Erde, Weg, Fels, Schlamm). Auto-Material nach Steigung und Höhe, Wege per Hand gemalt.
- **Prozedurale Platzierung (PCG):** Bäume, Büsche, Steine und Gras werden nach Regeln verteilt (Dichte nach Waldkarte, Abstand zu Wegen, keine Bäume auf Steilhängen). Handarbeit nur an wichtigen Stellen.
- **Bergwerk:** Eigenes Level, das beim Betreten des Stollens geladen wird (kurzer Übergang mit Aufzug als Ladezeit).

## Die Glutesse (Kern, in C++)

**Brand (Funktion `UGlutesse::Brennen`):**
- Eingabe: Metall (Art, Menge), Brennstoff, optionaler Zusatz.
- Schritt 1: **Art** zufällig aus dem Vorrat des Metalls (Datentabelle `Vorrat`, gleich gewichtet oder mit Gewichten).
- Schritt 2: **Qualität** zufällig nach der Glückstabelle (Datentabelle `Glueck`). Ohne Erzseele wird „Legendär“ zu „Meisterhaft“.
- Schritt 3: **Zusatzeigenschaft** zufällig, nur bei Fein und besser, aus der Liste des Zusatzes.
- Schritt 4: Grundwerte aus Material × Art, dann Qualitätsaufschlag.
- Zufall über einen **guten Zufallsgenerator**; im Mehrspieler ausschließlich auf dem Server.

**Enthüllung (Blueprint):** Zeitleiste mit Lichtfarbe durch die Ofenritzen, Partikeln, Klang und Kamerafahrt; die Farbe steht erst am Ende fest (vorher flackert sie durch die Stufen).

**Tests:** 100 000 Brände im automatischen Test: Die Verteilung muss die Tabelle treffen (±0,3 %). Einschmelzen gibt genau 30 % zurück. Reparatur gelingt immer.

## Figuren und Animation

- **Figuren:** Modulare Figur (Kopf, Körper, Hände, Kleidung, Rüstung als austauschbare Teile). Grundlage aus frei nutzbaren Quellen (z. B. MetaHuman mit seinen Lizenzbedingungen oder freie Modelle) – **Lizenz vor Verwendung prüfen**.
- **Bewegung:** Motion Matching (Unreal wählt aus vielen Bewegungsclips den passenden und blendet weich). Freie Animationspakete von Epic als Grundlage, wenn die Lizenz die Nutzung im eigenen Spiel erlaubt.
- **Hände an der Glutesse:** Control Rig: Die Hände greifen Ofentür und Blasebalg an den richtigen Stellen.
- **Physikalische Reaktion:** Bei Treffern reagiert der Körper leicht (Physical Animation), ohne die Steuerung zu verlieren. Bei Tod: Ragdoll mit Dämpfung.
- **Werkzeuge und Gegenstände:** Fallen lassen, umstoßen, Stapel – über die Chaos-Physik.

## Wetter

- **Zustandsmaschine** auf dem Server (Mehrspieler) bzw. lokal (Demo): klar → bewölkt → Regen → (Gewitter) → bewölkt → klar, mit Übergangszeiten.
- **Regen:** Niagara-Partikel um die Kamera. Kein Regen unter Dächern (Abfrage nach oben oder Volumen für Innenräume).
- **Nässe:** Ein globaler Material-Parameter `Wetness` (0–1). Alle Boden- und Wandmaterialien haben eine gemeinsame Nässe-Funktion: dunkler, glatter, stärker spiegelnd.
- **Pfützen:** Eine Pfützen-Maske (aus Geländehöhe und gemalter Maske) mit einem globalen Wasserstand `PuddleLevel`. Steigt bei Regen, sinkt danach. Tiefe Mulden füllen sich zuerst und trocknen zuletzt. **Keine echte Flüssigkeitssimulation** (viel zu teuer), sondern ein glaubwürdiger Füllstand.
- **Regenringe** in Pfützen und **Spiegelungen** nur ab Hoch.

## Wald

- **PCG** verteilt Bäume, Unterholz und Bodendecker in Schichten.
- **Detailstufen:** Nanite oder klassische LODs für Stämme, Impostor (Bildtafeln) für ferne Bäume. Übergänge weich.
- **Schatten:** Nur nahe Bäume werfen volle Schatten; ferne Bäume über vereinfachte Schatten oder gar nicht.
- **Wind:** Im Material (Vertex-Bewegung), nur nah.
- **Unterholz und Gras:** Dichte und Sichtweite nach Grafikstufe.

## Speichern

- **Demo:** Lokale Spielstände (mehrere Plätze), automatisches Speichern alle 5 Minuten und bei wichtigen Ereignissen. Speicherdatei mit **Versionsnummer**, damit ältere Stände nach Updates geladen werden können.
- **Mehrspieler (später):** Alles auf dem Server (siehe Kapitel Server).

## Leistung und Messung

- **Messwerkzeug im Spiel** (Taste F11 im Entwicklermodus): FPS, Bildzeit, Spielzeit, Grafikzeit, Draw Calls, Speicher.
- **Rundgang** (Umschalt+F11): Fliegt feste Kamerapunkte ab (Werkstatt, Dorfplatz, Wald, Zeche) zu festen Uhrzeiten und schreibt Messwerte und Bilder in einen Ordner. Grundlage für Vorher-Nachher-Vergleiche.
- **Unreal Insights** für tiefe Analysen.
- **Budget pro Bild (Mittel, 60 FPS = 16,6 ms):** Spiel-Logik ≤ 4 ms, Grafik ≤ 14 ms.

## Werkzeuge für die Entwicklung

- **Blender** (kostenlos) für eigene Modelle (Werkstatt, Amboss, Werkzeuge, Waffen).
- **Freie Asset-Quellen** mit klarer Lizenz (CC0), z. B. Poly Haven für Texturen und Umgebungen, Kenney für einfache Modelle und Klänge. **Jede Datei in die Lizenzliste.**
- **Fab / Epic-Marktplatz:** Nur kostenlose Inhalte, und nur nach Lizenzprüfung.
- **Kein bezahltes Werkzeug** ohne Zustimmung des Entwicklers.

## Was Claude selbst tun kann und was nicht

- **Kann:** C++ und Blueprint-Logik schreiben (C++ direkt; Blueprints über Beschreibung oder über Werkzeuge im Editor, soweit verfügbar), Datentabellen anlegen, Materialien beschreiben, Blender-Skripte schreiben, Tests schreiben, Dokumentation, Website, Messungen auswerten.
- **Braucht den Entwickler oder Zugriff auf seinen PC:** Unreal installieren, Editor bedienen (über Bildschirmsteuerung möglich, aber langsam), Spiel testen und das Gefühl beurteilen, Konten anlegen (Epic, Steam, itch.io).

## Entscheidungen

- UE5 mit C++-Kern und Blueprint-Inhalten, Daten in Tabellen.
- Mittel = 60 FPS auf dem Entwickler-Laptop als harte Grenze.
- Pfützen als Füllstand, nicht als Flüssigkeitssimulation.

## Offene Fragen

1. Darf Claude den Unreal-Editor über die Bildschirmsteuerung bedienen, wenn nötig (langsam, aber möglich)?
2. Ist Git LFS auf GitHub mit dem kostenlosen Kontingent ausreichend? (Wird bei großen Dateien knapp; Alternative: große Dateien nur lokal sichern.)
