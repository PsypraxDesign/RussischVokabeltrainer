"""Университе́т (1959): schlichte, rechteckige Pfeiler aus weißem Marmor, geflieste Gleiswände, Lichtschalen."""
from station import *  # noqa: F403


def deko(S):
    gurte(S, d=0.07)
    schale_hoch(S, 0, -9, 3.55, oben=4.95, r=0.46, watt=170)
    seitenlicht(S, y=3.5, r=0.19, metall='stahl', watt=85)
    baenke(S)
    for s in (0, 1):
        for zz, b in ((sp(-4.4, s), -1 if s else 1), (sp(-6.0, s), 1 if s else -1)):     # flache Lisenen auf den Pfeilern
            for x in (-2.7, -2.25, 2.19, 2.64):
                kiste('b_band', x, 0.34, zz, x + 0.06, 2.55, zz + b * 0.02, r=0.004)


S = Stil(bogen=False, boden=('#b79a86', 'schach', 1.2), streifen=('#5a3a32', 'granit', 0.6), pfeiler=('#f1eee8', 'marmor', 1.6), sockel=('#4a4446', 'granit', 0.6),
         band=('#cfc8bc', 'marmor', 1.0), wand=('#e9e2d2', 'fliese', 0.6), deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
