"""Воробьёвы го́ры (auf der Brücke über die Moskwa): helle Säulenhalle mit Fenstern, hinter denen der Fluss und die Berge gemalt sind."""
from station import *  # noqa: F403

SCHEIBEN = 0.9                                                  # Höhe der Fensteröffnung


def deko(S):
    for n, f, hell in (('himmel', '#a9d3f2', 0.9), ('ufer', '#4f7f45', 0.45), ('fluss', '#3f78a8', 0.55), ('haus', '#eee3cf', 0.6)):
        w.material('v_' + n, f, leuchtet=hell)
    saeulen(S, r=0.3, eckig=0)
    for s in (0, 1):
        leiste(S, sp(-2.9, s), 4.22, b=0.12, watt=140)
        b = -1 if s else 1                                      # von der Wand zum Bahnsteig
        z = sp(2.30, s)
        for x in (-2.05, 0.05):                                 # zwei Fenster je Joch, über dem Namensband
            x2 = x + 2.0
            for mat, y1, y2, t in (('v_himmel', 1.85, 2.76, 0.012), ('v_ufer', 1.85, 2.18, 0.016), ('v_fluss', 1.85, 2.02, 0.02)):
                kiste(mat, x, y1, z, x2, y2, z - b * t, r=0)
            for k in range(5):                                  # Häuser am anderen Ufer
                kiste('v_haus', x + 0.18 + k * 0.37, 2.18, z, x + 0.34 + k * 0.37, 2.24 + (k * 3 % 4) * 0.045, z - b * 0.018, r=0)
            for xa in (x - 0.03, x + 0.98, x2 - 0.03):          # Rahmen und Sprosse
                kiste('stahl', xa, 1.82, z, xa + 0.06, 2.79, z - b * 0.04, r=0.004)
            for y in (1.81, 2.76):
                kiste('stahl', x - 0.03, y, z, x2 + 0.03, y + 0.05, z - b * 0.05, r=0.004)
    kugellampe(S, 0, -9, 3.8, 4.95, r=0.22, metall='stahl', watt=170)


S = Stil(typ='saeule', boden=('#b9bcc0', 'platten', 1.2), streifen=('#4a5560', 'granit', 0.6), pfeiler=('#e8e6e1', 'marmor', 1.0), sockel=('#4a5058', 'granit', 0.6),
         band=('#5d7d92', 'marmor', 1.0), wand=('#dfe4e6', 'platten', 1.2), decke=('#f6f8f9', None, 1), waerme=(0.97, 0.99, 1.0), deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
