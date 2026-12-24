"""Ein Tunnelstück (6 m): Gusseisenringe, Kabel, Lampe, Gleis. Tunnelmitte z = 0."""
import math

import kit as K
import stoffe
import werkstatt as w
from werkstatt import flaeche, flaechenlicht, kiste, rohr

AUGEN = [(-2.8, -0.9, 2.8, 0.9)]
RASTER = 1.0
GROESSE = 512
SCHAU = 6.0
R, YM = 2.62, 0.75


def bau():
    stoffe.alles()
    a0 = math.asin((-1.15 - YM) / R)
    pts = [(R * math.cos(a0 + (math.pi - 2 * a0) * i / 26), YM + R * math.sin(a0 + (math.pi - 2 * a0) * i / 26)) for i in range(27)]
    K.schale('beton', pts, -3, 3, 2, kachel=2.0)
    for x in (-2.25, -0.75, 0.75, 2.25):
        K.rippe('beton', pts, x - 0.07, x + 0.07, 0.10)
    flaeche('schotter', -3, -1.85, 3, 1.85, -1.15)
    for i in range(8):
        x = -2.625 + 0.75 * i
        kiste('schwelle', x - 0.12, -1.16, -1.2, x + 0.12, -1.07, 1.2, r=0.01)
    for z in (-0.76, 0.76):
        kiste('schiene', -3, -1.07, z - 0.035, 3, -0.93, z + 0.035, r=0)
    kiste('noppen', -3, -0.95, 1.42, 3, -0.85, 1.55, r=0)
    for s in (-1, 1):
        for i in range(5):
            y = 0.35 + 0.13 * i
            z = s * (math.sqrt(R * R - (y - YM) ** 2) - 0.14)
            rohr('kabel', [(-3, y, z), (3, y, z)], 0.035, 6)
        z = s * (math.sqrt(R * R - (1.95 - YM) ** 2) - 0.16)
        kiste('licht', -0.28, 1.9, z - 0.05, 0.28, 2.0, z + 0.05, r=0.01)
        flaechenlicht(0, 1.93, z - s * 0.1, 0.5, 0.16, (0, -0.4, -s), 42, (1.0, 0.86, 0.62))
        for v in (-6, 6):
            flaechenlicht(v, 1.93, z - s * 0.1, 0.5, 0.16, (0, -0.4, -s), 42, (1.0, 0.86, 0.62))
