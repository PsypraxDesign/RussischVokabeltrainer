"""Аэропо́рт Вну́ково (2023): Metallpaneele wie Flugzeugflügel an Decke und Wand, Granitsäulen, Dunkelblau und Stahl."""
from station import *  # noqa: F403


def deko(S):
    w.material('b_fluegel', '#c6ced6', glanz=0.7, rau=0.25)
    w.material('b_dunkel', '#1f3355', glanz=0.6, rau=0.25)
    for i in range(4):                                          # Flügelpaneele: schräg gestellt, dazwischen Licht
        x = -2.25 + 1.5 * i
        for v in (-1, 1):
            o = kiste('b_fluegel' if i % 2 else 'b_dunkel', x - 0.6, 4.28, -9 + v * 0.15, x + 0.6, 4.34, -9 + v * 2.7, r=0.025, seg=2)
            w.drehe(o, (x, 4.3, -9), 'x', v * 9); w.drehe(o, (x, 4.3, -9), 'z', 14)
        kiste('licht_kalt', x + 0.68, 4.42, -11.5, x + 0.8, 4.45, -6.5, r=0)
    for s in (0, 1):
        for i in range(4):
            x = -2.25 + 1.5 * i
            w.drehe(kiste('b_fluegel' if (i + s) % 2 else 'b_dunkel', x - 0.62, 3.98, sp(-4.0, s), x + 0.62, 4.03, sp(1.6, s), r=0.02, seg=2), (x, 4.0, sp(-1, s)), 'z', 12)
            w.drehe(kiste('b_fluegel', x - 0.7, 1.85, sp(2.18, s), x + 0.7, 2.7, sp(2.24, s), r=0.02, seg=2), (x, 2.3, sp(2.2, s)), 'z', 5)
        for x in (-1.5, 1.5):
            z = sp(-5.2, s)
            dreh('b_pfeiler', [(0.40, 0.0), (0.33, 1.4), (0.42, KAMPF - 0.42)], x, 0, z, 26)
            dreh('stahl', [(0.415, 0), (0.41, 0.1)], x, 0, z, 26)
        leiste(S, sp(-2.45, s), 3.86, b=0.12, watt=170)
    licht(0, 4.1, -9, 380, S, 2.6)


S = Stil(typ='saeule', boden=('#b7bcc1', 'platten', 1.2), streifen=('#1f3355', 'granit', 0.6), pfeiler=('#8c9299', 'granit', 0.6), sockel=('#50565d', 'granit', 0.6), band=('#1f3355', 'granit', 0.6),
         wand=('#a9afb5', 'granit', 0.6), decke=('#d8dee4', None, 1), gesims=('#c6ced6', None, 1), waerme=(0.94, 0.97, 1.0), deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
