---
titel: Qualität, Prüfung und Risiken
kurz: Arbeitsregeln, wie geprüft wird, die vier Prüffragen für jede Idee, und die größten Risiken mit Gegenmaßnahmen.
gruppe: Produktion
---

# Qualität, Prüfung und Risiken

## Arbeitsregeln

1. **Gebaut ist nicht geprüft.** Etwas gilt erst als fertig, wenn es im Spiel getestet wurde, mit Beleg (Bild, Video, Messwert).
2. **Nichts vortäuschen.** Was nicht funktioniert, steht im Tagebuch. Prototypen heißen Prototypen.
3. **Keine toten Knöpfe.** Jeder Knopf tut etwas oder ist ausgegraut mit Erklärung.
4. **Messen, nicht schätzen.** Leistung wird auf dem Entwickler-Laptop gemessen.
5. **Kleine Schritte.** Jede Änderung einzeln, mit Sicherung davor.
6. **Lizenz vor Verwendung.** Kein Asset ohne Eintrag in der Lizenzliste.
7. **Keine Ausgaben ohne Zustimmung.**
8. **Der Plan ist verbindlich.** Änderungen am Plan werden mit Datum im Änderungsprotokoll festgehalten.

## Die vier Prüffragen (für jede Idee und jedes Feature)

| Frage | Bedeutung | Wenn nein |
|---|---|---|
| **1. Ergibt es Sinn?** | Passt es zu den Säulen und zur Welt? | Streichen oder auf die Ideenliste |
| **2. Kommt es gut an?** | Macht es Spielern Spaß? Würde der Entwickler es gern spielen? | Überarbeiten oder streichen |
| **3. Ist es zu viel?** | Braucht man es jetzt, oder kann es warten? Kostet es zu viel Zeit oder Leistung? | Verschieben |
| **4. Ist es zu wenig?** | Fehlt etwas, damit es wirkt? | Ergänzen |

## Prüfarten

| Art | Wer | Wann |
|---|---|---|
| **Automatische Tests** | Claude | Bei jeder Änderung an Kernsystemen (Glutesse, Gegenstände, Speichern) |
| **Im Editor gespielt** | Claude | Täglich |
| **Fertiger Build auf dem Entwickler-PC** | Claude (mit Zugriff) und Entwickler | Am Ende jeder Woche |
| **Gefühlsprüfung** | **Nur der Entwickler** | Nach Tag 4 (Schlag), Tag 7, Tag 14 |
| **Fremde Tester** | Freunde, Discord | Ab Phase 2 |

## Selbstprüfung dieses Dokuments

Claude hat dieses Dokument mit den vier Prüffragen durchgesehen. Ergebnis:

**Ergibt es Sinn?**
- Ja: Die Säulen tragen sich gegenseitig. Die Glutesse braucht Material (Abenteuer), Abenteurer brauchen, was die Glutesse schenkt (Glück), beide brauchen einander (Gemeinschaft), und das wirkt auf die Welt (Wärme, Ruf).
- Risiko: Die Lore ist groß. Für die Demo wird nur ein kleiner Teil gebraucht (Prolog). Das ist so gewollt.

**Kommt es gut an?**
- Glücksmomente (Enthüllungen) sind beliebt und funktionieren gut in Videos.
- **Risiko durch reines Glück:** Manche Spieler ärgern sich, wenn sie lange kein gutes Ergebnis bekommen, und Können zählt beim Herstellen nicht mehr. Gegenmittel ohne das Glück zu verändern: sichtbare Tabelle, Einschmelzen, Handel mit anderen Spielern, Sammelbuch. Ob das reicht, zeigen die Tests der Demo.

**Ist es zu viel?**
- **Für die Demo ja, wenn man alles auf einmal will.** Deshalb gibt es die Kürzungsliste.
- 14 Tage für die Demo sind **sehr knapp**, auch mit klarer Planung. Durch die Glutesse statt des Schmiede-Minispiels ist der Plan **deutlich realistischer** geworden: Die Glutesse braucht etwa 3–4 Tage statt 5–6.
- Das ganze Spiel (Vollversion) ist ein Projekt von **mindestens 10–12 Monaten**, eher länger.

**Ist es zu wenig?**
- Bisher wenig über **Langzeitmotivation nach der Demo** (was machen Spieler nach 50 Stunden?). Antwort im Plan: Meisterränge, Damast, beseelte Waffen, Gemeinschaftsprojekte, Werkstatt-Ausbau, Wettbewerbe, Ruhm. Das sollte nach der Demo genauer ausgearbeitet werden.
- Wenig über **Spieler, die Glück nicht mögen.** Antwort: Sie können gute Stücke von anderen Spielern kaufen oder sich auf Sammeln, Handel und Kampf konzentrieren.

## Risiken

| Risiko | Wahrscheinlichkeit | Folge | Gegenmaßnahme |
|---|---|---|---|
| **Die Enthüllung ist nicht spannend genug** | Mittel | Hoch – das Spiel steht und fällt damit | Tag 4 als Prüfpunkt; lieber einen Tag mehr an Licht, Klang und Kamera |
| **14 Tage reichen nicht** | Hoch | Mittel | Kürzungsliste; Demo-Termin ehrlich verschieben statt halbfertig veröffentlichen |
| **Laptop schafft 60 FPS auf Mittel nicht** | Mittel | Mittel | Tag 1 messen; Lumen auf Mittel aus; Hochskalierung |
| **Claude kann den Unreal-Editor nur langsam bedienen** | Hoch | Mittel | Möglichst viel in C++ und Datentabellen; Editor-Arbeit bündeln; Entwickler hilft bei Klickarbeit |
| **Lizenzprobleme bei Assets** | Mittel | Hoch (Verkauf unmöglich) | Lizenzliste vor Verwendung; im Zweifel eigene Modelle |
| **Mehrspieler zu aufwendig** | Hoch | Hoch | Stufenplan; Entscheidung nach Phase 2 anhand echter Zahlen |
| **Serverkosten zu hoch** | Mittel | Hoch | Erst Server, wenn Einnahmen da sind; Koop-Option |
| **Missbrauch in der Wirtschaft** | Mittel (später) | Mittel | Server entscheidet, Protokolle, Handelsgrenzen |
| **Zu große Welt für zu wenig Inhalt** | Mittel | Mittel | Erst kleine, dichte Gebiete, dann wachsen |
| **Motivation sinkt bei langen Projekten** | Mittel | Hoch | Jede Woche sichtbare Ergebnisse, Tagebuch, kleine Veröffentlichungen |

## Änderungsprotokoll dieses Dokuments

| Datum | Version | Änderung |
|---|---|---|
| 02.12.2026 | 2 | **Schmiede-Minispiel gestrichen, ersetzt durch die Glutesse mit reinem Glück** (Wunsch des Entwicklers). Alle Kapitel angepasst. |
| 02.12.2026 | 1 | Erste vollständige Fassung des Design-Dokuments (Neustart in Unreal). Wartet auf Prüfung durch den Entwickler. |
