"""Plan „tueren“ (Modul vysotka): die beiden Blätter der linken Aufzugtür, geschlossen. Eigene Materialnamen je Seite (… _l / _r), damit die App sie
auseinanderschieben kann; von beiden Seiten gleich beleuchtet und mit Relief."""
import stoffe
from werkstatt import flaechenlicht, kiste, material

AUGEN = [(-6.5, -4.4, -4.9, -2.0), (-6.3, -6.8, -5.1, -5.45)]
RASTER = 0.3
MITTEL = 0.54
GROESSE = 512
WELT = (0.35, 0.33, 0.30)
M, Z = -5.7, -5.0


def bau():
    stoffe.alles()
    for n, s in (('l', -1), ('r', 1)):
        material('u_blatt_' + n, '#d9ab4c', metall=True, glanz=0.95, rau=0.2)
        material('u_relief_' + n, '#8a6236', metall=True, glanz=0.8, rau=0.35)
        kiste('u_blatt_' + n, M + s * 0.002, 0.014, Z - 0.16, M + s * 0.455, 2.25, Z - 0.11, r=0.004)
        for y1, y2 in ((0.18, 0.95), (1.08, 2.08)):
            for z1, z2 in ((Z - 0.112, Z - 0.102), (Z - 0.168, Z - 0.158)):
                kiste('u_relief_' + n, M + s * 0.07, y1, z1, M + s * 0.38, y2, z2, r=0.004)
    flaechenlicht(M, 2.6, Z + 1.6, 1.6, 1.0, (0, -0.5, -1), 60, (1.0, 0.88, 0.70))
    flaechenlicht(M, 2.4, Z - 1.3, 0.9, 0.7, (0, -0.6, 1), 30, (1.0, 0.92, 0.78))
