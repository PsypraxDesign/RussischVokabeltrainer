"""Kachelbare Oberflächen der Modeläden – gerechnet, keine fremden Bilder.
Aufruf:  blender -b --factory-startup -P werkzeuge/mode_blender/texturen.py   → module/zhenskaya|muzhskaya/modell/t_<name>.webp"""
import importlib.util
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('ctexturen', HIER.parent / 'cafe_blender' / 'texturen.py')
ct = importlib.util.module_from_spec(spec); spec.loader.exec_module(ct)
z = ct.z


def platten():
    """1,4 m: vier polierte Marmorplatten in zwei hellen Tönen, feine Messingfuge, kleiner rosé Stein an den Ecken."""
    n = 1024; h = n // 2
    y, x = np.mgrid[0:n, 0:n]
    dx, dy = np.minimum(x % h, h - x % h), np.minimum(y % h, h - y % h)
    ecke = dx + dy
    p = ((x // h) + (y // h)) % 2
    a = z.rauschen(n, n, 90, 90); b = z.rauschen(n, n, 24, 24)
    ader = np.exp(-(np.abs(np.sin(2 * np.pi * (x + y) / n + 1.6 * a + 0.4 * b)) / 0.05) ** 1.2)
    f = np.where(p[..., None] == 0, np.array([0.98, 0.955, 0.92]), np.array([0.93, 0.87, 0.83]))
    f = f * (1 - 0.10 * ader[..., None])
    fuge = np.array([0.72, 0.58, 0.40])
    f = np.where((np.minimum(dx, dy) < 2)[..., None], fuge, f)
    f = np.where((ecke < 58)[..., None], fuge, f)
    f = np.where((ecke < 53)[..., None], np.array([0.66, 0.36, 0.40]), f)
    return ct.farbig(0.975 + 0.012 * a, f)


def fisch():
    """1,2 m: Fischgrätparkett, Stäbe 0,6 × 0,1 m, jeder Stab eigener Ton."""
    n = 1024; N = 12                                     # 12 Felder je Kachel, Stablänge 6 Felder
    y, x = np.mgrid[0:n, 0:n] / n * N
    ix, iy = np.floor(x).astype(int), np.floor(y).astype(int)
    d = (ix - iy) % N                                    # 0–5 waagrechter, 6–11 senkrechter Stab
    waag = d < 6
    sx, sy = np.where(waag, ix - d, ix), np.where(waag, iy, iy - (N - 1 - d))
    nr = (np.mod(sx, N) * 31 + np.mod(sy, N) * 17 + waag * 7) % 97
    ton = np.random.default_rng(5).uniform(0.74, 1.0, 97)[nr]
    fx, fy = x - ix, y - iy
    laengs = np.where(waag, d + fx, (N - 1 - d) + fy)
    quer = np.where(waag, fy, fx)
    rand = np.minimum(np.minimum(quer, 1 - quer), np.minimum(laengs, 6 - laengs))
    m1, m2 = z.rauschen(n, n, 90, 3), z.rauschen(n, n, 3, 90)
    v = ton * (0.97 + 0.045 * np.where(waag, m1, m2)) * np.where(rand < 0.035, 0.6, 1)
    v = np.clip(v, 0.2, 1)
    return np.stack([v ** 0.9, v ** 1.05, v ** 1.25], 2) if z.grau(v).shape[-1] == 3 else z.grau(v)


def strick():
    """Rechte Maschen: kleine V in Reihen."""
    n = 128; m = 8
    y, x = np.mgrid[0:n, 0:n] / n * m
    u = np.abs((x % 1) - 0.5) * 2
    v = (y + 0.5 * u) % 1
    return z.grau(np.clip(0.80 + 0.2 * np.sin(np.pi * v) ** 0.7 - 0.16 * (u > 0.88) - 0.12 * (u < 0.1), 0, 1))


def tweed():
    n = 256
    y, x = np.mgrid[0:n, 0:n]
    fischgr = np.where(((x // 16) % 2) == 0, (x + y) % 8 < 4, (y - x) % 8 < 4)
    return z.grau(np.clip(0.80 + 0.13 * fischgr + 0.06 * z.rauschen(n, n, 1.5, 1.5), 0, 1))


def nadel():
    """0,16 m: vier feine Nadelstreifen."""
    n = 256
    y, x = np.mgrid[0:n, 0:n]
    a = np.where(np.minimum(x % 64, 64 - x % 64) < 1.6, 1.0, 0.62)
    return z.grau(a + 0.02 * z.rauschen(n, n, 1.5, 1.5))


def stein():
    """2,4 m: Sandsteinquader in vier Schichten."""
    n = 1024
    y, x = np.mgrid[0:n, 0:n] / n
    r = np.floor(y * 4).astype(int)
    u = (x * 3 + 0.5 * (r % 2)) % 3
    q = np.floor(u).astype(int)
    ton = np.random.default_rng(3).uniform(0.88, 1.0, 12)[r * 3 + q]
    rand = np.minimum(np.minimum(u % 1, 1 - u % 1) * 0.8, np.minimum((y * 4) % 1, 1 - (y * 4) % 1) * 0.6)
    v = ton + 0.02 * z.rauschen(n, n, 30, 12) + 0.012 * z.rauschen(n, n, 2, 2)
    return z.grau(np.clip(np.where(rand < 0.006, 0.66, v), 0, 1))


GEMEINSAM = dict(gewebe=z.gewebe, leder=z.leder, holz=z.holz, marmor=ct.marmor, tapete=ct.wt.tapete, strick=strick, stein=stein, tweed=tweed, nadel=nadel)
if __name__ == '__main__':
    for modul, extra in (('zhenskaya', dict(platten=platten)), ('muzhskaya', dict(fisch=fisch))):
        z.ZIEL = HIER.parents[1] / 'module' / modul / 'modell'
        z.ZIEL.mkdir(parents=True, exist_ok=True)
        for name, f in {**GEMEINSAM, **extra}.items():
            z.speichere(name, f())
