"""Kachelbare Oberflächen für den Supermarkt – gerechnet, keine fremden Bilder.
Aufruf:  blender -b --factory-startup -P werkzeuge/markt_blender/texturen.py [-- name …]   → module/supermarket/modell/t_<name>.webp"""
import importlib.util
import sys
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('ctexturen', HIER.parent / 'cafe_blender' / 'texturen.py')
ct = importlib.util.module_from_spec(spec); spec.loader.exec_module(ct)
z = ct.z
z.ZIEL = HIER.parents[1] / 'module' / 'supermarket' / 'modell'


def cabochon():
    """1,2 m: vier helle Steinplatten (0,6 m), an den Ecken ein kleiner grüner Stein über Eck."""
    n = 1024
    y, x = np.mgrid[0:n, 0:n]
    h = n // 2
    dx, dy = np.minimum(x % h, h - x % h), np.minimum(y % h, h - y % h)
    ecke = dx + dy
    platte = ((x // h) + (y // h)) % 2
    f = np.where(platte[..., None] == 0, np.array([0.97, 0.95, 0.90]), np.array([0.93, 0.90, 0.84]))
    f = np.where(((np.minimum(dx, dy) < 2) & (ecke > 62))[..., None], np.array([0.70, 0.66, 0.58]), f)
    f = np.where((ecke < 66)[..., None], np.array([0.70, 0.66, 0.58]), f)
    f = np.where((ecke < 62)[..., None], np.array([0.24, 0.42, 0.33]), f)
    return ct.farbig(0.96 + 0.022 * z.rauschen(n, n, 40, 40) + 0.012 * z.rauschen(n, n, 2, 2), f)


def metro():
    """0,6 m: Metrofliesen 20 × 10 cm im Verband, zarter Schattenrand."""
    n = 512
    y, x = np.mgrid[0:n, 0:n] / n * 0.6
    reihe = np.floor(y / 0.1)
    u, v = (x + 0.1 * (reihe % 2)) % 0.2, y % 0.1
    rand = np.minimum(np.minimum(u, 0.2 - u), np.minimum(v, 0.1 - v))
    a = np.where(rand < 0.0016, 0.72, 0.97 - 0.10 * np.exp(-rand / 0.004))
    return z.grau(np.clip(a + 0.008 * z.rauschen(n, n, 30, 30), 0, 1))


def loch():
    """0,32 m: Lochwand, 8 × 8 Löcher."""
    n = 256
    y, x = np.mgrid[0:n, 0:n]
    r = np.hypot(x % 32 - 15.5, y % 32 - 15.5)
    return z.grau(0.97 - 0.42 * np.clip((5.0 - r) / 1.5, 0, 1))


ALLE = dict(korn=z.korn, holz=z.holz, gewebe=z.gewebe, leder=z.leder, marmor=ct.marmor, cabochon=cabochon, metro=metro, loch=loch)

if __name__ == '__main__':
    z.ZIEL.mkdir(parents=True, exist_ok=True)
    nur = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    for name, f in ALLE.items():
        if not nur or name in nur:
            z.speichere(name, f())
