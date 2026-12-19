"""Erzeugt module/kukhnya/modul.json und inhalt.json (Küche im Wohnhaus).

Die Inhalte stehen je Stufe in werkzeuge/kukhnya/<teil>.py (BLOCK und pruefe(block, ids)); fehlt ein Teil, fehlt seine Stufe.
Danach zeichnet werkzeuge/kukhnya/svg.py das Ersatzbild (innen.svg mit allen Klickflächen).
Aufruf aus dem Gorod-Ordner:  python -X utf8 werkzeuge/kukhnya_inhalt.py
"""
import importlib.util, json, os, sys, traceback

HIER = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HIER, "..", "module", "kukhnya")
fehler = []


def lade(name):
    p = os.path.join(HIER, "kukhnya", name + ".py")
    if not os.path.exists(p):
        return None
    try:
        sys.path.insert(0, os.path.join(HIER, "kukhnya"))
        spec = importlib.util.spec_from_file_location("kukhnya_" + name, p)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m
    except Exception:
        fehler.append(f"{name}.py lässt sich nicht laden:\n" + traceback.format_exc(limit=-2))
        return None
    finally:
        sys.path.pop(0)


def schreibe(datei, daten, einzug):
    tmp = os.path.join(B, datei + f".{os.getpid()}.tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(daten, f, ensure_ascii=False, indent=einzug)
    os.replace(tmp, os.path.join(B, datei))


w, u = lade("woerter"), lade("umgebung")
woerter, umgebung = (w.BLOCK if w else []), (u.BLOCK if u else [])
ids = {x["id"] for x in woerter} | {x["id"] for x in umgebung}
inhalt = {"entdecken_hinweis": "Du bist in Weras Küche. Tippe auf den Kühlschrank, den Topf, das Gemüse …", "woerter": woerter, "umgebung": umgebung}
for m, name in ((w, "woerter"), (u, "umgebung")):
    if m and hasattr(m, "pruefe"):
        fehler += [f"{name}: {f}" for f in m.pruefe(m.BLOCK, ids)]

da = set()
gerichte = []
for teil in ("rezepte_1", "rezepte_2"):
    m = lade(teil)
    if m:
        fehler += [f"{teil}: {f}" for f in m.pruefe(m.BLOCK, ids)]
        gerichte += m.BLOCK
if gerichte:
    inhalt["kochen"] = {"gerichte": gerichte}
    da.add("kochen")
for teil in ("zeiten", "vkus", "zdorovye", "produkty", "stol", "obed"):
    m = lade(teil)
    if not m:
        continue
    fehler += [f"{teil}: {f}" for f in m.pruefe(m.BLOCK, ids)]
    da.add(teil)
    if teil in ("produkty", "stol"):        # Baustein auftrag.js: BLOCK = {titel, text, runde, ziele{}, aufgaben[]}
        a = inhalt.setdefault("auftrag", {"ziele": {}})
        block = dict(m.BLOCK)
        a["ziele"].update(block.pop("ziele"))
        a[teil] = block
    elif teil == "obed":                    # Baustein schalter.js: BLOCK = die Schlüssel, die er in inhalt.json erwartet
        for k, v in m.BLOCK.items():
            inhalt.setdefault(k, {}).update(v) if isinstance(v, dict) else inhalt.__setitem__(k, v)
    else:
        inhalt[teil] = m.BLOCK

STUFEN = ["entdecken", "hoeren", "produkty", "kochen", "zeiten", "vkus", "zdorovye", "stol", "obed"]
modul = {
  "titel": {"ru": "ку́хня", "de": "Küche"},
  "praeposition": "на",
  "satz_hin": "Я иду́ на ку́хню.",
  "satz_hin_de": "Ich gehe in die Küche.",
  "stufen": [s for s in STUFEN if s in da or s in ("entdecken", "hoeren")],
  "stufen_titel": {"kochen": "Mit Wera kochen"},
  "grafik": {"aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg", "raum3d": "raum3d.js",
             "raum3d_laden": {"zeichen": "🍲", "text": "Wera bindet die Schürze um …"}},
  "in_stadt": False,
  "nebenan": [{"id": "dom", "zeichen": "🏠", "ru": "Домо́й", "de": "zurück ins Haus"}],
  "farbe": "#2c5f9e",
  "breite": 270
}
schreibe("modul.json", modul, 2)
schreibe("inhalt.json", inhalt, 1)
s = lade("svg")
if s:
    s.zeichne(inhalt, os.path.join(B, "grafik"))
for f in fehler:
    print("FEHLER", f)
print("ok" if not fehler else "MANGEL", len(woerter), "Wörter,", len(umgebung), "Drumherum,", len(gerichte), "Gerichte, Stufen:", ", ".join(modul["stufen"]))
sys.exit(1 if fehler else 0)
