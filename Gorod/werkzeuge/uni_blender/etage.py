"""Plan „etage“ (Modul vysotka): Flur vor dem Aufzug in den oberen Etagen – steht an derselben Stelle wie das Foyer, die App zeigt nur eines von beiden.
Das große Schild (Rahmen hier, Schrift je Etage aus der App) hängt gegenüber der Aufzugtür."""
import stoffe
from kit import blatt  # noqa: F401  (Pflanze aus t_foyer_moebel)
from t_foyer_moebel import pflanze
from werkstatt import dreh, flaeche, flaechenlicht, kiste, kugel, rohr, wand_x, wand_z

AUGEN = [(-6.2, -6.6, -5.2, -5.4)]
RASTER = 0.5
MITTEL = 0.54
GROESSE = 1024
WELT = (0.05, 0.05, 0.06)
X1, X2, Z1, Z2, H, M = -10.0, -1.4, -5.0, -2.0, 3.3, -5.7


def bau():
    stoffe.alles()
    flaeche('u_parkett', X1, Z1, X2, Z2, 0)
    flaeche('u_teppich', X1, -4.2, X2, -2.9, 0.008)
    flaeche('u_decke', X1, Z1, X2, Z2, H, unten=True)
    kw = dict(oben='u_wand', unten='u_eiche', hoehe=1.1, leiste='u_eiche_d', sockel=False, h=H)
    wand_x(Z2, Z2 + 0.2, X1 - 0.2, X2 + 0.2, innen=-1, **kw)
    wand_x(Z1 - 0.3, Z1, X1 - 0.2, X2 + 0.2, loecher=[(-6.25, -5.15, 0, 2.25)], innen=1, **kw)
    wand_z(X1 - 0.2, X1, Z1, Z2, innen=1, **kw)
    wand_z(X2, X2 + 0.2, Z1, Z2, innen=-1, **kw)
    kiste('u_stuck', X1, H - 0.2, Z2 - 0.12, X2, H + 0.01, Z2 + 0.002, r=0.03, seg=2)
    for a, b in ((M - 0.67, M - 0.45), (M + 0.45, M + 0.67)):                      # Einfassung wie im Foyer
        kiste('u_saeule', a, 0, Z1 - 0.29, b, 2.37, Z1 + 0.05, r=0.01)
    kiste('u_saeule', M - 0.68, 2.243, Z1 - 0.288, M + 0.68, 2.50, Z1 + 0.052, r=0.01)
    kiste('u_stahl', M - 0.45, 0.0, Z1 - 0.3, M + 0.45, 0.012, Z1, r=0)
    kiste('u_messing', M - 1.27, 1.42, Z2 - 0.03, M + 1.27, 2.68, Z2 + 0.002, r=0.012)     # Rahmen des Schildes (innen 2,4 × 1,12)
    for x in (M - 2.6, M + 2.6):                                                   # Türen links und rechts
        kiste('u_eiche_d', x - 0.56, 0, Z2 - 0.05, x + 0.56, 2.3, Z2 + 0.002, r=0.01)
        kiste('u_eiche', x - 0.45, 0.01, Z2 - 0.07, x + 0.45, 2.18, Z2 - 0.045, r=0.006)
        for y1, y2 in ((0.2, 0.95), (1.15, 2.0)):
            kiste('u_eiche_d', x - 0.33, y1, Z2 - 0.082, x + 0.33, y2, Z2 - 0.068, r=0.008)
        rohr('u_messing', [(x + 0.38, 1.04, Z2 - 0.07), (x + 0.38, 1.04, Z2 - 0.12), (x + 0.27, 1.04, Z2 - 0.12)], 0.011, seg=8, rund=0.02)
    for a in (M - 0.75, M + 0.69):                                                 # Bank unter dem Schild
        kiste('u_eiche_d', a, 0, Z2 - 0.48, a + 0.06, 0.42, Z2 - 0.1, r=0.006)
    kiste('u_eiche', M - 0.85, 0.42, Z2 - 0.52, M + 0.85, 0.46, Z2 - 0.08, r=0.012, seg=2)
    pflanze(M - 1.55, Z2 - 0.42); pflanze(M + 1.55, Z2 - 0.42)
    for x in (M - 2.2, M, M + 2.2):
        rohr('u_messing', [(x, H, -3.5), (x, H - 0.22, -3.5)], 0.012, seg=6)
        kugel('u_kugel', 0.15, x, H - 0.36, -3.5, seg=16, ringe=10)
        flaechenlicht(x, H - 0.55, -3.5, 0.7, 0.7, (0, -1, 0), 55, (1.0, 0.88, 0.70))
        flaechenlicht(x, H - 0.6, -3.5, 0.7, 0.7, (0, 0.2, 1), 25, (1.0, 0.90, 0.75))
