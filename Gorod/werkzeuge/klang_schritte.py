"""Schneidet aus einer Aufnahme mit Schritten einzelne Tritte und reiht sie im festen Raster aneinander (static/klang.js, Spur mit "schritte").

  python werkzeuge/klang_schritte.py <quelle.mp3> <ziel.ogg> [--zahl 12] [--vor 28]      Raster: 0,55 s je Tritt

Genommen werden mittellaute Tritte, die für sich stehen; alle auf gleiche Lautstärke gebracht. Braucht ffmpeg und numpy.
"""
import argparse
import subprocess
import numpy as np

RATE, RASTER = 44100, 0.55
p = argparse.ArgumentParser(); p.add_argument("quelle"); p.add_argument("ziel"); p.add_argument("--zahl", type=int, default=12)
p.add_argument("--vor", type=int, default=28, help="höchstens so viele Hundertstel vor der lautesten Stelle beginnen (Holz: 7, kurzer Anschlag)")
a = p.parse_args()
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", a.quelle, "-f", "f32le", "-ac", "1", "-ar", str(RATE), "-"], check=True, capture_output=True).stdout, np.float32)
h = RATE // 100
e = np.sqrt(np.convolve(x ** 2, np.ones(4 * h) / (4 * h), "same")[::h])
leise = np.array([e[max(0, i - 6):i + 7].min() for i in range(len(e))])
gipfel = [i for i in range(40, len(e) - 50) if e[i] == e[i - 20:i + 21].max() and e[i] > 0.3 * e.max()]
wahl = []
for i in gipfel:                                    # Anfang und Ende in der Stille vor bzw. nach dem Tritt
    von = i - 28 + int(np.argmin(e[i - 28:i - 4])); bis = i + 6 + int(np.argmin(e[i + 6:i + 34]))
    von = max(von, i - a.vor)
    wahl.append((max(e[von], e[bis]) / e[i], von, min(bis, von + int(RASTER * 100) - 2), e[i]))
wahl = sorted(sorted(wahl)[:a.zahl], key=lambda w: w[1])
n = int(RASTER * RATE); aus = np.zeros(n * len(wahl), np.float32)
for k, (_, von, bis, _g) in enumerate(wahl):
    s = x[von * h:bis * h].copy(); r = int(0.012 * RATE)
    s[:r] *= np.linspace(0, 1, r); s[-3 * r:] *= np.linspace(1, 0, 3 * r)
    s *= 0.11 / np.sqrt((s ** 2).mean()); aus[k * n:k * n + len(s)] = np.tanh(s)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i", "-", "-c:a", "libvorbis", "-q:a", "4", a.ziel], input=aus.tobytes(), check=True)
print(len(wahl), "Tritte, Restgeräusch am Rand höchstens %.0f %%" % (100 * max(w[0] for w in wahl)), "Spitze %.2f" % np.abs(aus).max())
