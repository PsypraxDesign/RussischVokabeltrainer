"""Парк Побе́ды (2003): glatte Pfeiler, warmer rotbrauner Stein auf der einen, grauer auf der anderen Fläche, Lichtbänder."""
from station import *  # noqa: F403


def deko(S):
    w.material('b_warm', '#a5552f', 'marmor', 1.4, glanz=0.8, rau=0.12, laengs=False)
    for s in (0, 1):
        for zz, b in ((sp(-4.4, s), -1 if s else 1), (sp(-6.0, s), 1 if s else -1)):
            for x1, x2 in ((X1, -1.57), (1.57, X2)):
                kiste('b_warm', x1, 0.34, zz - 0.022, x2, 2.62, zz + 0.022, r=0)
                kiste('stahl', x1, 2.62, zz - 0.03, x2, 2.68, zz + 0.03, r=0)
        leiste(S, sp(-2.9, s), 4.2, b=0.22, watt=150)
    leiste(S, -7.5, 4.05, b=0.16, watt=150); leiste(S, -10.5, 4.05, b=0.16, watt=150)
    gurte(S, xs=((-3.0, -2.8), (2.8, 3.0)), d=0.06)
    baenke(S, 'stahl_d')


S = Stil(bogen=False, boden=('#b9ada3', 'schach', 1.2), streifen=('#6a2f1e', 'granit', 0.6), pfeiler=('#b3b6ba', 'marmor', 1.4), sockel=('#3a3b40', 'granit', 0.6), band=('#a5552f', 'marmor', 1.2),
         wand=('#d9dbdd', 'platten', 1.2), decke=('#f6f6f4', None, 1), waerme=(1.0, 0.97, 0.92), deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
