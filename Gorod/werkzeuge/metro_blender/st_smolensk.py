"""Смоле́нская (blaue Linie, 1953): weißer Marmor, Säulenpaare an den Pfeilern, hohe Kronleuchter."""
from station import *  # noqa: F403


def deko(S):
    gurte(S, xs=((-3.0, -2.6), (2.6, 3.0)), d=0.12)
    for j in (6, 12, 18):
        K.laengs('b_decke', S.mitte, j, X1, X2, 0.14, 0.07)
    for s in (0, 1):
        for zz, b in ((sp(-4.4, s), -1 if s else 1), (sp(-6.0, s), 1 if s else -1)):
            for x in (-1.92, 1.92):
                z = zz + b * 0.1
                kiste('b_sockel', x - 0.2, 0, zz, x + 0.2, 0.4, zz + b * 0.3, r=0.01)
                dreh('b_pfeiler', [(0.16, 0.4), (0.16, 0.46), (0.135, 0.52), (0.12, 2.42), (0.17, 2.52), (0.17, 2.6)], x, 0, z, 16)
            tafel_rahmen(-2.98, -2.22, 0.7, 2.3, zz, b, 'gold', d=0.02, b=0.025); tafel_rahmen(2.22, 2.98, 0.7, 2.3, zz, b, 'gold', d=0.02, b=0.025)
    leuchter(S, 0, -9, 3.9, 5.2, r=0.7, arme=10, metall='gold', watt=270)
    seitenlicht(S, y=3.5, r=0.2, metall='gold', watt=95)


S = Stil(boden=('#77716e', 'schach', 1.2), pfeiler=('#f6f3ee', 'marmor', 1.8), sockel=('#4a4446', 'granit', 0.6), band=('#b9b2a8', 'marmor', 1.0), wand=('#f5f2ea', 'fliese', 0.6),
         decke=('#fbf8f0', None, 1), scheitel_m=5.3, deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
