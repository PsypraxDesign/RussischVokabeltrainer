"""Ки́евская (blaue Linie, 1953): weißer Uralmarmor, bunte Kachelbänder mit Stickmuster, sechseckige Leuchter."""
from station import *  # noqa: F403


def deko(S):
    w.material('b_stick', '#ffffff', 'stickerei', 0.48, glanz=0.35, rau=0.3, laengs=False)
    w.material('b_gruen', '#4f7f5a', glanz=0.3, rau=0.5)
    gurte(S, xs=((-3.0, -2.7), (2.7, 3.0)), d=0.14)
    p = S.mitte
    K.rippe('b_stick', p, -2.58, -2.1, 0.03, kachel=0.48); K.rippe('b_stick', p, 2.1, 2.58, 0.03, kachel=0.48)
    for s in (0, 1):
        for zz, b in ((sp(-4.4, s), -1 if s else 1), (sp(-6.0, s), 1 if s else -1)):
            for x1, x2 in ((-2.78, -1.98), (1.98, 2.78)):
                kiste('b_stick', x1, 0.8, zz, x2, 2.24, zz + b * 0.02, r=0)
                tafel_rahmen(x1 - 0.06, x2 + 0.06, 0.74, 2.3, zz, b, 'gold', d=0.04, b=0.06)
    r, y = 0.75, 3.95                                            # Sechseck aus Messing mit Leuchtbändern
    for q in (r, r * 0.62):
        e = [(q * math.cos(math.pi / 3 * i), q * math.sin(math.pi / 3 * i)) for i in range(7)]
        rohr('gold', [(a, y, -9 + c) for a, c in e], 0.03, 6)
        for (a, c), (a2, c2) in zip(e, e[1:]):
            rohr('licht', [(a * 0.93 + a2 * 0.07, y + 0.07 + (0.12 if q < r else 0), -9 + c * 0.93 + c2 * 0.07), (a * 0.07 + a2 * 0.93, y + 0.07 + (0.12 if q < r else 0), -9 + c * 0.07 + c2 * 0.93)], 0.05, 8)
    for i in range(3):
        a = 2 * math.pi * i / 3
        rohr('gold', [(0, 5.25, -9), (r * math.cos(a), y, -9 + r * math.sin(a))], 0.012, 5)
    licht(0, y - 0.1, -9, 270, S, 1.0); flaechenlicht(0, y + 0.3, -9, 1, 1, (0, 1, 0), 80, S.waerme)
    seitenlicht(S, y=3.5, r=0.2, metall='gold', watt=95)


S = Stil(boden=('#97908a', 'schach', 1.2), streifen=('#6b2a26', 'granit', 0.6), pfeiler=('#f2eee6', 'marmor', 1.6), sockel=('#7a4a3a', 'marmor', 1.0), band=('#b06a4c', 'marmor', 1.0),
         wand=('#f6f0e2', 'fliese', 0.6), decke=('#fbf6ea', None, 1), scheitel_m=5.3, deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
