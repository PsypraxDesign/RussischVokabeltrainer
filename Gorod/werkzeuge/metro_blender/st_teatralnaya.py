"""Театра́льная (1938, Iwan Fomin): weißer Marmor mit dunklem Labradorit, Kassettengewölbe, kleine Porzellanfiguren in Trachten, Kristallleuchter."""
import math

from station import *  # noqa: F403


def figur(x, y, z, rock, tuch, b):
    """Kleine Porzellanfigur auf einer Konsole (b = Blick in den Saal, ±z)."""
    kiste('b_gesims', x - 0.2, y - 0.07, z - 0.02 * b, x + 0.2, y, z + 0.2 * b, r=0.008)
    zz = z + 0.11 * b
    dreh(rock, [(0.115, 0.0), (0.075, 0.18), (0.04, 0.3), (0.062, 0.4), (0.03, 0.47)], x, y, zz, 10, scharf=60)
    kugel('porzellan', 0.052, x, y + 0.53, zz, 1.1, 9, 6)
    dreh(tuch, [(0.062, 0.0), (0.045, 0.045), (0.0, 0.075)], x, y + 0.55, zz, 9)
    hoch = 1 if x > 0 else -1
    rohr('porzellan', [(x + hoch * 0.05, y + 0.39, zz), (x + hoch * 0.15, y + 0.5, zz), (x + hoch * 0.12, y + 0.64, zz)], 0.016, 5, rund=0.03)
    rohr('porzellan', [(x - hoch * 0.05, y + 0.39, zz), (x - hoch * 0.15, y + 0.29, zz + 0.03 * b)], 0.016, 5)


def deko(S):
    w.material('porzellan', '#f4efe4', glanz=0.7, rau=0.2)
    for n, f in (('p_rot', '#b5352b'), ('p_blau', '#2b5c9e'), ('p_gruen', '#3b7d4f'), ('p_gold', '#d6a437')):
        w.material(n, f, glanz=0.6, rau=0.25)
    kassetten(S, nx=4, jede=3, d=0.07, b=0.14)
    farben = (('p_rot', 'p_gold'), ('p_blau', 'p_rot'), ('p_gruen', 'p_gold'), ('p_gold', 'p_blau'))
    for i, x in enumerate((-2.2, -0.72, 0.72, 2.2)):
        for k, (z, b) in enumerate(((-11.92, 1), (-6.08, -1))):
            figur(x, KAMPF + 0.14, z, *farben[(i + k * 2) % 4], b)
    leuchter(S, 0, -9, 4.0, 4.95, r=0.46, arme=8, metall='bronze', watt=210)
    seitenlicht(S, art=schale_hoch, y=3.45, r=0.32, watt=100)
    baenke(S)
    for s in (0, 1):
        for zz, b in ((sp(-4.4, s), -1 if s else 1), (sp(-6.0, s), 1 if s else -1)):     # Halbsäulen an den Pfeilern
            for x in (-1.78, 1.78):
                dreh('b_band', [(0.085, 0.34), (0.075, 1.9), (0.11, 2.0), (0.12, 2.06)], x, 0, zz, 10, scharf=40)


S = Stil(boden=('#8f8883', 'schach', 1.2), streifen=('#2c2f36', 'granit', 0.6), pfeiler=('#efeae0', 'marmor', 1.4), sockel=('#2b3038', 'granit', 0.6),
         band=('#3d4652', 'marmor', 0.8), wand=('#ece7db', 'fliese', 0.6), deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
