"""Комсомо́льская (rote Linie): hohe Säulen aus hellem, gelb-rosa Stein mit Bronzekapitellen, Majolika-Band."""
from station import *  # noqa: F403


def deko(S):
    saeulen(S, r=0.36, eckig=4 * 4, kapitell='bronze')
    gurte(S, xs=((-1.75, -1.25), (1.25, 1.75)), d=0.1)
    for s in (0, 1):                                            # Brüstungsgitter der Galerie über den Säulen
        for z in (-4.5, -5.9):
            zz = sp(z, s)
            for y in (3.02, 3.42):
                rohr('bronze', [(X1, y, zz), (X2, y, zz)], 0.02, 5)
            for i in range(20):
                x = X1 + 0.15 + 0.3 * i
                rohr('bronze', [(x, 3.02, zz), (x, 3.42, zz)], 0.009, 4)
    leuchter(S, 0, -9, 3.85, 4.95, r=0.6, arme=8, watt=210)
    seitenlicht(S, y=3.6, r=0.2, metall='bronze', watt=90)


S = Stil(typ='saeule', boden=('#c1a78c', 'schach', 1.2), streifen=('#5b4a3c', 'granit', 0.6), pfeiler=('#dcb795', 'marmor', 1.2), sockel=('#6b5546', 'granit', 0.6), band=('#b98a5f', 'marmor', 1.0),
         wand=('#f3e6cb', 'fliese', 0.6), decke=('#fbf5e8', None, 1), scheitel_m=5.4, deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
