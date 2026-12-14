"""Erzeugt module/aeroport/modul.json und inhalt.json (Flughafen).

Alle Reisenden sind erfunden. Aufruf aus dem Gorod-Ordner:
    python werkzeuge/aeroport_inhalt.py
"""
import json, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "module", "aeroport")
os.makedirs(os.path.join(B, "grafik"), exist_ok=True)

modul = {
  "titel": {"ru": "аэропо́рт", "de": "Flughafen"},
  "praeposition": "в",
  "satz_hin": "Я е́ду в аэропо́рт.",
  "satz_hin_de": "Ich fahre zum Flughafen.",
  "stufen": ["entdecken", "hoeren", "pass", "gepaeck", "zoll", "durchsagen"],
  # raum3d: begehbare Halle (module/aeroport/raum3d.js) – Ankunft im Osten, Abflug (Gates) im Westen;
  # innen.svg bleibt der Ersatz ohne 3D
  "grafik": {"aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg", "raum3d": "raum3d.js",
             "raum3d_laden": {"zeichen": "✈️", "text": "Der Flughafen wird aufgebaut …"}},
  "farbe": "#2b6f9e",
  "breite": 250
}

W = [
 ("kontrol", "па́спортный контро́ль", "die Passkontrolle", "m", "hs-kontrol", "Снача́ла – па́спортный контро́ль.", None),
 ("pogranichnik", "пограни́чник", "der Grenzbeamte", "m", "hs-pogranichnik", "Пограни́чник проверя́ет па́спорт.", "грани́ца – die Grenze"),
 ("pasport", "па́спорт", "der Pass", "m", "hs-pasport", "Па́спорт лежи́т на сто́йке.", "Für Auslandsreisen: загранпа́спорт"),
 ("samolyot", "самолёт", "das Flugzeug", "m", "hs-samolyot", "Самолёт стои́т за окно́м.", "прилете́ть – (mit dem Flugzeug) ankommen"),
 ("tablo", "табло́", "die Anzeigetafel", "n", "hs-tablo", "На табло́ – все ре́йсы.", "unveränderlich wie меню́; рейс – der Flug"),
 ("lenta", "бага́жная ле́нта", "das Gepäckband", "f", "hs-lenta", "Чемода́ны е́дут по ле́нте.", None),
 ("bagazh", "бага́ж", "das Gepäck", "m", "hs-bagazh", "Бага́ж е́дет по ле́нте.", "nur Singular: бага́ж = alles Gepäck zusammen"),
 ("chemodan", "чемода́н", "der Koffer", "m", "hs-chemodan", "Чемода́н стои́т на теле́жке.", None),
 ("telezhka", "теле́жка", "der Gepäckwagen", "f", "hs-telezhka", "Теле́жка стои́т у ле́нты.", None),
 ("ryukzak", "рюкза́к", "der Rucksack", "m", "hs-ryukzak", "Рюкза́к лежи́т на полу́.", "на полу́ – auf dem Boden (Sonderendung wie в саду́)"),
 ("sumka", "су́мка", "die Tasche", "f", "hs-sumka", "Су́мка стои́т ря́дом с рюкзако́м.", "ручна́я кладь – das Handgepäck"),
 ("passazhirka", "пассажи́рка", "die Passagierin", "f", "hs-passazhirka", "Пассажи́рка ждёт бага́ж.", "männlich: пассажи́р"),
 ("talon", "поса́дочный тало́н", "die Bordkarte", "m", "hs-talon", "У пассажи́рки в руке́ поса́дочный тало́н.", "бага́жный тало́н – der Gepäckschein"),
 ("rozysk", "ро́зыск багажа́", "die Gepäckermittlung", "m", "hs-rozysk", "Ро́зыск багажа́ – спра́ва.", "Hier meldet man verlorenes Gepäck."),
 ("sotrudnitsa", "сотру́дница", "die Mitarbeiterin", "f", "hs-sotrudnitsa", "Сотру́дница помога́ет пассажи́рам.", "männlich: сотру́дник"),
 ("tamozhnya", "тамо́жня", "der Zoll", "f", "hs-tamozhnya", "Тамо́жня – в конце́ за́ла.", "Grüner Ausgang: „Не́чего деклари́ровать“ – nichts zu verzollen"),
 ("tamozhennik", "тамо́женник", "der Zollbeamte", "m", "hs-tamozhennik", "Тамо́женник проверя́ет су́мки.", None),
 ("vykhod", "вы́ход", "der Ausgang", "m", "hs-vykhod", "Вы́ход – там, за тамо́жней.", "вход – der Eingang"),
 # Abflugbereich (Gates, westlich der Passkontrolle)
 ("gate", "вы́ход на поса́дку", "das Gate, der Flugsteig", "m", "hs-gate", "Вы́ход на поса́дку но́мер пять – там.",
  "поса́дка – das Einsteigen (ins Flugzeug); вы́ход allein heißt auch „Ausgang“"),
 ("gromkogovoritel", "громкоговори́тель", "der Lautsprecher", "m", "hs-gromkogovoritel", "Громкоговори́тель виси́т на стене́.",
  "объявле́ние – die Durchsage"),
]

# ------------------------------------------------------------------ Bausteine für die Reisenden
GEPAECK = {   # Wort, Genus, Gen, Akk, Präp, dt. Nom/Akk, dt. Pronomen
  "chemodan": dict(ru="чемода́н", g="m", gen="чемода́на", akk="чемода́н", de="Ihr Koffer", de_akk="Ihren Koffer", de_kurz="Koffer", ihn="ihn"),
  "sumka":    dict(ru="су́мка",   g="f", gen="су́мки",   akk="су́мку",   de="Ihre Tasche", de_akk="Ihre Tasche", de_kurz="Tasche", ihn="sie"),
  "ryukzak":  dict(ru="рюкза́к",  g="m", gen="рюкзака́", akk="рюкза́к",  de="Ihr Rucksack", de_akk="Ihren Rucksack", de_kurz="Rucksack", ihn="ihn"),
}
FARBEN = {  # m, f, deutsch (Grundform), Hex
  "rot":  ("кра́сный", "кра́сная", "rot", "#c8553d"),
  "schwarz": ("чёрный", "чёрная", "schwarz", "#2c2c2e"),
  "blau": ("си́ний", "си́няя", "blau", "#2b5fa8"),
  "gruen": ("зелёный", "зелёная", "grün", "#3f8f5f"),
  "gelb": ("жёлтый", "жёлтая", "gelb", "#e2b43c"),
  "grau": ("се́рый", "се́рая", "grau", "#8b9095"),
}
GROESSE = {True: ("большо́й", "больша́я", "groß"), False: ("ма́ленький", "ма́ленькая", "klein")}
ZWECKE = {
  "tourismus": ("Тури́зм.", "Tourismus.", "Urlaub"),
  "dienst": ("Командиро́вка.", "Dienstreise.", "Dienstreise"),
  "eltern": ("В го́сти к роди́телям.", "Besuch bei den Eltern.", "Besuch bei den Eltern"),
  "studium": ("Учёба.", "Studium.", "Studium"),
}

def gross(t): return t[0].upper() + t[1:]

def reisender(id, g, fam, fam_ander, imya, otch, otch_ander, vater, geburt, datum, stadt, zweck, dauer,
              gep, wohnen, ding, geld, zettel_de):
    f = g == "f"
    gp = GEPAECK[gep["art"]]
    farbe = FARBEN[gep["farbe"]]
    gr = GROESSE[gep["gross"]]
    fem = gp["g"] == "f"
    adj = lambda paar: paar[1] if fem else paar[0]
    adj_falsch = lambda paar: paar[0] if fem else paar[1]
    andere_farbe = FARBEN["blau" if gep["farbe"] != "blau" else "rot"]
    gross_de = {"rot": "roter", "schwarz": "schwarzer", "blau": "blauer", "gruen": "grüner", "gelb": "gelber", "grau": "grauer"}
    gross_de_f = {"rot": "rote", "schwarz": "schwarze", "blau": "blaue", "gruen": "grüne", "gelb": "gelbe", "grau": "graue"}
    beschr_de = (("große " if gep["gross"] else "kleine ") + gross_de_f[gep["farbe"]] + " " + gp["de_kurz"]) if fem else \
                (("großer " if gep["gross"] else "kleiner ") + gross_de[gep["farbe"]] + " " + gp["de_kurz"])
    mein = "Моя́" if fem else "Мой"
    mein_de = gp['de'].replace('Ihr', 'Mein')
    def beschr_von(fk, gf):
        gg = ("große " if gf else "kleine ") if fem else ("großer " if gf else "kleiner ")
        return gg + (gross_de_f[fk] if fem else gross_de[fk]) + " " + gp["de_kurz"]
    prishel = "пришла́" if fem else "пришёл"
    potreryal = "потеря́ла" if f else "потеря́л"
    zweck_ru, zweck_de, zweck_zettel = ZWECKE[zweck]

    felder = {
      "familie": {
        "richtig": {"text": f"Моя́ фами́лия – {fam}.", "de": f"Mein Familienname ist {fam}."},
        "falsch": [
          {"text": f"Моя́ фами́лия – {fam_ander}.", "de": f"Mein Familienname ist {fam_ander}.",
           "hinweis": (f"{fam_ander} ist die männliche Form – als Frau heißt du {fam}." if f
                       else f"{fam_ander} ist die weibliche Form – als Mann heißt du {fam}.")},
          {"text": f"Мой фами́лия – {fam}.", "de": f"Mein Familienname ist {fam}.", "hinweis": "фами́лия ist weiblich: моя́ фами́лия."},
        ]},
      "imya": {
        "richtig": {"text": f"Меня́ зову́т {imya}.", "de": f"Ich heiße {imya}."},
        "falsch": [
          {"text": f"Я зову́т {imya}.", "de": f"Ich heiße {imya}.", "hinweis": "Wörtlich „mich nennt man“: меня́ зову́т …"},
          {"text": f"Меня́ зову́т {fam}.", "de": f"Ich heiße {fam}.", "hinweis": f"{fam} ist dein Familienname – gefragt ist der Vorname."},
        ]},
      "otchestvo": {
        "richtig": {"text": f"{otch}.", "de": f"Mein Vatersname: {otch}."},
        "falsch": [
          {"text": f"{otch_ander}.", "de": f"Mein Vatersname: {otch_ander}.",
           "hinweis": (f"-ович/-евич ist die Form für Männer. Frauen: -овна/-евна – also {otch}." if f
                       else f"-овна/-евна ist die Form für Frauen. Männer: -ович/-евич – also {otch}.")},
          {"text": f"{vater}.", "de": f"Der Vorname meines Vaters: {vater}.", "hinweis": f"{vater} ist der Vorname deines Vaters – dein Vatersname lautet {otch}."},
        ]},
      "geburt": {
        "richtig": {"text": datum["ru"], "de": datum["de"]},
        "falsch": datum["falsch"]},
      "herkunft": {
        "richtig": {"text": f"Из {stadt['gen']}.", "de": f"Aus {stadt['de']}."},
        "falsch": [
          {"text": f"Из {stadt['nom']}.", "de": f"Aus {stadt['de']}.", "hinweis": f"Nach из steht der Genitiv: {stadt['nom']} → из {stadt['gen']}."},
          {"text": f"В {stadt['praep']}.", "de": f"In {stadt['de']}.", "hinweis": f"в {stadt['praep']} heißt „in {stadt['de']}“ (wo?). Gefragt ist woher: из {stadt['gen']}."},
        ]},
      "zweck": {
        "richtig": {"text": zweck_ru, "de": zweck_de},
        "falsch": [{"text": z[0], "de": z[1], "hinweis": f"Das heißt „{z[1][:-1]}“ – laut deinem Zettel: {zweck_zettel}."}
                   for k, z in ZWECKE.items() if k != zweck][:2]},
      "dauer": {"richtig": {"text": dauer[0], "de": dauer[1]}, "falsch": dauer[2]},
      "verlust": {
        "richtig": {"text": f"{mein} {gp['ru']} не {prishel}.", "de": f"{gp['de'].replace('Ihr', 'Mein').replace('Ihre', 'Meine')} ist nicht angekommen."},
        "falsch": [
          {"text": f"{mein} {gp['ru']} {prishel}.", "de": f"{mein_de} ist angekommen.", "hinweis": f"{prishel} heißt „ist angekommen“ – es fehlt das не: не {prishel}."},
          ({"text": f"{mein} {gp['ru']} не пришёл.", "de": f"{mein_de} ist nicht angekommen.", "hinweis": "су́мка ist weiblich: не пришла́."} if fem else
           {"text": f"{'Моя́' if gep['art'] == 'ryukzak' else mein} {gp['ru']} не пришла́.", "de": f"{mein_de} ist nicht angekommen.",
            "hinweis": f"{gp['ru']} ist männlich: мой {gp['ru']} не пришёл."}),
          {"text": f"Я {potreryal} па́спорт.", "de": "Ich habe meinen Pass verloren.", "hinweis": "Das heißt „Ich habe den Pass verloren“ – dein Pass ist doch da."},
        ]},
      "aussehen": {
        "richtig": {"text": f"{gross(adj(gr))} {adj(farbe)} {gp['ru']}.", "de": gross(beschr_de) + "."},
        "falsch": [
          {"text": f"{gross(adj_falsch(gr))} {adj_falsch(farbe)} {gp['ru']}.", "de": gross(beschr_de) + ".",
           "hinweis": f"{gp['ru']} ist {'weiblich' if fem else 'männlich'}: {adj(gr)} {adj(farbe)} {gp['ru']}."},
          {"text": f"{gross(adj(gr))} {adj(andere_farbe)} {gp['ru']}.", "de": gross(beschr_von("blau" if gep["farbe"] != "blau" else "rot", gep["gross"])) + ".",
           "hinweis": f"{adj(andere_farbe)} heißt {andere_farbe[2]}. Dein Gepäck ist {farbe[2]}: {adj(farbe)}."},
          {"text": f"{gross(adj(GROESSE[not gep['gross']]))} {adj(farbe)} {gp['ru']}.", "de": gross(beschr_von(gep["farbe"], not gep["gross"])) + ".",
           "hinweis": f"{adj(GROESSE[not gep['gross']])} heißt {GROESSE[not gep['gross']][2]} – schau aufs Bild auf deinem Zettel."},
        ]},
      "wohnen": {"richtig": {"text": wohnen[0], "de": wohnen[1]}, "falsch": wohnen[2]},
      "ding": {"richtig": {"text": ding[0], "de": ding[1]}, "falsch": ding[2]},
      "geld": {"richtig": {"text": geld[0], "de": geld[1]}, "falsch": geld[2]},
    }
    return {
      "id": id, "geschlecht": g,
      "pass": {"familie": fam, "imya": imya, "otchestvo": otch, "geburt": geburt},
      "gepaeck": {"art": gep["art"], "farbe": farbe[3], "gross": gep["gross"]},
      "p": {
        "vash": "ва́ша" if fem else "ваш", "gepaeck": gp["ru"], "gepaeck_akk": gp["akk"],
        "gepaeck_de": gp["de"], "gepaeck_de_akk": gp["de_akk"], "ihn_de": gp["ihn"],
        "nichtda": f"{'Ва́шей' if fem else 'Ва́шего'} {gp['gen']} нет.",
        "nichtda_de": f"{gp['de']} ist nicht da.",
      },
      "zettel": {
        "pass": [f"Flug aus {stadt['de']}", f"Zweck: {zweck_zettel}", f"Aufenthalt: {zettel_de['dauer']}"],
        "gepaeck": [f"Aufgegeben: {beschr_de}", f"Unterkunft: {zettel_de['wohnen']}"],
        "zoll": ["Nichts zu verzollen", f"In der Handtasche: {zettel_de['ding']}", f"Bargeld: {zettel_de['geld']}"],
      },
      "felder": felder,
    }

def datum(tag_ord, tag_kard, monat_gen, monat_nom, jahr_gen, jahr_nom, de, tausch=None):
    falsch = [
      {"text": f"{gross(tag_kard)} {monat_gen} {jahr_gen}.", "de": de,
       "hinweis": f"Beim Datum steht die Ordnungszahl im Neutrum (wie число́): {tag_ord}, nicht {tag_kard}."},
      {"text": f"{gross(tag_ord)} {monat_nom} {jahr_gen}.", "de": de,
       "hinweis": f"Der Monat steht im Genitiv („des …“): {monat_gen}, nicht {monat_nom}."},
    ]
    falsch.append(tausch or {"text": f"{gross(tag_ord)} {monat_gen} {jahr_nom}.", "de": de,
                             "hinweis": f"Auch das Jahr steht im Genitiv: {jahr_gen}."})
    if falsch[-1].get("_de"):
        t = falsch[-1]; t["de"] = t["_de"][0].upper() + t["_de"][1:] + " " + de.rstrip(".").split()[-1] + "."; del t["_de"]
    return {"ru": f"{gross(tag_ord)} {monat_gen} {jahr_gen}.", "de": de, "falsch": falsch}

def tausch(text, de, pass_datum, richtig_de):
    return {"text": text, "de": "", "_de": de, "hinweis": f"Das wäre {de} – im Pass steht {pass_datum}, also {richtig_de}. Erst der Tag, dann der Monat."}

def fuer(ru_wem_gen, ru_nom, ru_instr, was_ru, was_de, wem_de, mit_de):
    return (f"Э́то {was_ru} для {ru_wem_gen}.", f"Das ist {was_de} für {wem_de}.", [
      {"text": f"Э́то {was_ru} для {ru_nom}.", "de": f"Das ist {was_de} für {wem_de}.", "hinweis": f"для + Genitiv: {ru_nom} → для {ru_wem_gen}."},
      {"text": f"Э́то {was_ru} с {ru_instr}.", "de": f"Das ist {was_de} mit {mit_de}.", "hinweis": f"с {ru_instr} heißt „mit {mit_de}“. „Für“ heißt для + Genitiv: для {ru_wem_gen}."},
    ])

def wohnen_hotel(name, name_de):
    return (f"В гости́нице «{name}».", f"Im Hotel „{name_de}“.", [
      {"text": f"В гости́ница «{name}».", "de": f"Im Hotel „{name_de}“.", "hinweis": "Wo? в + Präpositiv: гости́ница → в гости́нице."},
      {"text": f"В гости́ницу «{name}».", "de": f"Ins Hotel „{name_de}“.", "hinweis": "в гости́ницу (Akkusativ) heißt „ins Hotel“ (wohin?). Gefragt ist wo: в гости́нице."},
    ])

def wohnen_bei(gen, nom, falsch2, de, falsch2_de=None):
    return (f"У {gen}.", f"Bei {de}.", [
      {"text": f"У {nom}.", "de": f"Bei {de}.", "hinweis": f"у + Genitiv: {nom} → у {gen}."},
      {"text": falsch2, "de": falsch2_de or f"Bei {de}.", "hinweis": f"„bei jemandem“ heißt у + Genitiv: у {gen}."},
    ])

def euro(richtig, falsch_zahl, zahl, falsch_zahl_de):
    return (f"{richtig} е́вро.", f"{zahl} Euro.", [
      {"text": f"{richtig} е́вров.", "de": f"{zahl} Euro.", "hinweis": "е́вро ist unveränderlich: … е́вро."},
      {"text": f"{falsch_zahl} е́вро.", "de": f"{falsch_zahl_de} Euro.", "hinweis": f"{falsch_zahl.lower()} = {falsch_zahl_de}. Du hast {zahl} Euro: {richtig.lower()}."},
    ])

def dollar(richtig, zahl):
    return (f"{richtig} до́лларов.", f"{zahl} Dollar.", [
      {"text": f"{richtig} до́ллара.", "de": f"{zahl} Dollar.", "hinweis": "Nach 5 und mehr (auch 300, 700) steht der Genitiv Plural: до́лларов."},
      {"text": f"{richtig} до́ллар.", "de": f"{zahl} Dollar.", "hinweis": "Nach 5 und mehr steht der Genitiv Plural: до́лларов."},
    ])

R = [
 reisender("anna", "f", "Петро́ва", "Петро́в", "А́нна", "Серге́евна", "Серге́евич", "Серге́й", "12.03.1985",
   datum("двена́дцатое", "двена́дцать", "ма́рта", "март", "ты́сяча девятьсо́т во́семьдесят пя́того го́да",
         "ты́сяча девятьсо́т во́семьдесят пя́тый год", "Der 12. März 1985.",
         tausch("Тре́тье декабря́ ты́сяча девятьсо́т во́семьдесят пя́того го́да.", "der 3. Dezember", "12.03.", "der 12. März")),
   dict(nom="Берли́н", gen="Берли́на", praep="Берли́не", de="Berlin"), "tourismus",
   ("Две неде́ли.", "Zwei Wochen.", [
     {"text": "Два неде́ли.", "de": "Zwei Wochen.", "hinweis": "неде́ля ist weiblich: две неде́ли."},
     {"text": "Две неде́ль.", "de": "Zwei Wochen.", "hinweis": "Nach 2, 3, 4 steht der Genitiv Singular: две неде́ли."}]),
   dict(art="chemodan", farbe="rot", gross=True), wohnen_hotel("Ко́смос", "Kosmos"),
   fuer("ма́мы", "ма́ма", "ма́мой", "пода́рок", "ein Geschenk", "Mama", "Mama"),
   euro("Две́сти", "Два́дцать", 200, "20"),
   {"dauer": "zwei Wochen", "wohnen": "Hotel „Kosmos“", "ding": "ein Geschenk für Mama", "geld": "200 Euro"}),

 reisender("dmitri", "m", "Смирно́в", "Смирно́ва", "Дми́трий", "Алекса́ндрович", "Алекса́ндровна", "Алекса́ндр", "03.11.1979",
   datum("тре́тье", "три", "ноября́", "ноя́брь", "ты́сяча девятьсо́т се́мьдесят девя́того го́да",
         "ты́сяча девятьсо́т се́мьдесят девя́тый год", "Der 3. November 1979.",
         tausch("Оди́ннадцатое ма́рта ты́сяча девятьсо́т се́мьдесят девя́того го́да.", "der 11. März", "03.11.", "der 3. November")),
   dict(nom="Фра́нкфурт", gen="Фра́нкфурта", praep="Фра́нкфурте", de="Frankfurt"), "dienst",
   ("Пять дней.", "Fünf Tage.", [
     {"text": "Пять дня.", "de": "Fünf Tage.", "hinweis": "Ab 5 steht der Genitiv Plural: пять дней."},
     {"text": "Пять день.", "de": "Fünf Tage.", "hinweis": "Ab 5 steht der Genitiv Plural: пять дней."}]),
   dict(art="sumka", farbe="schwarz", gross=False), wohnen_hotel("Метропо́ль", "Metropol"),
   fuer("бра́та", "брат", "бра́том", "кни́ги", "Bücher", "meinen Bruder", "meinem Bruder"),
   euro("Пятьсо́т", "Пятьдеся́т", 500, "50"),
   {"dauer": "fünf Tage", "wohnen": "Hotel „Metropol“", "ding": "Bücher für deinen Bruder", "geld": "500 Euro"}),

 reisender("elena", "f", "Кузнецо́ва", "Кузнецо́в", "Еле́на", "Ива́новна", "Ива́нович", "Ива́н", "25.07.1992",
   datum("два́дцать пя́тое", "два́дцать пять", "ию́ля", "ию́ль", "ты́сяча девятьсо́т девяно́сто второ́го го́да",
         "ты́сяча девятьсо́т девяно́сто второ́й год", "Der 25. Juli 1992."),
   dict(nom="Ве́на", gen="Ве́ны", praep="Ве́не", de="Wien"), "eltern",
   ("Оди́н ме́сяц.", "Einen Monat.", [
     {"text": "Одна́ ме́сяц.", "de": "Einen Monat.", "hinweis": "ме́сяц ist männlich: оди́н ме́сяц."},
     {"text": "Оди́н ме́сяца.", "de": "Einen Monat.", "hinweis": "Nach оди́н steht der Nominativ Singular: оди́н ме́сяц."}]),
   dict(art="ryukzak", farbe="blau", gross=True),
   wohnen_bei("роди́телей", "роди́тели", "В роди́телях.", "meinen Eltern", "In den Eltern."),
   fuer("сестры́", "сестра́", "сестро́й", "шокола́д", "Schokolade", "meine Schwester", "meiner Schwester"),
   dollar("Три́ста", 300),
   {"dauer": "einen Monat", "wohnen": "bei deinen Eltern", "ding": "Schokolade für deine Schwester", "geld": "300 Dollar"}),

 reisender("sergei", "m", "Попо́в", "Попо́ва", "Серге́й", "Никола́евич", "Никола́евна", "Никола́й", "08.01.1968",
   datum("восьмо́е", "во́семь", "января́", "янва́рь", "ты́сяча девятьсо́т шестьдеся́т восьмо́го го́да",
         "ты́сяча девятьсо́т шестьдеся́т восьмо́й год", "Der 8. Januar 1968.",
         tausch("Пе́рвое а́вгуста ты́сяча девятьсо́т шестьдеся́т восьмо́го го́да.", "der 1. August", "08.01.", "der 8. Januar")),
   dict(nom="Мю́нхен", gen="Мю́нхена", praep="Мю́нхене", de="München"), "tourismus",
   ("Три дня.", "Drei Tage.", [
     {"text": "Три дней.", "de": "Drei Tage.", "hinweis": "Nach 2, 3, 4 steht der Genitiv Singular: три дня."},
     {"text": "Три день.", "de": "Drei Tage.", "hinweis": "Nach 2, 3, 4 steht der Genitiv Singular: три дня."}]),
   dict(art="chemodan", farbe="gruen", gross=True),
   wohnen_bei("дру́га", "друг", "У дру́гу.", "einem Freund"),
   fuer("дру́га", "друг", "дру́гом", "вино́", "Wein", "einen Freund", "einem Freund"),
   euro("Ты́сяча", "Сто", 1000, "100"),
   {"dauer": "drei Tage", "wohnen": "bei einem Freund", "ding": "Wein für deinen Freund", "geld": "1000 Euro"}),

 reisender("olga", "f", "Во́лкова", "Во́лков", "О́льга", "Дми́триевна", "Дми́триевич", "Дми́трий", "19.09.2001",
   datum("девятна́дцатое", "девятна́дцать", "сентября́", "сентя́брь", "две ты́сячи пе́рвого го́да",
         "две ты́сячи пе́рвый год", "Der 19. September 2001."),
   dict(nom="Цю́рих", gen="Цю́риха", praep="Цю́рихе", de="Zürich"), "studium",
   ("Два ме́сяца.", "Zwei Monate.", [
     {"text": "Две ме́сяца.", "de": "Zwei Monate.", "hinweis": "ме́сяц ist männlich: два ме́сяца."},
     {"text": "Два ме́сяцев.", "de": "Zwei Monate.", "hinweis": "Nach 2, 3, 4 steht der Genitiv Singular: два ме́сяца."}]),
   dict(art="sumka", farbe="gelb", gross=True),
   wohnen_bei("сестры́", "сестра́", "У сестре́.", "meiner Schwester"),
   fuer("ба́бушки", "ба́бушка", "ба́бушкой", "конфе́ты", "Pralinen", "Oma", "Oma"),
   euro("Четы́реста", "Со́рок", 400, "40"),
   {"dauer": "zwei Monate", "wohnen": "bei deiner Schwester", "ding": "Pralinen für Oma", "geld": "400 Euro"}),

 reisender("aleksei", "m", "Моро́зов", "Моро́зова", "Алексе́й", "Петро́вич", "Петро́вна", "Пётр", "30.05.1990",
   datum("тридца́тое", "три́дцать", "ма́я", "май", "ты́сяча девятьсо́т девяно́стого го́да",
         "ты́сяча девятьсо́т девяно́стый год", "Der 30. Mai 1990."),
   dict(nom="Га́мбург", gen="Га́мбурга", praep="Га́мбурге", de="Hamburg"), "dienst",
   ("Де́сять дней.", "Zehn Tage.", [
     {"text": "Де́сять дня.", "de": "Zehn Tage.", "hinweis": "Ab 5 steht der Genitiv Plural: де́сять дней."},
     {"text": "Де́сять день.", "de": "Zehn Tage.", "hinweis": "Ab 5 steht der Genitiv Plural: де́сять дней."}]),
   dict(art="chemodan", farbe="grau", gross=False), wohnen_hotel("Украи́на", "Ukraina"),
   fuer("сы́на", "сын", "сы́ном", "игру́шка", "ein Spielzeug", "meinen Sohn", "meinem Sohn"),
   dollar("Семьсо́т", 700),
   {"dauer": "zehn Tage", "wohnen": "Hotel „Ukraina“", "ding": "ein Spielzeug für deinen Sohn", "geld": "700 Dollar"}),
]

szenen = {
 "pass": {
  "titel": "Passkontrolle", "zettel_titel": "Deine Reise",
  "geschafft": "Eingereist! Der Stempel ist im Pass.",
  "start": "dokumente",
  "knoten": {
   "dokumente": {"sprecher": "pogranichnik", "text": "Здра́вствуйте! Ва́ши докуме́нты, пожа́луйста.", "de": "Guten Tag! Ihre Dokumente, bitte.",
     "optionen": [
       {"text": "Здра́вствуйте! Вот мой па́спорт.", "de": "Guten Tag! Hier ist mein Pass.", "weiter": "familie"},
       {"text": "Здра́вствуйте! Вот моя́ па́спорт.", "de": "Guten Tag! Hier ist mein Pass.", "hinweis": "па́спорт ist männlich: мой па́спорт."},
       {"text": "Здра́вствуйте! Вот мой биле́т в кино́.", "de": "Guten Tag! Hier ist meine Kinokarte.", "hinweis": "биле́т в кино́ ist eine Kinokarte – gefragt sind die Reisedokumente."}]},
   "familie": {"sprecher": "pogranichnik", "text": "Ва́ша фами́лия?", "de": "Ihr Familienname?", "feld": "familie", "weiter": "imya"},
   "imya": {"sprecher": "pogranichnik", "text": "Как вас зову́т?", "de": "Wie heißen Sie (mit Vornamen)?", "feld": "imya", "weiter": "otchestvo"},
   "otchestvo": {"sprecher": "pogranichnik", "text": "Ва́ше о́тчество?", "de": "Ihr Vatersname?", "feld": "otchestvo", "weiter": "geburt"},
   "geburt": {"sprecher": "pogranichnik", "text": "Да́та рожде́ния?", "de": "Geburtsdatum?", "feld": "geburt", "weiter": "herkunft"},
   "herkunft": {"sprecher": "pogranichnik", "text": "Отку́да вы прилете́ли?", "de": "Woher kommen Sie (mit dem Flugzeug)?", "feld": "herkunft", "weiter": "zweck"},
   "zweck": {"sprecher": "pogranichnik", "text": "Цель пое́здки?", "de": "Zweck der Reise?", "feld": "zweck", "weiter": "dauer"},
   "dauer": {"sprecher": "pogranichnik", "text": "Ско́лько вре́мени вы здесь бу́дете?", "de": "Wie lange bleiben Sie hier?", "feld": "dauer", "weiter": "stempel"},
   "stempel": {"sprecher": "pogranichnik", "text": "Всё в поря́дке. Добро́ пожа́ловать!", "de": "Alles in Ordnung. Willkommen!", "aktion": "stempel",
     "optionen": [
       {"text": "Спаси́бо!", "de": "Danke!", "ende": True},
       {"text": "Добро́ пожа́ловать!", "de": "Willkommen!", "hinweis": "Das sagt der Beamte – du antwortest einfach: Спаси́бо!"}]},
  }},
 "gepaeck": {
  "titel": "Gepäck", "zettel_titel": "Dein Gepäck",
  "geschafft": "Verlustmeldung aufgegeben – das Gepäck wird gebracht.",
  "start": "band",
  "knoten": {
   "band": {"sprecher": "erzaehler", "text": "Вы стои́те у бага́жной ле́нты. Чемода́ны е́дут и е́дут…", "de": "Sie stehen am Gepäckband. Die Koffer rollen und rollen vorbei …",
     "pause": 2200, "weiter": "nichtda"},
   "nichtda": {"sprecher": "erzaehler", "text": "Прошёл час. {nichtda}", "de": "Eine Stunde ist vergangen. {nichtda_de}", "pause": 600, "weiter": "schalter"},
   "schalter": {"sprecher": "sotrudnitsa", "text": "Здра́вствуйте! Чем могу́ помо́чь?", "de": "Guten Tag! Wie kann ich helfen?", "feld": "verlust", "weiter": "talon"},
   "talon": {"sprecher": "sotrudnitsa", "text": "Ваш бага́жный тало́н, пожа́луйста.", "de": "Ihren Gepäckschein, bitte.",
     "optionen": [
       {"text": "Вот он.", "de": "Hier ist er.", "weiter": "aussehen"},
       {"text": "Вот она́.", "de": "Hier ist sie.", "hinweis": "тало́н ist männlich – also вот он."},
       {"text": "Вот оно́.", "de": "Hier ist es.", "hinweis": "тало́н ist männlich – also вот он."}]},
   "aussehen": {"sprecher": "sotrudnitsa", "text": "Как вы́глядит {vash} {gepaeck}?", "de": "Wie sieht {gepaeck_de} aus?", "feld": "aussehen", "weiter": "adresse"},
   "adresse": {"sprecher": "sotrudnitsa", "text": "Мы найдём {gepaeck_akk} и привезём. Где вы бу́дете жить?",
     "de": "Wir finden {gepaeck_de_akk} und bringen {ihn_de} vorbei. Wo werden Sie wohnen?", "feld": "wohnen", "weiter": "dank"},
   "dank": {"sprecher": "sotrudnitsa", "text": "Хорошо́. Мы вам позвони́м. Не волну́йтесь!", "de": "Gut. Wir rufen Sie an. Keine Sorge!",
     "optionen": [
       {"text": "Спаси́бо большо́е!", "de": "Vielen Dank!", "ende": True},
       {"text": "Не за что.", "de": "Keine Ursache.", "hinweis": "„Не за что“ antwortet man auf einen Dank – hier bedankst du dich selbst: Спаси́бо большо́е!"},
       {"text": "Пожа́луйста!", "de": "Bitte!", "hinweis": "Hier bedankst du dich: Спаси́бо большо́е!"}]},
  }},
 "zoll": {
  "titel": "Zoll", "zettel_titel": "Im Gepäck",
  "geschafft": "Durch den Zoll – willkommen in der Stadt!",
  "start": "deklarieren",
  "knoten": {
   "deklarieren": {"sprecher": "tamozhennik", "text": "До́брый день. Вам есть что деклари́ровать?", "de": "Guten Tag. Haben Sie etwas zu verzollen?",
     "optionen": [
       {"text": "Нет, мне не́чего деклари́ровать.", "de": "Nein, ich habe nichts zu verzollen.", "weiter": "oeffnen"},
       {"text": "Да, коне́чно.", "de": "Ja, natürlich.", "hinweis": "Auf deinem Zettel steht: nichts zu verzollen."},
       {"text": "Я не курю́.", "de": "Ich rauche nicht.", "hinweis": "„Я не курю́“ heißt „Ich rauche nicht“ – gefragt war, ob du etwas zu verzollen hast."}]},
   "oeffnen": {"sprecher": "tamozhennik", "text": "Откро́йте, пожа́луйста, су́мку.", "de": "Öffnen Sie bitte die Tasche.",
     "optionen": [
       {"text": "Хорошо́, вот.", "de": "Gut, hier.", "weiter": "ding"},
       {"text": "Нет, спаси́бо.", "de": "Nein, danke.", "hinweis": "Beim Zoll lehnt man nicht ab: Хорошо́, вот."}]},
   "ding": {"sprecher": "tamozhennik", "text": "А что э́то?", "de": "Und was ist das?", "feld": "ding", "weiter": "geld"},
   "geld": {"sprecher": "tamozhennik", "text": "Ско́лько у вас нали́чных?", "de": "Wie viel Bargeld haben Sie?", "feld": "geld", "weiter": "fertig"},
   "fertig": {"sprecher": "tamozhennik", "text": "Всё в поря́дке. Проходи́те.", "de": "Alles in Ordnung. Gehen Sie durch.",
     "optionen": [
       {"text": "Спаси́бо! До свида́ния!", "de": "Danke! Auf Wiedersehen!", "ende": True},
       {"text": "Приве́т!", "de": "Hallo!", "hinweis": "Приве́т ist eine Begrüßung unter Freunden. Zum Abschied: До свида́ния!"}]},
  }},
}

# Das Drumherum der 3D-Halle (module/aeroport/raum3d.js: k.zone('<id>', …), Boden: Rückgabe boden: 'pol').
# Jedes Ding und jede Fläche im Raum hat einen Namen – auch Boden, Wand, Decke, Lampen, Fenster.
# (id, Russisch, Deutsch, Genus, Beispielsatz, Hinweis)
U = [
 ("pol", "пол", "der Boden, der Fußboden", "m", "Пол в за́ле чи́стый.", "на полу́ – auf dem Boden (Sonderendung wie в саду́)"),
 ("stena", "стена́", "die Wand", "f", "Часы́ вися́т на стене́.", "Mehrzahl: сте́ны – die Betonung wandert nach vorn"),
 ("potolok", "потоло́к", "die Decke", "m", "Ла́мпы горя́т на потолке́.", "Das о fällt weg: на потолке́ – an der Decke"),
 ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа гори́т.", "свет – das Licht; Deckenleuchte auch: свети́льник"),
 ("okno", "окно́", "das Fenster", "n", "В за́ле больши́е о́кна.", "Mehrzahl: о́кна – die Betonung wandert nach vorn"),
 ("steklo", "стекло́", "das Glas, die Scheibe", "n", "Пограни́чник сиди́т за стекло́м.", "Das Trinkglas heißt anders: стака́н"),
 ("peregorodka", "перегоро́дка", "die Trennwand", "f", "За перегоро́дкой – зал.", None),
 ("ograzhdenie", "огражде́ние", "die Absperrung", "n", "Огражде́ние стои́т пе́ред па́спортным контро́лем.", None),
 ("liniya", "ли́ния", "die Linie", "f", "Жди́те за жёлтой ли́нией.", "„Warten Sie hinter der gelben Linie.“ – steht so an jeder Passkontrolle"),
 ("plakat", "плака́т", "das Plakat", "m", "На плака́те напи́сано: «Добро́ пожа́ловать!»", "Добро́ пожа́ловать! – Herzlich willkommen!"),
 ("prilyot", "прилёт", "die Ankunft (mit dem Flugzeug)", "m", "Э́то зал прилёта.", "вы́лет – der Abflug"),
 ("ukazatel", "указа́тель", "der Wegweiser", "m", "Указа́тель пока́зывает, где вы́ход.", "endet auf -ь und ist männlich"),
 ("kresla", "кре́сла", "die Sitze, die Sessel", "pl", "Кре́сла стоя́т у стены́.", "Einzahl: кре́сло (sächlich)"),
 ("chasy", "часы́", "die Uhr", "pl", "Часы́ вися́т на стене́.", "nur in der Mehrzahl; час – die Stunde"),
 ("urna", "у́рна", "der Abfalleimer", "f", "У́рна стои́т у стены́.", "му́сор – der Müll"),
 ("bankomat", "банкома́т", "der Geldautomat", "m", "В банкома́те мо́жно снять де́ньги.", "де́ньги – das Geld (nur Mehrzahl)"),
 ("monitor", "монито́р", "der Bildschirm", "m", "Сотру́дница смо́трит на монито́р.", None),
 ("passazhir", "пассажи́р", "der Passagier", "m", "Пассажи́р ждёт бага́ж.", "weiblich: пассажи́рка"),
 # Abflugbereich
 ("vylet", "вы́лет", "der Abflug", "m", "Пассажи́ры иду́т в зал вы́лета.", "прилёт – die Ankunft"),
 ("prokhod", "прохо́д", "der Durchgang", "m", "Прохо́д ведёт в зал вы́лета.", "проходи́ть – hindurchgehen"),
 ("teletrap", "телетра́п", "die Fluggastbrücke", "m", "По телетра́пу пассажи́ры иду́т в самолёт.",
  "трап – die Gangway (Treppe zum Flugzeug)"),
 ("dver", "дверь", "die Tür", "f", "Дверь в телетра́п пока́ закры́та.", "weiblich, obwohl auf -ь: э́та дверь"),
 ("sotrudnik", "сотру́дник", "der Mitarbeiter", "m", "Сотру́дник проверя́ет поса́дочные тало́ны.", "weiblich: сотру́дница"),
 ("kiosk", "кио́ск", "der Kiosk", "m", "В кио́ске продаю́т ко́фе и газе́ты.", "ко́фе ist männlich: чёрный ко́фе"),
 ("rastenie", "расте́ние", "die Pflanze", "n", "Расте́ние стои́т у окна́.", "Mehrzahl: расте́ния"),
 ("prodavshchitsa", "продавщи́ца", "die Verkäuferin", "f", "Продавщи́ца продаёт ко́фе.", "männlich: продаве́ц"),
]

# ------------------------------------------------------------------ Durchsagen im Abflugbereich
# Stufe „durchsagen“ (Baustein durchsage.js) und die Lautsprecher in der 3D-Halle (raum3d.js) nutzen dieselbe Liste.
# Flüge auf der Abflugtafel: (id, Nummer, Ziel auf der Tafel, Zeit, Gate)
# Die Uhr der Halle zeigt 12:40 (Ankunftstafel): Wien steigt gerade ein, München schließt gleich.
FLUEGE = [
 ("mue", "GD 413", "МЮНХЕН", "13:05", 3),
 ("wie", "GD 307", "ВЕНА", "13:20", 5),
 ("ber", "GD 105", "БЕРЛИН", "13:30", 1),
 ("fra", "GD 219", "ФРАНКФУРТ", "13:45", 2),
 ("zue", "GD 528", "ЦЮРИХ", "14:10", 6),
 ("ham", "GD 631", "ГАМБУРГ", "14:35", 3),
 ("ist", "GD 742", "СТАМБУЛ", "14:55", 2),
 ("pek", "GD 857", "ПЕКИН", "15:15", 6),
]

FALSCH_DE = {  # deutsche Übersetzung der falschen Antworten in den Durchsagen
  "На два часо́в.": "Zwei Stunden.",
  "В два часа́.": "Um zwei Uhr.",
  "На три часа́.": "Drei Stunden.",
  "Рейс в Берли́не.": "Der Flug in Berlin.",
  "Рейс из Берли́на.": "Der Flug aus Berlin.",
  "Из-за плоха́я пого́да.": "Wegen schlechten Wetters.",
  "По техни́ческим причи́нам.": "Aus technischen Gründen.",
  "Во Фра́нкфурте.": "In Frankfurt.",
  "Из Фра́нкфурта.": "Aus Frankfurt.",
  "К вы́ходу но́мер шесть.": "Zu Gate Nummer sechs.",
  "В вы́ход но́мер пять.": "In das Gate Nummer fünf.",
  "Регистра́ция на рейс в Ве́ну.": "Der Check-in für den Flug nach Wien.",
  "Поса́дка на рейс в Ве́не.": "Das Boarding für den Flug in Wien.",
  "Регистра́ция на рейс в Мю́нхен.": "Der Check-in für den Flug nach München.",
  "Поса́дка на рейс в Ве́ну.": "Das Boarding für den Flug nach Wien.",
  "У вы́ход но́мер три.": "An Gate Nummer drei.",
  "У вы́хода но́мер два.": "An Gate Nummer zwei.",
  "У вы́хода но́мер шесть.": "An Gate Nummer sechs.",
  "У вы́ходе но́мер четы́ре.": "An Gate Nummer vier.",
  "Вре́мя вы́лета.": "Die Abflugzeit.",
  "Но́мер ре́йса.": "Die Flugnummer.",
  "Он заде́рживается.": "Er hat Verspätung.",
  "Она́ отменена́.": "Sie ist annulliert.",
  "К вы́ходу но́мер оди́н.": "Zu Gate Nummer eins.",
  "К сто́йка авиакомпа́нии.": "Zum Schalter der Fluggesellschaft.",
  "На со́рок мину́ты.": "Vierzig Minuten.",
  "На четы́рнадцать мину́т.": "Vierzehn Minuten.",
  "На четы́ре мину́ты.": "Vier Minuten.",
  "На одну́ час.": "Eine Stunde.",
  "На полчаса́.": "Eine halbe Stunde.",
  "Из-за плохо́й пого́ды.": "Wegen schlechten Wetters.",
  "По техни́ческие причи́ны.": "Aus technischen Gründen.",
  "Пассажи́р Ивано́в.": "Der Fluggast Iwanow.",
  "Пассажи́рку Ивано́ву.": "Die Fluggästin Iwanowa.",
  "О пого́де.": "Um das Wetter.",
  "О бага́ж.": "Um das Gepäck.",
  "Есть.": "Essen.",
  "Спать.": "Schlafen.",
}

def frage(text, de, richtig, richtig_de, *falsch):
    return {"text": text, "de": de, "richtig": {"text": richtig, "de": richtig_de},
            "falsch": [{"text": t, "de": FALSCH_DE[t], "hinweis": h} for t, h in falsch]}

# Durchsage: id, Flug, Russisch, Deutsch, neuer Stand auf der Tafel, Fragen (eine je Runde, zufällig)
# status: {"text": …, "zeit": neue Zeit, "gate": neues Gate} – alles optional
DURCHSAGEN = [
 dict(id="ber_spaet", flug="ber",
  ru="Уважа́емые пассажи́ры! Рейс GD 105 в Берли́н заде́рживается на два часа́.",
  de="Sehr geehrte Fluggäste! Der Flug GD 105 nach Berlin hat zwei Stunden Verspätung.",
  status={"text": "ЗАДЕРЖАН", "zeit": "15:30"},
  fragen=[
   frage("На ско́лько заде́рживается рейс в Берли́н?", "Wie viel Verspätung hat der Flug nach Berlin?",
         "На два часа́.", "Zwei Stunden.",
         ("На два часо́в.", "Nach 2, 3, 4 steht der Genitiv Singular: два часа́. часо́в kommt erst ab 5."),
         ("В два часа́.", "в два часа́ heißt „um zwei Uhr“ (Uhrzeit). Eine Verspätung um eine Zeitspanne steht mit на + Akkusativ: на два часа́."),
         ("На три часа́.", "три = drei. Angesagt war: два часа́ – zwei Stunden.")),
   frage("Како́й рейс заде́рживается?", "Welcher Flug hat Verspätung?",
         "Рейс в Берли́н.", "Der Flug nach Berlin.",
         ("Рейс в Берли́не.", "в Берли́не heißt „in Berlin“ (wo?). Der Flug geht wohin: в Берли́н (Akkusativ)."),
         ("Рейс из Берли́на.", "из Берли́на = aus Berlin. Dieser Flug geht nach Berlin: в Берли́н.")),
  ]),
 dict(id="fra_pogoda", flug="fra",
  ru="Внима́ние! Рейс GD 219 во Фра́нкфурт заде́рживается из-за плохо́й пого́ды.",
  de="Achtung! Der Flug GD 219 nach Frankfurt verspätet sich wegen schlechten Wetters.",
  status={"text": "ЗАДЕРЖАН"},
  fragen=[
   frage("Почему́ заде́рживается рейс во Фра́нкфурт?", "Warum verspätet sich der Flug nach Frankfurt?",
         "Из-за плохо́й пого́ды.", "Wegen schlechten Wetters.",
         ("Из-за плоха́я пого́да.", "Nach из-за steht der Genitiv: плоха́я пого́да → из-за плохо́й пого́ды."),
         ("По техни́ческим причи́нам.", "Das hieße „aus technischen Gründen“. Angesagt war: из-за плохо́й пого́ды – wegen schlechten Wetters.")),
   frage("Куда́ лети́т рейс GD 219?", "Wohin fliegt der Flug GD 219?",
         "Во Фра́нкфурт.", "Nach Frankfurt.",
         ("Во Фра́нкфурте.", "во Фра́нкфурте heißt „in Frankfurt“ (wo?). Gefragt ist wohin: во Фра́нкфурт (Akkusativ)."),
         ("Из Фра́нкфурта.", "из Фра́нкфурта = aus Frankfurt. Der Flug geht dorthin: во Фра́нкфурт.")),
  ]),
 dict(id="wie_posadka", flug="wie",
  ru="Уважа́емые пассажи́ры! Объявля́ется поса́дка на рейс GD 307 в Ве́ну. Пройди́те, пожа́луйста, к вы́ходу но́мер пять.",
  de="Sehr geehrte Fluggäste! Das Boarding für den Flug GD 307 nach Wien beginnt. Bitte gehen Sie zu Gate Nummer fünf.",
  status={"text": "ПОСАДКА"},
  fragen=[
   frage("К како́му вы́ходу на́до идти́?", "Zu welchem Gate muss man gehen?",
         "К вы́ходу но́мер пять.", "Zu Gate Nummer fünf.",
         ("К вы́ходу но́мер шесть.", "шесть = sechs. Angesagt war: пять – fünf."),
         ("В вы́ход но́мер пять.", "„Zum“ Gate gehen heißt к + Dativ: к вы́ходу. в + Akkusativ wäre „hinein“ (в зал, в самолёт).")),
   frage("Что начина́ется?", "Was beginnt?",
         "Поса́дка на рейс в Ве́ну.", "Das Boarding für den Flug nach Wien.",
         ("Регистра́ция на рейс в Ве́ну.", "регистра́ция ist der Check-in. Angesagt war поса́дка – das Boarding (Einsteigen)."),
         ("Поса́дка на рейс в Ве́не.", "в Ве́не heißt „in Wien“ (wo?). Der Flug geht wohin: в Ве́ну (Akkusativ).")),
  ]),
 dict(id="mue_konec", flug="mue",
  ru="Внима́ние! Зака́нчивается поса́дка на рейс GD 413 в Мю́нхен. Вы́ход но́мер три.",
  de="Achtung! Das Boarding für den Flug GD 413 nach München endet gleich. Gate Nummer drei.",
  status={"text": "ПОСАДКА ЗАКАНЧИВАЕТСЯ"},
  fragen=[
   frage("Что зака́нчивается?", "Was endet gleich?",
         "Поса́дка на рейс в Мю́нхен.", "Das Boarding für den Flug nach München.",
         ("Регистра́ция на рейс в Мю́нхен.", "регистра́ция ist der Check-in – angesagt war поса́дка, das Boarding."),
         ("Поса́дка на рейс в Ве́ну.", "Wien kam in einer anderen Durchsage vor. Diesmal ging es um München: в Мю́нхен.")),
   frage("У како́го вы́хода идёт поса́дка?", "An welchem Gate läuft das Boarding?",
         "У вы́хода но́мер три.", "An Gate Nummer drei.",
         ("У вы́ход но́мер три.", "Nach у steht der Genitiv: у вы́хода."),
         ("У вы́хода но́мер два.", "два = zwei. Angesagt war: три – drei.")),
  ]),
 dict(id="zue_vykhod", flug="zue",
  ru="Внима́ние! Измене́ние вы́хода на поса́дку. Поса́дка на рейс GD 528 в Цю́рих бу́дет у вы́хода но́мер четы́ре.",
  de="Achtung! Gate-Änderung. Das Boarding für den Flug GD 528 nach Zürich findet an Gate Nummer vier statt.",
  status={"text": "ВЫХОД ИЗМЕНЁН", "gate": 4},
  fragen=[
   frage("Где бу́дет поса́дка на рейс в Цю́рих?", "Wo findet das Boarding für den Flug nach Zürich statt?",
         "У вы́хода но́мер четы́ре.", "An Gate Nummer vier.",
         ("У вы́хода но́мер шесть.", "Auf der Tafel stand bisher Gate 6 – das ist das alte Gate. Neu ist четы́ре – vier."),
         ("У вы́ходе но́мер четы́ре.", "у verlangt den Genitiv: у вы́хода – der Präpositiv (вы́ходе) passt nur nach в und на.")),
   frage("Что измени́лось?", "Was hat sich geändert?",
         "Вы́ход на поса́дку.", "Das Gate.",
         ("Вре́мя вы́лета.", "вре́мя вы́лета = die Abflugzeit. Geändert hat sich вы́ход на поса́дку – das Gate."),
         ("Но́мер ре́йса.", "Die Flugnummer bleibt GD 528. Geändert hat sich вы́ход на поса́дку – das Gate.")),
  ]),
 dict(id="ham_otmena", flug="ham",
  ru="Уважа́емые пассажи́ры! Рейс GD 631 в Га́мбург отменён. Пассажи́ров про́сят подойти́ к сто́йке авиакомпа́нии.",
  de="Sehr geehrte Fluggäste! Der Flug GD 631 nach Hamburg ist annulliert. Die Fluggäste werden gebeten, zum Schalter der Fluggesellschaft zu kommen.",
  status={"text": "ОТМЕНЁН"},
  fragen=[
   frage("Что случи́лось с ре́йсом в Га́мбург?", "Was ist mit dem Flug nach Hamburg passiert?",
         "Он отменён.", "Er ist annulliert.",
         ("Он заде́рживается.", "заде́рживается = er hat Verspätung. Angesagt war отменён – annulliert, der Flug fällt aus."),
         ("Она́ отменена́.", "рейс ist männlich: он отменён.")),
   frage("Куда́ на́до подойти́ пассажи́рам?", "Wohin sollen die Fluggäste gehen?",
         "К сто́йке авиакомпа́нии.", "Zum Schalter der Fluggesellschaft.",
         ("К вы́ходу но́мер оди́н.", "Ein Gate wurde nicht genannt – die Fluggäste sollen zum Schalter: к сто́йке авиакомпа́нии."),
         ("К сто́йка авиакомпа́нии.", "к verlangt den Dativ: сто́йка → к сто́йке.")),
  ]),
 dict(id="ist_spaet", flug="ist",
  ru="Внима́ние! Рейс GD 742 в Стамбу́л заде́рживается на со́рок мину́т.",
  de="Achtung! Der Flug GD 742 nach Istanbul hat vierzig Minuten Verspätung.",
  status={"text": "ЗАДЕРЖАН", "zeit": "15:35"},
  fragen=[
   frage("На ско́лько заде́рживается рейс в Стамбу́л?", "Wie viel Verspätung hat der Flug nach Istanbul?",
         "На со́рок мину́т.", "Vierzig Minuten.",
         ("На со́рок мину́ты.", "Ab 5 (auch nach 40) steht der Genitiv Plural: со́рок мину́т."),
         ("На четы́рнадцать мину́т.", "четы́рнадцать = vierzehn. Angesagt war со́рок – vierzig."),
         ("На четы́ре мину́ты.", "четы́ре = vier. Angesagt war со́рок – vierzig.")),
  ]),
 dict(id="pek_tekh", flug="pek",
  ru="Уважа́емые пассажи́ры! Рейс GD 857 в Пеки́н заде́рживается на оди́н час по техни́ческим причи́нам.",
  de="Sehr geehrte Fluggäste! Der Flug GD 857 nach Peking hat aus technischen Gründen eine Stunde Verspätung.",
  status={"text": "ЗАДЕРЖАН", "zeit": "16:15"},
  fragen=[
   frage("На ско́лько заде́рживается рейс в Пеки́н?", "Wie viel Verspätung hat der Flug nach Peking?",
         "На оди́н час.", "Eine Stunde.",
         ("На одну́ час.", "час ist männlich: оди́н час."),
         ("На полчаса́.", "полчаса́ = eine halbe Stunde. Angesagt war: оди́н час.")),
   frage("Почему́ заде́рживается рейс в Пеки́н?", "Warum verspätet sich der Flug nach Peking?",
         "По техни́ческим причи́нам.", "Aus technischen Gründen.",
         ("Из-за плохо́й пого́ды.", "Das hieße „wegen schlechten Wetters“. Angesagt war: по техни́ческим причи́нам."),
         ("По техни́ческие причи́ны.", "по + Dativ Plural: по техни́ческим причи́нам.")),
  ]),
 dict(id="ivanov", flug="wie",
  ru="Внима́ние! Пассажи́р Ивано́в, рейс GD 307 в Ве́ну! Вас ждут у вы́хода но́мер пять.",
  de="Achtung! Fluggast Iwanow, Flug GD 307 nach Wien! Sie werden an Gate Nummer fünf erwartet.",
  fragen=[
   frage("Кого́ ждут у вы́хода но́мер пять?", "Wen erwartet man an Gate Nummer fünf?",
         "Пассажи́ра Ивано́ва.", "Den Fluggast Iwanow.",
         ("Пассажи́р Ивано́в.", "ждать verlangt den Akkusativ (Кого́?). Bei belebten männlichen Wörtern sieht er aus wie der Genitiv: пассажи́ра Ивано́ва."),
         ("Пассажи́рку Ивано́ву.", "Gerufen wurde ein Mann: пассажи́р Ивано́в → пассажи́ра Ивано́ва.")),
  ]),
 dict(id="bagazh", flug=None,
  ru="Уважа́емые пассажи́ры! Не оставля́йте, пожа́луйста, бага́ж без присмо́тра.",
  de="Sehr geehrte Fluggäste! Bitte lassen Sie Ihr Gepäck nicht unbeaufsichtigt.",
  fragen=[
   frage("О чём э́то объявле́ние?", "Worum geht es in dieser Durchsage?",
         "О багаже́.", "Um das Gepäck.",
         ("О пого́де.", "о пого́де = über das Wetter. Es ging um das Gepäck: о багаже́."),
         ("О бага́ж.", "Nach о steht der Präpositiv: бага́ж → о багаже́.")),
  ]),
 dict(id="kurenie", flug=None,
  ru="Внима́ние! Куре́ние в зда́нии аэропо́рта запрещено́.",
  de="Achtung! Rauchen ist im Flughafengebäude verboten.",
  fragen=[
   frage("Что здесь нельзя́ де́лать?", "Was darf man hier nicht tun?",
         "Кури́ть.", "Rauchen.",
         ("Есть.", "есть = essen. Verboten ist куре́ние – das Rauchen: кури́ть."),
         ("Спать.", "спать = schlafen. Verboten ist куре́ние – das Rauchen: кури́ть.")),
  ]),
]

inhalt = {
  "entdecken_hinweis": "Was gibt es am Flughafen? Tippe auf das Flugzeug, den Koffer, die Passkontrolle …",
  "woerter": [dict(id=i, ru=ru, de=de, genus=g, hotspot=hs, satz=satz, **({"hinweis": h} if h else {}))
              for i, ru, de, g, hs, satz, h in W],
  "umgebung": [dict(id=i, ru=ru, de=de, genus=g, satz=satz, **({"hinweis": h} if h else {}))
               for i, ru, de, g, satz, h in U],
  "durchsagen": {
    "titel": "ВЫЛЕТ", "titel_de": "Abflug",
    "stufe_titel": "Durchsagen am Gate",
    # so liest die Stimme die Flugnummer: „Гэ-Дэ сто пять“
    "stimme_ersatz": [["GD ", "Гэ-Дэ "]],
    "fluege": [dict(id=i, nr=nr, ziel=ziel, zeit=zeit, gate=gate, status="ПО РАСПИСАНИЮ") for i, nr, ziel, zeit, gate in FLUEGE],
    "ansagen": [{k: v for k, v in d.items() if v is not None} for d in DURCHSAGEN],
  },
  "reise": {
    "figuren": {
      "pogranichnik": {"name": "Пограни́чник", "stimme": "maennlich", "blase": {"x": 0.115, "y": 0.43}},
      "sotrudnitsa": {"name": "Сотру́дница", "stimme": "weiblich", "blase": {"x": 0.79, "y": 0.47, "seite": "links"}},
      "tamozhennik": {"name": "Тамо́женник", "stimme": "maennlich", "blase": {"x": 0.93, "y": 0.45, "seite": "links"}},
      "erzaehler": {"name": "", "stimme": "erzaehler", "blase": {"x": 0.36, "y": 0.62}},
    },
    "reisende": R,
    "szenen": szenen,
  },
}

# ------------------------------------------------------------------ Nacharbeit
NAMEN_DE = {"Петро́ва": "Petrowa", "Смирно́в": "Smirnow", "Кузнецо́ва": "Kusnezowa", "Попо́в": "Popow",
            "Во́лкова": "Wolkowa", "Моро́зов": "Morosow", "А́нна": "Anna", "Дми́трий": "Dmitri", "Еле́на": "Jelena",
            "Серге́й": "Sergei", "О́льга": "Olga", "Алексе́й": "Alexei", "Серге́евна": "Sergejewna",
            "Алекса́ндрович": "Alexandrowitsch", "Ива́новна": "Iwanowna", "Никола́евич": "Nikolajewitsch",
            "Дми́триевна": "Dmitrijewna", "Петро́вич": "Petrowitsch",
            "Петро́в": "Petrow", "Смирно́ва": "Smirnowa", "Кузнецо́в": "Kusnezow", "Попо́ва": "Popowa", "Во́лков": "Wolkow",
            "Моро́зова": "Morosowa", "Алекса́ндровна": "Alexandrowna", "Ива́нович": "Iwanowitsch", "Никола́евна": "Nikolajewna",
            "Дми́триевич": "Dmitrijewitsch", "Петро́вна": "Petrowna", "Серге́евич": "Sergejewitsch", "Алекса́ндр": "Alexander",
            "Ива́н": "Iwan", "Никола́й": "Nikolaj", "Пётр": "Pjotr"}
ERSATZ = [("В Фра́нкфурте", "Во Фра́нкфурте"), ("в Фра́нкфурте", "во Фра́нкфурте"),
          ("Das ist Bücher", "Das sind Bücher"), ("Das ist Pralinen", "Das sind Pralinen")]
def nacharbeit(o, schluessel=None):
    if isinstance(o, dict):
        return {k: nacharbeit(v, k) for k, v in o.items()}
    if isinstance(o, list):
        return [nacharbeit(v, schluessel) for v in o]
    if isinstance(o, str):
        for a, n in ERSATZ:
            o = o.replace(a, n)
        if schluessel == "de":
            for ru, de in sorted(NAMEN_DE.items(), key=lambda x: -len(x[0])):
                o = o.replace(ru, de)
    return o
inhalt = nacharbeit(inhalt)
json.dump(modul, open(os.path.join(B, "modul.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
json.dump(inhalt, open(os.path.join(B, "inhalt.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(R), "Reisende,", len(W), "Wörter")
