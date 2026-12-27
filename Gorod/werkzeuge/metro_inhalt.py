"""Erzeugt module/metro/modul.json, inhalt.json und das Ersatzbild (Moskauer Metro).

Wörter: werkzeuge/metro/woerter.py, Drumherum: umgebung.py, Fahrten: fahrt.py, Durchsagen: durchsagen.py, Ersatzbild: svg.py. Raum: module/metro/raum3d.js, Modelle: werkzeuge/metro_blender/.
Aufruf aus dem Gorod-Ordner:  python -X utf8 werkzeuge/metro_inhalt.py
"""
import importlib.util, json, os, sys

HIER = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HIER, "..", "module", "metro")


def lade(name):
    spec = importlib.util.spec_from_file_location("metro_" + name, os.path.join(HIER, "metro", name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def schreibe(datei, daten, einzug):
    tmp = os.path.join(B, datei + f".{os.getpid()}.tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(daten, f, ensure_ascii=False, indent=einzug)
    os.replace(tmp, os.path.join(B, datei))


w, u, fahrt, ds = lade("woerter"), lade("umgebung"), lade("fahrt"), lade("durchsagen")
fehler = []


def betont(wo, text):
    for teil in text.replace("«", " ").replace("»", " ").split():
        if "\u0301" not in teil and "ё" not in teil and sum(c in "аеиоуыэюя" for c in teil.lower()) > 1:
            fehler.append(f"{wo}: Betonung fehlt in '{teil}'")


ids = [x["id"] for x in w.BLOCK + u.BLOCK]
fehler += [f"id doppelt: {i}" for i in set(ids) if ids.count(i) > 1]
for x in w.BLOCK + u.BLOCK:
    for k in ("ru", "de", "satz", "satz_de", "hinweis"):
        if not x.get(k):
            fehler.append(f"{x['id']}: '{k}' fehlt")
    betont(x["id"], x["ru"]); betont(x["id"], x["satz"])

ziele = []
for z in fahrt.ZIELE:
    z = {**z, "linien": [{**l, "halte": [{"st": st, "ru": ru, "de": fahrt.NAMEN_DE[ru], "info": ({"ru": i_ru, "de": i_de} if i_ru else None)} for st, ru, i_ru, i_de in l["halte"]]} for l in z["linien"]]}
    for l in z["linien"]:
        for h in l["halte"]:
            betont(z["id"], h["ru"])
            if h["info"]:
                betont(z["id"], h["info"]["ru"])
            if h["st"] and not os.path.exists(os.path.join(HIER, "metro_blender", f"st_{h['st']}.py")):
                fehler.append(f"{z['id']}: Station {h['st']} hat kein Modell")
    ziele.append(z)
for k, (ru, de) in fahrt.TEXTE.items():
    betont(k, ru.replace("{st}", ""))

namen = {h["st"]: h for z in ziele for l in z["linien"] for h in l["halte"] if h["st"]}
for z in ziele:                                             # Stationen, zu denen man nur zu Fuß kommt, und die Texte dazu
    for k in ("davor", "danach", "anfahrt"):
        t = z.get(k)
        if not t:
            continue
        betont(z["id"], t["ru"])
        if t.get("info"):
            betont(z["id"], t["info"]["ru"])
        if t.get("st"):
            namen.setdefault(t["st"], {"ru": t["name"], "de": fahrt.NAMEN_DE[t["name"]]})
            if not os.path.exists(os.path.join(HIER, "metro_blender", f"st_{t['st']}.py")):
                fehler.append(f"{z['id']}: Station {t['st']} hat kein Modell")
ansagen = []
for st, h in namen.items():
    ru, de = ds.STATION.get(st, ds.AUSGANG)
    ansagen.append({"id": "st_" + st, "st": st, "ru": ds.GRUSS[0].format(st=h["ru"]) + " " + ru, "de": ds.GRUSS[1].format(st=h["de"].split(" (")[0]) + " " + de})
fehler += [f"Durchsage: Station {s} gibt es nicht" for s in ds.STATION if s not in namen]
ansagen += [{"id": i, "ru": ru, "de": de} for i, ru, de in ds.ALLGEMEIN]
for a in ansagen:
    betont("Durchsage " + a["id"], a["ru"].replace("–", " "))

inhalt = {"entdecken_hinweis": "Du bist in der Moskauer Metro. Tippe auf den Zug, die Türen, die Rolltreppe – oder steig ein.",
          "woerter": w.BLOCK, "umgebung": u.BLOCK,
          "durchsagen": {"ansagen": ansagen},
          "fahrt": {"ziele": ziele, "texte": {k: {"ru": ru, "de": de} for k, (ru, de) in fahrt.TEXTE.items()}}}
modul = {
  "titel": {"ru": "метро́", "de": "Metro"},
  "praeposition": "в",
  "satz_hin": "Я иду́ в метро́.",
  "satz_hin_de": "Ich gehe in die Metro.",
  "stufen": ["fahrt", "entdecken", "hoeren"],
  "grafik": {"aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg", "raum3d": "raum3d.js",
             "raum3d_laden": {"zeichen": "🚇", "text": "Die Rolltreppe fährt hinunter zur Metro …"}},
  "in_stadt": False,
  "farbe": "#b3261e",
  "breite": 270
}
schreibe("modul.json", modul, 2)
schreibe("inhalt.json", inhalt, 1)
lade("svg").zeichne(os.path.join(B, "grafik"))
for f in fehler:
    print("FEHLER", f)
print("ok" if not fehler else "MANGEL", len(w.BLOCK), "Wörter,", len(u.BLOCK), "Drumherum,", len(ziele), "Ziele")
sys.exit(1 if fehler else 0)
