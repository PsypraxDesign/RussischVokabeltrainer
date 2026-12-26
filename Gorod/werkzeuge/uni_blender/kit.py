"""Bauhelfer der Universität: wie Café/Wohnzimmer (Bilder von der Maltafel, Schläuche, Blätter, Gruppen), mit eigener Tafel (atlas.json)."""
import importlib.util
import json
from pathlib import Path

import bmesh

from werkstatt import fertig

HIER = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('wkit', HIER.parent / 'wohnzimmer_blender' / 'kit.py')
_k = importlib.util.module_from_spec(_s); _s.loader.exec_module(_k)
_k.ATLAS = json.loads((HIER / 'atlas.json').read_text(encoding='utf-8')); _k.N = _k.ATLAS['groesse']
_s2 = importlib.util.spec_from_file_location('wkit2', HIER.parent / 'wohnzimmer_blender' / 'kit.py')
_k2 = importlib.util.module_from_spec(_s2); _s2.loader.exec_module(_k2)
_k2.ATLAS = json.loads((HIER / 'atlas2.json').read_text(encoding='utf-8')); _k2.N = _k2.ATLAS['groesse']
uv, schlauch, gruppe, blatt = _k.uv, _k.schlauch, _k.gruppe, _k.blatt


def bild(feld, lu, ru, ro, lo, mat='u_bilder', drehung=0):
    """Feld der Tafel auf ein Viereck: Ecken links unten, rechts unten, rechts oben, links oben – so gesehen, wie man davorsteht."""
    if feld in _k2.ATLAS:
        return _k2.bild(feld, lu, ru, ro, lo, mat='u_bilder2', drehung=drehung)
    return _k.bild(feld, lu, ru, ro, lo, mat=mat, drehung=drehung)


def schild(feld, x, y, z, breit, hoch, blick='S'):
    """Senkrechtes Schild, Mitte (x, y, z), sichtbar von S/N/O/W her (Blickseite)."""
    b, h = breit / 2, hoch / 2
    p = {'S': lambda a, q: (x + a, y + q, z), 'N': lambda a, q: (x - a, y + q, z), 'O': lambda a, q: (x, y + q, z - a), 'W': lambda a, q: (x, y + q, z + a)}[blick]
    return bild(feld, p(-b, -h), p(b, -h), p(b, h), p(-b, h))
