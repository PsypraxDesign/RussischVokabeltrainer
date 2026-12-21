"""Kachelbare Oberflächen für den Bahnhof – gerechnet, keine fremden Bilder (Grundlagen: ../zug_blender/texturen.py).
Aufruf:  blender -b --factory-startup -P werkzeuge/bahnhof_blender/texturen.py   → module/vokzal/modell/t_<name>.webp"""
import importlib.util
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('zugtexturen', HIER.parent / 'zug_blender' / 'texturen.py')
z = importlib.util.module_from_spec(spec); spec.loader.exec_module(z)
z.ZIEL = HIER.parents[1] / 'module' / 'vokzal' / 'modell'
R = np.random.default_rng(23)


def adern(h, w, staerke=0.13):
    """Marmor: helle Wolken mit feinen dunkleren Adern."""
    n = z.rauschen(h, w, 90, 60) + 0.45 * z.rauschen(h, w, 24, 18) + 0.15 * z.rauschen(h, w, 6, 5)
    linie = np.exp(-(np.abs(n) / 0.07)) + 0.5 * np.exp(-(np.abs(n - 0.9) / 0.05))
    return np.clip(0.94 + 0.03 * z.rauschen(h, w, 120, 90) - staerke * linie, 0, 1)


def marmor():
    v = adern(512, 512)
    return np.stack([v, v ** 1.06, v ** 1.15], 2)


def boden():
    """2,4 m: vier Platten zu 1,2 m, hell und sandfarben im Wechsel, dunkle Rauten auf den Kreuzungen, schmale Fugen."""
    n = 768; h = n // 2
    y, x = np.mgrid[0:n, 0:n]
    v = adern(n, n, 0.10)
    hell, sand, dunkel = z.hexa('#f0e6d2'), z.hexa('#d3b98c'), z.hexa('#5d3f33')
    feld = ((x // h) + (y // h)) % 2
    ton = 1 + 0.05 * (np.array([0.3, -0.5, 0.6, -0.2])[(x // h) + 2 * (y // h)])
    a = np.where(feld[..., None] == 0, hell, sand) * (v * ton)[..., None]
    dx, dy = np.minimum(x % h, h - x % h), np.minimum(y % h, h - y % h)
    fuge = (dx < 1.5) | (dy < 1.5)
    a[fuge] *= 0.72
    raute = dx + dy
    a[raute < 62] = (dunkel * (0.8 + 0.3 * v)[..., None])[raute < 62]
    a[(raute >= 62) & (raute < 65)] *= 0.6
    return np.clip(a, 0, 1)


def platten():
    """2 m: vier Betonplatten zu 1 m mit Fugen, Flecken und Abrieb."""
    n = 512; h = n // 2
    y, x = np.mgrid[0:n, 0:n]
    v = 0.9 + 0.035 * z.rauschen(n, n, 50, 50) + 0.03 * z.rauschen(n, n, 9, 9) + 0.035 * z.rauschen(n, n, 1.4, 1.4)
    v = v * (1 + 0.045 * np.array([0.8, -0.9, -0.3, 0.6])[(x // h) + 2 * (y // h)])
    d = np.minimum(np.minimum(x % h, h - x % h), np.minimum(y % h, h - y % h))
    v = np.where(d < 2, v * 0.55, np.where(d < 5, v * 0.93, v))
    return z.grau(v) * np.array([1.0, 0.985, 0.955])


def schotter():
    """Steine: je Bildpunkt der nächste von vielen Mittelpunkten (Voronoi), jeder Stein mit eigenem Ton."""
    n, zahl = 512, 900
    p = R.random((zahl, 2)) * n
    ton = 0.62 + 0.36 * R.random(zahl)
    y, x = np.mgrid[0:n, 0:n]
    d1, d2, wer = np.full((n, n), 1e9), np.full((n, n), 1e9), np.zeros((n, n), int)
    for i, (px, py) in enumerate(p):
        dx, dy = np.abs(x - px), np.abs(y - py)
        d = np.hypot(np.minimum(dx, n - dx), np.minimum(dy, n - dy))
        neu = d < d1
        d2 = np.where(neu, d1, np.minimum(d2, d)); wer = np.where(neu, i, wer); d1 = np.minimum(d1, d)
    rand = np.clip((d2 - d1) / 5, 0, 1)
    v = ton[wer] * (0.35 + 0.65 * rand) * (1 + 0.04 * z.rauschen(n, n, 2, 2))
    return z.grau(v) * np.array([1.0, 0.97, 0.92])


if __name__ == '__main__':
    z.ZIEL.mkdir(parents=True, exist_ok=True)
    for name, f in dict(korn=z.korn, holz=z.holz, gewebe=z.gewebe, leder=z.leder, marmor=marmor, boden=boden, platten=platten, schotter=schotter).items():
        z.speichere(name, f())
