"""Kachelbare Oberflächen für das Bad – gerechnet, keine fremden Bilder (Grundlagen: ../zug_blender/texturen.py).
Aufruf:  blender -b --factory-startup -P werkzeuge/bad_blender/texturen.py   → module/vannaya/modell/t_<name>.webp"""
import importlib.util
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('zugtexturen', HIER.parent / 'zug_blender' / 'texturen.py')
z = importlib.util.module_from_spec(spec); spec.loader.exec_module(z)
z.ZIEL = HIER.parents[1] / 'module' / 'vannaya' / 'modell'
R = np.random.default_rng(47)


def _kacheln(n, anzahl, farben, fuge, fugenfarbe, wolke=0.03):
    """n × n Bild mit anzahl × anzahl Fliesen; jede Fliese ein Ton aus farben, leicht wolkig, Fugen fuge Pixel breit."""
    a = np.zeros((n, n, 3))
    s = n // anzahl
    w = z.rauschen(n, n, 40, 40)
    for i in range(anzahl):
        for j in range(anzahl):
            f = np.array(z.hexa(farben[int(R.integers(0, len(farben)))]))
            ton = 1 + 0.02 * R.standard_normal()
            a[i * s:(i + 1) * s, j * s:(j + 1) * s] = f * ton
    a *= (1 + wolke * w)[..., None]
    g = np.array(z.hexa(fugenfarbe))
    for k in range(anzahl):
        a[k * s:k * s + fuge] = g; a[:, k * s:k * s + fuge] = g
        a[k * s + fuge:k * s + fuge + 1] *= 0.94; a[:, k * s + fuge:k * s + fuge + 1] *= 0.94     # Kante der Glasur
    return np.clip(a, 0, 1)


def wandfliese():
    """0,6 m: 3 × 3 Fliesen zu 20 cm, glasiert in Weiß und hellem Meeresgrün, helle Fugen."""
    return _kacheln(768, 3, ['#f4f6f2', '#eef3ef', '#dcebe6', '#f4f6f2', '#e6efeb'], 4, '#d4d6d2', 0.02)


def bodenfliese():
    """0,6 m: 2 × 2 Steinzeugfliesen zu 30 cm, warmgrau mit Steinkorn, dunklere Fugen."""
    a = _kacheln(768, 2, ['#b9b2a8', '#b3aca1', '#bfb8ad'], 5, '#8d877e', 0.06)
    korn = z.rauschen(768, 768, 2, 2)
    return np.clip(a * (1 + 0.035 * korn)[..., None], 0, 1)


def frottee():
    """Frotteeschlingen: feines, unruhiges Korn mit leichten Längsrippen (weiß, wird im Material eingefärbt)."""
    n = 128
    x = np.arange(n)[None, :]
    v = 0.8 + 0.08 * z.rauschen(n, n, 1.2, 1.2) + 0.05 * np.abs(np.sin(np.pi * x / 6)) + 0.03 * z.rauschen(n, n, 16, 16)
    return z.grau(v)


ALLE = dict(korn=z.korn, holz=z.holz, gewebe=z.gewebe, frottee=frottee, wandfliese=wandfliese, bodenfliese=bodenfliese)

if __name__ == '__main__':
    import sys
    z.ZIEL.mkdir(parents=True, exist_ok=True)
    nur = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    for name, f in ALLE.items():
        if not nur or name in nur:
            z.speichere(name, f())
