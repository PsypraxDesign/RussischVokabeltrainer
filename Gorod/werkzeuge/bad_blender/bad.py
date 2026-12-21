"""Plan „bad“: das Bad im Wohnhaus (Modul vannaya) – Hülle, Wanne, Dusche, Waschtisch, Kosmetik, Westwand – samt Licht.
Jedes Teile-Skript t_<name>.py baut eine Gruppe von Dingen; Lagen und Maße stehen in LIESMICH.md (die Klickflächen in
module/vannaya/raum3d.js hängen daran). Alles ist fest: die App zeichnet im Bad nichts selbst."""
import importlib

import stoffe
from werkstatt import flaechenlicht

TEILE = ['t_huelle', 't_wanne', 't_dusche', 't_waschtisch', 't_kosmetik', 't_westwand']

AUGEN = [(0.35, -3.05, 3.45, -0.3)]           # wo man steht: der freie Boden des Bades
RASTER = 0.35
WELT = (0.05, 0.055, 0.06)
WARM = (1.0, 0.9, 0.76)

X1, X2, Z1, Z2, H = 0.0, 3.8, -3.4, 0.0, 2.6


def bau():
    stoffe.alles()
    for name in TEILE:
        try:
            modul = importlib.import_module(name)
        except ModuleNotFoundError:
            print('fehlt noch:', name)
            continue
        modul.bau()
    licht()


def licht():
    # Tageslicht durch das Milchglasfenster über der Wanne (weich, von draußen)
    flaechenlicht(0.95, 1.75, Z1 - 0.15, 1.0, 0.8, (0, -0.1, 1), 55, stoffe.HIMMEL)
    # Deckenleuchte in der Mitte, Lichtleiste über dem Spiegel
    flaechenlicht(1.9, H - 0.06, -1.7, 0.42, 0.42, (0, -1, 0), 42, WARM)
    flaechenlicht(X2 - 0.15, 1.93, -1.4, 0.3, 0.3, (-0.5, -1, 0), 14, WARM)
    # sanfte Aufhellung von der Decke, damit Ecken und Dusche nicht absaufen
    flaechenlicht(1.9, H - 0.04, -1.7, 3.2, 3.0, (0, -1, 0), 34, (1.0, 0.97, 0.92))
