# Stufe „Küchenuhr“ (zeiten): Inhalte für static/bausteine/zeiten.js
# BLOCK wird von werkzeuge/kukhnya_inhalt.py nach inhalt.json → "zeiten" geschrieben; pruefe(block, ids) liefert Fehler.
#
# Zahlen, Uhrzeiten und die Formen мину́та/мину́ты/мину́т, час/часа́/часо́в erzeugt der Baustein selbst (Zahlwort);
# hier stehen die Dinge, die nicht berechenbar sind: Gerichte mit Kochzeiten, Reihenfolgen, до/по́сле, Aspekt, Merkkarte.

# ---- Kochzeiten -------------------------------------------------------------------------------------------------
# id, speise (Bild), subj (Russisch, Nominativ), rod (m/f/n/pl), verb (Präsens, passend zum Subjekt),
# de = [Subjekt, "kocht", "ist"] für die deutschen Sätze, min = mögliche Minuten ODER std = mögliche Stunden
KOCHZEITEN = [
    dict(id="yaytso", speise="yaytso", subj="Яйцо́", rod="n", verb="ва́рится", de=["Das Ei", "kocht", "ist"], min=[4, 5, 9, 10]),
    dict(id="makarony", speise="makarony", subj="Макаро́ны", rod="pl", verb="ва́рятся", de=["Die Nudeln", "kochen", "sind"], min=[8, 9, 10]),
    dict(id="pelmeni", speise="pelmeni", subj="Пельме́ни", rod="pl", verb="ва́рятся", de=["Die Pelmeni", "kochen", "sind"], min=[10]),
    dict(id="grechka", speise="grechka", subj="Гре́чка", rod="f", verb="ва́рится", de=["Der Buchweizen", "kocht", "ist"], min=[15, 18, 20]),
    dict(id="kartofel", speise="kartofel", subj="Карто́шка", rod="f", verb="ва́рится", de=["Die Kartoffeln", "kochen", "sind"], min=[25, 30]),
    dict(id="ris", speise="ris", subj="Рис", rod="m", verb="ва́рится", de=["Der Reis", "kocht", "ist"], min=[15, 20]),
    dict(id="kasha", speise="kasha", subj="Ка́ша", rod="f", verb="ва́рится", de=["Der Brei", "kocht", "ist"], min=[5, 7, 10]),
    dict(id="kompot", speise="kompot", subj="Компо́т", rod="m", verb="ва́рится", de=["Das Kompott", "kocht", "ist"], min=[10, 15, 20]),
    dict(id="bliny", speise="bliny", subj="Блин", rod="m", verb="жа́рится", de=["Der Pfannkuchen", "brät", "ist"], min=[2, 3]),
    dict(id="syrniki", speise="syrniki", subj="Сы́рники", rod="pl", verb="жа́рятся", de=["Die Syrniki", "braten", "sind"], min=[6, 8]),
    dict(id="kotlety", speise="kotlety", subj="Котле́ты", rod="pl", verb="жа́рятся", de=["Die Frikadellen", "braten", "sind"], min=[15, 20]),
    dict(id="pirozhki", speise="pirozhki", subj="Пирожки́", rod="pl", verb="пеку́тся", de=["Die Piroggen", "backen", "sind"], min=[25, 30, 35]),
    dict(id="svyokla", speise="svyokla", subj="Свёкла", rod="f", verb="ва́рится", de=["Die Rote Bete", "kocht", "ist"], std=[1]),
    dict(id="shchi", speise="shchi", subj="Щи", rod="pl", verb="ва́рятся", de=["Die Schtschi", "kochen", "sind"], std=[1]),
    dict(id="bulyon", speise="sup", subj="Бульо́н", rod="m", verb="ва́рится", de=["Die Brühe", "kocht", "ist"], std=[2]),
    dict(id="myaso", speise="myaso", subj="Мя́со", rod="n", verb="ту́шится", de=["Das Fleisch", "schmort", "ist"], std=[2, 3]),
    dict(id="kholodets", speise="myaso", subj="Холоде́ц", rod="m", verb="ва́рится", de=["Der Fleischaspik", "kocht", "ist"], std=[4, 5]),
    dict(id="varenye", speise="varenye", subj="Варе́нье", rod="n", verb="ва́рится", de=["Die Marmelade", "kocht", "ist"], std=[1]),
]

# Timer-Anweisungen für die Stufe „Wecker stellen“: Wera sagt „Поста́вь та́ймер на …“ (на + Akkusativ)
TIMER_SAETZE = [
    dict(ru="Поста́вь та́ймер на {x}.", de="Stell den Timer auf {x}."),
    dict(ru="Поста́вь, пожа́луйста, та́ймер на {x}.", de="Stell bitte den Timer auf {x}."),
    dict(ru="Заведи́ та́ймер на {x}.", de="Stell den Timer auf {x}."),
]

# Bruchteile der Stunde: min, ru, de
BRUCH = [
    dict(min=15, ru="че́тверть часа́", de="eine Viertelstunde"),
    dict(min=30, ru="полчаса́", de="eine halbe Stunde"),
    dict(min=45, ru="три че́тверти часа́", de="eine Dreiviertelstunde"),
    dict(min=60, ru="час", de="eine Stunde"),
    dict(min=90, ru="полтора́ часа́", de="anderthalb Stunden"),
    dict(min=120, ru="два часа́", de="zwei Stunden"),
]
# Bruch-Aufgaben: Gericht (Subjekt + Verb), deutscher Satzanfang, Minuten (muss in BRUCH vorkommen)
BRUCH_AUFGABEN = [
    dict(ru="Гре́чка ва́рится", de="Der Buchweizen kocht", min=15),
    dict(ru="Пирожки́ пеку́тся", de="Die Piroggen backen", min=30),
    dict(ru="Суп ва́рится", de="Die Suppe kocht", min=30),
    dict(ru="Варе́нье ва́рится", de="Die Marmelade kocht", min=45),
    dict(ru="Борщ ва́рится", de="Der Borschtsch kocht", min=90),
    dict(ru="Бульо́н ва́рится", de="Die Brühe kocht", min=120),
    dict(ru="Рис ва́рится", de="Der Reis kocht", min=15),
]

# ---- Reihenfolge: снача́ла – пото́м – зате́м – в конце́ ----------------------------------------------------------------
# Jeder Schritt ergänzt „Снача́ла я …“; warum = Begründung, warum dieser Schritt an dieser Stelle steht (Fehlerhinweis)
REIHEN = [
    dict(id="kartoffeln", titel="Kartoffeln kochen", bild="kartofel", schritte=[
        dict(ru="мо́ю карто́шку", de="ich wasche die Kartoffeln", warum="Man fängt mit dem Waschen an: Erst saubere Kartoffeln kann man schälen."),
        dict(ru="чи́щу карто́шку", de="ich schäle die Kartoffeln", warum="Nach dem Waschen kommt das Schälen – ungeschält würde man sie nicht schneiden."),
        dict(ru="ре́жу карто́шку", de="ich schneide die Kartoffeln", warum="Geschält wird geschnitten – erst dann kommen die Stücke in den Topf."),
        dict(ru="варю́ карто́шку", de="ich koche die Kartoffeln", warum="Das Kochen kommt zuletzt: Die Kartoffeln müssen vorher fertig vorbereitet sein."),
    ]),
    dict(id="tee", titel="Tee machen", bild="chay", schritte=[
        dict(ru="ста́влю ча́йник на плиту́", de="ich setze den Kessel auf den Herd", warum="Das Wasser braucht Zeit zum Heißwerden – deshalb setzt man den Kessel zuerst auf."),
        dict(ru="кладу́ чай в ча́шку", de="ich gebe Tee in die Tasse", warum="Während das Wasser heiß wird, kommt der Tee schon in die Tasse."),
        dict(ru="залива́ю чай кипятко́м", de="ich gieße kochendes Wasser über den Tee", warum="Erst wenn das Wasser kocht, kann man den Tee übergießen."),
        dict(ru="пью горя́чий чай", de="ich trinke heißen Tee", warum="Getrunken wird zum Schluss – der Tee muss erst aufgegossen sein."),
    ]),
    dict(id="jaitschniza", titel="Spiegeleier braten", bild="yaytso", schritte=[
        dict(ru="ста́влю сковороду́ на плиту́", de="ich stelle die Pfanne auf den Herd", warum="Die Pfanne muss zuerst auf den Herd, damit sie heiß wird."),
        dict(ru="кладу́ ма́сло на сковороду́", de="ich gebe Butter in die Pfanne", warum="Die Butter kommt in die Pfanne, bevor die Eier hineinkommen."),
        dict(ru="разбива́ю я́йца в сковороду́", de="ich schlage die Eier in die Pfanne", warum="Die Eier kommen in die heiße Pfanne mit der Butter."),
        dict(ru="ем яи́чницу", de="ich esse das Spiegelei", warum="Gegessen wird zum Schluss, wenn das Ei fertig gebraten ist."),
    ]),
    dict(id="pelmeni", titel="Pelmeni kochen", bild="pelmeni", schritte=[
        dict(ru="ста́влю во́ду на плиту́", de="ich setze das Wasser auf den Herd", warum="Zuerst muss das Wasser auf den Herd, denn es braucht Zeit zum Kochen."),
        dict(ru="кладу́ пельме́ни в во́ду", de="ich gebe die Pelmeni ins Wasser", warum="Die Pelmeni kommen erst ins Wasser, wenn es kocht."),
        dict(ru="жду де́сять мину́т", de="ich warte zehn Minuten", warum="Nach dem Hineingeben muss man warten, bis sie gar sind."),
        dict(ru="ем пельме́ни", de="ich esse die Pelmeni", warum="Gegessen wird zum Schluss, wenn sie fertig sind."),
    ]),
]
REIHE_MARKEN = ["Снача́ла", "Пото́м", "Зате́м", "В конце́"]

# ---- до / по́сле + Genitiv ---------------------------------------------------------------------------------------------
# a = Tätigkeit (Russisch, vollständiger Satzanfang), a_de, a_kurz (für die Zeitleiste);
# e = Ereignis (Nominativ), gen = Genitiv, e_dat = deutsch im Dativ, e_kurz; zuerst = 'a' (Tätigkeit zuerst → до) oder 'b' (Ereignis zuerst → по́сле)
DOPOSLE = [
    dict(a="Я мо́ю ру́ки", a_de="Ich wasche mir die Hände", a_kurz="Hände waschen", e="еда́", gen="еды́", e_dat="dem Essen", e_kurz="Essen", zuerst="a"),
    dict(a="Я мо́ю посу́ду", a_de="Ich spüle das Geschirr", a_kurz="Geschirr spülen", e="еда́", gen="еды́", e_dat="dem Essen", e_kurz="Essen", zuerst="b"),
    dict(a="Мы пьём чай", a_de="Wir trinken Tee", a_kurz="Tee trinken", e="обе́д", gen="обе́да", e_dat="dem Mittagessen", e_kurz="Mittagessen", zuerst="b"),
    dict(a="Я накрыва́ю на стол", a_de="Ich decke den Tisch", a_kurz="Tisch decken", e="обе́д", gen="обе́да", e_dat="dem Mittagessen", e_kurz="Mittagessen", zuerst="a"),
    dict(a="Я чи́щу зу́бы", a_de="Ich putze mir die Zähne", a_kurz="Zähne putzen", e="за́втрак", gen="за́втрака", e_dat="dem Frühstück", e_kurz="Frühstück", zuerst="b"),
    dict(a="Я кипячу́ во́ду", a_de="Ich koche Wasser", a_kurz="Wasser kochen", e="чай", gen="ча́я", e_dat="dem Tee", e_kurz="Tee", zuerst="a"),
    dict(a="Мы смо́трим телеви́зор", a_de="Wir sehen fern", a_kurz="Fernsehen", e="у́жин", gen="у́жина", e_dat="dem Abendessen", e_kurz="Abendessen", zuerst="b"),
    dict(a="Я иду́ в магази́н", a_de="Ich gehe einkaufen", a_kurz="Einkaufen", e="обе́д", gen="обе́да", e_dat="dem Mittagessen", e_kurz="Mittagessen", zuerst="a"),
]

# ---- Dauer oder Ergebnis? вари́ть … ↔ свари́ть за … ----------------------------------------------------------------------
# Je Paar zwei Aufgaben: „Wie lange?“ (unvollendet, ohne за) und „In wie viel Zeit?“ (vollendet, за + Akkusativ)
# pf-Form der Frage (Ergebnis): „За ско́лько вре́мени ты свари́ла …“
ASPEKT = [
    dict(id="borshch", ipf="вари́ла", pf="свари́ла", obj="борщ", zeit="полтора́ часа́", de_obj="den Borschtsch", de_zeit="anderthalb Stunden", de_ipf="gekocht", de_pf="fertig gekocht"),
    dict(id="obed", ipf="гото́вила", pf="пригото́вила", obj="обе́д", zeit="час", de_obj="das Mittagessen", de_zeit="eine Stunde", de_ipf="gekocht", de_pf="fertig gekocht"),
    dict(id="pirozhki", ipf="пекла́", pf="испекла́", obj="пирожки́", zeit="три́дцать мину́т", de_obj="die Piroggen", de_zeit="dreißig Minuten", de_ipf="gebacken", de_pf="fertig gebacken"),
    dict(id="kotlety", ipf="жа́рила", pf="пожа́рила", obj="котле́ты", zeit="пятна́дцать мину́т", de_obj="die Frikadellen", de_zeit="fünfzehn Minuten", de_ipf="gebraten", de_pf="fertig gebraten"),
    dict(id="posuda", ipf="мы́ла", pf="вы́мыла", obj="посу́ду", zeit="два́дцать мину́т", de_obj="das Geschirr", de_zeit="zwanzig Minuten", de_ipf="gespült", de_pf="fertig gespült"),
]

# ---- за / на / че́рез ----------------------------------------------------------------------------------------------------
# tpl mit {x} = Präposition + Zeit; prep = richtige Präposition; n/art = Zeit (art 'min'|'std') ODER fest = Wortgruppe (полчаса́);
# de = eindeutige Lesart, erkl = Erklärung der richtigen Präposition
PRAEP = [
    dict(tpl="Бульо́н бу́дет гото́в {x}.", de="Die Brühe ist in zwei Stunden fertig (gerechnet ab jetzt).", prep="че́рез", n=2, art="std",
         erkl="Akkusativ, denn че́рез + Zeitdauer: „in …“, gerechnet ab jetzt – was passiert nach dieser Zeit?"),
    dict(tpl="Я пригото́вила у́жин {x}.", de="Ich habe das Abendessen in einer halben Stunde geschafft (so lange hat es gedauert).", prep="за", fest="полчаса́", fest_de="einer halben Stunde",
         erkl="Akkusativ, denn за + Zeitdauer: „in … (geschafft)“ – wie viel Zeit hat die ganze Arbeit gebraucht? Dazu passt das vollendete пригото́вить."),
    dict(tpl="Я поста́вила та́ймер {x}.", de="Ich habe den Timer auf fünf Minuten gestellt.", prep="на", n=5, art="min",
         erkl="Akkusativ, denn на + Zeitdauer: „für / auf …“ – für wie lange ist etwas eingestellt oder gedacht?"),
    dict(tpl="Я выхожу́ из ку́хни {x}.", de="Ich verlasse die Küche für zehn Minuten.", prep="на", n=10, art="min",
         erkl="Akkusativ, denn на + Zeitdauer: „für …“ – wie lange man weg ist, bevor man zurückkommt."),
    dict(tpl="Суп бу́дет гото́в {x}.", de="Die Suppe ist in einer Stunde fertig (gerechnet ab jetzt).", prep="че́рез", n=1, art="std",
         erkl="Akkusativ, denn че́рез + Zeitdauer: „in …“, gerechnet ab jetzt."),
    dict(tpl="Ба́бушка испекла́ пирожки́ {x}.", de="Oma hat die Piroggen in dreißig Minuten fertig gebacken (so lange hat es gedauert).", prep="за", n=30, art="min",
         erkl="Akkusativ, denn за + Zeitdauer: „in … (fertig)“ – so viel Zeit hat die ganze Arbeit gebraucht; испекла́ ist vollendet."),
]

# ---- Merkkarte: typische Kochzeiten (Richtwerte, ungefähr) ------------------------------------------------------------------
MERK = [
    dict(speise="yaytso", name="Ei, weich (всмя́тку)", ru="Яйцо́ всмя́тку ва́рится пять мину́т.", ru_de="Das weiche Ei kocht fünf Minuten.", zeit="4–5 Min."),
    dict(speise="yaytso", name="Ei, hart (вкруту́ю)", ru="Яйцо́ вкруту́ю ва́рится де́сять мину́т.", ru_de="Das harte Ei kocht zehn Minuten.", zeit="9–10 Min."),
    dict(speise="kasha", name="Haferbrei", ru="Ка́ша ва́рится семь мину́т.", ru_de="Der Brei kocht sieben Minuten.", zeit="5–10 Min."),
    dict(speise="bliny", name="Pfannkuchen (pro Stück)", ru="Блин жа́рится две мину́ты.", ru_de="Ein Pfannkuchen brät zwei Minuten.", zeit="2–3 Min."),
    dict(speise="syrniki", name="Syrniki", ru="Сы́рники жа́рятся шесть мину́т.", ru_de="Die Syrniki braten sechs Minuten.", zeit="6–8 Min."),
    dict(speise="makarony", name="Nudeln", ru="Макаро́ны ва́рятся де́сять мину́т.", ru_de="Die Nudeln kochen zehn Minuten.", zeit="8–10 Min."),
    dict(speise="pelmeni", name="Pelmeni", ru="Пельме́ни ва́рятся де́сять мину́т.", ru_de="Die Pelmeni kochen zehn Minuten.", zeit="ca. 10 Min."),
    dict(speise="ris", name="Reis", ru="Рис ва́рится пятна́дцать мину́т.", ru_de="Der Reis kocht fünfzehn Minuten.", zeit="15–20 Min."),
    dict(speise="grechka", name="Buchweizen", ru="Гре́чка ва́рится два́дцать мину́т.", ru_de="Der Buchweizen kocht zwanzig Minuten.", zeit="15–20 Min."),
    dict(speise="kartofel", name="Kartoffeln", ru="Карто́шка ва́рится два́дцать пять мину́т.", ru_de="Die Kartoffeln kochen fünfundzwanzig Minuten.", zeit="25–30 Min."),
    dict(speise="kotlety", name="Frikadellen", ru="Котле́ты жа́рятся пятна́дцать мину́т.", ru_de="Die Frikadellen braten fünfzehn Minuten.", zeit="15–20 Min."),
    dict(speise="kompot", name="Kompott", ru="Компо́т ва́рится пятна́дцать мину́т.", ru_de="Das Kompott kocht fünfzehn Minuten.", zeit="10–20 Min."),
    dict(speise="pirozhki", name="Piroggen im Ofen", ru="Пирожки́ пеку́тся полчаса́.", ru_de="Die Piroggen backen eine halbe Stunde.", zeit="25–35 Min."),
    dict(speise="svyokla", name="Rote Bete", ru="Свёкла ва́рится час.", ru_de="Die Rote Bete kocht eine Stunde.", zeit="ca. 1 Std."),
    dict(speise="varenye", name="Marmelade", ru="Варе́нье ва́рится час.", ru_de="Die Marmelade kocht eine Stunde.", zeit="40–60 Min."),
    dict(speise="shchi", name="Schtschi (Kohlsuppe)", ru="Щи ва́рятся час.", ru_de="Die Schtschi kochen eine Stunde.", zeit="ca. 1 Std."),
    dict(speise="borshch", name="Borschtsch", ru="Борщ ва́рится полтора́ часа́.", ru_de="Der Borschtsch kocht anderthalb Stunden.", zeit="1–1,5 Std."),
    dict(speise="sup", name="Brühe", ru="Бульо́н ва́рится два часа́.", ru_de="Die Brühe kocht zwei Stunden.", zeit="1,5–2 Std."),
    dict(speise="myaso", name="Fleisch, geschmort", ru="Мя́со ту́шится три часа́.", ru_de="Das Fleisch schmort drei Stunden.", zeit="2–3 Std."),
    dict(speise="myaso", name="Fleischaspik (холоде́ц)", ru="Холоде́ц ва́рится пять часо́в.", ru_de="Der Fleischaspik kocht fünf Stunden.", zeit="4–6 Std."),
]

for _a in ASPEKT:
    _a["zeit_de"] = _a["de_zeit"]
for _p in PRAEP:
    _p["tpl_de"] = _p["de"]
for _m in MERK:
    _m["de"] = _m["ru_de"]

BLOCK = dict(
    titel="Küchenuhr",
    ru="Ку́хонные часы́",
    ru_de="Küchenuhr",
    de="Küchenuhr",
    text="Wera kocht – und die Zeit läuft. Stell den Wecker, lies die Uhr und sag, wie lange etwas dauert.",
    kochzeiten=KOCHZEITEN,
    timer=TIMER_SAETZE,
    bruch=BRUCH,
    bruch_aufgaben=BRUCH_AUFGABEN,
    reihen=REIHEN,
    reihe_marken=REIHE_MARKEN,
    doposle=DOPOSLE,
    aspekt=ASPEKT,
    praep=PRAEP,
    merk=MERK,
)

SPEISEN = {"borshch", "shchi", "okroshka", "pelmeni", "bliny", "syrniki", "olivye", "vinegret", "kotlety", "kasha", "pirozhki", "kompot",
           "svyokla", "kapusta", "kartofel", "morkov", "luk", "yaytso", "grechka", "myaso", "varenye", "ris", "makarony", "chay", "sup", "salat"}


def pruefe(block, ids):
    f = []
    gesehen = set()
    for k in block.get("kochzeiten", []):
        i = k.get("id")
        if i in gesehen:
            f.append(f"kochzeiten: id {i} doppelt")
        gesehen.add(i)
        if k.get("speise") not in SPEISEN:
            f.append(f"kochzeiten {i}: unbekanntes Bild {k.get('speise')}")
        if k.get("rod") not in ("m", "f", "n", "pl"):
            f.append(f"kochzeiten {i}: rod")
        if bool(k.get("min")) == bool(k.get("std")):
            f.append(f"kochzeiten {i}: genau eines von min/std")
        if len(k.get("de", [])) != 3:
            f.append(f"kochzeiten {i}: de braucht 3 Teile")
        grenze = 59 if k.get("min") else 12
        for n in (k.get("min") or []) + (k.get("std") or []):
            if not isinstance(n, int) or n < 1 or n > grenze:
                f.append(f"kochzeiten {i}: Zahl {n} außerhalb des Bereichs")
    for t in block.get("timer", []):
        if "{x}" not in t["ru"] or "{x}" not in t["de"]:
            f.append(f"timer: {{x}} fehlt in {t['ru']}")
    mins = {b["min"] for b in block.get("bruch", [])}
    for b in block.get("bruch_aufgaben", []):
        if b["min"] not in mins:
            f.append(f"bruch_aufgaben: {b['min']} Minuten ist kein Bruch")
    for r in block.get("reihen", []):
        if len(r["schritte"]) != 4:
            f.append(f"reihen {r['id']}: genau 4 Schritte")
        for s in r["schritte"]:
            if not (s.get("ru") and s.get("de") and s.get("warum")):
                f.append(f"reihen {r['id']}: Schritt braucht ru, de, warum")
    if len(block.get("reihe_marken", [])) != 4:
        f.append("reihe_marken: genau 4")
    for d in block.get("doposle", []):
        if d["zuerst"] not in ("a", "b"):
            f.append(f"doposle {d['a']}: zuerst a|b")
        for k in ("a", "a_de", "a_kurz", "e", "gen", "e_dat", "e_kurz"):
            if not d.get(k):
                f.append(f"doposle {d.get('a')}: {k} fehlt")
    for a in block.get("aspekt", []):
        for k in ("ipf", "pf", "obj", "zeit", "de_obj", "de_zeit", "de_ipf", "de_pf"):
            if not a.get(k):
                f.append(f"aspekt {a.get('id')}: {k} fehlt")
    for p in block.get("praep", []):
        if "{x}" not in p["tpl"]:
            f.append(f"praep: {{x}} fehlt in {p['tpl']}")
        if p["prep"] not in ("за", "на", "че́рез"):
            f.append(f"praep {p['tpl']}: prep")
        if bool(p.get("fest")) == bool(p.get("n")):
            f.append(f"praep {p['tpl']}: genau eines von n/fest")
        if p.get("n") and p.get("art") not in ("min", "std"):
            f.append(f"praep {p['tpl']}: art")
        if not (p.get("de") and p.get("erkl")):
            f.append(f"praep {p['tpl']}: de und erkl")
    for m in block.get("merk", []):
        if m["speise"] not in SPEISEN or not (m.get("ru") and m.get("ru_de") and m.get("name") and m.get("zeit")):
            f.append(f"merk {m.get('name')}: unvollständig")
    return f


if __name__ == "__main__":
    for x in pruefe(BLOCK, set()):
        print(x)
    print("ok" if not pruefe(BLOCK, set()) else "Fehler")
