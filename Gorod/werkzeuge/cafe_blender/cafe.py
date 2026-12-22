"""Plan „cafe“: Café am Roten Platz, sonniger Nachmittag – die Sonne fällt durch Fenster und Ladentür im Westen. Lagen: LIESMICH.md.
Kellnerin, Gast, Kreideschrift, Zifferblatt, Aussicht und alles Aufgetischte stellt die App hin (module/cafe/raum3d.js)."""
import importlib

import stoffe
from werkstatt import flaechenlicht, material, sonne

TEILE = ['t_huelle', 't_theke', 't_moebel']
AUGEN = [(0.3, -3.95, 6.4, -0.5), (6.0, -5.7, 6.9, -4.2)]
RASTER = 0.5
WELT = (0.09, 0.09, 0.095)
WARM, HIMMEL = (1.0, 0.84, 0.62), (0.82, 0.91, 1.0)


def bau():
    stoffe.alles()
    for name in TEILE:
        importlib.import_module(name).bau()
    licht()


def licht():
    sonne((0.78, -0.5, -0.3), 5.5, (1.0, 0.88, 0.7))
    flaechenlicht(-0.4, 1.65, -3.35, 2.4, 1.7, (1, -0.12, 0), 130, HIMMEL)         # Himmel vor dem Fenster
    flaechenlicht(-0.4, 1.5, -1.0, 0.7, 1.2, (1, -0.12, 0), 22, HIMMEL)           # … und vor der Ladentür
    for x, z, y, w in ((3.3, -2.25, 2.14, 15), (2.8, -4.45, 2.22, 15), (3.75, -4.45, 2.22, 15), (4.6, -4.45, 2.22, 15)):
        flaechenlicht(x, y, z, 0.24, 0.24, (0, -1, 0), w, WARM)                   # Hängelampen
    for z in (-3.92, -2.4, -0.7):
        flaechenlicht(7.06, 2.1, z, 0.12, 0.12, (-0.4, 1, 0), 5, WARM)            # Wandlampen
    flaechenlicht(3.75, 1.9, -4.95, 3.4, 0.3, (0, 0.25, -1), 16, WARM)            # Wandbord und Tapete hinter der Theke
    flaechenlicht(3.85, 0.905, -4.25, 1.6, 0.05, (0, -1, -0.5), 9, (1.0, 0.92, 0.78))      # Licht in der Auslage
    flaechenlicht(3.6, 3.04, -3.0, 6.2, 5.0, (0, -1, 0), 165, (1.0, 0.95, 0.87))   # sanfte Aufhellung: alles bleibt gut zu erkennen
