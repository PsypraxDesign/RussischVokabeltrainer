"""Ми́нская (2017): moderne Säulenhalle, kühles Weiß, blaue Säulen, Lichtlinien."""
from station import *  # noqa: F403


def deko(S):
    for s in (0, 1):
        for x in (-1.5, 1.5):
            z = sp(-5.2, s)
            dreh('b_pfeiler', [(0.36, 0.0), (0.36, KAMPF - 0.42)], x, 0, z, 28)
            dreh('stahl', [(0.375, 0.0), (0.375, 0.12), (0.365, 0.13)], x, 0, z, 28)
            dreh('stahl', [(0.372, 0), (0.372, 0.05)], x, 2.3, z, 28)
        leiste(S, sp(-2.9, s), 4.22, b=0.14, watt=150)
    for i in range(3):                                          # schräge Lichtlinien an der Decke
        x = -2 + 2 * i
        rohr('licht_kalt', [(x - 0.7, 4.72, -10.3), (x + 0.7, 4.72, -7.7)], 0.05, 6)
    licht(0, 4.6, -9, 330, S, 2.4)


S = Stil(typ='saeule', boden=('#c7cacd', 'platten', 1.2), streifen=('#33506f', 'granit', 0.6), pfeiler=('#2f5f94', None, 1), sockel=('#50565d', 'granit', 0.6), band=('#33506f', 'granit', 0.6),
         wand=('#e4e8eb', 'platten', 1.2), decke=('#f6f8f9', None, 1), waerme=(0.95, 0.98, 1.0), deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
