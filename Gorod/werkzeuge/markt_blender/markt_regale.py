"""Plan „markt_regale“ – Regale, Kühlregal, Truhen, Obst- und Brotregal. Die übrigen Teile stehen als Schattengeber dabei (raum.umfeld)."""
import importlib

import licht
import raum
import stoffe

EIGENE = ['t_regale', 't_frische']
AUGEN = [(-9.9, -6.9, 10.6, 7.6)]
RASTER = 0.9
WELT = (0.10, 0.10, 0.10)


def bau():
    stoffe.alles()
    for name in EIGENE:
        importlib.import_module(name).bau()
    raum.umfeld(EIGENE)
    licht.setze()
