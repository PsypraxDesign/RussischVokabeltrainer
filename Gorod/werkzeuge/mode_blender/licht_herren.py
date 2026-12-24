"""Licht der Herrenmode (für beide Modelle gleich)."""
from t_herren_huelle import LEUCHTER
from werkstatt import PROXYS, flaechenlicht, kiste, person, sonne

WARM, TAG = (1.0, 0.84, 0.63), (0.92, 0.96, 1.0)


def setze():
    sonne((-0.30, -0.92, -0.34), 2.6, (1.0, 0.93, 0.82))
    flaechenlicht(0, 7.0, 0, 16.5, 12.5, (0, -1, 0), 1500, TAG)
    flaechenlicht(0, 4.5, 0, 15.0, 11.0, (0, -1, 0), 330, (1.0, 0.95, 0.9))
    for x, z in LEUCHTER:
        flaechenlicht(x, 3.1, z, 0.45, 0.45, (0, -1, 0), 40, WARM)
    for x, b, y in ((-5.04, 2.4, 1.9), (-2.41, 2.1, 1.9)):
        flaechenlicht(x, y, -5.98, b, 0.04, (0, -1, -0.35), 16 * b, WARM); flaechenlicht(x, 3.3, -4.3, b, 0.3, (0, -0.65, -1), 26 * b, WARM)
    for x, b in ((1.6, 3.8), (6.45, 3.5)):
        flaechenlicht(x, 3.3, -4.3, b, 0.3, (0, -0.65, -1), 30 * b, WARM)
    flaechenlicht(6.6, 3.2, 0.4, 0.3, 1.6, (1, -0.9, 0), 40, WARM); flaechenlicht(-6.6, 3.2, 1.0, 0.3, 4.0, (-1, -0.8, 0), 70, WARM)
    for z in (-5.85, -4.7):
        flaechenlicht(-7.9, 2.15, z, 0.7, 0.7, (0, -1, 0), 14, WARM)
    for x, b in ((-6.55, 2.9), (-2.9, 2.8), (0.8, 3.0), (6.85, 2.3)):
        flaechenlicht(x, 2.1, 6.85, b, 2.6, (0, -0.1, -1), 24 * b, (1.0, 0.93, 0.8))
    flaechenlicht(4, 1.8, 6.85, 1.9, 3.4, (0, -0.1, -1), 50, (1.0, 0.93, 0.8))
    for p in ((-2.5, 1.1, 0.3), (6.35, -5.62, 0), (-6.5, -4.1, 1.0), (0.0, -3.0, 0.3), (3.6, -2.9, -0.5), (5.0, -1.3, -1.7), (8.16, 3.6, -1.571)):
        person(*p)
    kiste('proxy', -8.36, 0, -3.13, -8.04, 2.0, -2.27, r=0, liste=PROXYS)                 # Standspiegel (zeichnet die App)
