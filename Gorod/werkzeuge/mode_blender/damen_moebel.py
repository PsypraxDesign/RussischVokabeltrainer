"""Plan „damen_moebel“ (siehe LIESMICH.md). Der andere Teil des Ladens steht als Schattengeber dabei."""
import importlib

import licht_damen
import raum
import stoffe

AUGEN = [(-7.6, -5.4, 7.6, 5.9)]
RASTER = 1.25
WELT = (0.12, 0.12, 0.12)


def bau():
    stoffe.alles()
    importlib.import_module('t_damen_moebel').bau()
    raum.entflimmern()
    raum.umfeld('t_damen_huelle')
    licht_damen.setze()
