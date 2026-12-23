"""Materialien der Schule (zusätzlich zu ../zug_blender/werkstatt.py). Jedes benutzte Material = ein Zeichenaufruf (Raum ≤ 34)."""
from werkstatt import material as m


def alles():
    m('k_wand', '#f3e6c6', 'korn', 0.5, rau=0.9)                                     # warmes Creme
    m('k_sockel', '#7fa79a', 'korn', 0.5, glanz=0.35, rau=0.45)                      # Ölfarbensockel, Salbeigrün
    m('k_leiste', '#f7f1e3', glanz=0.35, rau=0.4)                                    # Leisten, Fenster, Türrahmen: weiß lackiert
    m('k_decke', '#f8f3e8', 'korn', 0.5, rau=0.9)
    m('k_boden', '#c08a54', 'holz', 0.5, glanz=0.55, rau=0.3)                        # Dielen / Fischgrät
    m('k_boden_d', '#a97442', 'holz', 0.5, glanz=0.55, rau=0.3)
    m('k_holz', '#cf9a5c', 'holz', 0.7, glanz=0.45, rau=0.35)                        # Buche: Tischplatten, Stühle
    m('k_holz_d', '#8a5530', 'holz', 0.8, glanz=0.45, rau=0.35)                      # Lehrertisch, Schrank, Tafelrahmen
    m('k_tafel', '#2f5a48', 'korn', 0.4, rau=0.85)                                   # Tafelgrün
    m('k_bank', '#4f8a80', glanz=0.5, rau=0.3)                                       # lackierte Schulbank-Gestelle
    m('k_rot', '#c8452f', glanz=0.5, rau=0.3)
    m('k_blau', '#3a6ea5', glanz=0.4, rau=0.4)
    m('k_gelb', '#edb53a', glanz=0.4, rau=0.4)
    m('k_gruen', '#5a9a4c', glanz=0.35, rau=0.45, doppel=True)                       # Blätter
    m('k_ton', '#b9643e', glanz=0.15, rau=0.7)
    m('k_stoff', '#ffffff', 'gewebe', 0.07, doppel=True)                             # Gardinen
    m('k_ranzen', '#2f6fb0', 'gewebe', 0.05)
    m('k_jacke', '#d9813a', 'gewebe', 0.05)
    m('k_eisen', '#e9e6dc', glanz=0.4, rau=0.4)                                      # Heizkörper
    m('k_bilder', '#ffffff', 'bilder', 1.0, laengs=False)                            # alles Gemalte (Karte, Plakate, Buchrücken, Globus)
    m('k_kugel', '#fff4dc', leuchtet=1.4)                                              # Lampenglas

    # Möbel (t_schulmoebel)
    m('k_stoffrot', '#b8413a', 'gewebe', 0.05)                                       # rote Jacke, Mütze, Schal, Sitzkissen
