#!/usr/bin/env python3
"""Baut die Website aus inhalt/*.md nach docs/*.html.

Aufruf: python3 build.py
Jede Markdown-Datei hat einen Kopf mit titel, kurz, gruppe.
"""
import html
import pathlib
import re

import markdown

import bilder as BI

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "inhalt"
OUT = ROOT / "docs"

GRUPPEN = ["Grundlagen", "Welt und Geschichte", "Spielsysteme", "Gestaltung", "Technik", "Produktion"]
STAND = "Version 1 · 02.12.2026 · Entwurf zur Prüfung"


def lies(pfad):
    text = pfad.read_text(encoding="utf-8")
    kopf, rumpf = {}, text
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if m:
        for zeile in m.group(1).splitlines():
            k, _, v = zeile.partition(":")
            kopf[k.strip()] = v.strip()
        rumpf = text[m.end():]
    slug = re.sub(r"^\d+-", "", pfad.stem)
    return {"slug": slug, "titel": kopf.get("titel", slug), "kurz": kopf.get("kurz", ""),
            "gruppe": kopf.get("gruppe", "Grundlagen"), "md": rumpf, "nr": pfad.stem.split("-")[0]}


def bild(f, w=1200, klasse="foto", gross=False):
    autor, text = BI.B[f]
    return (f'<figure class="{klasse}"><a href="{BI.seite(f)}" target="_blank" rel="noopener"><img loading="lazy" src="{BI.url(f, w)}" alt="{html.escape(text)}"></a>'
            f'<figcaption><span>{html.escape(text)}</span><small>Bild: {html.escape(autor)} · Wikimedia Commons · <a href="{BI.seite(f)}" target="_blank" rel="noopener">Lizenz und Quelle</a></small></figcaption></figure>')


def banner(k):
    f = BI.HERO.get(k["slug"])
    if not f:
        return ""
    autor, _ = BI.B[f]
    return (f'<header class="banner" style="--bild:url(&quot;{BI.url(f, 2000)}&quot;)"><div class="banner-text">'
            f'<p class="kapitel-meta">{html.escape(k["gruppe"])} · Kapitel {int(k["nr"])}</p><h1>{html.escape(k["titel"])}</h1>'
            f'<p class="banner-kurz">{html.escape(k["kurz"])}</p></div>'
            f'<a class="banner-credit" href="{BI.seite(f)}" target="_blank" rel="noopener">Bild: {html.escape(autor)} · Wikimedia Commons</a></header>')


def galerie(slug):
    fs = BI.GALERIE.get(slug)
    if not fs:
        return ""
    return '<section class="galerie"><h2 id="beispielbilder">Beispielbilder</h2><p class="hinweis-klein">So soll es sich anfühlen. Echte Fotos als Vorbild für Stimmung, Licht und Material – keine Bilder aus dem Spiel.</p><div class="galerie-raster">' + "".join(bild(f, 900) for f in fs) + "</div></section>"


def woerter(md):
    return len(re.findall(r"\w+", re.sub(r"<[^>]+>", " ", md)))


def seitenleiste(kapitel, aktiv):
    teile = ['<nav class="seitenleiste" aria-label="Kapitel"><a class="sl-start" href="index.html">Startseite</a>']
    for g in GRUPPEN:
        eintraege = [k for k in kapitel if k["gruppe"] == g]
        if not eintraege:
            continue
        teile.append(f'<p class="sl-gruppe" data-g="{GRUPPEN.index(g)}">{html.escape(g)}</p><ul>')
        for k in eintraege:
            cls = ' class="aktiv" aria-current="page"' if k["slug"] == aktiv else ""
            teile.append(f'<li><a{cls} href="{k["slug"]}.html">{html.escape(k["titel"])}</a></li>')
        teile.append("</ul>")
    teile.append("</nav>")
    return "".join(teile)


def kopfzeile():
    return ('<header class="top"><a class="logo" href="index.html">SIPHUNIX</a>'
            '<nav class="topnav"><a href="lore.html">Lore</a><a href="regionen.html">Welt</a>'
            '<a href="handwerk.html">Glutesse</a><a href="demo-plan.html">Demo-Plan</a><a href="galerie.html">Galerie</a>'
            '<a href="offene-fragen.html" class="btn small">Offene Fragen</a></nav>'
            '<button class="menue-knopf" aria-label="Kapitel anzeigen" onclick="document.body.classList.toggle(\'menue-offen\')">☰</button>'
            '</header>')


def fuss():
    return ('<footer class="foot"><p>Siphunix – Die Letzte Esse · Design-Dokument · ' + STAND +
            ' · Fotos: Wikimedia Commons, siehe <a href="bildnachweise.html">Bildnachweise</a> · <a href="glossar-quellen.html">Quellen</a> · '
            '<a href="impressum.html">Impressum</a> · <a href="v1/index.html">Alte Fassung (v1)</a></p></footer>')


def inhaltsverzeichnis(html_rumpf):
    eintraege = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', html_rumpf)
    if len(eintraege) < 3:
        return ""
    li = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in eintraege)
    return f'<details class="toc" open><summary>Auf dieser Seite</summary><ul>{li}</ul></details>'


def seite(titel, beschreibung, rumpf, kapitel, aktiv, oben=""):
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titel)} – Siphunix Design-Dokument</title>
<meta name="description" content="{html.escape(beschreibung)}">
<link rel="icon" href="bilder/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
{kopfzeile()}
{oben}
<div class="layout">
{seitenleiste(kapitel, aktiv)}
<main class="doc">
{rumpf}
</main>
</div>
{fuss()}
<script src="js/main.js"></script>
</body>
</html>
"""


def baue():
    kapitel = [lies(p) for p in sorted(SRC.glob("[0-9]*.md"))]
    extra = [lies(p) for p in sorted(SRC.glob("_*.md"))]
    md = markdown.Markdown(extensions=["tables", "toc", "attr_list", "md_in_html", "fenced_code"],
                           extension_configs={"toc": {"permalink": False, "slugify": slug_de}})
    gesamt = 0
    for i, k in enumerate(kapitel):
        md.reset()
        rumpf = md.convert(k["md"])
        gesamt += woerter(k["md"])
        rumpf = rumpf.replace("<table>", '<div class="tabelle"><table>').replace("</table>", "</table></div>")
        toc = inhaltsverzeichnis(rumpf)
        # Inhaltsverzeichnis nach der ersten Überschrift einsetzen
        rumpf = re.sub(r"<h1[^>]*>.*?</h1>", "", rumpf, count=1, flags=re.S)
        rumpf = toc + galerie(k["slug"]) + rumpf
        vor = kapitel[i - 1] if i > 0 else None
        nach = kapitel[i + 1] if i + 1 < len(kapitel) else None
        blaettern = '<nav class="blaettern">'
        blaettern += f'<a href="{vor["slug"]}.html">← {html.escape(vor["titel"])}</a>' if vor else "<span></span>"
        blaettern += f'<a href="{nach["slug"]}.html">{html.escape(nach["titel"])} →</a>' if nach else "<span></span>"
        blaettern += "</nav>"
        (OUT / f'{k["slug"]}.html').write_text(seite(k["titel"], k["kurz"], rumpf + blaettern, kapitel, k["slug"], banner(k)), encoding="utf-8")
    for k in extra:
        md.reset()
        slug = k["slug"].lstrip("_")
        (OUT / f"{slug}.html").write_text(seite(k["titel"], k["kurz"], md.convert(k["md"]), kapitel, slug), encoding="utf-8")
    alle = "".join(bild(f, 1000) for f in BI.B)
    (OUT / "galerie.html").write_text(seite("Galerie", "Alle Beispielbilder", '<h1>Galerie der Beispielbilder</h1><p>Echte Fotos als Vorbild für Stimmung, Licht und Material. Ein Klick öffnet die Quelle mit Lizenz.</p><div class="galerie-raster gross">' + alle + "</div>", kapitel, "galerie"), encoding="utf-8")
    zeilen = "".join(f'<tr><td>{html.escape(BI.B[f][1])}</td><td>{html.escape(BI.B[f][0])}</td><td><a href="{BI.seite(f)}" target="_blank" rel="noopener">Dateiseite mit Lizenz</a></td></tr>' for f in BI.B)
    (OUT / "bildnachweise.html").write_text(seite("Bildnachweise", "Credits aller Bilder", '<h1>Bildnachweise</h1><p>Alle Fotos stammen von Wikimedia Commons und stehen unter freien Lizenzen oder sind gemeinfrei. Die genaue Lizenz steht auf der jeweiligen Dateiseite. Die Bilder werden direkt von Commons geladen. Karten und Grafiken sind eigene Zeichnungen.</p><div class="tabelle"><table><thead><tr><th>Bild</th><th>Urheber</th><th>Quelle</th></tr></thead><tbody>' + zeilen + "</tbody></table></div>", kapitel, "bildnachweise"), encoding="utf-8")
    (OUT / "index.html").write_text(startseite(kapitel, gesamt), encoding="utf-8")
    print(f"{len(kapitel)} Kapitel, {gesamt} Wörter")


def slug_de(wert, trenner):
    wert = wert.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        wert = wert.replace(a, b)
    wert = re.sub(r"[^a-z0-9]+", trenner, wert).strip(trenner)
    return wert


def startseite(kapitel, gesamt):
    karten = []
    for g in GRUPPEN:
        eintraege = [k for k in kapitel if k["gruppe"] == g]
        if not eintraege:
            continue
        karten.append(f'<section class="gruppe reveal" data-g="{GRUPPEN.index(g)}"><h2>{html.escape(g)}</h2><div class="karten">')
        for k in eintraege:
            hb = BI.HERO.get(k["slug"])
            thumb = f'<img loading="lazy" src="{BI.url(hb, 600)}" alt="">' if hb else ""
            karten.append(f'<a class="karte-link" href="{k["slug"]}.html">{thumb}<span class="nr">{int(k["nr"]):02d}</span>'
                          f'<h3>{html.escape(k["titel"])}</h3><p>{html.escape(k["kurz"])}</p></a>')
        karten.append("</div></section>")
    rumpf = f"""
<section class="hero">
  <img class="hero-bild" src="{BI.url("Blacksmith_working.jpg", 2400)}" alt="Schmied am glühenden Eisen">
  <a class="banner-credit" href="{BI.seite("Blacksmith_working.jpg")}" target="_blank" rel="noopener">Bild: Jeff Kubina · Wikimedia Commons</a>
  <div class="hero-inner">
    <p class="kicker">Mittelalterliches Fantasy-MMORPG · Unreal Engine 5</p>
    <h1>Siphunix<span class="untertitel">Die Letzte Esse</span></h1>
    <p class="lead">In einer Welt, deren inneres Feuer erlischt, sind die Schmiede die Helden.</p>
    <div class="cta">
      <a class="btn" href="uebersicht.html">Design-Dokument lesen</a>
      <a class="btn ghost" href="demo-plan.html">14-Tage-Plan zur Demo</a>
    </div>
  </div>
</section>
<section class="band reveal">
  <div class="zahlen">
    <div><b>{len(kapitel)}</b><span>Kapitel</span></div>
    <div><b>{gesamt // 1000} 000+</b><span>Wörter</span></div>
    <div><b>8</b><span>Regionen</span></div>
    <div><b>4</b><span>Völker</span></div>
    <div><b>14</b><span>Tage bis zur Demo</span></div>
  </div>
</section>
<section class="band mosaik reveal">
  <h2>Die Stimmung</h2>
  <div class="mosaik-raster">
    {"".join(bild(f, 900, "foto m" + str(i)) for i, f in enumerate(["Red_hot_iron_is_forged_with_hammer_and_anvil.jpg", "Sun's_rays_in_a_dense_forest_(Unsplash).jpg", "Plönlein,_Rothenburg_ob_der_Tauber,_Alemania,_2023-06-17,_DD_37.jpg", "Neuschwanstein_Castle_above_the_clouds.jpg", "Uranium_mine_tunnel.jpg", "Mayon_Volcano_Eruption_at_Night.jpg"]))}
  </div>
  <p class="hinweis-klein">Echte Fotos als Vorbild – so soll Siphunix in Unreal Engine aussehen. Alle Bilder: Wikimedia Commons, freie Lizenzen, siehe <a href="bildnachweise.html">Bildnachweise</a>.</p>
</section>
<section class="band saeulen reveal">
  <h2>Die fünf Säulen</h2>
  <div class="cols">
    <article><h3>Glück</h3><p>Die Glutesse: Materialien nach Hause bringen, einlegen – und reines Glück entscheidet, ob eine Legende herauskommt.</p></article>
    <article><h3>Welt</h3><p>Die Haldmark erkaltet. Jede Esse, die wieder brennt, wärmt das Land für alle.</p></article>
    <article><h3>Gemeinschaft</h3><p>Gilden, Handel mit Glücksfunden, gemeinsames Staunen bei jeder Legende.</p></article>
    <article><h3>Abenteuer</h3><p>Erz aus der Tiefen Zeche, Rostwesen, die Kalten aus dem Norden.</p></article>
    <article><h3>Ruf</h3><p>Jedes Meisterstück trägt dein Zeichen und erzählt seine Geschichte.</p></article>
  </div>
</section>
<section class="band reveal">
  <figure class="karte"><img src="bilder/karte-haldmark.svg" alt="Eigene Übersichtskarte der Haldmark"><figcaption>Die Haldmark – eigene Entwurfskarte. Mehr im Kapitel <a href="regionen.html">Welt und Regionen</a>.</figcaption></figure>
</section>
<div class="wrap">{''.join(karten)}</div>
<section class="band hinweis reveal">
  <p><b>Stand:</b> {STAND}. Dieses Dokument ist der Bauplan. Noch ist nichts davon programmiert. Was geprüft ist und was nicht, steht ehrlich im Kapitel <a href="qualitaet-risiken.html">Qualität und Risiken</a>.</p>
</section>
"""
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Siphunix – Die Letzte Esse · Design-Dokument</title>
<meta name="description" content="Das vollständige Design-Dokument für Siphunix, ein mittelalterliches Fantasy-MMORPG über Schmiede in einer erkaltenden Welt.">
<link rel="icon" href="bilder/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="css/style.css">
</head>
<body class="start">
{kopfzeile()}
{rumpf}
{fuss()}
<script src="js/main.js"></script>
</body>
</html>
"""


if __name__ == "__main__":
    baue()
