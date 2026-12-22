"""Kachelbare Oberflächen für das Wohnzimmer – gerechnet, keine fremden Bilder (Grundlagen: ../zug_blender/texturen.py).
Aufruf:  blender -b --factory-startup -P werkzeuge/wohnzimmer_blender/texturen.py   → module/gostinaya/modell/t_<name>.webp
Die gemalten Bilder (t_bilder.webp) kommen aus bilder.js."""
import importlib.util
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('zugtexturen', HIER.parent / 'zug_blender' / 'texturen.py')
z = importlib.util.module_from_spec(spec); spec.loader.exec_module(z)
z.ZIEL = HIER.parents[1] / 'module' / 'gostinaya' / 'modell'


def tapete():
    """Damasttapete Ton in Ton (0,6 m): versetzte Medaillons aus Blättern, dazwischen feine Rauten; Farbe kommt vom Material."""
    n = 512
    y, x = np.mgrid[0:n, 0:n].astype(float)
    m = np.zeros((n, n))
    for cx, cy in ((0, 0), (n / 2, n / 2)):
        u = (x - cx + n / 2) % n - n / 2
        v = (y - cy + n / 2) % n - n / 2
        r, w = np.hypot(u / 0.72, v), np.arctan2(v, u / 0.72)
        rand = 108 + 26 * np.cos(4 * w) + 10 * np.cos(8 * w)
        m = np.maximum(m, ((r < rand) & (r > rand - 9)).astype(float))            # Umriss
        m = np.maximum(m, (r < 62 + 24 * np.cos(6 * w)).astype(float) * (r > 20))   # Blüte
        m = np.maximum(m, (r < 11).astype(float))
        m = np.maximum(m, (np.abs(np.abs(u) * 0.9 + np.abs(v) - 152) < 3).astype(float))
    weich = np.real(np.fft.ifft2(np.fft.fft2(m) * np.exp(-((np.fft.fftfreq(n)[None] ** 2 + np.fft.fftfreq(n)[:, None] ** 2) * 60))))
    return z.grau(0.89 + 0.06 * weich + 0.012 * z.rauschen(n, n, 2, 2) + 0.01 * np.sin(np.pi * x / 4))


def fell():
    """Katzenfell: kurze Haare mit getigerten Querstreifen (Streifen laufen entlang V)."""
    n = 256
    x = np.arange(n)[None, :]
    v = 0.84 + 0.1 * z.rauschen(n, n, 1.2, 7) * 0.5 + 0.03 * z.rauschen(n, n, 30, 30)
    streif = np.sin(2 * np.pi * (4 * x / n + 0.06 * z.rauschen(n, n, 40, 40)))
    return z.grau(v - 0.2 * np.clip(streif - 0.35, 0, 1))


ALLE = dict(korn=z.korn, holz=z.holz, gewebe=z.gewebe, leder=z.leder, parkett=z.parkett, tapete=tapete, fell=fell)

if __name__ == '__main__':
    import sys
    z.ZIEL.mkdir(parents=True, exist_ok=True)
    nur = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    for name, f in ALLE.items():
        if not nur or name in nur:
            z.speichere(name, f())
