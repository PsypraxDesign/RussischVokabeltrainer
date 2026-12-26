"""Erzeugt module/mavzoley/modul.json und inhalt.json (Lenin-Mausoleum mit Kino der russischen Geschichte).

Die Texte stehen in werkzeuge/mavzoley/: raum.py (Wörter und Drumherum) und je Film eine Datei film_<id>.py
(Untertitel Russisch/Deutsch, Fragen). Die gemalten Szenen dazu: module/mavzoley/filme/<id>.js (gleiche Szenen-ids).
Aufruf aus dem Gorod-Ordner:  python werkzeuge/mavzoley_inhalt.py
"""
import importlib.util, json, os, re, sys

HIER = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HIER, "..", "module", "mavzoley")
REIHE = ["rus", "kreshchenie", "mongoly", "nevskiy", "groznyy", "smuta", "pyotr", "ekaterina", "voyna1812", "krepostnoe",
         "revolyutsiya", "sssr", "stalin", "voyna1941", "kosmos", "perestroyka", "rossiya", "platz"]


def lade(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HIER, "mavzoley", name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


sys.path.insert(0, HIER)
import satzteile
ERKL = satzteile.lies(lade("erklaerungen").TEXT)      # jeder Satz vollständig erklärt


def eintrag(zeile, hotspot=False):
    i, ru, de, genus, satz, hinweis, satz_de = zeile
    d = dict(id=i, ru=ru, de=de, genus=genus, satz=satz, satz_de=satz_de)
    if hotspot:
        d["hotspot"] = "hs-" + i
    if hinweis:
        d["hinweis"] = hinweis
    return d


def film(fid):
    f = lade("film_" + fid).FILM
    fehler = []
    if f["id"] != fid:
        fehler.append("id passt nicht zum Dateinamen")
    js = open(os.path.join(B, "filme", fid + ".js"), encoding="utf-8").read()
    for s in f["szenen"]:
        if not re.search(r"\b" + re.escape(s["id"]) + r"\s*[(:]", js):
            fehler.append(f"Szene {s['id']} fehlt in filme/{fid}.js")
        if not (s.get("ru") and s.get("de")):
            fehler.append(f"Szene {s['id']}: ru oder de fehlt")
        satzteile.einsetzen(ERKL, fid, s, fehler)
    fragen = []
    for q in f["fragen"]:
        texte = [q["richtig"][0]] + [x[0] for x in q["falsch"]]
        if len(set(texte)) != len(texte):
            fehler.append(f"zwei gleiche Antworten: {q['ru']}")
        fragen.append({k: v for k, v in dict(
            text=q["ru"], de=q["de"], erkl=q.get("erkl"), richtig=dict(text=q["richtig"][0], de=q["richtig"][1]),
            falsch=[dict(text=t, de=d, hinweis=h) for t, d, h in q["falsch"]]).items() if v})
    for x in fehler:
        print(f"FEHLER {fid}: {x}")
    return dict(id=fid, jahr=f["jahr"], ru=f["ru"], de=f["de"], szenen=f["szenen"], fragen=fragen), len(fehler)


modul = {
  "titel": {"ru": "мавзоле́й Ле́нина", "de": "Lenin-Mausoleum"},
  "praeposition": "в",
  "satz_hin": "Я иду́ в мавзоле́й.",
  "satz_hin_de": "Ich gehe ins Mausoleum.",
  "stufen": ["entdecken", "hoeren", "kino"],
  "stufen_titel": {"entdecken": "Entdecken", "hoeren": "Hören & Zeigen", "kino": "Kino: Geschichte Russlands"},
  "grafik": {"aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg", "raum3d": "raum3d.js",
             "raum3d_laden": {"zeichen": "🎞️", "text": "Der Filmvorführer legt die Rolle ein …"}},
  "in_stadt": False,
  "farbe": "#7a2620",
  "breite": 270
}

raum = lade("raum")
filme, fehler = [], 0
for fid in REIHE:
    f, n = film(fid)
    filme.append(f)
    fehler += n
for k in ERKL:
    print(f"FEHLER erklaerungen: {k} gehört zu keiner Szene")
    fehler += 1
inhalt = {
  "entdecken_hinweis": "Du bist im Mausoleum. Tippe auf den Sarkophag, die Wache, die Leinwand …",
  "woerter": [eintrag(z, True) for z in raum.W],
  "umgebung": [eintrag(z) for z in raum.U],
  "kino": {"titel": "Кинотеа́тр исто́рии", "titel_de": "Kino der Geschichte", "filme": filme},
}
json.dump(modul, open(os.path.join(B, "modul.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
json.dump(inhalt, open(os.path.join(B, "inhalt.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(raum.W), "Wörter,", len(raum.U), "Drumherum,", len(filme), "Filme,", sum(len(f["szenen"]) for f in filme), "Szenen,",
      sum(len(f["fragen"]) for f in filme), "Fragen,", fehler, "Fehler")
sys.exit(1 if fehler else 0)
