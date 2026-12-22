"""Bauhelfer des Supermarkts: wie Café/Wohnzimmer (Bilder von der Maltafel, Schläuche, Blätter, Gruppen), mit eigener Tafel (atlas.json)."""
import importlib.util
import json
from pathlib import Path

import bmesh

from werkstatt import fertig

HIER = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('wkit', HIER.parent / 'wohnzimmer_blender' / 'kit.py')
_k = importlib.util.module_from_spec(_s); _s.loader.exec_module(_k)
_k.ATLAS = json.loads((HIER / 'atlas.json').read_text(encoding='utf-8')); _k.N = _k.ATLAS['groesse']
uv, schlauch, gruppe, blatt = _k.uv, _k.schlauch, _k.gruppe, _k.blatt


def bild(feld, lu, ru, ro, lo, mat='m_bilder', drehung=0):
    """Feld der Tafel auf ein Viereck: Ecken links unten, rechts unten, rechts oben, links oben – so gesehen, wie man davorsteht."""
    return _k.bild(feld, lu, ru, ro, lo, mat=mat, drehung=drehung)


def schild(feld, x, y, z, breit, hoch, blick='S'):
    """Senkrechtes Schild, Mitte (x, y, z), sichtbar von S/N/O/W her (Blickseite)."""
    b, h = breit / 2, hoch / 2
    p = {'S': lambda a, q: (x + a, y + q, z), 'N': lambda a, q: (x - a, y + q, z), 'O': lambda a, q: (x, y + q, z - a), 'W': lambda a, q: (x, y + q, z + a)}[blick]
    return bild(feld, p(-b, -h), p(b, -h), p(b, h), p(-b, h))


def preisleiste(x, y, z, lang, blick='S', hoch=0.034):
    """Preisschildchen an der Regalkante: Mitte (x, y, z), Länge lang, sichtbar von der Seite blick."""
    b, h = lang / 2, hoch / 2
    p = {'S': lambda a, q: (x + a, y + q, z), 'N': lambda a, q: (x - a, y + q, z), 'O': lambda a, q: (x, y + q, z - a), 'W': lambda a, q: (x, y + q, z + a)}[blick]
    bm = bmesh.new(); lage = bm.loops.layers.uv.new('bild')
    f = bm.faces.new([bm.verts.new(p(*e)) for e in ((-b, -h), (b, -h), (b, h), (-b, h))])
    for l, (u, v) in zip(f.loops, ((0, 0.02), (lang / 1.92, 0.02), (lang / 1.92, 0.98), (0, 0.98))):
        l[lage].uv = (u, v)
    return fertig(bm, 'm_preise', uv='fertig')
