"""Со́лнцево (2018): weiße Flächen mit runden Lichtöffnungen – Sonnenflecken an Decke und Wänden."""
import random

from station import *  # noqa: F403


def deko(S):
    rnd = random.Random(8)
    from mathutils import Vector
    for pts, mz in ((S.mitte, -9), (S.seite[0], -1.05), (S.seite[1], -16.95)):
        for _ in range(26):
            j = rnd.randrange(3, len(pts) - 3)
            x, r = rnd.uniform(-2.7, 2.7), rnd.choice((0.05, 0.08, 0.12, 0.2, 0.3))
            z, y = pts[j]
            n = Vector((0, 2.2 - y, (mz - z))).normalized()
            m = Vector((x, y, z)) + n * (0.05 + 0.10 * r)
            a, b = Vector((1, 0, 0)), n.cross(Vector((1, 0, 0)))
            rohr('licht', [tuple(m), tuple(m + n * 0.012)], r, 18)
    for s in (0, 1):
        for x in (-1.5, 1.5):
            z = sp(-5.2, s)
            dreh('b_pfeiler', [(0.3, 0.0), (0.3, 1.9), (0.42, KAMPF - 0.42)], x, 0, z, 26)
            for i in range(9):
                t, h, r = rnd.uniform(0, 6.28), rnd.uniform(0.5, 1.85), rnd.choice((0.03, 0.05, 0.075))
                p = Vector((math.sin(t), 0, math.cos(t)))
                m = Vector((x, h, z)) + p * 0.296
                rohr('licht', [tuple(m), tuple(m + p * 0.01)], r, 12)
        kiste('b_gelb', X1, 0.36, sp(2.28, s), X2, 0.44, sp(2.31, s), r=0)
        licht(0, 4.3, sp(-2.9, s), 90, S, 2.0)
    licht(0, 4.8, -9, 150, S, 2.6)


S = Stil(typ='saeule', boden=('#d8d5cf', 'platten', 1.2), streifen=('#f0b41e', 'granit', 0.6), pfeiler=('#f7f5f0', None, 1), sockel=('#d8d5cf', None, 1), band=('#c9c5bd', None, 1),
         wand=('#faf8f3', None, 1), decke=('#fcfaf5', None, 1), waerme=(1.0, 0.94, 0.78), deko=deko)


def bau():
    w.material('b_gelb', '#f5b91f', glanz=0.3)
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
