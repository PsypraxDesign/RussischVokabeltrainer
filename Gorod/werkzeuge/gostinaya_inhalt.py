"""Erzeugt module/gostinaya/modul.json und inhalt.json (Wohnzimmer im Wohnhaus, mit Fernsehprogramm) und das Ersatzbild.

Wörter: werkzeuge/gostinaya/woerter.py, Drumherum: umgebung.py, Ersatzbild: svg.py, Sendungen: film_<id>.py (Bilder: module/gostinaya/filme/<id>.js).
Der 3D-Raum kommt aus Blender (werkzeuge/wohnzimmer_blender/), die Klickflächen stehen in module/gostinaya/raum3d.js.
Aufruf aus dem Gorod-Ordner:  python -X utf8 werkzeuge/gostinaya_inhalt.py
"""
import importlib, json, os, re, sys

HIER = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HIER, "..", "module", "gostinaya")
SENDUNGEN = ["pogoda", "novosti", "reklama", "zveri", "sport", "lyubov", "detektiv", "kosmolyot"]
sys.path[:0] = [os.path.join(HIER, "gostinaya"), HIER]
import satzteile
fehler = []
ERKL = satzteile.lies(importlib.import_module("erklaerungen").TEXT)      # jeder Satz vollständig erklärt


def film(fid):
    f = importlib.import_module("film_" + fid).FILM
    with open(os.path.join(B, "filme", fid + ".js"), encoding="utf-8") as d:
        js = d.read()
    if f["id"] != fid:
        fehler.append(f"film {fid}: id passt nicht zum Dateinamen")
    szenen, fragen = [], []
    for s in f["szenen"]:
        s = dict(s)
        if isinstance(s.get("wer"), (tuple, list)):
            s["wer"] = dict(ru=s["wer"][0], de=s["wer"][1])
        bild = s.get("bild") or s["id"]
        if not re.search(r"\b" + re.escape(bild) + r"\b", js):
            fehler.append(f"film {fid}: Bild {bild} fehlt in filme/{fid}.js")
        if not (s.get("ru") and s.get("de")):
            fehler.append(f"film {fid}: Szene {s['id']} ohne ru oder de")
        dazu = satzteile.einsetzen(ERKL, fid, s, fehler)
        s.pop("info", None)
        if dazu:
            s["info"] = dazu
        szenen.append(s)
    for q in f["fragen"]:
        texte = [q["richtig"][0]] + [x[0] for x in q["falsch"]]
        if len(set(texte)) != len(texte):
            fehler.append(f"film {fid}: zwei gleiche Antworten: {q['ru']}")
        fragen.append({k: v for k, v in dict(
            text=q["ru"], de=q["de"], erkl=q.get("erkl"), richtig=dict(text=q["richtig"][0], de=q["richtig"][1]),
            falsch=[dict(text=t, de=d, hinweis=h) for t, d, h in q["falsch"]]).items() if v})
    return dict(id=fid, jahr=f["jahr"], ru=f["ru"], de=f["de"], farbe=f.get("farbe", "#2b5fa8"), szenen=szenen, fragen=fragen)


def schreibe(datei, daten, einzug):
    tmp = os.path.join(B, datei + f".{os.getpid()}.tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(daten, f, ensure_ascii=False, indent=einzug)
    os.replace(tmp, os.path.join(B, datei))


w, u = importlib.import_module("woerter"), importlib.import_module("umgebung")
ids = {x["id"] for x in w.BLOCK} | {x["id"] for x in u.BLOCK}
fehler += [f"woerter: {f}" for f in w.pruefe(w.BLOCK, ids)] + [f"umgebung: {f}" for f in u.pruefe(u.BLOCK, ids)]
fehler += [f"id '{i}' ist Wort und Drumherum" for i in {x["id"] for x in w.BLOCK} & {x["id"] for x in u.BLOCK}]
filme = [film(f) for f in SENDUNGEN]

fehler += [f"erklaerungen: {k} gehört zu keiner Szene" for k in ERKL]
inhalt = {"entdecken_hinweis": "Du bist im Wohnzimmer. Tippe auf den Fernseher, das Sofa, den Kater am Kamin …",
          "woerter": w.BLOCK, "umgebung": u.BLOCK,
          "kino": {"art": "tv", "titel": "Телеви́зор", "titel_de": "Fernsehen",
                   "text": "Such dir eine Sendung aus – hier oder an den Hüllen unter dem Fernseher. Untertitel auf Russisch und Deutsch, jedes Wort lässt sich antippen.",
                   "filme": filme}}
modul = {
  "titel": {"ru": "гости́ная", "de": "Wohnzimmer"},
  "praeposition": "в",
  "satz_hin": "Я иду́ в гости́ную.",
  "satz_hin_de": "Ich gehe ins Wohnzimmer.",
  "stufen": ["entdecken", "hoeren", "televizor"],
  "grafik": {"aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg", "raum3d": "raum3d.js",
             "raum3d_laden": {"zeichen": "📺", "text": "Im Kamin wird Feuer gemacht …"}},
  "in_stadt": False,
  "nebenan": [{"id": "dom", "zeichen": "🏠", "ru": "Домо́й", "de": "zurück ins Haus"}],
  "farbe": "#3f7076",
  "breite": 270
}
schreibe("modul.json", modul, 2)
schreibe("inhalt.json", inhalt, 1)
importlib.import_module("svg").zeichne(inhalt, os.path.join(B, "grafik"))
for f in fehler:
    print("FEHLER", f)
print("ok" if not fehler else "MANGEL", len(w.BLOCK), "Wörter,", len(u.BLOCK), "Drumherum,", len(filme), "Sendungen,", sum(len(f["szenen"]) for f in filme), "Szenen")
sys.exit(1 if fehler else 0)
