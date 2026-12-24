"""Licht der Damenmode (für beide Modelle gleich): Himmel und Sonne durch das Glasdach, Kronleuchter, Leuchtleisten, Galerie im Süden."""
from t_damen_huelle import LEUCHTER
from werkstatt import PROXYS, flaechenlicht, kiste, person, sonne

WARM, TAG = (1.0, 0.86, 0.68), (0.93, 0.96, 1.0)


def setze():
    sonne((-0.30, -0.92, -0.34), 1.7, (1.0, 0.93, 0.82))
    flaechenlicht(0, 6.9, 0, 13.0, 9.2, (0, -1, 0), 520, TAG)
    flaechenlicht(0, 4.0, 0, 14.0, 10.0, (0, -1, 0), 130, (1.0, 0.95, 0.9))
    for x, z in LEUCHTER:
        flaechenlicht(x, 3.36, z, 0.6, 0.6, (0, -1, 0), 26, WARM); flaechenlicht(x, 3.75, z, 0.5, 0.5, (0, 1, 0), 10, WARM)
    for x, b in ((-3.8, 3.8), (0.29, 2.6), (3.81, 3.6)):          # Leisten und Strahler der Nischen
        flaechenlicht(x, 2.05, -5.95, b, 0.04, (0, -1, -0.35), 8 * b, WARM); flaechenlicht(x, 3.4, -4.2, b, 0.3, (0, -0.55, -1), 7 * b, WARM)
    flaechenlicht(7.96, 2.11, -3.75, 0.04, 3.5, (0.35, -1, 0), 28, WARM); flaechenlicht(6.1, 3.4, -3.75, 0.3, 3.5, (1, -0.55, 0), 26, WARM)
    flaechenlicht(-5.9, 3.2, 2.7, 0.3, 4.4, (-1, -0.75, 0), 30, WARM)                       # Regal
    for z in (-5.75, -4.6, -3.45):
        flaechenlicht(-7.9, 2.15, z, 0.7, 0.7, (0, -1, 0), 9, WARM)                         # in den Kabinen
    for x in (-5.2, 5.2):
        flaechenlicht(x, 2.1, 6.85, 5.0, 2.6, (0, -0.1, -1), 45, (1.0, 0.93, 0.8))
    flaechenlicht(0, 1.8, 6.85, 2.9, 3.4, (0, -0.1, -1), 30, (1.0, 0.93, 0.8))
    flaechenlicht(2.05, 1.78, 5.95, 0.8, 0.3, (0, -1, 0), 6, WARM)
    for p in ((0.3, 0.1, 0, 0.0), (-5.3, -0.7, 1.2, 0), (7.82, 3.8, -1.571, 0), (3.7, 5.4, 3.14, 0), (-4.9, 4.6, 0.5, 0), (-2.0, -4.5, 0.5, 0), (-2.4, 4.1, 2.7, 0)):
        person(*p[:3])
    person(1.9, 1.2, -0.5)                                                               # Katja (Kind)
    kiste('proxy', -8.3, 0, -2.6, -7.95, 2.0, -1.6, r=0, liste=PROXYS)                    # Standspiegel (zeichnet die App)
