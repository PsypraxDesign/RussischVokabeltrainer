"""Plan „markt_halle“ – Baukörper: Boden, Wände, Decke, Lampen, Türen, Schilder. Die übrigen Teile stehen als Schattengeber dabei (raum.umfeld)."""
import importlib

import licht
import raum
import stoffe

EIGENE = ['t_markthalle']
AUGEN = [(-9.9, -6.9, 10.6, 7.6)]
RASTER = 0.9
WELT = (0.10, 0.10, 0.10)


def bau():
    stoffe.alles()
    for name in EIGENE:
        importlib.import_module(name).bau()
    raum.umfeld(EIGENE)
    licht.setze()
