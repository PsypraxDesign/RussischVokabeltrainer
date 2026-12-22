"""Licht des Supermarkts – für alle drei Modelle dasselbe, damit sie zusammenpassen. Teile-Skripte setzen selbst keine Lichter."""
from raum import LAMPEN, LAMPE_Y
from werkstatt import flaechenlicht, person

WARM, TAG, KUEHL = (1.0, 0.87, 0.68), (0.86, 0.93, 1.0), (0.88, 0.95, 1.0)


def setze():
    for x, z in LAMPEN:
        flaechenlicht(x, LAMPE_Y - 0.17, z, 0.3, 0.3, (0, -1, 0), 34, WARM)
        flaechenlicht(x, LAMPE_Y + 0.17, z, 0.3, 0.3, (0, 1, 0), 7, WARM)
    flaechenlicht(2.8, 1.75, 8.3, 5.0, 1.6, (0, -0.1, -1), 70, TAG)                 # Schaufenster
    for x in (-2.0, 7.2):
        flaechenlicht(x, 1.3, 8.3, 2.4, 2.2, (0, -0.1, -1), 30, TAG)                # Türen
    flaechenlicht(-2.6, 1.95, -7.3, 7.8, 0.06, (0, -1, -0.25), 42, KUEHL)           # Kühlregal: Leiste unter der Haube
    for y, t in ((0.70, 0.5), (1.03, 0.46), (1.34, 0.42), (1.64, 0.38)):
        flaechenlicht(-2.6, y - 0.012, -7.96 + t, 7.8, 0.03, (0, -1, -0.5), 9, KUEHL)
    flaechenlicht(-10.55, 2.26, -0.5, 0.08, 10.8, (0.25, -1, 0), 120, WARM)         # Obstregal: Leiste unter dem Bord
    flaechenlicht(-8.6, 3.2, -0.5, 0.5, 10.8, (-1, -1.15, 0), 210, WARM)            # Strahler auf Obst und Gemüse
    flaechenlicht(6.8, 1.262, -6.0, 5.5, 0.05, (0, -1, 0.35), 34, WARM)             # Auslage der Theke
    flaechenlicht(1.6, 1.72, 2.95, 1.2, 0.05, (0, -1, -0.3), 12, WARM)               # Brotstand
    flaechenlicht(0, 3.42, 0, 20, 14, (0, -1, 0), 260, (1.0, 0.95, 0.88))           # sanfte Aufhellung
    person(6.6, -6.92, 0); person(8.02, 3.75, -1.571, 0.48); person(-8.9, -3.9, -1.571); person(0.5, -6.55, 3.1416)
    person(-2.9, 4.8, 0.43); person(-6.4, -3.0, 1.571); person(2.6, -6.3, 0)
