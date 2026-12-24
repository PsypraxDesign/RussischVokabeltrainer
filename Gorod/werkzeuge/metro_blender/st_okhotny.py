"""Охо́тный Ряд (1935): helle Marmorpfeiler, weiße Kassettendecke, Kugellampen."""
from station import *  # noqa: F403


def deko(S):
    kassetten(S, nx=4, jede=3)
    kugellampe(S, 0, -9, 3.75, 4.95, r=0.24, watt=150)
    seitenlicht(S, y=3.5, r=0.18, watt=75)
    baenke(S)
    for s in (0, 1):
        for z, b in ((-4.4, 1), (-6.0, -1)):                   # flache Spiegel aus grauem Marmor auf den Pfeilern
            b = -b if s else b
            for x1, x2 in ((-2.96, -1.78), (1.78, 2.96)):
                tafel_rahmen(x1, x2, 0.55, 2.55, sp(z, s), b, 'b_band', d=0.02, b=0.05)


S = Stil(boden=('#b4b0aa', 'schach', 1.2), pfeiler=('#ebe7df', 'marmor', 1.6), band=('#8b8d92', 'marmor', 1.0), wand=('#f0ece3', 'fliese', 0.6), deko=deko)


def bau():
    baue(S)


from station import AUGEN, GROB, GROESSE, MITTEL, RASTER, SCHAU, WELT  # noqa: E402,F401
