"""Gemeinsames für alle Teile des Supermarkts (GUM-Gastronom): Maße, Lampenplätze, Umfeld fürs Backen. App-Koordinaten: x Ost, y hoch, z Süd (Norden = −z)."""
import importlib

import bpy

import werkstatt as w

X1, X2, Z1, Z2, H = -11.0, 11.0, -8.0, 8.0, 3.5
# Süden: Eingang (x −3,3 … −0,7), Schaufenster (0,2 … 5,4, y 0,9 … 2,6), Ausgang (5,9 … 8,5); Türhöhe 2,5
EINGANG, SCHAUFENSTER, AUSGANG, TUER_H = (-3.3, -0.7), (0.2, 5.4, 0.9, 2.6), (5.9, 8.5), 2.5
BAND = (2.56, 3.02)                                   # grünes Schriftband rundum (y)
LAMPEN = [(x, z) for x in (-8.4, -5.2, -2.2, 0.9, 4.1, 8.3) for z in (-5.2, -1.7, 1.8, 5.5)]     # Kugelleuchten
LAMPE_Y = 3.02                                        # Mitte der Glaskugel (r 0,15)
ALLE_TEILE = ['t_markthalle', 't_regale', 't_frische', 't_tresen']


def umfeld(eigene):
    """Alle übrigen Teile mitbauen – nur als Schattengeber (PROXYS), nicht im Modell. Fehlt ein Teil noch, wird es übergangen."""
    for name in ALLE_TEILE:
        if name in eigene:
            continue
        try:
            teil = importlib.import_module(name)
        except ModuleNotFoundError as e:
            print('Umfeld fehlt noch:', name, e); continue
        a, b = len(w.TEILE), len(w.LEUCHTEN)
        teil.bau()
        w.PROXYS.extend(w.TEILE[a:]); del w.TEILE[a:]
        for o in w.LEUCHTEN[b:]:
            bpy.data.objects.remove(o)
        del w.LEUCHTEN[b:]
