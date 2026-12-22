"""Plan „wohnzimmer“ (Modul gostinaya): Winterabend mit Lampenlicht und Kaminfeuer. Lagen: LIESMICH.md – die Klickflächen in
module/gostinaya/raum3d.js hängen daran. Bild des Fernsehers, Sendungs-Hüllen, Feuer, Zifferblatt, Pendel und Winteraussicht zeichnet die App."""
import importlib

import stoffe
from werkstatt import flaechenlicht

TEILE = ['t_raum', 't_fernsehwand', 't_sitzgruppe', 't_kaminecke', 't_klavier']
AUGEN = [(0.3, -5.0, 6.1, -0.3)]
RASTER = 0.42
WELT = (0.035, 0.037, 0.045)
X1, X2, Z1, Z2, H = 0.0, 6.4, -5.6, 0.0, 2.75
WARM, GLUT, BLAU = (1.0, 0.82, 0.6), (1.0, 0.5, 0.2), (0.45, 0.6, 1.0)


def bau():
    stoffe.alles()
    for name in TEILE:
        importlib.import_module(name).bau()
    licht()


def licht():
    flaechenlicht(3.2, 2.16, -2.55, 0.7, 0.7, (0, -1, 0), 62, WARM)               # Kronleuchter nach unten …
    flaechenlicht(3.2, 2.42, -2.55, 0.8, 0.8, (0, 1, 0), 26, WARM)                # … und an die Decke
    flaechenlicht(6.05, 1.47, -1.62, 0.28, 0.28, (0, -1, 0), 15, WARM)            # Stehlampe
    flaechenlicht(6.05, 1.78, -1.62, 0.2, 0.2, (0, 1, 0), 9, WARM)
    flaechenlicht(5.95, 0.36, -3.15, 0.8, 0.45, (-1, 0.12, 0), 34, GLUT)          # Kaminfeuer
    flaechenlicht(-0.3, 1.55, -2.9, 1.5, 1.3, (1, -0.15, 0), 30, BLAU)             # blaue Stunde vor dem Fenster
    flaechenlicht(3.2, 1.5, -5.4, 2.0, 1.1, (0, -0.1, 1), 12, (0.7, 0.85, 1.0))    # Schein des Fernsehers
    flaechenlicht(3.2, 2.7, -2.8, 5.6, 4.8, (0, -1, 0), 46, (1.0, 0.92, 0.8))      # sanfte Aufhellung: alles bleibt gut zu erkennen
