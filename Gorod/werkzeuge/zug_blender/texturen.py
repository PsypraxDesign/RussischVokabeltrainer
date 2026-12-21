"""Kachelbare Oberflächenbilder für die Zug-Modelle – alle gerechnet, keine fremden Bilder.

Die meisten sind hell (Mittelwert nahe Weiß) und werden mit der Farbe des Materials malgenommen.
Aufruf:  blender -b --factory-startup -P texturen.py        → module/poezd/modell/t_<name>.webp
Das Bild ist immer waagrecht = U (bei Holz die Faserrichtung), Kanten passen nahtlos aneinander.
"""
import sys
from pathlib import Path

import bpy
import numpy as np

ZIEL = Path(__file__).resolve().parents[2] / 'module' / 'poezd' / 'modell'
R = np.random.default_rng(11)


def rauschen(h, w, lx, ly, potenz=2.0):
    """Nahtloses Rauschen (über die Fourier-Ebene gefiltert), Mittel 0, Streuung 1; lx, ly = Größe der Flecken in Pixeln."""
    fx, fy = np.fft.fftfreq(w)[None, :], np.fft.fftfreq(h)[:, None]
    filt = 1 / (1 + (fx * lx * 2) ** 2 + (fy * ly * 2) ** 2) ** potenz
    filt[0, 0] = 0
    n = np.real(np.fft.ifft2(np.fft.fft2(R.standard_normal((h, w))) * filt))
    return n / n.std()


def grau(a):
    return np.repeat(np.clip(a, 0, 1)[..., None], 3, 2)


def hexa(f):
    return np.array([int(f[i:i + 2], 16) / 255 for i in (1, 3, 5)])


def korn():
    return grau(0.965 + 0.012 * rauschen(256, 256, 3, 3) + 0.008 * rauschen(256, 256, 40, 40))


def holz():
    h, w = 512, 1024
    y = np.arange(h)[:, None] / h
    biegung = 0.05 * rauschen(h, w, 420, 60) + 0.012 * rauschen(h, w, 160, 20)
    ringe = 0.5 + 0.5 * np.sin(2 * np.pi * (9 * (y + biegung)))
    ringe = ringe ** 2.2
    faser = rauschen(h, w, 110, 1.2, 1.4)
    poren = np.clip(rauschen(h, w, 46, 0.9, 1.6) - 1.5, 0, 1.6)
    v = 0.93 - 0.17 * ringe + 0.028 * faser - 0.12 * poren + 0.03 * rauschen(h, w, 200, 50)
    v = np.clip(v, 0.35, 1)
    return np.stack([v ** 0.82, v ** 1.05, v ** 1.35], 2)       # dunkle Maserung wird rötlich-warm


def lino():
    n = rauschen(512, 512, 2.2, 2.2)
    v = 0.93 + 0.035 * rauschen(512, 512, 60, 60)
    v = v + np.where(n > 1.5, 0.09, 0) - np.where(n < -1.5, 0.17, 0)
    v = v + 0.015 * R.standard_normal((512, 512))
    return grau(v)


def gewebe():
    n = 128
    x, y = np.meshgrid(np.arange(n), np.arange(n))
    kett = np.abs(np.sin(np.pi * x / 8)) ** 0.6
    schuss = np.abs(np.sin(np.pi * y / 8)) ** 0.6
    oben = ((x // 8 + y // 8) % 2).astype(float)
    v = 0.78 + 0.2 * (oben * kett + (1 - oben) * schuss) + 0.02 * rauschen(n, n, 3, 3) + 0.015 * rauschen(n, n, 24, 24)
    return grau(v)


def leder():
    n, zellen = 512, 900
    p = R.random((zellen, 2)) * n
    y, x = np.mgrid[0:n, 0:n]
    d1 = np.full((n, n), 1e9); d2 = np.full((n, n), 1e9)
    for px, py in p:                                            # Abstand zur nächsten und übernächsten Zelle, nahtlos
        dx = np.abs(x - px); dx = np.minimum(dx, n - dx)
        dy = np.abs(y - py); dy = np.minimum(dy, n - dy)
        d = dx * dx + dy * dy
        kleiner = d < d1
        d2 = np.where(kleiner, d1, np.minimum(d2, d))
        d1 = np.where(kleiner, d, d1)
    rand = np.sqrt(d2) - np.sqrt(d1)
    v = 0.80 + 0.17 * np.clip(rand / 5, 0, 1) ** 0.6 + 0.02 * rauschen(n, n, 70, 70)
    return grau(v)


def parkett():
    """Stabparkett, Stäbe entlang U, halb versetzt."""
    h, w = 512, 1024
    basis = holz()
    a = np.zeros((h, w, 3))
    reihen, stab = 8, w // 2
    rh = h // reihen
    for r in range(reihen):
        for s in range(2):
            x0 = s * stab + (r % 2) * stab // 2 + (r % 3) * 40
            xs = (np.arange(stab) + x0) % w
            oy, ox = R.integers(0, h - rh), R.integers(0, w)
            teil = basis[oy:oy + rh][:, (np.arange(stab) + ox) % w] * (0.82 + 0.2 * R.random())
            teil = teil.copy()
            teil[0] *= 0.55; teil[-1] *= 0.75; teil[:, 0] *= 0.5; teil[:, -1] *= 0.7
            a[r * rh:(r + 1) * rh, xs] = teil
    return np.clip(a, 0, 1)


def _laeufer(grund, rand, hell, dunkel):
    """Teppichläufer: U läuft entlang (nahtlos), V quer über die ganze Breite."""
    h, w = 384, 384
    y, x = np.mgrid[0:h, 0:w]
    a = np.tile(hexa(grund), (h, w, 1))

    def setze(maske, f):
        a[maske] = hexa(f)
    q = np.minimum(y, h - 1 - y)
    setze(q < 62, rand)
    setze((q >= 12) & (q < 18), hell); setze((q >= 54) & (q < 60), hell)
    mx = (x % 48) - 24
    setze((np.abs(mx) + np.abs(q - 36) * 1.3 < 13), hell)       # kleine Rauten im Rand
    setze((np.abs(mx) + np.abs(q - 36) * 1.3 < 6), grund)
    dx, dy = np.abs((x % 192) - 96), np.abs(y - h / 2)
    m = dx / 84 + dy / 100                                      # großes Medaillon
    setze((m < 1.0) & (m > 0.93), hell); setze((m < 0.78) & (m > 0.0), dunkel)
    setze((m < 0.78) & (m > 0.72), hell); setze(m < 0.42, hell); setze(m < 0.34, grund); setze(m < 0.14, hell)
    ex, ey = 96 - dx, np.abs(y - h / 2)                         # halbe Rauten dazwischen
    m2 = ex / 22 + np.abs(ey - 96) / 26
    setze(m2 < 1, dunkel); setze(m2 < 0.5, hell)
    flor = 0.88 + 0.07 * np.abs(np.sin(np.pi * x / 4)) * np.abs(np.sin(np.pi * y / 4)) + 0.05 * rauschen(h, w, 1.5, 1.5) + 0.03 * rauschen(h, w, 50, 30)
    return np.clip(a * flor[..., None], 0, 1)


def teppich_rot():
    return _laeufer('#9c1f28', '#6e131c', '#e0b660', '#4d1018')


def teppich_grau():
    return _laeufer('#4a5868', '#36424f', '#b9c2c8', '#2c3742')


def matratze():
    """Drell: blaue Streifen auf Leinen, Streifen laufen entlang U."""
    n = 256
    y, x = np.mgrid[0:n, 0:n]
    a = np.tile(hexa('#ece6d8'), (n, n, 1))
    t = y % 64
    a[(t >= 8) & (t < 26)] = hexa('#4d6d9c')
    a[((t >= 31) & (t < 34)) | ((t >= 0) & (t < 3))] = hexa('#4d6d9c')
    a[(t >= 44) & (t < 48)] = hexa('#b25a4c')
    web = 0.93 + 0.05 * (((x // 2 + y // 2) % 2)) + 0.02 * rauschen(n, n, 2, 2)
    return np.clip(a * web[..., None], 0, 1)


def karo():
    """Tischtuch: rot-weißes Webkaro (Streifen mischen sich wie beim echten Vichy-Karo)."""
    n = 256
    y, x = np.mgrid[0:n, 0:n]
    sx, sy = (x // 64) % 2, (y // 64) % 2
    weiss, rosa, rot = hexa('#f6f1e7'), hexa('#d98578'), hexa('#b5322a')
    s = (sx + sy)[..., None]
    a = np.where(s == 0, weiss, np.where(s == 1, rosa, rot))
    web = 0.95 + 0.04 * np.abs(np.sin(np.pi * x / 4)) * np.abs(np.sin(np.pi * y / 4)) + 0.015 * rauschen(n, n, 2, 2)
    return np.clip(a * web[..., None], 0, 1)


def damast():
    """Weißer Damast: matte und glänzende Rauten mit Blüte."""
    n = 256
    y, x = np.mgrid[0:n, 0:n]
    u, v = (x % 128) - 64, (y % 128) - 64
    w = np.arctan2(v, u)
    bl = np.hypot(u, v) < 26 + 12 * np.cos(6 * w)
    ra = np.abs(np.abs(u) + np.abs(v) - 58) < 5
    a = 0.955 - 0.055 * (bl | ra) + 0.012 * rauschen(n, n, 2, 2)
    return grau(a)


def netz():
    """Gepäcknetz: helle Schnüre in Rauten vor dunklem Grund."""
    n = 128
    y, x = np.mgrid[0:n, 0:n]
    d = np.minimum(np.abs((x + y) % 32 - 16), np.abs((x - y) % 32 - 16))
    a = np.where((d < 3.6)[..., None], hexa('#d8c79c'), hexa('#6f6248'))
    return np.clip(a * (0.95 + 0.04 * rauschen(n, n, 2, 2))[..., None], 0, 1)


def zeitung():
    h, w = 512, 360
    a = np.full((h, w), 0.9)
    a[18:58, 24:336] = 0.16; a[27:49, 36:324:26] = 0.9          # Titelzeile aus Blöcken
    a[66:69, 20:340] = 0.3
    a[82:104, 24:250] = 0.25; a[82:104, 60:250:44] = 0.9
    foto = 0.5 + 0.12 * rauschen(150, 200, 30, 18)
    foto[95:] -= 0.15
    a[116:266, 24:224] = foto
    for sp, (x1, x2, y1) in enumerate(((236, 336, 116), (24, 118, 282), (130, 224, 282), (236, 336, 300))):
        for y in range(y1, 490, 9):
            x = x1
            while x < x2:
                l = int(R.integers(6, 22))
                a[y:y + 4, x:min(x + l, x2)] = 0.42
                x += l + 4
    return grau(a) * np.array([1.0, 0.975, 0.92])


def speichere(name, a):
    h, w = a.shape[:2]
    img = bpy.data.images.new(name, w, h, alpha=False)
    img.colorspace_settings.name = 'sRGB'
    px = np.ones((h, w, 4), np.float32)
    px[..., :3] = a[::-1]                                       # Blender zählt von unten
    img.pixels.foreach_set(px.ravel())
    img.filepath_raw = str(ZIEL / f't_{name}.webp')
    img.file_format = 'WEBP'
    bpy.context.scene.render.image_settings.quality = 88
    img.save(quality=88)
    print('Bild', name, w, h, (ZIEL / f't_{name}.webp').stat().st_size // 1024, 'KB')


ALLE = dict(korn=korn, holz=holz, lino=lino, gewebe=gewebe, leder=leder, parkett=parkett, teppich_rot=teppich_rot, teppich_grau=teppich_grau,
            matratze=matratze, karo=karo, damast=damast, netz=netz, zeitung=zeitung)

if __name__ == '__main__':
    ZIEL.mkdir(parents=True, exist_ok=True)
    nur = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    for name, f in ALLE.items():
        bild = f()                                              # immer alle rechnen: sonst ändert sich der Zufall der folgenden
        if not nur or name in nur:
            speichere(name, bild)
