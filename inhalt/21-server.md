---
titel: Mehrspieler und Server
kurz: Vom Prototyp der Demo zum echten MMO-Server: Aufbau, Daten, Sicherheit, Kosten und Stufenplan.
gruppe: Technik
---

# Mehrspieler und Server

## Ehrlich vorweg

Ein echtes MMORPG mit hunderten gleichzeitigen Spielern ist **die schwierigste Art von Spiel**, die man bauen kann. Es braucht Server, die rund um die Uhr laufen, eine Datenbank, Schutz gegen Betrug, Support und laufende Kosten. Siphunix geht deshalb in **Stufen** vor. Jede Stufe wird ehrlich benannt.

| Stufe | Was es ist | Wann |
|---|---|---|
| **0 – Einzelspieler** | Alles lokal, kein Netzwerk | Demo (Hauptmodus) |
| **1 – Prototyp** | 2–4 Spieler, einer ist Gastgeber (Listen-Server), im lokalen Netz oder über Steam/EOS-Einladung | Demo (Tag 13–14), klar als Prototyp markiert |
| **2 – Kleine Welt** | Eigener Server (Dedicated Server), bis ca. 50 Spieler, Spielstände auf dem Server | Monat 3 nach der Demo |
| **3 – Gemeinschaftsserver** | Mehrere Bereiche, 200–500 Spieler, Datenbank, Konten | Monat 4–6 |
| **4 – MMO** | Mehrere Server oder verteilte Welt, tausende Spieler | Nur wenn das Spiel erfolgreich ist |

## Stufe 1: Prototyp in der Demo

**Was synchron ist (echt):**
- Position und Bewegung der Spieler
- Aussehen und angelegte Ausrüstung
- Sprechen-Chat (Umkreis)
- Werkstatt: Ein zweiter Spieler sieht das Werkstück und die Schläge des ersten
- (Wenn die Zeit reicht) Zuschläger: Zwei Spieler schlagen auf dasselbe Werkstück

**Was nicht synchron ist:**
- Aufträge, Geld, Rucksack (jeder hat seinen eigenen Stand)
- Gegner in der Zeche (nur beim Gastgeber)
- Wetter und Tageszeit (vom Gastgeber übernommen, ohne Garantie)

**So steht es auch im Spiel:** Im Menü heißt der Knopf „Mit Freunden testen (Prototyp)“ mit einem Hinweis, was funktioniert und was nicht.

## Stufe 2–3: Aufbau eines echten Servers

<figure><img src="bilder/server-aufbau.svg" alt="Eigene Grafik: Aufbau der Server"><figcaption>Geplanter Aufbau ab Stufe 3 (eigene Grafik).</figcaption></figure>

**Bausteine:**
1. **Spiel-Client** (Unreal): Darstellung, Eingabe, Klang. Vertraut dem Server.
2. **Spielserver** (Unreal Dedicated Server): Berechnet Bewegung, Kampf, Schmiede-Ergebnisse, Gegner. **Der Server entscheidet, nicht der Client.** Ein Schmiedeergebnis wird auf dem Server aus den Eingaben des Spielers berechnet, damit niemand Qualität fälschen kann.
3. **Datenbank** (z. B. PostgreSQL): Konten, Charaktere, Gegenstände (mit eindeutigen Nummern), Werkstätten, Gilden, Markt, Chronik.
4. **Dienste-Server** (Backend, z. B. in Go, C# oder Node): Anmeldung, Markt und Auftragsbörse, Gilden, Chat über Bereiche hinweg, Wärmekarte, Website-Daten.
5. **Konten und Anmeldung:** Über Steam oder Epic Online Services (EOS) – dann muss man kein eigenes Passwortsystem bauen. Kosten vorher prüfen.

**Wichtige Regeln:**
- **Server hat immer recht.** Alles, was Geld, Gegenstände oder Werte verändert, passiert auf dem Server.
- **Jede Veränderung an Gegenständen wird protokolliert** (wer, was, wann). Für Support und gegen Betrug.
- **Transaktionen:** Handel und Markt laufen als Datenbank-Transaktionen (entweder alles klappt oder nichts).
- **Sicherungen:** Datenbank täglich gesichert, mindestens 14 Tage aufbewahrt.

## Bewegung und Netzwerk

- Unreal Replication für Bewegung (mit Vorhersage auf dem Client, damit es sich flüssig anfühlt).
- **Relevanz:** Jeder Spieler bekommt nur Daten über Dinge in seiner Nähe.
- **Ziel:** Spielbar bis 150 ms Ping.

## Schmieden im Mehrspieler

Schmieden ist eine Geschicklichkeitsaufgabe und braucht schnelle Rückmeldung. Lösung:
- Der Client zeigt Schläge **sofort** (Funken, Klang, Verformung).
- Er schickt die Eingaben (Zeitpunkt, Position, Kraft) an den Server.
- Der Server rechnet nach denselben Regeln und bestätigt. Bei Abweichung korrigiert er (selten, weil die Regeln gleich sind).
- Das Endergebnis (Qualität) kommt **nur** vom Server.

## Betrug und Missbrauch

- Keine Werte, die der Client selbst festlegt.
- Erkennung von unmöglichen Mustern (zu schnell, zu perfekt über Stunden, Bewegung durch Wände).
- Bot-Erkennung beim Bergbau und Handel.
- Melde-System für Spieler.
- Strafen in Stufen: Warnung, zeitweise Sperre, dauerhafte Sperre.

## Datenschutz

- Nur speichern, was nötig ist (Kontoname, Spielstände, Chat-Protokolle für eine begrenzte Zeit zur Moderation).
- Datenschutzerklärung vor dem ersten Online-Test.
- Spieler können ihr Konto löschen lassen.
- **Das ist keine Rechtsberatung.** Vor dem Online-Start sollte der Entwickler das prüfen lassen.

## Kosten (Schätzung, vor Umsetzung neu prüfen)

| Stufe | Was kostet | Grobe Größenordnung |
|---|---|---|
| 0–1 | Nichts (Gastgeber spielt selbst) | 0 € |
| 2 | Ein gemieteter Server (VPS) | etwa 10–40 € im Monat |
| 3 | Mehrere Server, Datenbank, Sicherungen | etwa 50–200 € im Monat |
| 4 | Je nach Spielerzahl | deutlich mehr |

**Keine dieser Kosten fällt ohne Zustimmung des Entwicklers an.** Die Preise sind Schätzungen und müssen vor jeder Entscheidung bei den Anbietern geprüft werden.

## Entscheidungen

- Mehrspieler in fünf ehrlich benannten Stufen.
- Server entscheidet über alles, was Werte verändert.
- Demo: nur Stufe 0 und 1.

## Offene Fragen

1. Soll die Anmeldung später über Steam oder über Epic Online Services laufen (abhängig von der Plattform-Entscheidung)?
