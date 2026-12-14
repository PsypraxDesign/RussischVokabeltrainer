"""Satzübersetzungen: deutsche Fassung der Beispielsätze auf den Wortkarten (Feld "satz" in module/*/inhalt.json).

Die Grammatik-Erklärung (Gorod.satz) zeigt oben die Übersetzung des ganzen Satzes. Wo ein Baustein sie nicht
selbst mitgibt – vor allem bei den Beispielsätzen beim Entdecken –, schlägt kern.js hier nach.

Liest werkzeuge/saetze/teil_*.py
    SAETZE = {"Ру́сский текст.": "Deutscher Text."}
(Schlüssel mit oder ohne Betonung), schreibt static/saetze_de.json (Schlüssel ohne Betonung, е statt ё, klein,
Leerraum zusammengefasst – dieselbe Regel wie G.satzDe in kern.js) und meldet fehlende Sätze in
werkzeuge/saetze/offen.txt.

Aufruf: python werkzeuge/saetze.py
"""
import glob
import importlib.util
import json
import os

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDNER = os.path.join(WURZEL, "werkzeuge", "saetze")


def schluessel(t):
    return " ".join(t.replace("́", "").replace("ё", "е").replace("Ё", "Е").lower().split())


def gesucht():
    """Satz → Modul, für jeden Beispielsatz ohne eigenes satz_de."""
    saetze = {}

    for p in sorted(glob.glob(os.path.join(WURZEL, "module", "*", "inhalt.json"))):
        inhalt = json.load(open(p, encoding="utf-8"))
        modul = os.path.basename(os.path.dirname(p))
        for w in inhalt.get("woerter", []) + inhalt.get("umgebung", []):
            if isinstance(w.get("satz"), str) and not w.get("satz_de"):
                saetze.setdefault(w["satz"], modul)
    return saetze


def eintraege():
    alle = {}
    for p in sorted(glob.glob(os.path.join(ORDNER, "teil_*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
        assert spec and spec.loader
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        for ru, de in m.SAETZE.items():
            alle[schluessel(ru)] = de
    return alle


def main():
    os.makedirs(ORDNER, exist_ok=True)
    daten = eintraege()
    saetze = gesucht()
    offen = [(m, s) for s, m in saetze.items() if schluessel(s) not in daten]
    json.dump(daten, open(os.path.join(WURZEL, "static", "saetze_de.json"), "w", encoding="utf-8"),
              ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    with open(os.path.join(ORDNER, "offen.txt"), "w", encoding="utf-8") as f:
        for m, s in sorted(offen):
            f.write(f"{m}\t{s}\n")
    print(f"ok {len(daten)} Übersetzungen, {len(saetze)} Beispielsätze, {len(offen)} offen -> saetze/offen.txt")


if __name__ == "__main__":
    main()
