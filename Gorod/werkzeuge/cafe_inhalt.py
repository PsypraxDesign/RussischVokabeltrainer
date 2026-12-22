"""Ergänzt module/cafe/inhalt.json um das Drumherum des 3D-Raums (Block „umgebung“, Quelle: werkzeuge/cafe/umgebung.py).
Alles andere in inhalt.json (Wörter, Speisekarte, Dialog) ist von Hand gepflegt und bleibt unberührt.
Aufruf aus dem Gorod-Ordner:  python -X utf8 werkzeuge/cafe_inhalt.py
"""
import json, os, re, sys

HIER = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HIER, "..", "module", "cafe")
sys.path.insert(0, os.path.join(HIER, "cafe"))
import umgebung as u

datei = os.path.join(B, "inhalt.json")
with open(datei, encoding="utf-8", newline="") as f:
    roh = f.read()
daten = json.loads(roh)
fehler = u.pruefe(u.BLOCK) + [f"id '{i}' ist Wort und Drumherum" for i in {x["id"] for x in daten["woerter"]} & {x["id"] for x in u.BLOCK}]
with open(os.path.join(B, "raum3d.js"), encoding="utf-8") as f:
    raum = f.read()
im_raum = set(re.findall(r"name\('(\w+)'", raum)) | set(re.findall(r"boden: '(\w+)'", raum))
fehler += [f"im Raum, aber ohne Wort: {i}" for i in im_raum - {x["id"] for x in u.BLOCK}] + [f"Wort ohne Fläche im Raum: {i}" for i in {x["id"] for x in u.BLOCK} - im_raum]
if fehler:
    print("\n".join("FEHLER " + f for f in fehler)); sys.exit(1)
neu = {}
for k, v in daten.items():
    if k != "umgebung":
        neu[k] = v
    if k == "woerter":
        neu["umgebung"] = u.BLOCK
text = json.dumps(neu, ensure_ascii=False, indent=2) + ("\n" if roh.endswith("\n") else "")
if "\r\n" in roh:
    text = text.replace("\n", "\r\n")
tmp = datei + f".{os.getpid()}.tmp"
with open(tmp, "w", encoding="utf-8", newline="") as f:
    f.write(text)
os.replace(tmp, datei)
print(f"geschrieben: {len(neu['woerter'])} Wörter, {len(u.BLOCK)} Drumherum")
