"""Kachelbare Oberflächen für das Café – gerechnet, keine fremden Bilder. Damast und Grundlagen kommen vom Wohnzimmer.
Aufruf:  blender -b --factory-startup -P werkzeuge/cafe_blender/texturen.py [-- name …]   → module/cafe/modell/t_<name>.webp"""
import importlib.util
import sys
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('wtexturen', HIER.parent / 'wohnzimmer_blender' / 'texturen.py')
wt = importlib.util.module_from_spec(spec); spec.loader.exec_module(wt)
z = wt.z
z.ZIEL = HIER.parents[1] / 'module' / 'cafe' / 'modell'


def farbig(v, farbe):
    """v = Helligkeit (n, n), farbe = (n, n, 3) in 0 … 1 → Bild wie von z.grau()"""
    g = z.grau(np.clip(v, 0, 1))
    if g.shape[-1] == 4:
        g = g.copy(); g[..., :3] *= farbe
        return g
    return g * farbe


def schach():
    """Schachbrett aus vier Fliesen (0,6 m): Terrakotta und Creme mit schmaler Fuge."""
    n = 512
    y, x = np.mgrid[0:n, 0:n]
    dunkel = ((x // (n // 2)) + (y // (n // 2))) % 2 == 0
    fuge = np.minimum(np.minimum(x % 256, 255 - x % 256), np.minimum(y % 256, 255 - y % 256)) < 2
    f = np.where(dunkel[..., None], np.array([0.72, 0.38, 0.27]), np.array([0.94, 0.89, 0.78]))
    f = np.where(fuge[..., None], np.array([0.6, 0.53, 0.45]), f)
    return farbig(0.95 + 0.025 * z.rauschen(n, n, 24, 24) + 0.012 * z.rauschen(n, n, 1.5, 1.5), f)


def marmor():
    """Heller Marmor mit grauen Adern."""
    n = 512
    y, x = np.mgrid[0:n, 0:n] / n
    a = z.rauschen(n, n, 50, 50); b = z.rauschen(n, n, 16, 16)
    ader = np.exp(-(np.abs(np.sin(2 * np.pi * (x + y) + 1.3 * a + 0.35 * b)) / 0.07) ** 1.2)
    fein = np.exp(-(np.abs(np.sin(2 * np.pi * (2 * x - y) + 1.7 * a + 0.4 * b)) / 0.05) ** 1.2)
    return z.grau(np.clip(0.95 - 0.2 * ader - 0.1 * fein + 0.018 * a, 0, 1))


def gebaeck():
    """Goldbraun Gebackenes: helle und dunklere Flecken; die Farbe kommt vom Material."""
    n = 256
    a, b = z.rauschen(n, n, 14, 14), z.rauschen(n, n, 4, 4)
    return z.grau(np.clip(0.86 + 0.09 * a + 0.045 * b, 0.4, 1))


ALLE = dict(korn=z.korn, holz=z.holz, gewebe=z.gewebe, leder=z.leder, tapete=wt.tapete, schach=schach, marmor=marmor, gebaeck=gebaeck)

if __name__ == '__main__':
    z.ZIEL.mkdir(parents=True, exist_ok=True)
    nur = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    for name, f in ALLE.items():
        if not nur or name in nur:
            z.speichere(name, f())
