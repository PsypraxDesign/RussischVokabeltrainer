"""Plan „speisen“: die fünfzehn Posten der Speisekarte, je 0,6 m auseinander (Mitte x = Nummer · 0,6, z = 0, Standfläche y = 0,78).
module/cafe/raum3d_speisen.js schneidet das Modell nach diesen Plätzen auseinander und stellt das Bestellte auf den Tisch.
Reihenfolge = speisen_formen.ALLE = SPEISEN in raum3d_speisen.js."""
import stoffe
from speisen_formen import ALLE
from werkstatt import PROXYS, flaechenlicht, kiste, material

AUGEN = [(-1.0, 0.5, 9.4, 1.5), (-1.0, -1.5, 9.4, -0.5)]
RASTER = 0.6
WELT = (0.42, 0.41, 0.4)
Y = 0.78


def bau():
    stoffe.alles()
    material('scheibe_wasser', '#cfe6ee', glanz=1.0, rau=0.06)
    for i, f in enumerate(ALLE):
        f(i * 0.6, Y, 0.0)
    kiste('proxy', -0.6, Y - 0.03, -0.5, 9.0, Y - 0.003, 0.5, r=0, liste=PROXYS)
    flaechenlicht(4.2, 2.1, 0.15, 9.6, 0.5, (0, -1, 0), 95, (1.0, 0.88, 0.7))      # Hängelampe
    flaechenlicht(4.2, 1.9, -1.8, 9.6, 1.0, (0, -0.55, 1), 60, (0.9, 0.95, 1.0))   # Tageslicht von hinten: Glanz und Kanten
