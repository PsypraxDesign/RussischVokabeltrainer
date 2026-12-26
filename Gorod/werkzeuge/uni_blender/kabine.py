"""Plan „kabine“ (Modul vysotka): Aufzugkabine hinter der linken Tür. Man steht darin und schaut nach Süden zur Tür; Anzeige malt die App."""
import stoffe
from werkstatt import flaeche, flaechenlicht, kiste, rohr

AUGEN = [(-6.3, -6.8, -5.1, -5.45)]
RASTER = 0.3
MITTEL = 0.54
GROESSE = 1024
WELT = (0.05, 0.05, 0.06)
M, X1, X2, Z1, Z2, H = -5.7, -6.45, -4.95, -6.95, -5.40, 2.5


def bau():
    stoffe.alles()
    flaeche('u_band', X1, Z1, X2, Z2 + 0.09, 0.0)
    flaeche('u_stufe', X1 + 0.18, Z1 + 0.18, X2 - 0.18, Z2 - 0.10, 0.003)
    flaeche('u_stuck', X1, Z1, X2, Z2 + 0.09, H, unten=True)
    kiste('u_messing', M - 0.42, H - 0.03, -6.5, M + 0.42, H + 0.01, -5.85, r=0.008)
    kiste('u_kugel', M - 0.38, H - 0.036, -6.46, M + 0.38, H - 0.02, -5.89, r=0.004)
    for a, b in ((X1, X1 - 0.05), (X2, X2 + 0.05)):
        kiste('u_eiche', a, 0, Z1, b, H, Z2 + 0.09, r=0)
    kiste('u_eiche', X1, 0, Z1 - 0.05, X2, H, Z1, r=0)
    for a, b in ((X1, M - 0.456), (M + 0.456, X2)):                                  # Front neben und über der Tür
        kiste('u_eiche', a, 0, Z2, b, H, Z2 + 0.085, r=0.004)
        kiste('u_eiche_d', a + 0.05, 0.25, Z2 - 0.010, b - 0.05, 1.55, Z2 + 0.004, r=0.006)
    kiste('u_eiche', M - 0.451, 2.25, Z2 + 0.001, M + 0.451, H, Z2 + 0.084, r=0.004)
    kiste('u_messing', M - 0.47, 2.235, Z2 - 0.008, M + 0.47, 2.262, Z2 + 0.086, r=0.003)
    for s in (-1, 1):
        kiste('u_messing', M + s * 0.45, 0, Z2 - 0.007, M + s * 0.472, 2.24, Z2 + 0.086, r=0.003)
        x = X1 if s < 0 else X2
        for z1, z2 in ((-6.85, -6.2), (-6.12, -5.48)):                             # Füllungen
            for y1, y2 in ((0.2, 0.82), (1.06, 2.2)):
                kiste('u_eiche_d', x, y1, z1, x - s * 0.012, y2, z2, r=0.005)
        rohr('u_messing', [(x, 0.94, -6.8), (x - s * 0.06, 0.94, -6.8), (x - s * 0.06, 0.94, -5.52), (x, 0.94, -5.52)], 0.016, seg=10, rund=0.03)
    kiste('u_dunkel', -5.215, 1.80, Z2 - 0.014, -4.985, 1.98, Z2 + 0.004, r=0.006)  # Gehäuse der Anzeige
    kiste('u_messing', X1 + 0.02, 0.0, Z1 + 0.0, X2 - 0.02, 0.10, Z1 + 0.012, r=0.003)
    flaechenlicht(M, H - 0.06, -6.17, 0.75, 0.55, (0, -1, 0), 26, (1.0, 0.92, 0.78))
