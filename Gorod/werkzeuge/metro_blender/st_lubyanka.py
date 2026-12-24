"""Лубя́нка: glatter weißer Marmor, dunkle Sockel, schlichtes Gewölbe mit flachen Gurten."""
from station import *  # noqa: F403


def deko(S):
    gurte(S, d=0.12)
    leiste(S, -7.0, 3.55, b=0.1, watt=70, fassung='b_gesims', mat='licht'); leiste(S, -11.0, 3.55, b=0.1, watt=70, fassung='b_gesims', mat='licht')
    schale_hoch(S, 0, -9, 4.05, r=0.5, metall='stahl', watt=170, oben=4.98)
    seitenlicht(S, schale_hoch, y=3.65, r=0.36, metall='stahl', watt=95)
    baenke(S)


S = Stil(boden=('#8f8a86', 'schach', 1.2), pfeiler=('#f4f2ee', 'marmor', 2.0), sockel=('#2f2f33', 'granit', 0.6), band=('#33343a', 'granit', 0.6), wand=('#f3f0ea', 'fliese', 0.6), deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
