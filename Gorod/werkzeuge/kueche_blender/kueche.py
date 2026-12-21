"""Plan „kueche“: Weras Küche (Modul kukhnya) – Hülle, Einbauküche, Kochinsel, Kühlschrank, Esstisch – samt Licht.
Jedes Teile-Skript t_<name>.py baut eine Gruppe von Dingen (Lagen aus module/kukhnya/kueche_moebel.js, Maße in kueche_masse.js).
Bewegliches (Ofentür, Glut), Vorräte, Geräte auf der Insel, Vera, Kater, Uhr und der gedeckte Tisch bleiben in der App."""
import importlib

import stoffe
from werkstatt import PROXYS, flaechenlicht, kiste, person, sonne, zylinder

TEILE = ['t_huelle', 't_nordzeile', 't_zeilen', 't_kuehlschrank', 't_insel', 't_tisch']

AUGEN = [(2.35, -4.1, 6.0, 0.55)]            # wo man steht: zwischen den Zeilen bis zum Tisch
RASTER = 0.45
WELT = (0.05, 0.055, 0.06)                   # ein Hauch Umgebung; das Tageslicht kommt durch die Fenster
WARM = (1.0, 0.86, 0.66)

X1, X2, Z1, Z2, H = 1.7, 6.5, -5.5, 0.8, 2.7


def bau():
    stoffe.alles()
    for name in TEILE:
        try:
            modul = importlib.import_module(name)
        except ModuleNotFoundError:
            print('fehlt noch:', name)
            continue
        modul.bau()
    # Schatten von Vera (hinter der Insel, Blick nach Süden) – die Figur zeichnet die App
    person(4.3, -3.35, 0)
    schatten_der_app()
    licht()


def schatten_der_app():
    """Was die App selbst zeichnet (kueche_vorrat.js), wirft hier nur Schatten: grobe Formen, nicht ausgegeben."""
    def klotz(x1, y1, z1, x2, y2, z2):
        kiste('proxy', x1, y1, z1, x2, y2, z2, r=0, liste=PROXYS)

    def topf(x, y, z, r, h):
        zylinder('proxy', r, h, x, y, z, seg=10, fase=0, liste=PROXYS)
    klotz(1.78, 0.92, -4.08, 2.22, 1.19, -3.62)        # Mikrowelle (Westzeile)
    topf(2.0, 0.92, -2.55, 0.1, 0.19)                  # Wasserkocher
    topf(6.3, 0.82, -3.1, 0.17, 0.62)                  # Samowar auf der Anrichte
    topf(4.14, 0.92, -2.76, 0.13, 0.17)                # Topf, Pfanne, Schüssel, Waage auf der Insel
    topf(4.5, 0.92, -2.74, 0.13, 0.05)
    topf(5.0, 0.92, -2.8, 0.15, 0.09)
    klotz(5.19, 0.92, -2.43, 5.41, 1.05, -2.25)


def licht():
    # Morgensonne von Osten, flach durch das Ostfenster auf Insel und Boden
    sonne((-0.67, -0.6, -0.12), 3.2, (1.0, 0.9, 0.74))
    # Himmel und Garten vor beiden Fenstern (scheinen in den Raum)
    flaechenlicht(4.1, 1.6, Z1 - 0.2, 1.7, 1.1, (0, -0.15, 1), 70, stoffe.HIMMEL)
    flaechenlicht(X2 + 0.2, 1.6, -2.5, 1.7, 1.1, (-1, -0.15, 0), 70, stoffe.HIMMEL)
    # Hängelampen über der Insel, Licht unter der Haube, Licht im Kühlschrank
    for x in (3.45, 5.15):
        flaechenlicht(x, 1.72, -2.6, 0.22, 0.22, (0, -1, 0), 22, WARM)
    flaechenlicht(4.3, 1.81, -2.6, 0.4, 0.4, (0, -1, 0), 10, WARM)
    flaechenlicht(2.07, 1.8, -5.15, 0.4, 0.4, (0, -1, 0), 3, (0.92, 0.96, 1.0))
    # sanfte Aufhellung von der Decke, damit die Ecken nicht absaufen
    flaechenlicht(4.1, H - 0.05, -2.3, 3.6, 4.6, (0, -1, 0), 60, (1.0, 0.95, 0.88))
