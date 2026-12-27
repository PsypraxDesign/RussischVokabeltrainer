"""Kachelbare Oberflächen für die Wohnhaus-Räume, gerechnet (Grundlagen: ../zug_blender/texturen.py) → module/dom/modell/t_<name>.webp
Aufruf: blender -b --factory-startup -P werkzeuge/haus_blender/texturen.py [-- name …]. korn, holz, gewebe, parkett, tapete, fell, leder,
frottee, wandfliese, bodenfliese sind Kopien aus Wohnzimmer, Bad und Zug."""
import importlib.util
import sys
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('zugtexturen', HIER.parent / 'zug_blender' / 'texturen.py')
z = importlib.util.module_from_spec(_s); _s.loader.exec_module(z)
z.ZIEL = HIER.parents[1] / 'module' / 'dom' / 'modell'
N = 512
Y, X = np.mgrid[0:N, 0:N].astype(float)


def farbig(a):
    return np.clip(np.asarray(a, float), 0, 1)


def misch(f, muster):
    return farbig(np.array(f)[None, None, :] * muster[..., None])


def bretter():
    """Fünf Dielen entlang U mit Fugen und Ästen."""
    n, h = 5, N / 5
    a = 0.86 + 0.05 * z.rauschen(N, N, 60, 1.6) + 0.02 * z.rauschen(N, N, 3, 3)
    rnd = np.random.default_rng(3)
    for i in range(n):
        s = slice(int(i * h), int((i + 1) * h)); a[s] *= 0.9 + 0.16 * rnd.random()
    for _ in range(5):
        cx, cy = rnd.random() * N, (rnd.integers(n) + 0.5) * h
        r = np.hypot((np.abs(X - cx + N / 2) % N - N / 2) / 1.7, Y - cy)
        a -= 0.28 * np.exp(-(r / 7) ** 2) + 0.05 * np.exp(-((r - 13) / 3) ** 2)
    f = np.minimum(Y % h, h - Y % h)
    return z.grau(a - 0.42 * np.exp(-(f / 1.6) ** 2))


def beton():
    a = 0.84 + 0.04 * z.rauschen(N, N, 60, 60) + 0.03 * z.rauschen(N, N, 9, 9) + 0.02 * z.rauschen(N, N, 1.5, 1.5)
    return z.grau(a)


def steine(reihen, spalten, fuge, grund, farben, versatz=0.5, saat=4):
    rnd = np.random.default_rng(saat)
    h, b = N / reihen, N / spalten
    zeile = (Y // h).astype(int) % reihen
    xx = (X + (zeile % 2) * b * versatz) % N
    spalte = (xx // b).astype(int) % spalten
    d = np.minimum(np.minimum(xx % b, b - xx % b), np.minimum(Y % h, h - Y % h))
    f = np.array(farben)[rnd.integers(len(farben), size=(reihen, spalten))] * (0.9 + 0.2 * rnd.random((reihen, spalten, 1)))
    a = f[zeile, spalte] * (1 + 0.06 * z.rauschen(N, N, 3, 3) + 0.05 * z.rauschen(N, N, 20, 20))[..., None]
    t = np.clip((d - fuge) / 2.0, 0, 1)[..., None]
    return farbig(a * t + np.array(grund) * (1 - t))


def ziegel():
    return steine(14, 4, 2.4, (0.78, 0.74, 0.68), [(0.68, 0.34, 0.25), (0.62, 0.3, 0.22), (0.74, 0.41, 0.3), (0.58, 0.29, 0.23)])


def pflaster():
    return steine(8, 6, 2.6, (0.5, 0.47, 0.42), [(0.7, 0.67, 0.62), (0.62, 0.6, 0.57), (0.75, 0.7, 0.62), (0.66, 0.6, 0.55)], saat=8)


def gras():
    a = 0.8 + 0.1 * z.rauschen(N, N, 40, 40) + 0.12 * z.rauschen(N, N, 1.2, 4)
    g = misch((0.45, 0.64, 0.27), a)
    fl = np.clip(z.rauschen(N, N, 25, 25) - 0.6, 0, 1)[..., None]
    return farbig(g * (1 - 0.35 * fl) + np.array((0.62, 0.66, 0.3)) * 0.35 * fl)


def streifen():
    """Breite Tapetenstreifen Ton in Ton (Material gibt die Farbe)."""
    return z.grau(0.9 + 0.06 * np.sign(np.sin(X / N * 2 * np.pi * 4)) + 0.01 * z.rauschen(N, N, 2, 2))


def ranken():
    """Tapete mit Zweigen und Blättern Ton in Ton."""
    m = np.zeros((N, N))
    for ox, oy in ((0, 0), (N / 2, N / 2)):
        x, y = (X - ox) % N, (Y - oy) % N
        welle = N / 4 + 26 * np.sin(y / N * 2 * np.pi)
        m = np.maximum(m, (np.abs(x - welle) < 3).astype(float))
        for i in range(8):
            cy = (i + 0.5) * N / 8; s = 1 if i % 2 else -1
            cx = N / 4 + 26 * np.sin(cy / N * 2 * np.pi) + s * 34
            u, v = (x - cx) * 0.8 + (y - cy) * 0.6 * s, -(x - cx) * 0.6 * s + (y - cy) * 0.8
            m = np.maximum(m, ((u / 32) ** 2 + (v / 12) ** 2 < 1).astype(float) * (np.abs(v) > 1.2))
    return z.grau(0.9 + 0.08 * m + 0.01 * z.rauschen(N, N, 2, 2))


def sterne():
    """Kinderzimmertapete: kleine Sterne und Punkte."""
    m = np.zeros((N, N)); rnd = np.random.default_rng(12)
    for i in range(4):
        for j in range(4):
            cx, cy = (i + 0.5 * (j % 2) + 0.25) * N / 4, (j + 0.5) * N / 4
            u, v = (X - cx + N / 2) % N - N / 2, (Y - cy + N / 2) % N - N / 2
            r, w = np.hypot(u, v), np.arctan2(v, u) + rnd.random()
            m = np.maximum(m, np.clip((15 + 8 * np.cos(5 * w) - r) / 2, 0, 1) if (i + j) % 2 else np.clip((7 - r) / 2, 0, 1))
    return z.grau(0.87 + 0.12 * m + 0.008 * z.rauschen(N, N, 2, 2))


ALLE = dict(bretter=bretter, beton=beton, ziegel=ziegel, pflaster=pflaster, gras=gras, streifen=streifen, ranken=ranken, sterne=sterne)
if __name__ == '__main__':
    nur = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    for name, f in ALLE.items():
        if not nur or name in nur:
            z.speichere(name, f())
