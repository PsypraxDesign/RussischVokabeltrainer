"""Kachelbare Oberflächen der Metro – gerechnet, keine fremden Bilder.
Aufruf:  blender -b --factory-startup -P werkzeuge/metro_blender/texturen.py   → module/metro/modell/t_<name>.webp"""
import importlib.util
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('ctexturen', HIER.parent / 'cafe_blender' / 'texturen.py')
ct = importlib.util.module_from_spec(spec); spec.loader.exec_module(ct)
z = ct.z


def granit():
    """0,6 m: polierter Granit, feine Körner."""
    n = 512
    a, b = z.rauschen(n, n, 1.6, 1.6), z.rauschen(n, n, 5, 5)
    return z.grau(np.clip(0.86 + 0.07 * a + 0.05 * b, 0.4, 1))


def schach():
    """1,2 m: Bodenplatten im Schachbrett, zwei Grautöne, feine Fuge."""
    n = 1024; h = n // 2
    y, x = np.mgrid[0:n, 0:n]
    p = ((x // h) + (y // h)) % 2
    rand = np.minimum(np.minimum(x % h, h - x % h), np.minimum(y % h, h - y % h))
    v = np.where(p == 0, 0.96, 0.62) + 0.035 * z.rauschen(n, n, 2, 2) + 0.03 * z.rauschen(n, n, 40, 40)
    return z.grau(np.clip(np.where(rand < 2, 0.5, v), 0, 1))


def platten():
    """1,2 m: große Platten in einem Ton, versetzt."""
    n = 1024
    y, x = np.mgrid[0:n, 0:n] / n
    r = np.floor(y * 2).astype(int)
    u = (x * 2 + 0.5 * r) % 2
    ton = np.array([0.93, 1.0, 0.97, 0.90])[r * 2 + np.floor(u).astype(int)]
    rand = np.minimum(np.minimum(u % 1, 1 - u % 1), np.minimum((y * 2) % 1, 1 - (y * 2) % 1))
    v = ton + 0.025 * z.rauschen(n, n, 2, 2) + 0.02 * z.rauschen(n, n, 50, 50)
    return z.grau(np.clip(np.where(rand < 0.004, 0.6, v), 0, 1))


def fliese():
    """0,6 m: Wandfliesen 15 × 15 cm mit weicher Kante."""
    n = 512; h = n // 4
    y, x = np.mgrid[0:n, 0:n]
    rand = np.minimum(np.minimum(x % h, h - x % h), np.minimum(y % h, h - y % h))
    ton = np.random.default_rng(4).uniform(0.92, 1.0, (4, 4))[y // h, x // h]
    return z.grau(np.clip(np.where(rand < 2, 0.55, ton * (0.93 + 0.07 * np.clip(rand / 10, 0, 1))), 0, 1))


def noppen():
    """0,3 m: Leitstreifen mit Noppen."""
    n = 256; h = n // 6
    y, x = np.mgrid[0:n, 0:n]
    d = np.hypot((x % h) - h / 2, (y % h) - h / 2)
    return z.grau(np.clip(np.where(d < h * 0.3, 1.0, np.where(d < h * 0.38, 0.7, 0.9)), 0, 1))


def beton():
    n = 512
    return z.grau(np.clip(0.8 + 0.10 * z.rauschen(n, n, 40, 40) + 0.06 * z.rauschen(n, n, 3, 3), 0.3, 1))


def stickerei():
    """0,48 m: rot-schwarzes Kreuzstichmuster auf Weiß (Kachelband der Kijewskaja)."""
    m = 32; n = 512; k = n // m
    y, x = np.mgrid[0:m, 0:m]
    u, v = np.abs(x - 15.5), np.abs(y - 15.5)
    r = u + v
    f = np.ones((m, m, 3)) * np.array([0.97, 0.94, 0.88])
    rot, dunkel, gold = np.array([0.72, 0.13, 0.12]), np.array([0.16, 0.13, 0.15]), np.array([0.85, 0.62, 0.2])
    f[(r > 13) & (r < 16)] = rot
    f[(r > 9) & (r < 11)] = dunkel
    f[(r < 6) & (np.abs(u - v) < 3.2)] = rot
    f[r < 2.2] = gold
    f[(r > 21) & (r < 24)] = dunkel
    f[r > 27] = rot
    g = np.repeat(np.repeat(f, k, 0), k, 1)
    yy, xx = np.mgrid[0:n, 0:n]
    stich = np.minimum(np.abs((xx % k) - (yy % k)), np.abs((xx % k) + (yy % k) - k)) < 2.6
    return ct.farbig(np.ones((n, n)), np.clip(g * np.where(stich, 1.0, 0.86)[..., None], 0, 1))


ALLE = dict(marmor=ct.marmor, granit=granit, schach=schach, platten=platten, fliese=fliese, noppen=noppen, beton=beton, stickerei=stickerei, gewebe=z.gewebe)
if __name__ == '__main__':
    z.ZIEL = HIER.parents[1] / 'module' / 'metro' / 'modell'
    z.ZIEL.mkdir(parents=True, exist_ok=True)
    for name, f in ALLE.items():
        z.speichere(name, f())
