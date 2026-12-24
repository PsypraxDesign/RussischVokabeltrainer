"""Пло́щадь Револю́ции: rot-schwarze Marmorbögen, in jeder Ecke eine Bronzefigur (Grenzsoldat mit Hund, Matrosin mit Buch)."""
from station import *  # noqa: F403


def soldat(x, z, b, v):
    """Kniender Grenzsoldat; b = Blick (+1 Süden), v = Seite des Hundes."""
    m = 'bronze'
    Y = 0.46
    dreh(m, [(0.14, 0.24), (0.17, 0.40), (0.2, 0.62), (0.17, 0.74), (0.07, 0.82)], x, Y, z, 12, scharf=80)            # Mantel
    dreh(m, [(0.26, 0.0), (0.24, 0.1), (0.15, 0.26)], x, Y, z, 12, scharf=80)
    kugel(m, 0.098, x, Y + 0.94, z + b * 0.02, 1.18, 12, 8)
    dreh(m, [(0.125, 0.0), (0.12, 0.03), (0.1, 0.07), (0.02, 0.17), (0.0, 0.2)], x, Y + 0.97, z, 12)                    # Budjonny-Mütze
    rohr(m, [(x - v * 0.19, Y + 0.7, z), (x - v * 0.27, Y + 0.45, z + b * 0.08), (x - v * 0.1, Y + 0.38, z + b * 0.22)], 0.05, 7, rund=0.06)
    rohr(m, [(x + v * 0.19, Y + 0.7, z), (x + v * 0.3, Y + 0.5, z + b * 0.06), (x + v * 0.34, Y + 0.42, z + b * 0.16)], 0.05, 7, rund=0.06)
    rohr(m, [(x - v * 0.1, Y + 0.26, z), (x - v * 0.12, Y + 0.3, z + b * 0.26), (x - v * 0.12, Y + 0.02, z + b * 0.27)], 0.075, 8, rund=0.08)
    rohr(m, [(x - v * 0.02, Y + 0.38, z + b * 0.25), (x - v * 0.2, Y + 1.2, z + b * 0.1)], 0.014, 6)                    # Gewehr
    # Hund: sitzt daneben, die Schnauze ist blank gerieben
    hx, hz = x + v * 0.38, z + b * 0.1
    dreh(m, [(0.05, 0.0), (0.13, 0.04), (0.14, 0.18), (0.1, 0.36), (0.085, 0.46)], hx, Y, hz, 10, scharf=80)
    for d in (-0.05, 0.05):
        rohr(m, [(hx + d, Y + 0.32, hz + b * 0.06), (hx + d, Y + 0.02, hz + b * 0.13)], 0.03, 6)
        dreh(m, [(0.03, 0), (0.022, 0.05), (0.0, 0.1)], hx + d * 1.1, Y + 0.6, hz - b * 0.01, 6)
    kugel(m, 0.085, hx, Y + 0.55, hz + b * 0.03, 0.95, 10, 7)
    rohr(m, [(hx, Y + 0.54, hz + b * 0.06), (hx, Y + 0.51, hz + b * 0.17)], 0.042, 8)
    rohr('bronze_blank', [(hx, Y + 0.512, hz + b * 0.165), (hx, Y + 0.506, hz + b * 0.205)], 0.043, 8)


def leserin(x, z, b, v):
    m = 'bronze'
    Y = 0.46
    dreh(m, [(0.24, 0.0), (0.25, 0.18), (0.2, 0.32), (0.13, 0.42), (0.17, 0.6), (0.17, 0.72), (0.06, 0.8)], x, Y, z, 12, scharf=80)
    rohr(m, [(x - 0.09, Y + 0.3, z), (x - 0.1, Y + 0.32, z + b * 0.27), (x - 0.1, Y + 0.02, z + b * 0.28)], 0.07, 8, rund=0.07)
    rohr(m, [(x + 0.09, Y + 0.3, z), (x + 0.1, Y + 0.32, z + b * 0.27), (x + 0.1, Y + 0.02, z + b * 0.28)], 0.07, 8, rund=0.07)
    kugel(m, 0.095, x, Y + 0.92, z + b * 0.03, 1.15, 12, 8); kugel(m, 0.1, x, Y + 0.95, z - b * 0.03, 1.0, 10, 7)
    for d in (-1, 1):
        rohr(m, [(x + d * 0.18, Y + 0.68, z), (x + d * 0.24, Y + 0.46, z + b * 0.05), (x + d * 0.08, Y + 0.47, z + b * 0.22)], 0.043, 7, rund=0.05)
    w.drehe(kiste(m, x - 0.15, Y + 0.48, z + b * 0.22, x + 0.15, Y + 0.51, z + b * 0.22 + b * 0.2, r=0.006), (x, Y + 0.48, z + b * 0.22), 'x', -b * 28)


def deko(S):
    gurte(S, d=0.1)
    for s in (0, 1):
        for z, b in ((-4.42, 1), (-5.98, -1)):
            zz, b = sp(z, s), (-b if s else b)
            for i, x in enumerate((-2.12, 2.12)):
                v = -1 if x > 0 else 1
                kiste('b_sockel', x - 0.48, 0, zz, x + 0.5, 0.46, zz + b * 0.62, r=0.012)
                (soldat if (i + s + (z < -5)) % 2 else leserin)(x, zz + b * 0.3, b, v)
        for x1, x2 in ((-1.72, -1.6), (1.6, 1.72)):             # helle Bogenkanten
            for zz, b in ((sp(-4.4, s), -1 if s else 1), (sp(-6.0, s), 1 if s else -1)):
                kiste('b_band', x1, 0, zz, x2, 1.95, zz + b * 0.035, r=0.008)
    leuchter(S, 0, -9, 3.9, 4.95, r=0.5, arme=6, watt=210)
    seitenlicht(S, y=3.5, r=0.19, metall='bronze', watt=95)


S = Stil(boden=('#9a8f86', 'schach', 1.2), streifen=('#3a1512', 'granit', 0.6), pfeiler=('#8c2f27', 'marmor', 1.2), sockel=('#2a2426', 'granit', 0.6), band=('#d9b98a', 'marmor', 1.0),
         wand=('#eee6d8', 'fliese', 0.6), decke=('#f6f0e4', None, 1), deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
