"""Plan „bahnsteig“: Bahnsteig mit Dach, Fassade, Gleisen; der Zug wirft nur Schatten."""
import math

import stoffe
import t_bahnsteig
import t_lok
import t_wagen
from werkstatt import WARM, flaechenlicht, person

AUGEN = [(-19.6, -5.55, 19.6, -0.7), (-2.6, 0.3, 2.6, 11)]
RASTER = 0.9
WELT = stoffe.DRAUSSEN
GROB = {'gelaende': 0.04, 'schotter': 0.25, 'schwelle': 0.4, 'schiene': 0.3}


def bau():
    t_bahnsteig.bau()
    stoffe.nur_schatten(t_wagen.bau, t_lok.bau, stoffe.hallenwand)
    person(2.7, -5.2, 0); person(-13, -3.6, math.pi); person(10, -1.3, math.pi, 0.45)
    stoffe.vormittag()
    flaechenlicht(0, 1.9, 0.2, 5.6, 3.0, (0, -0.2, -1), 60, WARM)    # Schein aus der Halle durchs Tor
    for x, z in ((-17, -3.0), (-5, -3.0), (11, -3.0)):
        flaechenlicht(x, 3.55, z, 0.25, 0.25, (0, -1, 0), 9, WARM)
