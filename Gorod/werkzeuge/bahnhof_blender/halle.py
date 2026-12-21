"""Plan „halle“: die Wartehalle samt Einbauten und Möbeln, dazu ihr Licht."""
import math

import stoffe
import t_halle
import t_moebel
import t_schalter
from werkstatt import WARM, flaechenlicht, person, sonne

AUGEN = [(-11.6, 0.4, 11.6, 11.6), (-10, -5.4, 10, -0.7)]        # drinnen und vom Bahnsteig durch Tor und Fenster
RASTER = 0.9
WELT = stoffe.HIMMEL
LEUCHTER = (1.0, 0.95, 0.86)


def bau():
    t_halle.bau()
    t_schalter.bau()
    t_moebel.bau()
    # Schatten der Menschen (die Figuren baut raum3d.js)
    person(-11.3, 4.8, math.pi / 2, 0.47); person(11.25, 3.2, -math.pi / 2); person(3.6, 4.6, math.pi)
    person(6.6, 9.5, math.pi, 0.45); person(8.4, 9.5, math.pi, 0.45)
    # Kronleuchter: nach unten und an die Decke
    for x in (-6, 0, 6):
        for z in (3, 9):
            flaechenlicht(x, 4.85, z, 1.3, 1.3, (0, -1, 0), 100, LEUCHTER)
            flaechenlicht(x, 5.6, z, 1.0, 1.0, (0, 1, 0), 24, LEUCHTER)
    # Tageslicht durch Fenster und Tor; die Sonnenflecken auf dem Boden sind erfunden (Norden), aber schön
    sonne((0.42, -0.62, 0.66), 2.6, (1.0, 0.88, 0.68))
    flaechenlicht(-11.4, 2.75, 5.2, 0.9, 2.0, (0, -1, 0), 14, WARM)   # Kassenraum
    flaechenlicht(11.1, 2.6, 3.3, 0.5, 2.2, (0.45, -1, 0), 14, WARM)   # Kiosk
