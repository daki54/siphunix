"""Beispielbilder von Wikimedia Commons (freie Lizenzen; Lizenz je Bild auf der Dateiseite).
Die Seite bindet sie direkt von Commons ein (kein Download)."""
import urllib.parse

B = {
 "Blacksmith_working.jpg": ("Jeff Kubina", "Schmied bei der Arbeit am glühenden Eisen"),
 "Blacksmith's_fire_(30148481152).jpg": ("David Whelan", "Glut im Ofen – Stimmung für die Glutesse"),
 "Blacksmith_hammering_iron_(29901113240).jpg": ("David Whelan", "Hammerschlag auf heißes Eisen"),
 "Blacksmith_at_work02.jpg": ("Fir0002", "Glühender Ring auf dem Amboss"),
 "Red_hot_iron_is_forged_with_hammer_and_anvil.jpg": ("Hi-Res Images of Chemical Elements", "Rotglühendes Eisen unter dem Hammer"),
 "Blacksmith_J1.jpg": ("Jamain", "Blasebalg am Feuer – so wird die Glutesse entfacht"),
 "Tempering_colors_in_steel.jpg": ("Zaereth", "Farbspiel auf Stahl – Vorbild für die Lichtfarben der Enthüllung"),
 "DamaszenerKlinge.JPG": ("Ralf Pfeifer", "Damaszener Klinge – so könnte eine Legende aussehen"),
 "Iron_bloom.jpg": ("Morgan Riley", "Frische Luppe aus dem Rennofen"),
 "Meiler_10.JPG": ("EPei", "Kohlenmeiler mit Tonschicht – Vorbild für die Köhlerei"),
 "Bas_fourneau.png": ("Georgius Agricola, De re metallica (1556), gemeinfrei", "Eisenverhüttung im Mittelalter"),
 "Blacksmith_at_the_anvil._Wellcome_L0005875.jpg": ("Wellcome Collection (nach William Gilbert, 1600)", "Schmied am Amboss, alter Holzschnitt"),
 "Neuschwanstein_Castle_above_the_clouds.jpg": ("Arto Teräs", "Burg über dem Nebel – Stimmung für Kronamboss"),
 "Plönlein,_Rothenburg_ob_der_Tauber,_Alemania,_2023-06-17,_DD_37.jpg": ("Diego Delso", "Fachwerkgasse – Vorbild für Esseldorf"),
 "Ploenlein_Rothenburg_1900.jpg": ("Photochrom-Sammlung, Library of Congress, gemeinfrei", "Fachwerkstadt um 1900"),
 "Sun's_rays_in_a_dense_forest_(Unsplash).jpg": ("Filip Varga (Unsplash)", "Lichtstrahlen im dichten Wald – Vorbild für den Dämmerforst"),
 "Misty_Forest_(227339925).jpeg": ("Artem Kavalerov", "Nebelwald – Stimmung am Morgen"),
 "Castle_Mountain_in_Clouds.jpg": ("ThartmannWiki", "Berge in Wolken – Vorbild für den Graukamm"),
 "Salt_marsh_along_The_Wash_coast_-_geograph.org.uk_-_3784009.jpg": ("Mat Fascione", "Salzmarsch – Vorbild für die Salzmarschen"),
 "Mayon_Volcano_Eruption_at_Night.jpg": ("Bien Orellana Bacarra Jr", "Vulkan bei Nacht – Vorbild für die Aschenküste"),
 "Black_Volcanic_Sand_Punaluu_Beach_Hawaii.jpg": ("octal", "Schwarzer Vulkansand"),
 "Frozen_lake_in_Ranua.JPG": ("Zouavman Le Zouave", "Gefrorener See – Vorbild für die Frostgrenze"),
 "Uranium_mine_tunnel.jpg": ("Drimogemon26", "Alter Stollen – Vorbild für die Tiefe Zeche"),
 "Scandinavian_grey_wolf_Canis_lupus.jpg": ("Malene Thyssen", "Grauwolf"),
 "Armour_with_chain_mail_(29849299852).jpg": ("Thomas Quine", "Rüstung mit Kettenhemd"),
}

def url(f, w=1600):
    return "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(f) + f"?width={w}"

def seite(f):
    return "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(f)

HERO = {
 "uebersicht": "Blacksmith_working.jpg", "lore": "Blacksmith's_fire_(30148481152).jpg", "chronik": "Ploenlein_Rothenburg_1900.jpg",
 "legenden": "Blacksmith_at_the_anvil._Wellcome_L0005875.jpg", "regionen": "Neuschwanstein_Castle_above_the_clouds.jpg",
 "esseldorf": "Plönlein,_Rothenburg_ob_der_Tauber,_Alemania,_2023-06-17,_DD_37.jpg", "voelker-fraktionen": "Armour_with_chain_mail_(29849299852).jpg",
 "figuren": "Blacksmith_J1.jpg", "charakter": "Blacksmith_hammering_iron_(29901113240).jpg", "handwerk": "Red_hot_iron_is_forged_with_hammer_and_anvil.jpg",
 "wirtschaft": "Ploenlein_Rothenburg_1900.jpg", "kampf": "Armour_with_chain_mail_(29849299852).jpg", "gemeinschaft": "Plönlein,_Rothenburg_ob_der_Tauber,_Alemania,_2023-06-17,_DD_37.jpg",
 "quests": "Misty_Forest_(227339925).jpeg", "erste-stunde": "Blacksmith's_fire_(30148481152).jpg", "bestiarium": "Scandinavian_grey_wolf_Canis_lupus.jpg",
 "gegenstaende": "DamaszenerKlinge.JPG", "kunst-licht": "Sun's_rays_in_a_dense_forest_(Unsplash).jpg", "klang": "Blacksmith_at_work02.jpg",
 "oberflaeche": "Tempering_colors_in_steel.jpg", "technik": "Castle_Mountain_in_Clouds.jpg", "server": "Frozen_lake_in_Ranua.JPG",
 "geschaeft": "Plönlein,_Rothenburg_ob_der_Tauber,_Alemania,_2023-06-17,_DD_37.jpg", "demo-plan": "Blacksmith_working.jpg",
 "roadmap": "Castle_Mountain_in_Clouds.jpg", "qualitaet-risiken": "Tempering_colors_in_steel.jpg", "ideenspeicher": "Blacksmith's_fire_(30148481152).jpg",
 "offene-fragen": "Red_hot_iron_is_forged_with_hammer_and_anvil.jpg", "tagebuch": "Blacksmith_hammering_iron_(29901113240).jpg", "glossar-quellen": "Bas_fourneau.png",
}

GALERIE = {
 "uebersicht": ["Blacksmith_hammering_iron_(29901113240).jpg", "Plönlein,_Rothenburg_ob_der_Tauber,_Alemania,_2023-06-17,_DD_37.jpg", "Sun's_rays_in_a_dense_forest_(Unsplash).jpg", "Uranium_mine_tunnel.jpg"],
 "lore": ["Bas_fourneau.png", "Mayon_Volcano_Eruption_at_Night.jpg", "Frozen_lake_in_Ranua.JPG"],
 "regionen": ["Plönlein,_Rothenburg_ob_der_Tauber,_Alemania,_2023-06-17,_DD_37.jpg", "Sun's_rays_in_a_dense_forest_(Unsplash).jpg", "Uranium_mine_tunnel.jpg", "Neuschwanstein_Castle_above_the_clouds.jpg", "Castle_Mountain_in_Clouds.jpg", "Salt_marsh_along_The_Wash_coast_-_geograph.org.uk_-_3784009.jpg", "Mayon_Volcano_Eruption_at_Night.jpg", "Frozen_lake_in_Ranua.JPG"],
 "esseldorf": ["Ploenlein_Rothenburg_1900.jpg", "Meiler_10.JPG", "Iron_bloom.jpg"],
 "handwerk": ["Blacksmith_J1.jpg", "Blacksmith_at_work02.jpg", "Iron_bloom.jpg", "Meiler_10.JPG", "Tempering_colors_in_steel.jpg", "DamaszenerKlinge.JPG"],
 "kampf": ["Scandinavian_grey_wolf_Canis_lupus.jpg", "Uranium_mine_tunnel.jpg"],
 "bestiarium": ["Uranium_mine_tunnel.jpg", "Misty_Forest_(227339925).jpeg"],
 "gegenstaende": ["Iron_bloom.jpg", "Armour_with_chain_mail_(29849299852).jpg", "Tempering_colors_in_steel.jpg"],
 "kunst-licht": ["Misty_Forest_(227339925).jpeg", "Neuschwanstein_Castle_above_the_clouds.jpg", "Mayon_Volcano_Eruption_at_Night.jpg", "Frozen_lake_in_Ranua.JPG", "Blacksmith's_fire_(30148481152).jpg", "Black_Volcanic_Sand_Punaluu_Beach_Hawaii.jpg"],
 "erste-stunde": ["Plönlein,_Rothenburg_ob_der_Tauber,_Alemania,_2023-06-17,_DD_37.jpg", "Blacksmith_J1.jpg", "Red_hot_iron_is_forged_with_hammer_and_anvil.jpg", "Scandinavian_grey_wolf_Canis_lupus.jpg"],
 "figuren": ["Blacksmith_working.jpg", "Blacksmith_at_the_anvil._Wellcome_L0005875.jpg"],
 "quests": ["Uranium_mine_tunnel.jpg", "Scandinavian_grey_wolf_Canis_lupus.jpg"],
}
