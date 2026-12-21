"""Materialien der Küche (zusätzlich zu denen aus ../zug_blender/werkstatt.py: holz, holz_dunkel, messing, stahl, chrom, dunkel,
weiss, porzellan, rot, gelb, glas …). Jedes benutzte Material kostet einen Zeichenaufruf – erst hier suchen, dann erst eigene anlegen.
Farben wie in module/kukhnya/kueche_masse.js (F). Bilder der Küche: korn, holz, gewebe, karo, laeufer, dielen, fliese."""
from werkstatt import material as m


def alles():
    # Hülle
    m('k_wand', '#f1eadb', 'korn', 0.5, glanz=0.05, rau=0.9)              # warmweißer Putz
    m('k_decke', '#f3eddd', 'korn', 0.5, glanz=0.0, rau=0.9)
    m('k_dielen', '#ffffff', 'dielen', 1.6, glanz=0.45, rau=0.4, laengs=False)   # Holzdielen (Bild 1,6 m, Dielen laufen in z)
    m('k_balken', '#7a5233', 'holz', 0.6, glanz=0.2, rau=0.6)              # Deckenbalken, Gardinenstangen, Sockel
    m('k_lack', '#f4f0e6', glanz=0.45, rau=0.35)                          # weißer Lack: Fenster, Türen, Leisten
    m('k_fuellung', '#d9cdb0', glanz=0.4, rau=0.4)                        # Türfüllungen, Schattenfugen
    m('k_gardine', '#f7f3ea', 'gewebe', 0.08, doppel=True)                # weiße Baumwolle
    # Einbauküche
    m('k_creme', '#e9dfc8', 'korn', 0.5, glanz=0.35, rau=0.45)            # Fronten und Korpusse (Landhaus, lackiert)
    m('k_kobalt', '#1f4a9a', 'korn', 0.5, glanz=0.45, rau=0.35)           # Kochinsel, Anrichte, Borten, Knöpfe
    m('k_kobalt_dunkel', '#17387a', glanz=0.3, rau=0.5)                   # Konsolen, Schattenfugen der blauen Fronten
    m('k_platte', '#c29468', 'holz', 0.35, glanz=0.55, rau=0.3)            # geölte Arbeitsplatte (Eiche/Buche)
    m('k_holz', '#b88a55', 'holz', 0.45, glanz=0.35, rau=0.45)             # Regale, Tisch, Stuhlbeine
    m('k_holz_hell', '#d2a96f', 'holz', 0.45, glanz=0.35, rau=0.45)        # Fensterbänke, Sitze
    m('k_fliese', '#ffffff', 'fliese', 0.3, glanz=0.85, rau=0.12, laengs=False)  # Gschel-Fliesen, Kachel 0,30 m
    m('k_kochfeld', '#17181b', glanz=0.9, rau=0.08)                       # Glaskeramik
    m('k_kochzone', '#3b3c42', glanz=0.6, rau=0.3)
    m('k_ofenglas', '#15161a', glanz=1.0, rau=0.05)                       # Backofentür, dunkle Öffnungen
    m('k_kuehl', '#f6f8fa', glanz=0.5, rau=0.3)                           # Kühlschrank weiß
    m('k_kuehl_innen', '#d8e8ef', glanz=0.7, rau=0.15)                    # Glasböden, Schubladen innen
    m('k_gold', '#d4a84a', metall=True, glanz=0.9, rau=0.25)              # Griffe, Knöpfe
    # Tisch und Textiles
    m('k_karo', '#ffffff', 'karo', 0.25, laengs=False)                    # rot-weißes Tischtuch
    m('k_laeufer', '#ffffff', 'laeufer', 0.72)                            # Läufer vor der Insel
    m('k_rot', '#c2321f', 'gewebe', 0.1)                                  # Sitzkissen, Handtuchstreifen
    m('k_korb', '#b8884a', 'gewebe', 0.06)                                # Weidenkorb
    m('k_gruen', '#5f8f4a', glanz=0.2, rau=0.6)                           # Kräuter, Schwamm
    m('k_lampe', '#fff3da', leuchtet=2.6)                                 # leuchtende Glühbirnen, Haubenlicht
    m('k_kuehllicht', '#eef6ff', leuchtet=1.6)                            # Licht im Kühlschrank


# Licht, das von draußen durch die Fenster fällt (der Garten ist hell)
HIMMEL = (0.82, 0.9, 1.0)
