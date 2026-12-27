"""Город — lokaler Server der Stadt-Lern-App.

Liefert den Kern (static/), die Gebaeude-Module (module/<name>/) und
speichert den Spielstand sofort in daten/spielstand.json.

Jedes Modul ist ein Ordner mit modul.json, inhalt.json und grafik/.
Beim Start prueft der Server jedes Modul gegen die Modul-Beschreibung
(siehe MODULE.md) und meldet Fehler an die Oberflaeche, statt still
zu scheitern.
"""

import json
import os
import re
import shutil
from pathlib import Path

from flask import Flask, abort, jsonify, request, send_from_directory

BASIS = Path(__file__).resolve().parent
STATIC = BASIS / "static"
MODULE = BASIS / "module"
# Für Tests: GOROD_DATEN und GOROD_PORT setzen, damit der Spielstand des
# Nutzers und sein laufender Server unberührt bleiben.
DATEN = Path(os.environ.get("GOROD_DATEN", BASIS / "daten"))
SPIELSTAND = DATEN / "spielstand.json"

# Stimmen und Schluessel kommen aus dem Vokabeltrainer — nur diese Dateien,
# damit es Azure-Modul und Schluessel weiterhin nur einmal gibt.
VOKABELTRAINER = Path(os.environ.get("GOROD_VOKABELTRAINER", BASIS.parent / "Vokabeltrainer"))
GETEILT = {
    "api-key.js": VOKABELTRAINER / "api-key.js",
    "tts.js": VOKABELTRAINER / "js" / "tts.js",
    "azure-tts.js": VOKABELTRAINER / "js" / "azure-tts.js",
}

PORT = int(os.environ.get("GOROD_PORT", 5083))

app = Flask(__name__, static_folder=None)


# ---------------------------------------------------------------------------
# Modul-Pruefung
# ---------------------------------------------------------------------------
SCHALTER = {"pass", "gepaeck", "zoll", "fahrkarte", "zug", "theke", "kasse", "unterricht", "anprobe",
           "tee", "provodnitsa", "sosedi", "klasse",   # schalter.js (Zug: tee … klasse)
           "vozvrat", "atele", "obed"}                         # Mode: Umtausch (Damen), Maßatelier (Herren)
AUFTRAEGE = {"platz", "verstauen", "kto", "poryadok", "produkty", "stol", "utro", "zadaniya"}   # auftrag.js: Ziele im Zug / in der Mode antippen
TAFELN = {"fahrplan", "stundenplan"}   # fahrplan.js: Abfahrtstafel / Stundenplan
STUFEN = {"entdecken", "hoeren", "dialog", "bezahlen", "wo", "etagen", "aufzug", "einkaufen", "rechnen", "literatur", "wege", "kasus",
          "durchsagen", "naryad", "kino", "kochen", "zeiten", "vkus", "zdorovye", "televizor", "urok", "spektakl", "fahrt", "poezdka", "avto", "dopros", "istoriya", "uprazhneniya"} | SCHALTER | TAFELN | AUFTRAEGE

# Kleidung (naryad.js, static/raum3d_mode.js): Art -> belegte Slots; ein neues Teil verdraengt alles im selben Slot
KLEIDER_SLOTS = {
    "kleid": {"oben", "unten"}, "anzug": {"jacke", "unten"}, "rock": {"unten"}, "hose": {"unten"}, "jeans": {"unten"},
    "pulli": {"oben"}, "bluse": {"oben"}, "hemd": {"oben"}, "sakko": {"jacke"}, "mantel": {"mantel"}, "jacke": {"mantel"},
    "schal": {"hals"}, "krawatte": {"kragen"}, "guertel": {"taille"}, "muetze": {"kopf"}, "handschuhe": {"haende"},
    "pumps": {"fuesse"}, "schuhe": {"fuesse"}, "stiefel": {"fuesse"}, "socken": {"socken"}, "tasche": {"tasche"},
}
HEX_FARBE = re.compile(r"^#[0-9a-fA-F]{6}$")
# Aktionen, die ein Schalter-Knoten (`raum`) am 3D-Raum ausloesen darf
RAUM_AKTIONEN = {"vorhang_zu", "vorhang_auf", "spiegel", "spiegel_passt", "spiegel_weg", "massband", "stoff", "tresen", "tresen_weg"}


def _pflicht(obj, schluessel, typ, ort, fehler):
    if not isinstance(obj, dict) or schluessel not in obj:
        fehler.append(f"{ort}: '{schluessel}' fehlt")
        return None
    wert = obj[schluessel]
    if not isinstance(wert, typ):
        fehler.append(f"{ort}: '{schluessel}' hat den falschen Typ")
        return None
    return wert


def pruefe_modul(ordner: Path):
    """Gibt (modul_info, fehlerliste) zurueck."""
    fehler = []
    name = ordner.name
    try:
        modul = json.loads((ordner / "modul.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None, [f"{name}: modul.json fehlt"]
    except json.JSONDecodeError as e:
        return None, [f"{name}/modul.json: kein gueltiges JSON ({e})"]
    try:
        inhalt = json.loads((ordner / "inhalt.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None, [f"{name}: inhalt.json fehlt"]
    except json.JSONDecodeError as e:
        return None, [f"{name}/inhalt.json: kein gueltiges JSON ({e})"]

    ort = f"{name}/modul.json"
    _pflicht(modul, "titel", dict, ort, fehler)
    praep = _pflicht(modul, "praeposition", str, ort, fehler)
    if praep and praep not in ("в", "на", "во", "у"):
        fehler.append(f"{ort}: 'praeposition' muss в, во, на oder у sein")
    stufen = _pflicht(modul, "stufen", list, ort, fehler) or []
    for s in stufen:
        if s not in STUFEN:
            fehler.append(f"{ort}: unbekannte Stufe '{s}'")
    grafik = _pflicht(modul, "grafik", dict, ort, fehler) or {}
    svg_text = {}
    for art in ("aussen", "innen"):
        datei = grafik.get(art)
        if not datei:
            fehler.append(f"{ort}: grafik.{art} fehlt")
            continue
        pfad = ordner / datei
        if not pfad.exists():
            fehler.append(f"{ort}: Grafik {datei} fehlt")
        else:
            svg_text[art] = pfad.read_text(encoding="utf-8")

    # Klickflaechen muessen in der Innen-Grafik existieren
    innen = svg_text.get("innen", "")
    ids_im_bild = set(re.findall(r'\bid="([^"]+)"', innen))
    ort = f"{name}/inhalt.json"
    woerter = _pflicht(inhalt, "woerter", list, ort, fehler) or []
    wort_ids = set()
    for i, w in enumerate(woerter):
        wo = f"{ort} woerter[{i}]"
        for k in ("id", "ru", "de", "hotspot"):
            _pflicht(w, k, str, wo, fehler)
        if isinstance(w, dict):
            wort_ids.add(w.get("id"))
            if innen and w.get("hotspot") not in ids_im_bild:
                fehler.append(f"{wo}: Klickflaeche '{w.get('hotspot')}' nicht in der Grafik")

    # Drumherum des 3D-Raums (Boden, Wand, Lampe ...): optional, aber wenn, dann vollstaendig
    umgebung = inhalt.get("umgebung")
    if umgebung is not None:
        if not isinstance(umgebung, list):
            fehler.append(f"{ort}: 'umgebung' muss eine Liste sein")
        else:
            for i, u in enumerate(umgebung):
                for k in ("id", "ru", "de"):
                    _pflicht(u, k, str, f"{ort} umgebung[{i}]", fehler)

    raeume = inhalt.get("raeume")
    if raeume is not None:
        raum_ids = set()
        for i, r in enumerate(raeume):
            wo = f"{ort} raeume[{i}]"
            for k in ("id", "ru", "de", "wo"):
                _pflicht(r, k, str, wo, fehler)
            a = r.get("ansicht")
            if not (isinstance(a, list) and len(a) == 4):
                fehler.append(f"{wo}: 'ansicht' braucht [x, y, Breite, Hoehe]")
            raum_ids.add(r.get("id"))
            if innen and f"raum-{r.get('id')}" not in ids_im_bild:
                fehler.append(f"{wo}: Gruppe 'raum-{r.get('id')}' fehlt in der Grafik")
        for i, w in enumerate(woerter):
            if isinstance(w, dict) and w.get("raum") not in raum_ids:
                fehler.append(f"{ort} woerter[{i}]: Zimmer '{w.get('raum')}' unbekannt")
    elif "wo" in stufen:
        fehler.append(f"{ort}: Stufe 'wo' braucht 'raeume'")

    if "dialog" in stufen:
        dialog = _pflicht(inhalt, "dialog", dict, ort, fehler) or {}
        knoten = dialog.get("knoten", {})
        start = dialog.get("start")
        if start not in knoten:
            fehler.append(f"{ort}: dialog.start '{start}' ist kein Knoten")
        for kid, k in knoten.items():
            ziele = [o.get("weiter") for o in k.get("optionen", []) if o.get("weiter")]
            if k.get("weiter"):
                ziele.append(k["weiter"])
            for z in ziele:
                if z not in knoten:
                    fehler.append(f"{ort}: Knoten '{kid}' verweist auf unbekannten Knoten '{z}'")
        menue = inhalt.get("menue", [])
        menue_ids = {m.get("id") for m in menue}
        menue_arten = {m.get("art") for m in menue}
        for kid, k in knoten.items():
            a = k.get("auswahl")
            if a and a.get("art") not in menue_arten:
                fehler.append(f"{ort}: Knoten '{kid}' waehlt aus Art '{a.get('art')}', die im Menue fehlt")
            for o in k.get("optionen", []):
                if o.get("zahlart") and o["zahlart"] not in ("bar", "karte"):
                    fehler.append(f"{ort}: Knoten '{kid}': zahlart muss bar oder karte sein")
        for a in dialog.get("auftraege", []):
            for teil in a.get("teile", []):
                if teil not in menue_ids:
                    fehler.append(f"{ort}: Auftrag nennt unbekanntes Gericht '{teil}'")
        for m in menue:
            sid = m.get("auf_dem_tisch")
            if sid and innen and sid not in ids_im_bild:
                fehler.append(f"{ort}: Tisch-Grafik '{sid}' fuer {m.get('id')} fehlt")

    if SCHALTER & set(stufen):
        reise = _pflicht(inhalt, "reise", dict, ort, fehler) or {}
        reisende = reise.get("reisende") or []
        if not reisende:
            fehler.append(f"{ort}: reise.reisende ist leer")
        figuren = reise.get("figuren", {})
        for s in [x for x in stufen if x in SCHALTER]:
            szene = (reise.get("szenen") or {}).get(s)
            if not isinstance(szene, dict):
                fehler.append(f"{ort}: reise.szenen.{s} fehlt")
                continue
            knoten = szene.get("knoten", {})
            if szene.get("start") not in knoten:
                fehler.append(f"{ort}: reise.szenen.{s}.start ist kein Knoten")
            for kid, k in knoten.items():
                wo = f"{ort} szenen.{s}.{kid}"
                if k.get("sprecher") not in figuren:
                    fehler.append(f"{wo}: Sprecher '{k.get('sprecher')}' fehlt in reise.figuren")
                if not (k.get("optionen") or k.get("feld") or k.get("weiter")):
                    fehler.append(f"{wo}: Sackgasse (weder optionen noch feld noch weiter)")
                ziele = [o.get("weiter") for o in k.get("optionen", []) if o.get("weiter")]
                if k.get("weiter"):
                    ziele.append(k["weiter"])
                for z in ziele:
                    if z not in knoten:
                        fehler.append(f"{wo}: verweist auf unbekannten Knoten '{z}'")
                if k.get("feld"):
                    for r in reisende:
                        f = (r.get("felder") or {}).get(k["feld"])
                        if not (isinstance(f, dict) and "richtig" in f and f.get("falsch")):
                            fehler.append(f"{wo}: Reisende(r) '{r.get('id')}' hat kein Feld '{k['feld']}'")
                if k.get("aktion") == "bezahlen":
                    for r in reisende:
                        if not isinstance(r.get("preis"), int) or r["preis"] <= 0:
                            fehler.append(f"{wo}: Reisende(r) '{r.get('id')}' braucht 'preis' zum Bezahlen")
                if k.get("raum") is not None:      # Aktionen am 3D-Raum (Vorhang, Spiegel, Tresen ...)
                    namen = k["raum"] if isinstance(k["raum"], list) else [k["raum"]]
                    for n in namen:
                        if n not in RAUM_AKTIONEN:
                            fehler.append(f"{wo}: raum '{n}' ist keine bekannte Raum-Aktion")
                    for r in reisende:
                        if {"spiegel", "spiegel_passt"} & set(namen):
                            an = r.get("anprobe")
                            if not (isinstance(an, dict) and an.get("art") in KLEIDER_SLOTS and HEX_FARBE.match(str(an.get("farbe", "")))
                                    and an.get("passt") in ("klein", "gross")):
                                fehler.append(f"{wo}: Reisende(r) '{r.get('id')}' braucht anprobe {{art, farbe, passt: klein|gross}} fuer den Spiegel")
                        if "tresen" in namen:
                            zu = r.get("zurueck")
                            if not (isinstance(zu, dict) and zu.get("art") in KLEIDER_SLOTS and HEX_FARBE.match(str(zu.get("farbe", "")))):
                                fehler.append(f"{wo}: Reisende(r) '{r.get('id')}' braucht zurueck {{art, farbe}} fuer den Tresen")
                        if "stoff" in namen and not HEX_FARBE.match(str(r.get("stoff", ""))):
                            fehler.append(f"{wo}: Reisende(r) '{r.get('id')}' braucht stoff (#rrggbb) fuer den Stoffballen")

    if "einkaufen" in stufen:
        reisende = (inhalt.get("reise") or {}).get("reisende") or []
        if not reisende:
            fehler.append(f"{ort}: Stufe 'einkaufen' braucht reise.reisende mit 'liste'")
        for r in reisende:
            for posten in r.get("liste") or []:
                if posten.get("ware") not in wort_ids:
                    fehler.append(f"{ort}: Einkauf '{r.get('id')}': Ware '{posten.get('ware')}' ist kein Wort mit Klickflaeche")
            if not r.get("liste"):
                fehler.append(f"{ort}: Einkauf '{r.get('id')}' hat keine 'liste'")

    if "rechnen" in stufen:
        r = _pflicht(inhalt, "rechnen", dict, ort, fehler) or {}
        nomen_ids = {n.get("id") for n in r.get("nomen", []) if len(n.get("ru", [])) == 3}
        if not nomen_ids:
            fehler.append(f"{ort}: rechnen.nomen braucht Woerter mit drei Formen")
        for i, a in enumerate(r.get("aufgaben", [])):
            if a.get("op") not in ("+", "−") or not set(a.get("nomen", [])) <= nomen_ids:
                fehler.append(f"{ort}: rechnen.aufgaben[{i}]: op muss + oder − sein, Nomen muessen existieren")
            for key in re.findall(r"\[[^\]|]+\|(\w+)\]", a.get("text", "")):
                if key not in r.get("grammatik", {}):
                    fehler.append(f"{ort}: rechnen.aufgaben[{i}]: Grammatik-Schluessel '{key}' fehlt in rechnen.grammatik")

    if "literatur" in stufen:
        lit = _pflicht(inhalt, "literatur", dict, ort, fehler) or {}
        if not lit.get("texte"):
            fehler.append(f"{ort}: literatur.texte ist leer")
        for t in lit.get("texte", []):
            if not t.get("zeilen") or not t.get("fragen"):
                fehler.append(f"{ort}: Text '{t.get('id')}' braucht zeilen und fragen")
            for i, f in enumerate(t.get("fragen", [])):
                if not (f.get("richtig") and f.get("falsch")):
                    fehler.append(f"{ort}: Text '{t.get('id')}' Frage {i}: richtig und falsch fehlen")
                if f.get("zeile") is not None and not 0 <= f["zeile"] < len(t.get("zeilen", [])):
                    fehler.append(f"{ort}: Text '{t.get('id')}' Frage {i}: Zeile {f['zeile']} gibt es nicht")

    if "wege" in stufen:
        wege = _pflicht(inhalt, "wege", dict, ort, fehler) or {}
        if not wege.get("fragen"):
            fehler.append(f"{ort}: wege.fragen ist leer")
        for i, f in enumerate(wege.get("fragen", [])):
            texte = [(f.get("richtig") or {}).get("text")] + [x.get("text") for x in f.get("falsch", [])]
            if "…" not in f.get("text", "") or not f.get("bild") or len(texte) < 2 or len(set(texte)) != len(texte):
                fehler.append(f"{ort}: wege.fragen[{i}]: braucht Lücke (…), bild, richtig und verschiedene falsche Antworten")

    if "kasus" in stufen:           # kasus.js: Fälle am Bahnhof (werkzeuge/vokzal_kasus.py)
        ks = _pflicht(inhalt, "kasus", dict, ort, fehler) or {}
        ids = {s.get("id") for s in ks.get("schritte", [])}
        if not ks.get("aufgaben") or not ids:
            fehler.append(f"{ort}: kasus braucht schritte und aufgaben")
        for i, f in enumerate(ks.get("aufgaben", [])):
            texte = [(f.get("richtig") or {}).get("text")] + [x.get("text") for x in f.get("falsch", [])]
            if ("…" not in f.get("text", "") or f.get("schritt") not in ids or len(texte) < 2 or len(set(texte)) != len(texte)
                    or not all(x.get("de") for x in f.get("falsch", []))):
                fehler.append(f"{ort}: kasus.aufgaben[{i}]: braucht Lücke (…), bekannten Schritt, richtig und verschiedene falsche Antworten mit de")

    if "naryad" in stufen:          # naryad.js: Schaufensterpuppe einkleiden
        nr = _pflicht(inhalt, "naryad", dict, ort, fehler) or {}
        wo = f"{ort} naryad"
        for k in ("titel", "text", "puppe_ru", "puppe_de"):
            _pflicht(nr, k, str, wo, fehler)
        if nr.get("figur") not in ("f", "m"):
            fehler.append(f"{wo}: figur muss f oder m sein")
        if not isinstance(nr.get("runde", 6), int) or nr.get("runde", 6) <= 0:
            fehler.append(f"{wo}: runde muss eine positive Zahl sein")
        teile = nr.get("teile")
        if not isinstance(teile, dict) or not teile:
            fehler.append(f"{wo}: teile fehlt oder ist leer")
            teile = {}
        for tid, t in teile.items():
            tw = f"{wo}.teile['{tid}']"
            if tid not in wort_ids:
                fehler.append(f"{tw}: kein Wort in woerter")
            if not isinstance(t, dict):
                fehler.append(f"{tw}: kein Objekt")
                continue
            if t.get("art") not in KLEIDER_SLOTS:
                fehler.append(f"{tw}: art '{t.get('art')}' unbekannt")
            if not HEX_FARBE.match(str(t.get("farbe", ""))):
                fehler.append(f"{tw}: farbe muss #rrggbb sein")
            for k in ("akk", "akk_de"):
                if not (isinstance(t.get(k), str) and t[k]):
                    fehler.append(f"{tw}: '{k}' fehlt")
        aufgaben = nr.get("aufgaben")
        if not isinstance(aufgaben, list) or not aufgaben:
            fehler.append(f"{wo}: aufgaben ist leer")
            aufgaben = []
        ids = set()
        for i, a in enumerate(aufgaben):
            aw = f"{wo}.aufgaben[{i}]"
            if not isinstance(a, dict):
                fehler.append(f"{aw}: kein Objekt")
                continue
            for k in ("id", "ru", "de", "hinweis"):
                _pflicht(a, k, str, aw, fehler)
            if a.get("id") in ids:
                fehler.append(f"{aw}: id '{a.get('id')}' kommt doppelt vor")
            ids.add(a.get("id"))
            soll = a.get("soll")
            if not isinstance(soll, list) or not soll or not all(isinstance(g, list) and g for g in soll):
                fehler.append(f"{aw}: soll braucht eine Liste nichtleerer Gruppen")
                continue
            belegt = {}
            for gi, gruppe in enumerate(soll):
                slots = None
                for tid in gruppe:
                    if tid not in teile:
                        fehler.append(f"{aw}: soll nennt '{tid}', das nicht in naryad.teile steht")
                        continue
                    s = KLEIDER_SLOTS.get(teile[tid].get("art"), set()) if isinstance(teile[tid], dict) else set()
                    if slots is None:
                        slots = s
                    elif s != slots:
                        fehler.append(f"{aw}: Alternativen in soll[{gi}] liegen nicht im gleichen Slot ('{tid}')")
                for s in (slots or set()):
                    if s in belegt and belegt[s] != gi:
                        fehler.append(f"{aw}: soll[{gi}] und soll[{belegt[s]}] belegen beide den Slot '{s}'")
                    belegt[s] = gi
            for tid in (a.get("falsch") or {}):
                if tid not in teile:
                    fehler.append(f"{aw}: falsch['{tid}'] steht nicht in naryad.teile")
            if a.get("danach") is not None and not (isinstance(a["danach"], dict) and a["danach"].get("ru") and a["danach"].get("de")):
                fehler.append(f"{aw}: danach braucht ru und de")

    for tafel in [x for x in stufen if x in TAFELN]:
        fp = _pflicht(inhalt, tafel, dict, ort, fehler) or {}
        zug_ids = {z.get("id") for z in (fp.get("zuege") or fp.get("zeilen") or [])}
        if not zug_ids:
            fehler.append(f"{ort}: {tafel} braucht zuege oder zeilen")
        for i, f in enumerate(fp.get("fragen", [])):
            wo = f"{ort} {tafel}.fragen[{i}]"
            if (f.get("zeile") or f.get("zug")) not in zug_ids:
                fehler.append(f"{wo}: unbekannte Zeile '{f.get('zeile') or f.get('zug')}'")
            if not (isinstance(f.get("richtig"), dict) and f.get("falsch")):
                fehler.append(f"{wo}: braucht richtig und falsch")
            texte = [f.get("richtig", {}).get("text")] + [x.get("text") for x in f.get("falsch", [])]
            if len(set(texte)) != len(texte):
                fehler.append(f"{wo}: zwei Antworten sind gleich")

    if "poezdka" in stufen:      # poezdka.js: Fahrt nach St. Petersburg (Zug von innen)
        pz = _pflicht(inhalt, "poezdka", dict, ort, fehler) or {}
        for z in pz.get("zuege", []):
            for richtung in ("hin", "zurueck"):
                for i, sz in enumerate(z.get(richtung) or []):
                    wo = f"{ort} poezdka.{z.get('id')}.{richtung}[{i}]"
                    if not sz.get("ru") or not sz.get("de"):
                        fehler.append(f"{wo}: braucht ru und de")
                    if sz.get("art") == "frage" and (not any(x.get("ok") for x in sz.get("antworten", []))
                                                     or any(not x.get("de") or (not x.get("ok") and not x.get("hinweis")) for x in sz["antworten"])):
                        fehler.append(f"{wo}: braucht eine richtige Antwort, jede ein de, jede falsche einen hinweis")
        if not pz.get("zuege"):
            fehler.append(f"{ort}: poezdka braucht zuege")

    if "dopros" in stufen:       # dopros.js: Verhör am Schlagbaum
        dp = _pflicht(inhalt, "dopros", dict, ort, fehler) or {}
        for i, s in enumerate((s for a in dp.get("abschnitte") or [] for s in a.get("schritte") or []), 1):
            if s.get("art") not in ("sage", "frage", "pruefe") or s.get("wer") not in (dp.get("wachen") or {}) or not s.get("ru") or not s.get("de"):
                fehler.append(f"{ort}: dopros Schritt {i} unvollständig")
            if s.get("art") != "sage" and not s.get("antworten"):
                fehler.append(f"{ort}: dopros Schritt {i} ohne Antworten")
    if "avto" in stufen:         # avto.js: Autofahrt (Garage, Tankstelle)
        av = _pflicht(inhalt, "avto", dict, ort, fehler) or {}
        for i, s in enumerate(av.get("schritte") or [], 1):
            if s.get("art") not in ("sage", "tat", "wahl", "frage", "ankunft") or not s.get("ru") or not s.get("de"):
                fehler.append(f"{ort}: avto.schritte[{i}] unvollständig")
            if s.get("art") == "tat" and s.get("ziel") not in (av.get("worte") or {}):
                fehler.append(f"{ort}: avto.schritte[{i}] Ziel „{s.get('ziel')}“ ohne Wort")
        if not av.get("schritte"):
            fehler.append(f"{ort}: avto braucht schritte")

    if "durchsagen" in stufen:      # durchsage.js: Lautsprecher-Durchsagen am Gate (Flughafen)
        ds = _pflicht(inhalt, "durchsagen", dict, ort, fehler) or {}
        flug_ids = {f.get("id") for f in ds.get("fluege", [])}
        if not ds.get("ansagen"):
            fehler.append(f"{ort}: durchsagen braucht ansagen")
        for i, a in enumerate(ds.get("ansagen", [])):
            wo = f"{ort} durchsagen.ansagen[{i}]"
            if not (a.get("id") and a.get("ru") and a.get("de") and a.get("fragen")):
                fehler.append(f"{wo}: braucht id, ru, de und fragen")
            if a.get("flug") and a["flug"] not in flug_ids:
                fehler.append(f"{wo}: unbekannter Flug '{a['flug']}'")
            for j, f in enumerate(a.get("fragen", [])):
                texte = [f.get("richtig", {}).get("text")] + [x.get("text") for x in f.get("falsch", [])]
                if not (f.get("text") and isinstance(f.get("richtig"), dict) and f.get("falsch")):
                    fehler.append(f"{wo}.fragen[{j}]: braucht text, richtig und falsch")
                elif len(set(texte)) != len(texte):
                    fehler.append(f"{wo}.fragen[{j}]: zwei Antworten sind gleich")

    if {"kino", "televizor", "urok", "spektakl"} & set(stufen):     # kino.js: Filme mit Untertiteln (Mausoleum), Fernsehen (Wohnhaus); Bilder in filme/<id>.js
        kino = _pflicht(inhalt, "kino", dict, ort, fehler) or {}
        if not kino.get("filme"):
            fehler.append(f"{ort}: kino braucht filme")
        for i, f in enumerate(kino.get("filme", [])):
            wo = f"{ort} kino.filme[{i}]"
            for k in ("id", "jahr", "ru", "de"):
                _pflicht(f, k, str, wo, fehler)
            if not (ordner / "filme" / f"{f.get('id')}.js").exists():
                fehler.append(f"{wo}: filme/{f.get('id')}.js fehlt")
            if not f.get("szenen") or any(not (s.get("id") and s.get("ru") and s.get("de")) for s in f["szenen"]):
                fehler.append(f"{wo}: braucht szenen mit id, ru und de")
            for j, q in enumerate(f.get("fragen", [])):
                if not (q.get("text") and q.get("de") and isinstance(q.get("richtig"), dict) and q.get("falsch")):
                    fehler.append(f"{wo}.fragen[{j}]: braucht text, de, richtig und falsch")

    if AUFTRAEGE & set(stufen):     # auftrag.js: Platz finden / Gepäck verstauen
        auftrag = _pflicht(inhalt, "auftrag", dict, ort, fehler) or {}
        ziele = auftrag.get("ziele")
        if not isinstance(ziele, dict) or not ziele:
            fehler.append(f"{ort}: auftrag.ziele fehlt oder ist leer")
            ziele = {}
        for zid, z in ziele.items():
            if not zid.startswith("ziel-") or not (isinstance(z, dict) and z.get("ru") and z.get("de")):
                fehler.append(f"{ort}: auftrag.ziele['{zid}']: id muss mit 'ziel-' beginnen, ru und de fehlen nicht")
            elif innen and zid not in ids_im_bild:
                fehler.append(f"{ort}: Ziel '{zid}' hat keine Klickflaeche im Ersatzbild (grafik.innen)")
        for s in [x for x in stufen if x in AUFTRAEGE]:
            block = auftrag.get(s)
            if not isinstance(block, dict):
                fehler.append(f"{ort}: auftrag.{s} fehlt")
                continue
            for k in ("titel", "text"):
                _pflicht(block, k, str, f"{ort} auftrag.{s}", fehler)
            aufgaben = block.get("aufgaben")
            if not isinstance(aufgaben, list) or not aufgaben:
                fehler.append(f"{ort}: auftrag.{s}.aufgaben ist leer")
                continue
            if not isinstance(block.get("runde", 8), int) or block.get("runde", 8) <= 0:
                fehler.append(f"{ort}: auftrag.{s}.runde muss eine positive Zahl sein")
            if block.get("ziel_muster") is not None:
                try:
                    muster = re.compile(block["ziel_muster"])
                    if not any(muster.search(z) for z in ziele):
                        fehler.append(f"{ort}: auftrag.{s}.ziel_muster trifft kein Ziel")
                except (re.error, TypeError):
                    fehler.append(f"{ort}: auftrag.{s}.ziel_muster ist keine gueltige Regex")
            ids = set()
            for i, a in enumerate(aufgaben):
                wo = f"{ort} auftrag.{s}.aufgaben[{i}]"
                if not isinstance(a, dict):
                    fehler.append(f"{wo}: kein Objekt")
                    continue
                for k in ("id", "ru", "de", "ziel"):
                    _pflicht(a, k, str, wo, fehler)
                if a.get("id") in ids:
                    fehler.append(f"{wo}: id '{a.get('id')}' kommt doppelt vor")
                ids.add(a.get("id"))
                if a.get("ziel") and a["ziel"] not in ziele:
                    fehler.append(f"{wo}: Ziel '{a['ziel']}' steht nicht in auftrag.ziele")
                for zid in (a.get("falsch") or {}):
                    if zid.startswith("ziel-") and zid not in ziele:
                        fehler.append(f"{wo}: falsch['{zid}'] ist kein bekanntes Ziel")
                if a.get("danach") is not None and not (isinstance(a["danach"], dict) and a["danach"].get("ru") and a["danach"].get("de")):
                    fehler.append(f"{wo}: danach braucht ru und de")
                if not a.get("hinweis"):
                    fehler.append(f"{wo}: 'hinweis' fehlt")
                if s == "poryadok":        # das Kleidungsstueck in der Hand: Objekt, nicht Text
                    d = a.get("ding")
                    if not (isinstance(d, dict) and d.get("wort") in wort_ids and d.get("art") in KLEIDER_SLOTS
                            and HEX_FARBE.match(str(d.get("farbe", "")))):
                        fehler.append(f"{wo}: ding braucht wort (Wort-id), art (Kleidungsart) und farbe (#rrggbb)")

    if "istoriya" in stufen:        # geschichte.js: Geschichten im Raum
        figuren = (inhalt.get("raum") or {}).get("figuren") or {}
        for i, g in enumerate(_pflicht(inhalt, "geschichten", list, ort, fehler) or [{}]):
            wo = f"{ort} geschichten[{i}]"
            for k in ("id", "ru", "de", "zeichen"):
                _pflicht(g, k, str, wo, fehler)
            if not g.get("szenen") or any(not (s.get("ru") and s.get("de")) or (s.get("wer") and s["wer"] not in figuren) for s in g["szenen"]):
                fehler.append(f"{wo}: braucht szenen mit ru und de (wer = Figur aus raum.figuren)")
            for j, f in enumerate(g.get("fragen") or [{}]):
                if not (f.get("ru") and f.get("de") and isinstance(f.get("richtig"), dict) and f.get("falsch")):
                    fehler.append(f"{wo}.fragen[{j}]: braucht ru, de, richtig und falsch")
    if "uprazhneniya" in stufen:    # uebung.js
        for i, u in enumerate(_pflicht(inhalt, "uebungen", list, ort, fehler) or [{}]):
            if u.get("art") not in ("luecke", "bauen", "paare", "versuch") or not (u.get("id") and u.get("titel") and u.get("regel") and u.get("aufgaben")):
                fehler.append(f"{ort} uebungen[{i}]: braucht id, titel, art (luecke|bauen|paare|versuch), regel und aufgaben")

    if "kochen" in stufen:          # kochen.js: Gerichte mit Schritten
        for i, g in enumerate((_pflicht(inhalt, "kochen", dict, ort, fehler) or {}).get("gerichte") or [{}]):
            wo = f"{ort} kochen.gerichte[{i}]"
            for k in ("id", "ru", "de"):
                _pflicht(g, k, str, wo, fehler)
            for z in g.get("zutaten", []):
                if z.get("id") not in wort_ids:
                    fehler.append(f"{wo}: Zutat '{z.get('id')}' ist kein Wort")
            if not g.get("schritte") or any(not (s.get("ru") and s.get("de") and isinstance(s.get("aktion"), dict)) for s in g["schritte"]):
                fehler.append(f"{wo}: braucht schritte mit ru, de und aktion")
    for s in {"zeiten", "vkus", "zdorovye"} & set(stufen):      # Inhalt prüft werkzeuge/kukhnya/<teil>.py
        _pflicht(inhalt, s, dict, ort, fehler)

    info = {
        "id": name,
        "titel": modul.get("titel"),
        "praeposition": modul.get("praeposition"),
        "satz_hin": modul.get("satz_hin"),
        "satz_hin_de": modul.get("satz_hin_de"),
        "stufen": stufen,
        "stufen_titel": modul.get("stufen_titel") or {},
        "lage": modul.get("lage", {}),
        "grafik": grafik,
        "farbe": modul.get("farbe"),
        "breite": modul.get("breite"),
        "in_stadt": modul.get("in_stadt", True) is not False,     # false: kein Haus in der 3D-Stadt (Zug)
        "im_haus": bool(modul.get("im_haus")),                    # Zimmer des Wohnhauses: kein eigenes Haus auf der gezeichneten Strasse
        "nebenan": modul.get("nebenan") or [],                    # Knöpfe neben dem Titel (Wohnhaus ↔ Küche)
    }
    return info, fehler


@app.get("/api/module")
def api_module():
    module, fehler = [], []
    if MODULE.exists():
        for ordner in sorted(p for p in MODULE.iterdir() if p.is_dir()):
            info, f = pruefe_modul(ordner)
            fehler.extend(f)
            if info and not f:
                module.append(info)
    return jsonify({"module": module, "fehler": fehler})


@app.get("/api/module/<name>/inhalt")
def api_inhalt(name):
    ordner = MODULE / name
    if not re.fullmatch(r"[a-z0-9_-]+", name) or not ordner.is_dir():
        abort(404)
    return send_from_directory(ordner, "inhalt.json")


@app.get("/module/<path:pfad>")
def modul_datei(pfad):
    return send_from_directory(MODULE, pfad)


# ---------------------------------------------------------------------------
# Spielstand — sofort auf die Platte, vorherige Fassung als .bak
# ---------------------------------------------------------------------------
@app.get("/api/spielstand")
def spielstand_laden():
    if SPIELSTAND.exists():
        try:
            return jsonify(json.loads(SPIELSTAND.read_text(encoding="utf-8")))
        except json.JSONDecodeError:
            # Kaputte Datei nie ueberschreiben — beiseitelegen und melden
            kaputt = SPIELSTAND.with_suffix(".kaputt.json")
            shutil.copy2(SPIELSTAND, kaputt)
            return jsonify({"_warnung": f"Spielstand war beschaedigt, gesichert als {kaputt.name}"})
    return jsonify({})


@app.post("/api/spielstand")
def spielstand_speichern():
    stand = request.get_json(silent=True)
    if not isinstance(stand, dict):
        abort(400)
    DATEN.mkdir(exist_ok=True)
    if SPIELSTAND.exists():
        shutil.copy2(SPIELSTAND, SPIELSTAND.with_suffix(".bak"))
    tmp = SPIELSTAND.with_suffix(".tmp")
    tmp.write_text(json.dumps(stand, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, SPIELSTAND)
    return jsonify({"ok": True})


# Ton-Protokoll (Fehlersuche): static/stimmen.js meldet jede Sprachausgabe, jeden Abbruch und jeden
# Azure-Fehler. Nur russische Lernsätze und Zeitstempel, keine Personendaten. Datei wächst höchstens auf ~1 MB.
TON_LOG = DATEN / "ton.log"


@app.post("/api/tonprotokoll")
def tonprotokoll():
    text = request.get_data(as_text=True)[:20000]
    if text:
        DATEN.mkdir(exist_ok=True)
        if TON_LOG.exists() and TON_LOG.stat().st_size > 1_000_000:
            os.replace(TON_LOG, TON_LOG.with_suffix(".alt.log"))
        with TON_LOG.open("a", encoding="utf-8") as f:
            f.write(text.rstrip("\n") + "\n")
    return ("", 204)


# ---------------------------------------------------------------------------
# Kern und geteilte Dateien
# ---------------------------------------------------------------------------
@app.get("/geteilt/<name>")
def geteilt(name):
    pfad = GETEILT.get(name)
    if not pfad or not pfad.exists():
        # Fehlt die Schluesseldatei, laeuft die App mit Browser-Stimmen weiter
        return ("/* nicht vorhanden */", 200, {"Content-Type": "application/javascript"})
    return send_from_directory(pfad.parent, pfad.name)


@app.get("/")
def startseite():
    return send_from_directory(STATIC, "index.html")


@app.get("/favicon.ico")
def symbol():
    return send_from_directory(STATIC, "symbol.svg", mimetype="image/svg+xml")


@app.get("/static/<path:pfad>")
def statisch(pfad):
    return send_from_directory(STATIC, pfad)


@app.after_request
def kein_cache(antwort):
    # Waehrend der Entwicklung immer frisch laden
    antwort.headers["Cache-Control"] = "no-store"
    return antwort


# ---------------------------------------------------------------------------
# Ein neuer Start löst einen noch laufenden alten Server ab.
# Windows lässt zwei Server auf demselben Port zu — dann antwortet weiter der
# alte, und neue Programmteile fehlen (29.10.2026: Stufe „Stockwerke“ unsichtbar).
# ---------------------------------------------------------------------------
@app.post("/api/beenden")
def beenden():
    # Nur von diesem Rechner und mit eigenem Kopf — ein fremder Browser-Tab
    # kann diesen Kopf nicht ohne Vorab-Anfrage setzen, die hier nie erlaubt wird.
    if request.remote_addr != "127.0.0.1" or request.headers.get("X-Gorod") != "neustart":
        abort(403)
    import threading
    threading.Timer(0.3, lambda: os._exit(0)).start()
    return jsonify({"ok": True})


def alten_server_abloesen():
    import socket
    import time
    import urllib.request

    def belegt():
        with socket.socket() as s:
            s.settimeout(0.3)
            return s.connect_ex(("127.0.0.1", PORT)) == 0

    if not belegt():
        return
    print("Ein alter Gorod-Server laeuft noch - er wird beendet ...")
    try:
        anfrage = urllib.request.Request(f"http://127.0.0.1:{PORT}/api/beenden", method="POST",
                                         headers={"X-Gorod": "neustart"})
        urllib.request.urlopen(anfrage, timeout=2).read()
    except Exception:
        pass   # alter Stand ohne diese Route: siehe Hinweis unten
    for _ in range(30):
        if not belegt():
            return
        time.sleep(0.1)
    print(f"ACHTUNG: Port {PORT} ist weiter belegt. Bitte das alte Server-Fenster schliessen.")


if __name__ == "__main__":
    # Beim Neuladen (Reloader) läuft dieser Teil im Kindprozess erneut — dort ist
    # der Port dann schon frei.
    if os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        alten_server_abloesen()
        print(f"Gorod laeuft auf http://localhost:{PORT}")
    # use_reloader: Änderungen an server.py werden ohne Neustart übernommen
    app.run(host="127.0.0.1", port=PORT, debug=False, use_reloader=True)
