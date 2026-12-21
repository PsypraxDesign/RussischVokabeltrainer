"""Macht aus einer Aufnahme eine nahtlose Schleife für das Hintergrundgeräusch eines Moduls (static/klang.js).

  python werkzeuge/klang_schleife.py <quelle.mp3> <ziel.ogg> --von 3 --bis 82 [--blende 3]
  python werkzeuge/klang_schleife.py <quelle.mp3> <ziel.ogg> --bis 30 --einmal     (Vorbeifahrt u. ä.: keine Schleife, nur sanfter Rand)

Ein- und Ausblendung der Aufnahme mit --von/--bis abschneiden. Das Ende wird über --blende Sekunden
in den Anfang übergeblendet, sodass der letzte Ton genau in den ersten übergeht. Braucht ffmpeg und numpy.
"""
import argparse
import subprocess
import numpy as np

RATE = 48000
p = argparse.ArgumentParser()
p.add_argument("quelle")
p.add_argument("ziel")
p.add_argument("--von", type=float, default=0)
p.add_argument("--bis", type=float, required=True)
p.add_argument("--blende", type=float, default=3)
p.add_argument("--einmal", action="store_true")
a = p.parse_args()

roh = subprocess.run(["ffmpeg", "-v", "error", "-i", a.quelle, "-f", "f32le", "-ac", "2", "-ar", str(RATE), "-"],
                     check=True, capture_output=True).stdout
ton = np.frombuffer(roh, np.float32).reshape(-1, 2)[int(a.von * RATE):int(a.bis * RATE)]
n = int(a.blende * RATE)
w = np.linspace(0, np.pi / 2, n)[:, None]
if a.einmal:
    aus = ton.copy()
    aus[:n] *= np.sin(w)
    aus[-n:] *= np.cos(w)
else:
    aus = ton[n:].copy()
    aus[-n:] = ton[-n:] * np.cos(w) + ton[:n] * np.sin(w)  # gleiche Leistung: kein Loch in der Mitte
aus *= 0.7 / np.abs(aus).max()                              # Luft nach oben, nichts übersteuert
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(RATE), "-i", "-",
                "-c:a", "libopus", "-b:a", "96k", a.ziel], input=aus.astype(np.float32).tobytes(), check=True)
print(f"ok {a.ziel}: {len(aus) / RATE:.1f} s, Sprung an der Naht {np.abs(aus[0] - aus[-1]).max():.4f}")
