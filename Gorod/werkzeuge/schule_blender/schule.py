"""Plan „schule“ (Modul shkola): Klassenzimmer einer 1. Klasse, sonniger Septembermorgen, Sonne durch die drei Westfenster. Lagen: LIESMICH.md.
Tafelbild (Unterricht), Lehrerin, Kinder, Zifferblatt und Aussicht zeichnet die App (module/shkola/raum3d.js)."""
import importlib

import stoffe
from werkstatt import flaechenlicht, person, sonne

TEILE = ['t_klassenraum', 't_schulmoebel']
AUGEN = [(-4.0, -3.2, 4.0, 3.2)]
RASTER = 0.45
WELT = (0.1, 0.1, 0.105)
X1, X2, Z1, Z2, H = -4.6, 4.6, -3.8, 3.8, 3.3
WARM, HIMMEL = (1.0, 0.88, 0.7), (0.83, 0.92, 1.0)
# Kinder auf den Bänken (Blick nach Norden): Schattengeber
KINDER = [(-3.0, -0.22), (-0.45, -0.22), (0.95, 1.18), (-2.4, 1.18), (1.55, -0.22), (-1.05, 2.58)]


def bau():
    stoffe.alles()
    for name in TEILE:
        importlib.import_module(name).bau()
    licht()


def licht():
    sonne((0.8, -0.62, 0.12), 5.0, (1.0, 0.9, 0.74))
    for z in (-2.2, 0.0, 2.2):
        flaechenlicht(X1 - 0.4, 1.85, z, 1.5, 1.8, (1, -0.15, 0), 95, HIMMEL)      # Himmel vor den Fenstern
    for x in (-2.7, 0.0, 2.7):
        for z in (-1.5, 1.7):
            flaechenlicht(x, 2.55, z, 0.34, 0.34, (0, -1, 0), 17, WARM)            # Kugellampen
    flaechenlicht(0.25, 2.62, -3.35, 2.8, 0.06, (0, -1, -0.45), 26, WARM)          # Tafelleuchte
    flaechenlicht(0, 3.22, 0, 8.4, 6.8, (0, -1, 0), 150, (1.0, 0.96, 0.9))         # sanfte Aufhellung
    person(2.05, -3.15, 0.0)
    for x, z in KINDER:
        person(x, z, 3.1416, 0.42)
