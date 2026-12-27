"""Erzeugt das Modul Universität, module/vysotka/ (modul.json, inhalt.json, flaechen.json, Ersatzbild innen.svg). aussen.svg bleibt von Hand.

Wörter: werkzeuge/universitet/woerter.py, Drumherum: umgebung.py, Stufe „Aufzug“: etagen.py, Klickflächen und Figuren: flaechen.py, Ersatzbild: svg.py.
Modelle aus Blender: werkzeuge/uni_blender/ (LIESMICH.md). Aufruf aus dem Gorod-Ordner:  python -X utf8 werkzeuge/universitet_inhalt.py
"""
import importlib.util
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HIER, "..", "module", "vysotka")


def lade(name):
    spec = importlib.util.spec_from_file_location("universitet_" + name, os.path.join(HIER, "universitet", name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def schreibe(datei, daten, einzug):
    tmp = os.path.join(B, datei + f".{os.getpid()}.tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(daten, f, ensure_ascii=False, indent=einzug)
    os.replace(tmp, os.path.join(B, datei))


w, u, fl = lade("woerter").BLOCK, lade("umgebung").BLOCK, lade("flaechen").BLOCK
etagen = lade("etagen").BLOCK
fehler = []
ids = [x["id"] for x in w + u]
fehler += [f"doppelte id {i}" for i in set(ids) if ids.count(i) > 1]
flaechen = {x["wort"] for x in fl["flaechen"]} | {fl["boden"]}
soll = {x["hotspot"] for x in w} | {x["id"] for x in u}
fehler += [f"ohne Klickfläche: {i}" for i in soll - flaechen] + [f"Fläche ohne Wort: {i}" for i in flaechen - soll]
for x in w + u:
    for feld in ("ru", "satz"):
        for wort in re.findall(r"[а-яёА-ЯЁ\u0301]+", x[feld]):
            if len(re.findall(r"[аеёиоуыэюяАЕЁИОУЫЭЮЯ]", wort)) > 1 and "\u0301" not in wort and "ё" not in wort.lower():
                fehler.append(f"{x['id']}: Betonung fehlt in „{wort}“")
for e in etagen["ziele"]:
    if not 1 <= e["n"] <= etagen["stockwerke"]:
        fehler.append(f"Etage {e['n']} gibt es nicht")
modul = {
    "titel": {"ru": "университе́т", "de": "Lomonossow-Universität"},
    "praeposition": "в",
    "satz_hin": "Я иду́ в университе́т.",
    "satz_hin_de": "Ich gehe in die Universität.",
    "stufen": ["entdecken", "hoeren", "aufzug"],
    "grafik": {"aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg", "raum3d": "raum3d.js",
               "raum3d_laden": {"zeichen": "🎓", "text": "Die Universität öffnet ihre Türen …"}},
    "farbe": "#7c5ea8",
    "breite": 200,
    "nebenan": [{"id": "psikhfak", "zeichen": "🧠", "ru": "На психологи́ческий факульте́т", "de": "Psychologische Fakultät"}, {"id": "metro", "zeichen": "🚇", "ru": "В метро́", "de": "Zur Metro"}],
}
schreibe("modul.json", modul, 2)
schreibe("inhalt.json", {"entdecken_hinweis": "Du stehst im Foyer der Universität. Tippe auf die Garderobe, das Drehkreuz, den Stundenplan … und geh durch die offene Tür in den Hörsaal.", "woerter": w, "umgebung": u, "etagen": etagen}, 1)
schreibe("flaechen.json", fl, None)
lade("svg").zeichne(w, os.path.join(B, "grafik"))
for f in fehler:
    print("FEHLER", f)
print("ok" if not fehler else "MANGEL", len(w), "Wörter,", len(u), "Drumherum,", len(fl["flaechen"]), "Flächen")
sys.exit(1 if fehler else 0)
