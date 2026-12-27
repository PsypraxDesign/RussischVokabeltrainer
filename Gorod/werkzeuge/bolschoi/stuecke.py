"""Aufführungen im Bolschoi: baut den Block „kino“ (art: teatr) aus film_<id>.py und erklaerungen.py.
Wird von werkzeuge/haus/bolshoi_zal.py eingebunden; bei Lücken bricht das Erzeugen ab."""
import importlib, os, re, sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HIER, os.path.dirname(HIER)]
import satzteile

STUECKE = ["ozero", "nuss", "boris", "kartinki", "zharptitsa", "petrushka", "vesna", "ledi"]                              # Reihenfolge im Spielplan
BILDER = os.path.join(HIER, "..", "..", "module", "bolshoi_zal")


def kino():
    erkl = satzteile.lies(importlib.import_module("erklaerungen").TEXT)
    filme, fehler = [], []
    for fid in STUECKE:
        f = importlib.import_module("film_" + fid).FILM
        with open(os.path.join(BILDER, "filme", fid + ".js"), encoding="utf-8") as d:
            js = d.read()
        szenen = []
        for s in f["szenen"]:
            s = dict(s)
            if s.get("wer"):
                s["wer"] = dict(ru=s["wer"][0], de=s["wer"][1])
            if not re.search(r"\b" + re.escape(s.get("bild") or s["id"]) + r"\b", js):
                fehler.append(f"{fid}: Bild {s.get('bild') or s['id']} fehlt")
            dazu = satzteile.einsetzen(erkl, fid, s, fehler)
            if dazu:
                s["info"] = dazu
            szenen.append(s)
        fragen = [dict(text=q["ru"], de=q["de"], richtig=dict(text=q["richtig"][0], de=q["richtig"][1]),
                       falsch=[dict(text=t, de=d, hinweis=h) for t, d, h in q["falsch"]]) for q in f["fragen"]]
        musik = f.get("musik")
        if musik and not os.path.exists(os.path.join(BILDER, musik)):
            fehler.append(f"{fid}: {musik} fehlt (python -X utf8 werkzeuge/bolschoi/musik.py)")
        filme.append({k: v for k, v in dict(id=fid, jahr=f["jahr"], ru=f["ru"], de=f["de"], farbe=f.get("farbe"), musik=musik, video=f.get('video'),
                                            szenen=szenen, fragen=fragen).items() if v})
    fehler += [f"erklaerungen: {k} gehört zu keiner Szene" for k in erkl]
    if fehler:
        raise SystemExit("\n".join("FEHLER " + x for x in fehler))
    return dict(art="teatr", titel="Спекта́кль", titel_de="Die Aufführung",
                text="Der Vorhang geht auf: Die Stücke des Bolschoi, gemalt auf der Bühne. Wähle eins und schau zu.", filme=filme)
