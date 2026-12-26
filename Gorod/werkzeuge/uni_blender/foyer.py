"""Plan „foyer“ (Modul universitet): Eingangshalle der Lomonossow-Universität, Wintervormittag, Sonne durch die Südfenster. Lagen: LIESMICH.md.
Menschen zeichnet die App (werkzeuge/universitet/flaechen.py: FIGUREN)."""
import importlib
import math

import stoffe
from werkstatt import flaechenlicht, person, sonne

TEILE = ['t_foyer', 't_foyer_moebel']
AUGEN = [(-6.6, -4.4, 6.6, 2.6), (-6.6, 3.4, 6.6, 4.6), (4.2, -7.5, 5.6, -5.1), (3.2, -9.5, 7.6, -7.0), (-6.2, -6.0, -5.2, -5.5)]
RASTER = 0.8
MITTEL = 0.54          # entspricht der üblichen Belichtung 0,8; mit MITTEL füllt backen.py die schwarzen Säume an Leisten
WELT = (0.05, 0.05, 0.06)
WARM, HIMMEL = (1.0, 0.85, 0.63), (0.80, 0.90, 1.0)
LEUCHTER = [(0, -2.2), (0, 1.6)]


def bau():
    stoffe.alles()
    for name in TEILE:
        importlib.import_module(name).bau()
    licht()


def licht():
    sonne((-0.42, -0.62, -0.75), 6.0, (1.0, 0.88, 0.70))
    for x in (-4.6, 4.6):
        flaechenlicht(x, 2.4, 5.3, 1.7, 2.8, (0, -0.2, -1), 190, HIMMEL)         # Himmel vor den Fenstern
    flaechenlicht(0, 1.5, 5.3, 1.9, 2.3, (0, -0.1, -1), 90, HIMMEL)              # verglaste Eingangstür
    for x, z in LEUCHTER:
        flaechenlicht(x, 3.35, z, 1.1, 1.1, (0, -1, 0), 150, WARM)
        flaechenlicht(x, 3.75, z, 1.1, 1.1, (0, 1, 0), 60, WARM)
    for x in (-5, 5):
        for z in (-2.4, 1.4):
            flaechenlicht(x, 4.9, z, 1.6, 1.6, (0, -1, 0), 55, WARM)             # Seitenschiffe
    flaechenlicht(0, 4.9, -7.3, 2.6, 2.0, (0, -1, 0), 120, WARM)                 # Treppenhaus
    flaechenlicht(-8.3, 2.75, -1.1, 1.4, 3.6, (0, -1, 0), 60, WARM)              # Garderobe
    flaechenlicht(4.9, 1.3, -5.35, 1.4, 2.3, (0, 0, 1), 35, (1.0, 0.93, 0.82))    # Licht aus dem Hörsaal
    person(4.3, 3.85, math.pi)
    person(5.9, -1.9, 2.3)
    person(6.5, 1.0, -math.pi / 2, 0.45)
    person(-7.75, -0.4, math.pi / 2)
