"""Materialien der Universität (zusätzlich zu ../zug_blender/werkstatt.py). Jedes benutzte Material = ein Zeichenaufruf (Raum ≤ 34)."""
from werkstatt import material as m


def alles():
    m('u_boden', '#e9dcc6', 'schach', 1.2, glanz=0.8, rau=0.12, laengs=False)       # Marmorplatten, poliert
    m('u_band', '#8c3a2c', 'granit', 0.6, glanz=0.8, rau=0.12, laengs=False)        # rotes Granitband
    m('u_wand', '#f1e3c4', 'korn', 0.5, rau=0.9)                                    # warmer Putz
    m('u_sockel', '#c9a27c', 'marmor', 1.4, glanz=0.7, rau=0.18, laengs=False)      # Wandsockel, Marmor
    m('u_stuck', '#fbf5e8', rau=0.8)                                                # Gesims, Kassetten, Kapitelle
    m('u_decke', '#f6eedd', 'korn', 0.5, rau=0.9)
    m('u_saeule', '#d9b795', 'marmor', 1.1, glanz=0.75, rau=0.15, laengs=False)
    m('u_stufe', '#e6ddcf', 'marmor', 1.4, glanz=0.5, rau=0.25, laengs=False)
    m('u_teppich', '#a3262a', 'gewebe', 0.10, rau=0.9)
    m('u_eiche', '#8f5a30', 'holz', 0.9, glanz=0.55, rau=0.3)
    m('u_eiche_d', '#5e3519', 'holz', 0.9, glanz=0.55, rau=0.3)
    m('u_messing', '#d9ab4c', metall=True, glanz=0.95, rau=0.2)
    m('u_bronze', '#8a6236', metall=True, glanz=0.8, rau=0.35)
    m('u_gips', '#f4f0e6', rau=0.6)                                                 # Büste
    m('u_stahl', '#c3c7cb', metall=True, glanz=0.85, rau=0.25)
    m('u_dunkel', '#26282c', glanz=0.5, rau=0.35)
    m('u_eisen', '#eee9dc', glanz=0.4, rau=0.4)                                     # Heizkörper
    m('u_kork', '#c79a63', 'korn', 0.3)
    m('u_blatt', '#3f7d3a', glanz=0.45, rau=0.35, doppel=True)
    m('u_ton', '#b9643e', glanz=0.15, rau=0.7)
    m('u_mantel1', '#3a4a63', 'gewebe', 0.06)
    m('u_mantel2', '#7a3b32', 'gewebe', 0.06)
    m('u_mantel3', '#b99a6b', 'gewebe', 0.06)
    m('u_mantel4', '#4f5d48', 'gewebe', 0.06)
    m('u_bilder', '#ffffff', 'bilder', 1.0, laengs=False)                           # alles Gemalte
    m('u_parkett', '#b98a56', 'holz', 0.8, glanz=0.45, rau=0.35)
    m('u_tafel', '#23483a', rau=0.7)
    m('u_papier', '#f7f4ea', rau=0.8)
    m('u_buch_r', '#a8342c', glanz=0.2, rau=0.5)
    m('u_buch_b', '#2f5a94', glanz=0.2, rau=0.5)
    m('u_meer', '#4f8fc0', glanz=0.5, rau=0.25)
    m('u_bilder2', '#ffffff', 'bilder2', 1.0, laengs=False)                         # Gemaltes im Hörsaal (atlas2.json)
    m('u_kugel', '#fff1d2', leuchtet=1.5)
    m('u_himmel', '#dcebf6', leuchtet=1.15)
    m('u_gruen_an', '#49d66a', leuchtet=1.3)
