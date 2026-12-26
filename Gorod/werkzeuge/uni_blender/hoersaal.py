"""Plan „hoersaal“ (Modul vysotka): Hörsaal 1 hinter dem Foyer, Tageslicht von Norden, Kugelleuchten. Lagen: LIESMICH.md. Menschen zeichnet die App."""
import math

import stoffe
import t_hoersaal
from werkstatt import flaechenlicht, person

AUGEN = [(3.0, -12.4, 7.7, -5.8), (4.2, -5.5, 5.6, -3.0), (0.0, -4.6, 6.5, 2.0)]
RASTER = 0.8
MITTEL = 0.54
WELT = (0.05, 0.05, 0.06)
WARM, HIMMEL = (1.0, 0.86, 0.66), (0.86, 0.93, 1.0)


def bau():
    stoffe.alles(); t_hoersaal.bau()
    for m in t_hoersaal.FENSTER:
        flaechenlicht(m, 3.0, -13.1, 1.9, 2.5, (0, -0.25, 1), 260, HIMMEL)
    for x in (4.4, 7.4, 10.5, 13.2):
        for z in (-11.1, -7.2):
            flaechenlicht(x, 4.0, z, 0.8, 0.8, (0, -1, 0), 60, WARM)
            flaechenlicht(x, 4.45, z, 0.8, 0.8, (0, 1, 0), 14, WARM)
    flaechenlicht(4.9, 1.3, -5.2, 1.4, 2.3, (0, 0, -1), 25, WARM)                # Licht aus dem Foyer
    person(3.72, -7.65, math.pi / 2)
