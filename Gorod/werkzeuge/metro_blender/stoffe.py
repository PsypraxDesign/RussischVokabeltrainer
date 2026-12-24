"""Materialien der Metro (zusätzlich zu ../zug_blender/werkstatt.py). Jedes benutzte Material = ein Zeichenaufruf je Modell.
Die Farben eines Bahnhofs setzt station.py aus seinem Stil (b_*), hier steht, was überall gleich ist."""
from werkstatt import material as m


def alles():
    m('beton', '#6e6c69', 'beton', 2.0)
    m('schotter', '#4a4744', 'beton', 0.7)
    m('schiene', '#9aa0a6', glanz=0.8, rau=0.3, metall=True)
    m('schwelle', '#3b3733', 'beton', 0.6)
    m('kabel', '#24262a', rau=0.7)
    m('noppen', '#f1c531', 'noppen', 0.3, laengs=False)
    m('kante', '#f4f2ec', glanz=0.3, rau=0.4)
    m('bronze', '#6f4c27', glanz=0.8, rau=0.32, metall=True)
    m('bronze_blank', '#e8b85a', glanz=1.0, rau=0.15, metall=True)
    m('gold', '#d9ab4c', glanz=0.9, rau=0.25, metall=True)
    m('eiche', '#8d5d34', glanz=0.4, rau=0.4)
    m('stahl', '#b9bec4', glanz=0.7, rau=0.3, metall=True)
    m('stahl_d', '#4b5057', glanz=0.4, rau=0.45)
    m('licht', '#fff3dc', leuchtet=1.5)
    m('licht_kalt', '#f3f8ff', leuchtet=1.4)
    # Wagen
    m('w_blech', '#dfe5ea', glanz=0.6, rau=0.3)
    m('w_blau', '#1f4f9c', glanz=0.6, rau=0.3)
    m('w_schwarz', '#15181d', glanz=0.9, rau=0.12)
    m('w_innen', '#eceff1', glanz=0.35, rau=0.45)
    m('w_grau', '#aeb6bd', glanz=0.25, rau=0.5)
    m('w_boden', '#6d757c', 'granit', 0.6, glanz=0.3, rau=0.4)
    m('w_sitz', '#2c62b0', 'gewebe', 0.06, glanz=0.08, rau=0.8)
    m('w_sitz_d', '#1d3f73', glanz=0.3, rau=0.5)
    m('w_griff', '#f0b41e', glanz=0.7, rau=0.25)
    m('w_unten', '#2a2c30', rau=0.8)
    m('w_rot', '#ff3b2a', leuchtet=1.3)
