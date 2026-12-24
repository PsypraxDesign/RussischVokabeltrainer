"""Кра́сные Воро́та: dunkelroter Marmor mit Nischen, helle Kassetten."""
from station import *  # noqa: F403


def deko(S):
    kassetten(S, nx=4, jede=3, d=0.13, b=0.2)
    for s in (0, 1):                                            # Nischen in den Pfeilern (heller Rahmen, dunkle Tiefe)
        for z, b in ((-4.4, 1), (-6.0, -1)):
            b = -b if s else b
            for x in (-2.36, 2.36):
                kiste('b_band', x - 0.36, 0.6, sp(z, s), x + 0.36, 2.35, sp(z, s) + b * 0.03, r=0.004)
                tafel_rahmen(x - 0.44, x + 0.44, 0.52, 2.43, sp(z, s), b, 'b_sockel', d=0.06, b=0.09)
    schale_hoch(S, 0, -9, 3.95, r=0.5, metall='bronze', watt=190, oben=4.98)
    seitenlicht(S, y=3.5, r=0.18, metall='bronze', watt=85)


S = Stil(boden=('#a5584a', 'schach', 1.2), streifen=('#5a2620', 'granit', 0.6), pfeiler=('#a03c30', 'marmor', 1.4), sockel=('#e3cfae', 'marmor', 1.0), band=('#74261f', 'marmor', 1.0),
         wand=('#f2ead9', 'fliese', 0.6), decke=('#faf3e2', None, 1), deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
