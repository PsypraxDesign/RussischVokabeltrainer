"""Erzeugt die Zimmer-Module des Wohnhauses (modul.json, inhalt.json, raum3d.js falls neu, Ersatzbild) aus werkzeuge/haus/<zimmer>.py
und die Zimmerliste im Wohnhaus (module/dom/modul.json, Feld nebenan).

Aufruf aus dem Gorod-Ordner:  python -X utf8 werkzeuge/haus_inhalt.py [zimmer …]      (ohne Angabe: alle fertigen)
Räume aus Blender: werkzeuge/haus_blender/ (LIESMICH.md: Vertrag für Raum UND Inhalt). Prüft Betonung, Klickflächen, Verweise, Übersetzungen.
"""
import importlib.util
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.join(HIER, "..")
E1, E2, E3 = "Пе́рвый эта́ж|Erdgeschoss", "Второ́й эта́ж|1. Obergeschoss", "Тре́тий эта́ж|2. Obergeschoss"
EK, EA = "Подва́л|Untergeschoss", "Во дворе́|draußen"
ED = "Под кры́шей|unter dem Dach"
# id → (Zeichen, „wohin?“, Deutsch, Etage); Reihenfolge = Reihenfolge in der Zimmerwahl
ZIMMER = {
    "cherdak": ("🧳", "На черда́к", "Dachboden", ED),
    "sportzal": ("🏋️", "В спортза́л", "Fitnessraum", E3), "zimniy_sad": ("🌴", "В зи́мний сад", "Wintergarten", E3), "masterskaya": ("🎨", "В мастерску́ю", "Atelier", E3),
    "spalnya": ("🛏️", "В спа́льню", "Schlafzimmer", E2), "detskaya": ("🧸", "В де́тскую", "Kinderzimmer", E2), "vannaya": ("🛁", "В ва́нную", "Bad", E2), "kabinet": ("💻", "В кабине́т", "Arbeitszimmer", E2),
    "prikhozhaya": ("🧥", "В прихо́жую", "Flur", E1), "gostinaya": ("📺", "В гости́ную", "Wohnzimmer", E1), "stolovaya": ("🍽️", "В столо́вую", "Esszimmer", E1), "kukhnya": ("🍲", "На ку́хню", "Küche", E1),
    "podval": ("🫙", "В подва́л", "Keller", EK), "sauna": ("🧖", "В са́уну", "Sauna", EK),
    "garazh": ("🚗", "В гара́ж", "Garage und Hof", EA), "sad": ("🌳", "В сад", "Garten", EA),
}
# Kreml und Basilius-Kathedrale: gleiche Bauweise, aber kein Zimmer des Wohnhauses (Eingang in der 3D-Stadt; Lektionen statt Geschichten)
STADT = {
    "kreml": ("🏰", "На Собо́рную пло́щадь", "Kathedralenplatz"), "dvorets": ("🏛️", "Во дворе́ц", "Kremlpalast: Staat und Verfassung"), "pressa": ("🎙️", "В пресс-центр", "Pressesaal"),
    "khram": ("⛪", "К хра́му", "vor der Basilius-Kathedrale"), "khram_vnutri": ("🕯️", "В храм", "in der Kathedrale"),
    "poliklinika": ("🩺", "В поликли́нику", "Anmeldung und Hausarzt"), "zubnoy": ("🦷", "К зубно́му врачу́", "Zahnarzt"), "neotlozhka": ("🚑", "В приёмный поко́й", "Notaufnahme"),
    "politsiya": ("👮", "В поли́цию", "Polizeiwache mit Fundbüro"),
    "knizhny": ("📚", "В кни́жный магази́н", "Buchhandlung"), "zoomagazin": ("🐹", "В зоомагази́н", "Zoofachgeschäft"), "akvariumy": ("🐠", "В аква́риумный отде́л", "Aquaristikabteilung"),
    "bank": ("🏦", "В банк", "Bankfiliale"),
    "gostinitsa": ("🛎️", "В гости́ницу", "Hotelhalle"), "nomer": ("🛏️", "В но́мер", "Hotelzimmer"), "restoran_gost": ("🥞", "На за́втрак", "Frühstückssaal"),
    "bolshoi": ("🎭", "В Большо́й теа́тр", "Foyer des Bolschoi-Theaters"), "bolshoi_zal": ("🩰", "В зри́тельный зал", "Zuschauerraum und Bühne"),
    # St. Petersburg: Ankunft mit dem Zug (Modul poezd), kein Haus in der Moskauer 3D-Stadt
    "nevskiy": ("🌉", "На Не́вский проспе́кт", "Newski-Prospekt"), "ermitazh": ("🖼️", "В Эрмита́ж", "Eremitage"), "koshki": ("🐈", "К эрмита́жным кота́м", "Katzenkeller der Eremitage"),
    "russkiy_muzey": ("🖌️", "В Ру́сский музе́й", "Russisches Museum"), "krepost": ("⚓", "В Петропа́вловскую кре́пость", "Peter-und-Paul-Festung"),
    "dostoevskiy": ("🕯️", "В кварта́л Достое́вского", "Dostojewskis Viertel"), "yusupov": ("🕰️", "В Юсу́повский дворе́ц", "Jussupow-Palais: Rasputin"),
    "kronshtadt": ("🚢", "В Кроншта́дт", "Kronstadt"), "kinoatelye": ("🎬", "На киносту́дию", "Filmatelier: Potemkin und Eisenstein"),
    # Ausflüge
    "borodino": ("🥁", "На Бороди́нское по́ле", "Schlachtfeld von Borodino"), "borodino_muzey": ("🎖️", "В музе́й Бородина́", "Museum von Borodino"),
    "zapravka": ("⛽", "На запра́вку", "Tankstelle"), "kpp": ("🚧", "К пропускно́му пу́нкту", "Kontrollposten bei Murmansk"), "podlodka": ("🌊", "На подво́дную ло́дку", "U-Boot"), "prichal": ("⚓", "На прича́л", "Pier beim U-Boot"),
    # Psychologische Fakultät (Aufzug im Foyer der Universität)
    "psikhfak": ("🧠", "На психологи́ческий факульте́т", "Psychologische Fakultät: Galerie und Bibliothek"), "psikhlab": ("🔬", "В лаборато́рию", "Psychologisches Labor"),
    "psikhseminar": ("🧩", "В семина́рскую", "Seminarraum"), "psikhkab": ("🛋️", "В кабине́т консульта́ции", "Beratungszimmer"),
}
ALLTAG = {"poliklinika", "zubnoy", "neotlozhka", "politsiya", "knizhny", "zoomagazin", "akvariumy", "bank", "gostinitsa", "nomer", "restoran_gost", "zapravka", "kpp", "podlodka", "prichal"}     # hier heißt die Stufe „Geschichten“, nicht „Lektionen“
EIGENES_HAUS = {"poliklinika", "politsiya", "knizhny", "zoomagazin", "bank", "gostinitsa", "bolshoi"}                      # stehen als Haus in der 3D-Stadt (PLAETZE in stadt3d.js)
HAUPT = {"kreml", "khram", "nevskiy"} | EIGENES_HAUS                                      # stehen auch auf der gezeichneten Straße
FERTIG_ALT = {"vannaya", "kukhnya", "gostinaya"}                # eigene Inhaltsskripte
ALLE = {**ZIMMER, **STADT}
EXTERN = {"poezd": ("🚆", "В по́езд", "zurück in den Zug"), "vokzal": ("🚉", "На вокза́л", "zum Bahnhof"), "vysotka": ("🎓", "В фойе́ университе́та", "Foyer der Universität"), "metro": ("🚇", "В метро́", "zur Metro")}                              # Nachbarn, die nicht aus diesem Skript stammen
VOKALE = "аеёиоуыэюяАЕЁИОУЫЭЮЯ"
fehler = []


def lade(name):
    spec = importlib.util.spec_from_file_location("haus_" + re.sub(r"\W", "_", name), os.path.join(HIER, "haus", name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def schreibe(pfad, text):
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    tmp = pfad + f".{os.getpid()}.tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.replace(tmp, pfad)


def js(daten, einzug=1):
    return json.dumps(daten, ensure_ascii=False, indent=einzug)


def betont(text, wo, streng=True):
    for wort in re.findall(r"[а-яёА-ЯЁ\u0301]+", (text or "").replace("е\u0301 было", "е\u0301").replace("е\u0301 были", "е\u0301").replace("-таки", "")):      # не́ было, не́ были, всё-таки: ohne eigene Betonung
        n = sum(c in VOKALE for c in wort)
        if n > 1 and wort.lower() != "подо" and "\u0301" not in wort and "ё" not in wort.lower() and streng:
            fehler.append(f"{wo}: Betonung fehlt in „{wort}“")
        if re.search(r"[^аеёиоуыэюяАЕЁИОУЫЭЮЯ]\u0301", wort):
            fehler.append(f"{wo}: Betonungszeichen steht nicht hinter einem Vokal in „{wort}“")


def ru_de(d, wo, zusatz=()):
    for k in ("ru", "de", *zusatz):
        if not d.get(k):
            fehler.append(f"{wo}: „{k}“ fehlt")
    betont(d.get("ru"), wo)


def baue(zid):
    m, wo = lade(zid), zid
    Z = m.ZIMMER
    if os.path.exists(os.path.join(HIER, "haus", "lektionen", zid + ".py")):      # Lektionen in eigener Datei (Kreml: Staat, Pressekonferenz) stehen vor den Geschichten des Raums
        m.GESCHICHTEN = lade(os.path.join("lektionen", zid)).LEKTIONEN + m.GESCHICHTEN
    woerter = [dict(id=i, ru=ru, de=de, genus=g, hotspot="hs-" + i, satz=s, satz_de=sd, hinweis=h) for i, ru, de, g, s, sd, h in m.W]
    umgebung = [dict(id=i, ru=ru, de=de, genus=g, satz=s, satz_de=sd, hinweis=h) for i, ru, de, g, s, sd, h in m.U]
    for i in getattr(m, "DE_EINZAHL", ()):                       # Russisch nur Mehrzahl, Deutsch Einzahl („Wo ist …?“)
        next(w for w in woerter if w["id"] == i)["de_zahl"] = "sg"
    ids = [w["id"] for w in woerter + umgebung]
    namen = {w["id"]: (w["ru"], w["de"]) for w in woerter + umgebung}
    for w in woerter + umgebung:
        ru_de(w, f"{wo} {w['id']}", ("satz", "satz_de", "hinweis"))
        betont(w["satz"], f"{wo} {w['id']} (Satz)")
        if w["genus"] not in ("m", "f", "n", "pl"):
            fehler.append(f"{wo} {w['id']}: Genus „{w['genus']}“")
    fehler.extend(f"{wo}: id „{i}“ doppelt" for i in {i for i in ids if ids.count(i) > 1})

    raum = dict(m.RAUM)
    for o in raum["orte"]:
        ru_de(o, f"{wo} Ort")
    raum["orte"] = [dict(raum["start"], **o) for o in raum["orte"]]
    figuren = raum.get("figuren", {})
    for n, f in figuren.items():
        if not f.get("weg") and f.get("wort", n) not in ids:              # weg=True: nur in Geschichten zu sehen, braucht kein Wort
            fehler.append(f"{wo}: Figur „{n}“ hat kein Wort in W oder U")
        if f.get("stimme") not in ("weiblich", "maennlich"):
            fehler.append(f"{wo}: Figur „{n}“ braucht stimme weiblich|maennlich")
    # Klickflächen aus dem Modell
    pfad = os.path.join(WURZEL, "module", "dom", "modell", zid + ".json")
    if os.path.exists(pfad):
        da = {f["wort"] for f in json.load(open(pfad, encoding="utf-8"))["flaechen"]} | {f.get("wort", n) for n, f in figuren.items() if not f.get("weg")} | {raum.get("boden", "pol")} | {b[0] for b in raum.get("boeden", [])}
        fehler.extend(f"{wo}: Wort ohne Klickfläche im Raum: {i}" for i in ids if i not in da)
        fehler.extend(f"{wo}: Klickfläche ohne Wort: {i}" for i in sorted(da - set(ids)))
    else:
        print(f"  ({zid}: Modell fehlt noch – Klickflächen ungeprüft)")

    # Geschichten
    geschichten = []
    for g in m.GESCHICHTEN:
        gw = f"{wo} Geschichte {g['id']}"
        ru_de(g, gw, ("zeichen", "thema"))
        szenen = []
        for n, s in enumerate(g["szenen"], 1):
            sw = f"{gw} Satz {n}"
            ru_de(s, sw)
            if s.get("wer") and s["wer"] not in figuren:
                fehler.append(f"{sw}: unbekannte Figur „{s['wer']}“")
            if isinstance(s.get("ort"), int) and not 0 <= s["ort"] < len(raum.get("orte", [])):
                fehler.append(f"{sw}: ort {s['ort']} gibt es nicht in RAUM.orte")
            if s.get("blick") and s["blick"] not in ids:
                fehler.append(f"{sw}: blick „{s['blick']}“ ist kein Wort des Zimmers")
            fehler.extend(f"{sw}: unbekannte Figur „{q}“" for q in (s.get("figuren") or {}) if q not in figuren)
            # Wer eine Lage bekommt, soll zu sehen sein: ohne diese Zeile bliebe eine sonst ausgeblendete Figur unsichtbar
            if s.get("figuren"):
                s = {**s, "figuren": {q: ({**l, "weg": False} if l and "x" in l and "weg" not in l and figuren.get(q, {}).get("weg") else l) for q, l in s["figuren"].items()}}
            o = s.get("ort")                                 # Blickziel auch als (x, y, z): die App braucht die Namen, sonst bleibt das Bild schwarz
            if isinstance(o, dict) and isinstance(o.get("auf"), (list, tuple)):
                s = {**s, "ort": {**o, "auf": dict(zip("xyz", o["auf"]))}}
            szenen.append(s)
        fragen = []
        for n, (ru, de, richtig, falsch) in enumerate(g["fragen"], 1):
            fw = f"{gw} Frage {n}"
            f = dict(ru=ru, de=de, richtig=dict(ru=richtig[0], de=richtig[1]), falsch=[dict(ru=a, de=b, hinweis=c) for a, b, c in falsch])
            ru_de(f, fw); ru_de(f["richtig"], fw)
            for x in f["falsch"]:
                ru_de(x, fw, ("hinweis",))
            if len(f["falsch"]) < 2:
                fehler.append(f"{fw}: mindestens zwei falsche Antworten")
            fragen.append(f)
        ordnen = g.get("ordnen", [])
        if ordnen != sorted(ordnen) or not 3 <= len(ordnen) <= 6 or min(ordnen) < 1 or len(set(ordnen)) < len(ordnen) or max(ordnen) > len(szenen):
            fehler.append(f"{gw}: ordnen = 3–6 aufsteigende Satznummern ab 1")
        geschichten.append({**g, "szenen": szenen, "fragen": fragen})

    # Aufträge (auftrag.js)
    A = m.AUFTRAG
    aufgaben, benutzt = [], set()

    def ziel(i, aw):
        if i not in ids:
            fehler.append(f"{aw}: Ziel „{i}“ ist kein Wort des Zimmers")
        benutzt.add(i)
        return "ziel-u-" + i

    def wandle(a, aw):
        b = dict(ru=a["ru"], de=a["de"], ziel=ziel(a["ziel"], aw), hinweis=a["hinweis"])
        ru_de(b, aw, ("hinweis",))
        if a.get("falsch"):
            b["falsch"] = {ziel(k, aw): v for k, v in a["falsch"].items()}
        if a.get("danach"):
            b["danach"] = dict(ru=a["danach"][0], de=a["danach"][1]); ru_de(b["danach"], aw)
        if a.get("dann"):
            b["dann"] = wandle(a["dann"], aw + " (dann)")
        return b
    for n, a in enumerate(A["aufgaben"], 1):
        aufgaben.append(dict(id=f"{zid}{n:02d}", **wandle(a, f"{wo} Auftrag {n}")))
    zusatz = [i for i in A.get("auch_ziele", [])]
    for i in zusatz:
        ziel(i, f"{wo} auch_ziele")
    ziele = {"ziel-u-" + i: dict(ru=namen[i][0], de=namen[i][1]) for i in ids if i in benutzt}
    auftrag = dict(ziele=ziele, zadaniya=dict(titel=A["stufe"], text=A["text"], runde=A.get("runde", 8), ziel_muster="^ziel-u-", aufgaben=aufgaben))
    if A.get("folgen"):                                           # feste Abläufe: Listen von Aufgabennummern ab 1
        auftrag["zadaniya"]["folgen"] = [[aufgaben[n - 1]["id"] for n in f] for f in A["folgen"]]

    # Übungen (uebung.js)
    uebungen = []
    for u in m.UEBUNGEN:
        uw = f"{wo} Übung {u['id']}"
        for n, a in enumerate(u["aufgaben"], 1):
            aw = f"{uw} Nr. {n}"
            if u["art"] == "luecke":
                betont(a["text"], aw)
                if a["text"].count("…") != 1 or not a.get("de") or not a["richtig"].get("erkl"):
                    fehler.append(f"{aw}: braucht genau eine Lücke …, de und richtig.erkl")
                betont(a["richtig"]["text"], aw)
                a["richtig"]["de"] = a["de"]
                for x in a["falsch"]:
                    betont(x["text"], aw)
                    if not (x.get("de") and x.get("hinweis")):
                        fehler.append(f"{aw}: falsche Antwort „{x['text']}“ ohne de/hinweis")
                if a.get("blick") and a["blick"] not in ids:
                    fehler.append(f"{aw}: blick „{a['blick']}“ unbekannt")
            elif u["art"] == "bauen":
                ru_de(a, aw, ("erkl",))
                [betont(x, aw) for x in a.get("dazu", []) + a.get("auch", [])]
            elif u["art"] == "paare":
                [betont(p[0], aw) for p in a["paare"]]
                if not 4 <= len(a["paare"]) <= 6 or len({p[1] for p in a["paare"]}) < len(a["paare"]):
                    fehler.append(f"{aw}: 4–6 Paare, jedes Deutsch nur einmal")
            else:
                fehler.append(f"{uw}: art „{u['art']}“ gibt es nicht")
        uebungen.append(u)

    inhalt = dict(entdecken_hinweis=Z["hinweis"], woerter=woerter, umgebung=umgebung, raum=raum, geschichten=geschichten, auftrag=auftrag, uebungen=uebungen)
    tueren = [] if zid in STADT else [dict(id="dom", zeichen="🏠", ru="В дом", de="alle Zimmer")]
    for i in Z["nebenan"]:
        z, ru, de = (STADT.get(i) or ZIMMER.get(i) or EXTERN[i])[:3]
        tueren.append(dict(id=i, zeichen=z, ru=ru, de=de))
    inhalt.update(getattr(m, "DAZU", {}))                     # eigene Blöcke eines Raums (Bolschoi: kino für die Stufe „Aufführung“)
    modul = dict(titel=dict(ru=Z["titel"][0], de=Z["titel"][1]), praeposition=Z["praep"], satz_hin=Z["hin"][0], satz_hin_de=Z["hin"][1],
                 stufen=["entdecken", "hoeren", "istoriya", "zadaniya", "uprazhneniya"], stufen_titel=dict(zadaniya=A["stufe"], **(dict(istoriya="Lektionen") if zid in STADT and zid not in ALLTAG else {})),
                 grafik=dict(aussen="grafik/aussen.svg", innen="grafik/innen.svg", raum3d="raum3d.js", raum3d_laden=dict(zeichen=ALLE[zid][0], text=Z["laden"]), **({"klang": Z["klang"]} if Z.get("klang") else {})),
                 in_stadt=zid in EIGENES_HAUS, im_haus=zid not in HAUPT, nebenan=tueren, farbe=Z["farbe"], breite=250)
    modul["stufen"][2:2] = Z.get("stufen_dazu", [])
    modul["stufen_titel"].update(Z.get("titel_dazu", {}))      # eigene Namen für solche Stufen
    betont(Z["titel"][0], wo); betont(Z["hin"][0], wo)
    B = os.path.join(WURZEL, "module", zid)
    schreibe(os.path.join(B, "inhalt.json"), js(inhalt))
    schreibe(os.path.join(B, "modul.json"), js(modul, 2))
    if not os.path.exists(os.path.join(B, "raum3d.js")):
        schreibe(os.path.join(B, "raum3d.js"), f"// {Z['titel'][1]} in 3D: alles Feste kommt aus Blender (werkzeuge/haus_blender/{zid}.py), der Rest aus static/raum3d_zimmer.js.\n"
                 f"import {{ zimmer }} from '/static/raum3d_zimmer.js';\n\nconst z = zimmer('{zid}');\nexport const vorab = z.vorab;\nexport default z.baue;\n")
    ersatzbild(zid, B, woerter, umgebung, benutzt, Z)
    print(f"  {zid}: {len(woerter)} Wörter, {len(umgebung)} Drumherum, {len(geschichten)} Geschichten, {len(aufgaben)} Aufträge, {len(uebungen)} Übungen")


def ersatzbild(zid, B, woerter, umgebung, benutzt, Z):
    """Ersatz ohne 3D: Fotowand – je Wort ein Bild aus dem Raum (fotos.webp von werkzeuge/haus_fotos.js, 6 je Reihe à 200 × 150)."""
    alle = woerter + [u for u in umgebung if u["id"] in benutzt]
    liste = os.path.join(B, "grafik", "fotos.json")
    fotos = json.load(open(liste, encoding="utf-8")) if os.path.exists(liste) else []
    n = 6
    zeilen = -(-len(alle) // n)
    b, h = 40 + n * 212, 40 + zeilen * 162
    aus = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {b} {h}"><rect width="{b}" height="{h}" fill="#efe4cf"/>']
    reihen = -(-len(fotos) // n) or 1
    for i, w in enumerate(alle):
        x, y = 26 + (i % n) * 212, 26 + (i // n) * 162
        if w["id"] in fotos:
            k = fotos.index(w["id"])
            innen = (f'<svg x="{x}" y="{y}" width="200" height="150" viewBox="{k % n * 200} {k // n * 150} 200 150"><image href="/module/{zid}/grafik/fotos.webp" width="{n * 200}" height="{reihen * 150}"/></svg>')
        else:
            innen = f'<text x="{x + 100}" y="{y + 92}" font-size="52" text-anchor="middle">{ALLE[zid][0]}</text>'
        rahmen = f'<rect x="{x - 4}" y="{y - 4}" width="208" height="158" rx="6" fill="#fffdf6" stroke="#c9b48c"/>'
        if "hotspot" in w:
            aus.append(f'<g id="{w["hotspot"]}" class="hotspot">{rahmen}{innen}</g>')
        else:
            aus.append(rahmen + innen)
        if w["id"] in benutzt:
            aus.append(f'<g id="ziel-u-{w["id"]}" class="hotspot ziel"><rect x="{x - 4}" y="{y - 4}" width="208" height="158" rx="6" fill="#fff" fill-opacity="0"/></g>')
    schreibe(os.path.join(B, "grafik", "innen.svg"), "".join(aus) + "</svg>")
    schreibe(os.path.join(B, "grafik", "aussen.svg"), f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 250 260"><rect x="12" y="20" width="226" height="230" rx="10" fill="#f4ead6" stroke="#6d5a42"/><rect x="80" y="110" width="90" height="140" rx="4" fill="{Z["farbe"]}"/><text x="125" y="86" font-size="46" text-anchor="middle">{ALLE[zid][0]}</text></svg>')


def wohnhaus():
    """Alle fertigen Zimmer in die Zimmerwahl des Wohnhauses eintragen; ein Tipp auf ein Zimmer im Schnittbild bietet den 3D-Raum an."""
    p = os.path.join(WURZEL, "module", "dom", "modul.json")
    d = json.load(open(p, encoding="utf-8"))
    d["nebenan"] = [dict(id=i, zeichen=z, ru=ru, de=de, etage=e) for i, (z, ru, de, e) in ZIMMER.items() if i in FERTIG_ALT or os.path.exists(os.path.join(HIER, "haus", i + ".py"))]
    schreibe(p, js(d, 2) + "\n")


if __name__ == "__main__":
    wahl = sys.argv[1:] or [i for i in ALLE if os.path.exists(os.path.join(HIER, "haus", i + ".py"))]
    for i in wahl:
        baue(i)
    if len(sys.argv) == 1:
        wohnhaus()
    for f in fehler:
        print("FEHLER", f)
    print("ok" if not fehler else f"MANGEL ({len(fehler)})")
    sys.exit(1 if fehler else 0)
