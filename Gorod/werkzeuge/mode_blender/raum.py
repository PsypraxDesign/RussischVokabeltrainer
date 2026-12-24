"""Umfeld fürs Backen: Der andere Teil des Ladens und die Menschen werfen Schatten, stehen aber nicht im Modell."""
import importlib

import bpy

import werkstatt as w


def umfeld(*andere):
    for name in andere:
        a, b = len(w.TEILE), len(w.LEUCHTEN)
        importlib.import_module(name).bau()
        w.PROXYS.extend(w.TEILE[a:]); del w.TEILE[a:]
        for o in w.LEUCHTEN[b:]:
            bpy.data.objects.remove(o)
        del w.LEUCHTEN[b:]


def entflimmern():
    """Jedes Teil um 0 bis 3,6 mm schrumpfen, jedes anders: So liegen nie zwei gleich gerichtete Flächen genau aufeinander."""
    for i, o in enumerate(w.TEILE):
        v = o.data.vertices
        lo = [min(p.co[a] for p in v) for a in range(3)]
        hi = [max(p.co[a] for p in v) for a in range(3)]
        e = (i * 3 % 5) * 0.0009
        f = [1 - e / (hi[a] - lo[a]) if hi[a] - lo[a] > 0.012 else 1 for a in range(3)]
        for p in v:
            for a in range(3):
                m = (lo[a] + hi[a]) / 2
                p.co[a] = m + (p.co[a] - m) * f[a]
