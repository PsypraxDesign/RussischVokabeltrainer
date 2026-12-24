"""Чи́стые пруды́: Säulenhalle aus graublauem Marmor."""
from station import *  # noqa: F403


def deko(S):
    kassetten(S, nx=3, jede=4, d=0.07, b=0.2)
    saeulen(S, r=0.34, eckig=8)
    kugellampe(S, 0, -9, 3.8, 4.95, r=0.24, metall='stahl', watt=170)
    seitenlicht(S, y=3.5, r=0.17, metall='stahl', watt=80)


S = Stil(typ='saeule', boden=('#8d949c', 'schach', 1.2), pfeiler=('#8796a6', 'marmor', 1.0), sockel=('#3c434c', 'granit', 0.6), band=('#5f7186', 'marmor', 1.0),
         wand=('#e6eaec', 'fliese', 0.6), waerme=(1.0, 0.96, 0.9), deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
