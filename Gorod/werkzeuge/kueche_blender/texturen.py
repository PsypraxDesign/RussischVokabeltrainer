"""Kachelbare Oberflächen für die Küche – gerechnet, keine fremden Bilder (Grundlagen: ../zug_blender/texturen.py).
Aufruf:  blender -b --factory-startup -P werkzeuge/kueche_blender/texturen.py   → module/kukhnya/modell/t_<name>.webp"""
import importlib.util
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('zugtexturen', HIER.parent / 'zug_blender' / 'texturen.py')
z = importlib.util.module_from_spec(spec); spec.loader.exec_module(z)
z.ZIEL = HIER.parents[1] / 'module' / 'kukhnya' / 'modell'
R = np.random.default_rng(31)


def dielen():
    """1,6 m: Holzdielen (honigfarben), 8 Dielen zu 20 cm quer, Stöße versetzt; U = quer, V = längs der Dielen."""
    n = 1024
    a = np.zeros((n, n, 3))
    holz = z.holz()                                           # 512 × 1024, Maserung entlang der Breite
    breite = n // 8
    for i in range(8):
        stoss = int(R.integers(0, n))
        streifen = np.roll(holz, int(R.integers(0, 1024)), axis=1)[:breite * 4:4, :]      # quer gestaucht
        streifen = np.roll(np.repeat(streifen[:, :, :], 1, axis=1), stoss, axis=1)
        ton = 0.9 + 0.16 * R.random()
        teil = np.transpose(streifen[:, :n], (1, 0, 2)) * ton * np.array([1.0, 0.86, 0.66])
        teil[:, :2] *= 0.55; teil[:, -2:] *= 0.75
        teil[stoss % n:stoss % n + 2] *= 0.6
        a[:, i * breite:(i + 1) * breite] = teil
    return np.clip(a, 0, 1)


def laeufer():
    return z._laeufer('#2a5aa8', '#1f4a9a', '#f1e7d0', '#a8312a')


ALLE = dict(korn=z.korn, holz=z.holz, gewebe=z.gewebe, karo=z.karo, laeufer=laeufer, dielen=dielen)
# t_fliese.webp (Gschel) malt node werkzeuge/kueche_blender/fliese.js – wie bisher im Browser, in doppelter Auflösung

if __name__ == '__main__':
    import sys
    z.ZIEL.mkdir(parents=True, exist_ok=True)
    nur = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    for name, f in ALLE.items():
        if not nur or name in nur:
            z.speichere(name, f())
