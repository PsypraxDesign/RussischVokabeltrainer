"""Fehlende Wörterbuch-Formen EINES Zimmers – ohne die gemeinsamen Dateien anzufassen (für paralleles Arbeiten).
Aufruf: python -X utf8 werkzeuge/haus_woerter.py <zimmer>  → werkzeuge/woerterbuch/offen_<zimmer>.txt (Form, Tabulator, Beispielsatz).
Nachtragen in werkzeuge/woerterbuch/teil_haus_<zimmer>.py: EINTRAEGE = {"форма": ("гру́ндформа", "deutsch", "Form")} – Schlüssel ohne Betonung, klein, е statt ё."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import woerterbuch as wb  # noqa: E402

zimmer = sys.argv[1]
daten, beispiel = wb.eintraege(), {}


def lauf(x):
    if isinstance(x, str):
        for w in wb.WORT.findall(re.sub(r"<[^>]+>", " ", x)):
            k = wb.schluessel(w).strip("-")
            if k:
                beispiel.setdefault(k, " ".join(x.split())[:110])
    else:
        for v in x.values() if isinstance(x, dict) else x if isinstance(x, list) else []:
            lauf(v)


for n in ("inhalt.json", "modul.json"):
    lauf(json.load(open(os.path.join(wb.WURZEL, "module", zimmer, n), encoding="utf-8")))
offen = sorted(k for k in beispiel if k not in daten)
with open(os.path.join(wb.ORDNER, f"offen_{zimmer}.txt"), "w", encoding="utf-8") as f:
    f.writelines(f"{k}\t{beispiel[k]}\n" for k in offen)
print(f"{zimmer}: {len(beispiel)} Formen, {len(offen)} fehlen → werkzeuge/woerterbuch/offen_{zimmer}.txt")
