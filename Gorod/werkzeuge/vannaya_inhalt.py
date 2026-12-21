"""Erzeugt module/vannaya/modul.json und inhalt.json (Bad im Wohnhaus) und das Ersatzbild.

Wörter: werkzeuge/vannaya/woerter.py, Drumherum: werkzeuge/vannaya/umgebung.py, Ersatzbild: werkzeuge/vannaya/svg.py.
Der 3D-Raum kommt aus Blender (werkzeuge/bad_blender/), die Klickflächen stehen in module/vannaya/raum3d.js.
Aufruf aus dem Gorod-Ordner:  python -X utf8 werkzeuge/vannaya_inhalt.py
"""
import importlib.util, json, os, sys

HIER = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HIER, "..", "module", "vannaya")


def lade(name):
    spec = importlib.util.spec_from_file_location("vannaya_" + name, os.path.join(HIER, "vannaya", name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def schreibe(datei, daten, einzug):
    tmp = os.path.join(B, datei + f".{os.getpid()}.tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(daten, f, ensure_ascii=False, indent=einzug)
    os.replace(tmp, os.path.join(B, datei))


w, u, utro = lade("woerter"), lade("umgebung"), lade("utro")
ids = {x["id"] for x in w.BLOCK} | {x["id"] for x in u.BLOCK}
fehler = [f"woerter: {f}" for f in w.pruefe(w.BLOCK, ids)] + [f"umgebung: {f}" for f in u.pruefe(u.BLOCK, ids)]
doppelt = {x["id"] for x in w.BLOCK} & {x["id"] for x in u.BLOCK}
fehler += [f"id '{i}' ist Wort und Drumherum" for i in doppelt]
fehler += [f"utro: {f}" for f in utro.pruefe(utro.BLOCK, ids)]

inhalt = {"entdecken_hinweis": "Du bist im Bad. Tippe auf die Badewanne, die Zahnbürste, den Föhn …",
          "woerter": w.BLOCK, "umgebung": u.BLOCK}
morgen = dict(utro.BLOCK)                         # Baustein auftrag.js: auftrag = {ziele{}, utro{titel, text, runde, folgen, aufgaben}}
inhalt["auftrag"] = {"ziele": morgen.pop("ziele"), "utro": morgen}
modul = {
  "titel": {"ru": "ва́нная", "de": "Bad"},
  "praeposition": "в",
  "satz_hin": "Я иду́ в ва́нную.",
  "satz_hin_de": "Ich gehe ins Bad.",
  "stufen": ["entdecken", "hoeren", "utro"],
  "grafik": {"aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg", "raum3d": "raum3d.js",
             "raum3d_laden": {"zeichen": "🛁", "text": "Das Wasser läuft in die Wanne …"}},
  "in_stadt": False,
  "nebenan": [{"id": "dom", "zeichen": "🏠", "ru": "Домо́й", "de": "zurück ins Haus"}],
  "farbe": "#2f7f86",
  "breite": 270
}
schreibe("modul.json", modul, 2)
schreibe("inhalt.json", inhalt, 1)
lade("svg").zeichne(inhalt, os.path.join(B, "grafik"))
for f in fehler:
    print("FEHLER", f)
print("ok" if not fehler else "MANGEL", len(w.BLOCK), "Wörter,", len(u.BLOCK), "Drumherum,", len(utro.AUFGABEN), "Morgen-Aufgaben")
sys.exit(1 if fehler else 0)
