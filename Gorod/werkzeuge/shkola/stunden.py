"""Laufender Unterricht der Schule: setzt die Stunden urok_<id>.py zum Block „kino“ (Art „urok“, Baustein static/bausteine/kino.js) zusammen und prüft sie.
Tafelbilder: module/shkola/filme/<id>.js (kreide.js)."""
import importlib

import satzteile
from pathlib import Path

STUNDEN = "bukvy schyot slozhenie vychitanie vremya kto_chto rod mnozhestvennoe glagol gde".split()
FILME = Path(__file__).resolve().parents[2] / "module" / "shkola" / "filme"


def stunde(sid, nr, fehler, erkl):
    f = importlib.import_module(f"shkola.urok_{sid}").FILM
    js = (FILME / f"{sid}.js").read_text(encoding="utf-8")
    szenen, fragen, ids = [], [], set()
    for s in f["szenen"]:
        wer = s.get("wer")
        if s["id"] in ids:
            fehler.append(f"{sid}: Szene {s['id']} doppelt")
        ids.add(s["id"])
        if (s.get("bild") or s["id"]) not in js:
            fehler.append(f"{sid}: Tafelbild {s.get('bild') or s['id']} fehlt")
        if not (s.get("ru") and s.get("de") and s.get("info")):
            fehler.append(f"{sid}.{s['id']}: ru, de oder info fehlt")
        s = dict(s)
        satzteile.einsetzen(erkl, sid, s, fehler)      # jeder Satz vollständig erklärt
        szenen.append({k: v for k, v in {**s, "wer": dict(ru=wer[0], de=wer[1]) if wer else None}.items() if v})
    for q in f["fragen"]:
        if len({q["richtig"][0], *(x[0] for x in q["falsch"])}) != 1 + len(q["falsch"]):
            fehler.append(f"{sid}: gleiche Antworten: {q['ru']}")
        if any(len(x) != 3 or not all(x) for x in q["falsch"]):
            fehler.append(f"{sid}: falsche Antwort ohne de/hinweis: {q['ru']}")
        fragen.append({k: v for k, v in dict(text=q["ru"], de=q["de"], erkl=q.get("erkl"), richtig=dict(text=q["richtig"][0], de=q["richtig"][1]),
                                             falsch=[dict(text=t, de=d, hinweis=h) for t, d, h in q["falsch"]]).items() if v})
    return dict(id=sid, jahr=f"№ {nr}", ru=f["ru"], de=f["de"], farbe=f.get("farbe", "#2f5a48"), szenen=szenen, fragen=fragen)


def block():
    fehler = []
    erkl = satzteile.lies(importlib.import_module("shkola.erklaerungen").TEXT)
    filme = [stunde(s, n, fehler, erkl) for n, s in enumerate(STUNDEN, 1)]
    fehler += [f"erklaerungen: {k} gehört zu keiner Szene" for k in erkl]
    assert not fehler, "\n".join(fehler)
    return {"art": "urok", "titel": "Уро́к", "titel_de": "Unterricht für Anfänger",
            "text": "Setz dich dazu: Marija Iwanowna schreibt an die Tafel, die Kinder antworten. Untertitel auf Russisch und Deutsch, jedes Wort lässt sich antippen.",
            "filme": filme}
