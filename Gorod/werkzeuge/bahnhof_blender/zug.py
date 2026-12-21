"""Plan „zug“: Wagen 7, Wagen 8 und Lok von außen; Bahnsteig und Dach werfen nur Schatten."""
import stoffe
import t_bahnsteig
import t_lok
import t_wagen
from werkstatt import WARM, flaechenlicht, person

AUGEN = [(-19.6, -5.55, 19.6, -0.7), (-2.6, 0.3, 2.6, 11)]
RASTER = 0.9
WELT = stoffe.DRAUSSEN


def bau():
    t_wagen.bau()
    t_lok.bau()
    stoffe.nur_schatten(t_bahnsteig.bau, stoffe.hallenwand)
    person(2.7, -5.2, 0)
    stoffe.vormittag()
    flaechenlicht(0, 1.9, 0.2, 5.6, 3.0, (0, -0.2, -1), 60, WARM)
    flaechenlicht(1.5, 2.05, -6.75, 0.5, 0.5, (0, -1, 0), 6, WARM)   # Vorraum hinter der offenen Tür
    flaechenlicht(-1.5, 2.4, -7.15, 1.2, 1.4, (0, -1, 0), 10, WARM)   # Abteil hinter dem offenen Fenster
