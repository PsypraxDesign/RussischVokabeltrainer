"""Erzeugt module/shkola/modul.json und inhalt.json (Schule).

Ranzen packen (Zahl + Akkusativ), Stundenplan (Wochentage, Ordnungszahlen, уро́ка/уро́ков),
Unterricht (Name, Alter, Klasse, Lieblingsfach), Mathe (Zahlen, Textaufgaben mit Kasus) und
Literatur (Inhaltsangaben großer Romane: Достое́вский, Толсто́й, Турге́нев, Ле́рмонтов, Булга́ков) entstehen hier.
Alle Schülerinnen und Schüler sind erfunden. Aufruf aus dem Gorod-Ordner:
    python werkzeuge/shkola_inhalt.py
"""
import json, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "module", "shkola")
os.makedirs(os.path.join(B, "grafik"), exist_ok=True)

modul = {
  "titel": {"ru": "шко́ла", "de": "Schule"},
  "praeposition": "в",
  "satz_hin": "Я иду́ в шко́лу.",
  "satz_hin_de": "Ich gehe in die Schule.",
  "stufen": ["entdecken", "hoeren", "urok", "einkaufen", "stundenplan", "unterricht", "rechnen", "literatur"],
  "stufen_titel": {"einkaufen": "Ranzen packen"},
  "grafik": {"aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg", "raum3d": "raum3d.js",
             "raum3d_laden": {"zeichen": "🔔", "text": "Es klingelt gleich zur ersten Stunde …"}},
  "farbe": "#c8862f",
  "breite": 260
}

W = [  # id, ru, de, genus, Satz, Hinweis
 ("doska", "доска́", "die Tafel", "f", "Доска́ виси́т на стене́.", "у доски́ – an der Tafel"),
 ("mel", "мел", "die Kreide", "m", "Мел лежи́т у доски́.", "nur Singular: мел"),
 ("uchitelnitsa", "учи́тельница", "die Lehrerin", "f", "Учи́тельница стои́т у доски́.", "männlich: учи́тель. Man spricht sie mit Vor- und Vatersnamen an: Мари́я Ива́новна"),
 ("uchenik", "учени́к", "der Schüler", "m", "Учени́к сиди́т за па́ртой.", "Plural: ученики́"),
 ("uchenitsa", "учени́ца", "die Schülerin", "f", "Учени́ца пи́шет в тетра́ди.", None),
 ("parta", "па́рта", "die Schulbank", "f", "За па́ртой сидя́т ученики́.", "за па́ртой – an der Schulbank"),
 ("okno", "окно́", "das Fenster", "n", "За окно́м о́сень.", None),
 ("zvonok", "звоно́к", "die Schulklingel", "m", "Звоно́к звени́т в конце́ уро́ка.", "звоно́к heißt auch „der Anruf“"),
 ("karta", "ка́рта", "die Landkarte", "f", "На ка́рте – вся Росси́я.", "auch: die Karte (Bankkarte, Kundenkarte)"),
 ("globus", "гло́бус", "der Globus", "m", "Гло́бус стои́т на столе́.", None),
 ("zhurnal", "журна́л", "das Klassenbuch", "m", "Учи́тельница пи́шет в журна́ле.", "Hier stehen die Noten: пятёрка (5) ist die beste, дво́йка (2) eine schlechte"),
 ("tetradi", "тетра́ди", "die Hefte", "pl", "Тетра́ди лежа́т на па́рте.", "Singular: тетра́дь – weiblich!"),
 ("ruchki", "ру́чки", "die Kulis", "pl", "Ру́чки стоя́т в стака́не.", "Singular: ру́чка"),
 ("karandashi", "карандаши́", "die Bleistifte", "pl", "Карандаши́ стоя́т в стака́не.", "Singular: каранда́ш"),
 ("uchebniki", "уче́бники", "die Schulbücher", "pl", "Уче́бники лежа́т на па́рте.", "Singular: уче́бник"),
 ("lineyka", "лине́йка", "das Lineal", "f", "Лине́йка лежи́т на па́рте.", None),
 ("lastik", "ла́стик", "der Radiergummi", "m", "Ла́стик лежи́т на па́рте.", None),
 ("ryukzak", "рюкза́к", "der Schulranzen", "m", "Рюкза́к стои́т на полу́.", "auch: портфе́ль – die Schultasche"),
]

# ------------------------------------------------------------------ Ranzen packen (Akkusativ)
SACHEN = {  # Akkusativ-Formen (1 / 2–4 / 5+), Genus, deutsch Sg/Pl, Bild
 "tetradi": (("тетра́дь", "тетра́ди", "тетра́дей"), "f", "Heft", "Hefte", "📓"),
 "ruchki": (("ру́чку", "ру́чки", "ру́чек"), "f", "Kuli", "Kulis", "🖊️"),
 "karandashi": (("каранда́ш", "карандаша́", "карандаше́й"), "m", "Bleistift", "Bleistifte", "✏️"),
 "uchebniki": (("уче́бник", "уче́бника", "уче́бников"), "m", "Schulbuch", "Schulbücher", "📘"),
 "lineyka": (("лине́йку", "лине́йки", "лине́ек"), "f", "Lineal", "Lineale", "📏"),
 "lastik": (("ла́стик", "ла́стика", "ла́стиков"), "m", "Radiergummi", "Radiergummis", "🧽"),
}
ZAHL_AKK = {1: {"m": "оди́н", "f": "одну́"}, 2: {"m": "два", "f": "две"}, 3: "три", 4: "четы́ре", 5: "пять", 6: "шесть"}

def sache(ware, n):
    formen, genus, sg, pl, bild = SACHEN[ware]
    zahl = ZAHL_AKK[n][genus] if isinstance(ZAHL_AKK[n], dict) else ZAHL_AKK[n]
    form = formen[0] if n == 1 else formen[1] if n <= 4 else formen[2]
    return {"ware": ware, "menge": n, "text": f"{zahl} {form}", "de": f"{n} {sg if n == 1 else pl}", "bild": bild}

def gross(t): return t[0].upper() + t[1:]

# ------------------------------------------------------------------ Stundenplan
FACH = {  # Tafel (kurz, ohne Betonung), Antwort, deutsch
 "mat": ("Математика", "матема́тика", "Mathe"), "rus": ("Русский", "ру́сский язы́к", "Russisch"),
 "cht": ("Чтение", "чте́ние", "Lesen"), "muz": ("Музыка", "му́зыка", "Musik"),
 "ang": ("Английский", "англи́йский язы́к", "Englisch"), "okr": ("Окр. мир", "окружа́ющий мир", "Sachkunde"),
 "ris": ("Рисование", "рисова́ние", "Kunst"), "fiz": ("Физкультура", "физкульту́ра", "Sport"),
}
TAGE = [  # id, Tafel, в + Akkusativ, deutsch, typische Fehlform (Text, Hinweis)
 ("pn", "Понедельник", "в понеде́льник", "Montag", ("В понеде́льнике.", "Wann? в + Akkusativ: в понеде́льник.")),
 ("vt", "Вторник", "во вто́рник", "Dienstag", ("В вто́рник.", "Vor вт- wird в zu во: во вто́рник.")),
 ("sr", "Среда", "в сре́ду", "Mittwoch", ("В среда́.", "в + Akkusativ: среда́ → в сре́ду (die Betonung wandert).")),
 ("cht", "Четверг", "в четве́рг", "Donnerstag", ("В четверге́.", "Wann? в + Akkusativ: в четве́рг.")),
 ("pt", "Пятница", "в пя́тницу", "Freitag", ("В пя́тница.", "в + Akkusativ: пя́тница → в пя́тницу.")),
]
PLAN = {"pn": ["mat", "rus", "cht", "muz"], "vt": ["rus", "mat", "ang", "okr", "cht"], "sr": ["mat", "ris", "cht"],
        "cht": ["ang", "rus", "fiz", "mat"], "pt": ["mat", "cht", "rus", "okr", "ang"]}
ORD_M = ["пе́рвый", "второ́й", "тре́тий", "четвёртый", "пя́тый"]
ORD_F = ["пе́рвая", "втора́я", "тре́тья", "четвёртая", "пя́тая"]
ANZAHL = {3: ("Три уро́ка.", "Три уро́ков.", "Nach 2, 3, 4 steht der Genitiv Singular: три уро́ка."),
          4: ("Четы́ре уро́ка.", "Четы́ре уро́ков.", "Nach 2, 3, 4 steht der Genitiv Singular: четы́ре уро́ка."),
          5: ("Пять уро́ков.", "Пять уро́ка.", "Ab 5 steht der Genitiv Plural: пять уро́ков.")}
TAG = {t[0]: t for t in TAGE}

def plan_fragen():
    fragen = []
    def ohne_doppelte(richtig, falsch):
        gesehen, aus = {richtig}, []
        for f in falsch:
            if f["text"] not in gesehen:
                gesehen.add(f["text"]); aus.append(f)
        return aus
    # A: Welches Fach in der n-ten Stunde?
    for tid, pos in [("pn", 0), ("vt", 2), ("sr", 1), ("cht", 3), ("pt", 4)]:
        _, tafel, akk, de, _ = TAG[tid]
        fach = PLAN[tid][pos]
        richtig = f"{gross(FACH[fach][1])}."
        falsch = []
        for p2 in (pos - 1, pos + 1):
            if 0 <= p2 < len(PLAN[tid]) and PLAN[tid][p2] != fach:
                falsch.append({"text": f"{gross(FACH[PLAN[tid][p2]][1])}.", "de": FACH[PLAN[tid][p2]][2] + ".", "hinweis": f"Das ist die {p2 + 1}. Stunde am {de}. Gefragt ist die {pos + 1}."})
        for t2 in TAGE:
            if t2[0] != tid and pos < len(PLAN[t2[0]]) and PLAN[t2[0]][pos] != fach:
                falsch.append({"text": f"{gross(FACH[PLAN[t2[0]][pos]][1])}.", "de": FACH[PLAN[t2[0]][pos]][2] + ".", "hinweis": f"Das ist die {pos + 1}. Stunde am {t2[3]}. Schau in die Zeile {tafel}."})
        fragen.append({"zeile": tid, "text": f"Како́й {ORD_M[pos]} уро́к {akk}?", "de": f"Was ist die {pos + 1}. Stunde am {de}?",
                       "richtig": {"text": richtig, "de": FACH[fach][2] + "."}, "falsch": ohne_doppelte(richtig, falsch)[:2]})
    # B: Wann haben wir …? (nur Fächer, die an genau einem Tag stehen)
    for fach, tid in [("muz", "pn"), ("ris", "sr"), ("fiz", "cht")]:
        _, tafel, akk, de, (fehl, fehl_hinweis) = TAG[tid]
        anderer = TAG["vt"] if tid != "vt" else TAG["pt"]
        fragen.append({"zeile": tid, "text": f"Когда́ у нас {FACH[fach][1]}?", "de": f"Wann haben wir {FACH[fach][2]}?",
          "richtig": {"text": f"{gross(akk)}.", "de": f"Am {de}."},
          "falsch": [{"text": fehl, "de": f"Am {de}.", "hinweis": fehl_hinweis},
                     {"text": f"{gross(anderer[2])}.", "de": f"Am {anderer[3]}.", "hinweis": f"{FACH[fach][2]} steht am {de} im Plan, nicht am {anderer[3]}."}]})
    # C: Wie viele Stunden?
    for tid, _, akk, de, _ in TAGE:
        n = len(PLAN[tid])
        richtig, fehlform, hinweis = ANZAHL[n]
        andere = 4 if n != 4 else 5
        fragen.append({"zeile": tid, "text": f"Ско́лько уро́ков {akk}?", "de": f"Wie viele Stunden sind am {de}?",
          "richtig": {"text": richtig, "de": f"{n} Stunden."},
          "falsch": [{"text": fehlform, "de": f"{n} Stunden.", "hinweis": hinweis},
                     {"text": ANZAHL[andere][0], "de": f"{andere} Stunden.", "hinweis": f"Zähl nach: am {de} sind es {n} Stunden."}]})
    # D: Die wievielte Stunde?
    for fach, tid in [("muz", "pn"), ("ris", "sr"), ("fiz", "cht")]:
        _, tafel, akk, de, _ = TAG[tid]
        pos = PLAN[tid].index(fach)
        nachbar = pos - 1 if pos > 0 else pos + 1
        fragen.append({"zeile": tid, "text": f"Како́й по счёту уро́к {akk} – {FACH[fach][1]}?", "de": f"Die wievielte Stunde ist am {de} {FACH[fach][2]}?",
          "richtig": {"text": f"{gross(ORD_M[pos])}.", "de": f"Die {pos + 1}. Stunde."},
          "falsch": [{"text": f"{gross(ORD_F[pos])}.", "de": f"Die {pos + 1}. Stunde.", "hinweis": f"уро́к ist männlich: {ORD_M[pos]}."},
                     {"text": f"{gross(ORD_M[nachbar])}.", "de": f"Die {nachbar + 1}. Stunde.", "hinweis": f"{ORD_M[nachbar]} = die {nachbar + 1}. Stunde. Zähl in der Zeile {tafel}."}]})
    # E: An welchem Tag nur drei Stunden?
    fragen.append({"zeile": "sr", "text": "В како́й день у нас то́лько три уро́ка?", "de": "An welchem Tag haben wir nur drei Stunden?",
      "richtig": {"text": "В сре́ду.", "de": "Am Mittwoch."},
      "falsch": [{"text": "В среда́.", "de": "Am Mittwoch.", "hinweis": "в + Akkusativ: среда́ → в сре́ду."},
                 {"text": "В понеде́льник.", "de": "Am Montag.", "hinweis": "Am Montag sind es vier Stunden."}]})
    return fragen

stundenplan = {
  "titel": "Расписа́ние уро́ков", "titel_de": "Stundenplan", "stufe_titel": "Stundenplan", "stil": "kreide",
  "spalten": ["День", "1", "2", "3", "4", "5"],
  "raster": "minmax(0, 1.15fr) repeat(5, minmax(0, 1fr))",
  "zeilen": [{"id": tid, "zellen": [tafel] + [FACH[f][0] for f in PLAN[tid]] + [""] * (5 - len(PLAN[tid]))}
             for tid, tafel, *_ in TAGE],
  "fragen": plan_fragen(),
}

# ------------------------------------------------------------------ Unterricht
JAHRE = {7: "семь", 8: "во́семь", 9: "де́вять", 10: "де́сять", 11: "оди́ннадцать"}
KLEIN = {1: ("оди́н год", "оди́н го́да", "Nach 1 steht год: оди́н год."),
         2: ("два го́да", "два лет", "Nach 2, 3, 4 steht го́да: два го́да."),
         3: ("три го́да", "три лет", "Nach 2, 3, 4 steht го́да: три го́да."),
         4: ("четы́ре го́да", "четы́ре лет", "Nach 2, 3, 4 steht го́да: четы́ре го́да.")}
KLASSE = {1: ("пе́рвом", "пе́рвый"), 2: ("второ́м", "второ́й"), 3: ("тре́тьем", "тре́тий"), 4: ("четвёртом", "четвёртый"), 5: ("пя́том", "пя́тый")}
LIEBLING = {"mat": ("матема́тика", "Mathe"), "ris": ("рисова́ние", "Kunst"), "fiz": ("физкульту́ра", "Sport"),
            "muz": ("му́зыка", "Musik"), "ist": ("исто́рия", "Geschichte"), "rus": ("ру́сский язы́к", "Russisch")}

def vo(klasse): return "Во" if klasse == 2 else "В"   # во второ́м: vor вт- wird в zu во

def akkusativ_name(name):
    # Ми́ша → Ми́шу, Ка́тя → Ка́тю (Betonungszeichen stehen nie am Wortende)
    return name[:-1] + ("ю" if name.endswith("я") else "у")

def schueler(id, g, name, name_de, alter, geschw, klasse, fach, sachen):
    gesch, gesch_alter = geschw          # ("bruder"|"schwester", 1–4)
    pron, pron_falsch = ("ему́", "ей") if gesch == "bruder" else ("ей", "ему́")
    wer_ru = "брат" if gesch == "bruder" else "сестра́"
    alter_ru, alter_falsch, alter_hinweis = KLEIN[gesch_alter]
    gesch_jahre = "1 Jahr alt" if gesch_alter == 1 else f"{gesch_alter} Jahre alt"
    andere_kl = klasse + 1 if klasse < 5 else klasse - 1
    anderes_fach = "mat" if fach != "mat" else "muz"
    liste = [sache(w, n) for w, n in sachen]
    felder = {
      "imya": {"richtig": {"text": f"Меня́ зову́т {name}.", "de": f"Ich heiße {name_de}."},
        "falsch": [{"text": f"Мне зову́т {name}.", "de": f"Ich heiße {name_de}.", "hinweis": "Wörtlich „mich nennt man“: меня́ зову́т (Akkusativ), nicht мне."},
                   {"text": f"Меня́ зову́т {akkusativ_name(name)}.", "de": f"Ich heiße {name_de}.", "hinweis": f"Der Name selbst steht im Nominativ: {name}."}]},
      "alter": {"richtig": {"text": f"Мне {JAHRE[alter]} лет.", "de": f"Ich bin {alter} Jahre alt."},
        "falsch": [{"text": f"Мне {JAHRE[alter]} го́да.", "de": f"Ich bin {alter} Jahre alt.", "hinweis": f"Ab 5 heißt es лет: {JAHRE[alter]} лет."},
                   {"text": f"Я {JAHRE[alter]} лет.", "de": f"Ich bin {alter} Jahre alt.", "hinweis": "Das Alter steht mit dem Dativ: мне … лет (wörtlich „mir sind … Jahre“)."}]},
      "geschwister": {"richtig": {"text": f"Да, есть {wer_ru}. {gross(pron)} {alter_ru}.",
                                  "de": f"Ja, ich habe {'einen Bruder' if gesch == 'bruder' else 'eine Schwester'}. {'Er' if gesch == 'bruder' else 'Sie'} ist {gesch_jahre}."},
        "falsch": [{"text": f"Да, есть {wer_ru}. {gross(pron_falsch)} {alter_ru}.",
                    "de": f"Ja, ich habe {'einen Bruder' if gesch == 'bruder' else 'eine Schwester'}. {'Sie' if gesch == 'bruder' else 'Er'} ist {gesch_jahre}.",
                    "hinweis": (f"Für den Bruder: ему́ (Dativ von он). ей ist weiblich." if gesch == "bruder"
                                else f"Für die Schwester: ей (Dativ von она́). ему́ ist männlich.")},
                   {"text": f"Да, есть {wer_ru}. {gross(pron)} {alter_falsch}.",
                    "de": f"Ja, ich habe {'einen Bruder' if gesch == 'bruder' else 'eine Schwester'}. {'Er' if gesch == 'bruder' else 'Sie'} ist {gesch_jahre}.", "hinweis": alter_hinweis}]},
      "klasse": {"richtig": {"text": f"{vo(klasse)} {KLASSE[klasse][0]} кла́ссе.", "de": f"In der {klasse}. Klasse."},
        "falsch": [{"text": f"{vo(klasse)} {KLASSE[klasse][1]} класс.", "de": f"In der {klasse}. Klasse.", "hinweis": f"Wo? в + Präpositiv: {vo(klasse).lower()} {KLASSE[klasse][0]} кла́ссе."},
                   {"text": f"{vo(andere_kl)} {KLASSE[andere_kl][0]} кла́ссе.", "de": f"In der {andere_kl}. Klasse.", "hinweis": f"{KLASSE[andere_kl][1]} = Klasse {andere_kl}. Laut Zettel gehst du in die {klasse}."}]},
      "fach": {"richtig": {"text": f"Мой люби́мый предме́т – {LIEBLING[fach][0]}.", "de": f"Mein Lieblingsfach ist {LIEBLING[fach][1]}."},
        "falsch": [{"text": f"Моя́ люби́мая предме́т – {LIEBLING[fach][0]}.", "de": f"Mein Lieblingsfach ist {LIEBLING[fach][1]}.", "hinweis": "предме́т ist männlich: мой люби́мый предме́т."},
                   {"text": f"Мой люби́мый предме́т – {LIEBLING[anderes_fach][0]}.", "de": f"Mein Lieblingsfach ist {LIEBLING[anderes_fach][1]}.",
                    "hinweis": f"{LIEBLING[anderes_fach][0]} heißt {LIEBLING[anderes_fach][1]}. Laut Zettel: {LIEBLING[fach][1]}."}]},
    }
    return {
      "id": id, "geschlecht": g,
      "liste": liste,
      "liste_satz": "Положи́, пожа́луйста, в рюкза́к: " + ", ".join(p["text"] for p in liste) + ".",
      "p": {"neu": "но́вый учени́к" if g == "m" else "но́вая учени́ца",
            "neu_de": "einen neuen Schüler" if g == "m" else "eine neue Schülerin"},
      "zettel": {"unterricht": [f"Du heißt {name}", f"Du bist {alter} Jahre alt",
                                f"{'Dein Bruder' if gesch == 'bruder' else 'Deine Schwester'} ist {gesch_jahre}",
                                f"Du gehst in die {klasse}. Klasse", f"Lieblingsfach: {LIEBLING[fach][1]}"]},
      "felder": felder,
    }

R = [
 schueler("misha", "m", "Ми́ша", "Mischa", 9, ("schwester", 3), 3, "mat", [("tetradi", 2), ("ruchki", 1), ("karandashi", 5), ("uchebniki", 1)]),
 schueler("masha", "f", "Ма́ша", "Mascha", 8, ("bruder", 1), 2, "ris", [("tetradi", 1), ("ruchki", 3), ("lineyka", 1), ("uchebniki", 2)]),
 schueler("sasha", "m", "Са́ша", "Sascha", 10, ("schwester", 4), 4, "fiz", [("tetradi", 3), ("lastik", 1), ("ruchki", 2), ("karandashi", 6)]),
 schueler("katya", "f", "Ка́тя", "Katja", 7, ("bruder", 2), 1, "muz", [("ruchki", 1), ("karandashi", 4), ("tetradi", 1), ("lastik", 1)]),
 schueler("dima", "m", "Ди́ма", "Dima", 11, ("schwester", 1), 5, "ist", [("tetradi", 5), ("uchebniki", 2), ("lineyka", 1), ("ruchki", 2)]),
 schueler("anya", "f", "А́ня", "Anja", 9, ("bruder", 3), 3, "rus", [("tetradi", 4), ("lastik", 1), ("uchebniki", 3), ("karandashi", 1)]),
]

szenen = {
 "unterricht": {
  "titel": "Im Unterricht", "zettel_titel": "Das bist du",
  "geschafft": "Der erste Schultag ist geschafft!",
  "start": "gruss",
  "knoten": {
   "gruss": {"sprecher": "uchitelnitsa", "text": "До́брое у́тро, де́ти! Сади́тесь.", "de": "Guten Morgen, Kinder! Setzt euch.",
     "optionen": [
       {"text": "До́брое у́тро, Мари́я Ива́новна!", "de": "Guten Morgen, Maria Iwanowna!", "weiter": "imya"},
       {"text": "Приве́т, Мари́я!", "de": "Hallo, Maria!", "hinweis": "Lehrerinnen spricht man mit Vor- und Vatersnamen an und siezt sie: До́брое у́тро, Мари́я Ива́новна!"},
       {"text": "Споко́йной но́чи!", "de": "Gute Nacht!", "hinweis": "Das sagt man vor dem Schlafen. Am Morgen: До́брое у́тро!"}]},
   "imya": {"sprecher": "uchitelnitsa", "text": "У нас {neu}. Как тебя́ зову́т?", "de": "Wir haben {neu_de}. Wie heißt du?", "feld": "imya", "weiter": "alter"},
   "alter": {"sprecher": "uchitelnitsa", "text": "Ско́лько тебе́ лет?", "de": "Wie alt bist du?", "feld": "alter", "weiter": "geschwister"},
   "geschwister": {"sprecher": "uchitelnitsa", "text": "У тебя́ есть брат и́ли сестра́?", "de": "Hast du einen Bruder oder eine Schwester?", "feld": "geschwister", "weiter": "klasse"},
   "klasse": {"sprecher": "uchitelnitsa", "text": "Ты в како́м кла́ссе?", "de": "In welcher Klasse bist du?", "feld": "klasse", "weiter": "fach"},
   "fach": {"sprecher": "uchitelnitsa", "text": "Како́й твой люби́мый предме́т?", "de": "Was ist dein Lieblingsfach?", "feld": "fach", "weiter": "seite"},
   "seite": {"sprecher": "uchitelnitsa", "text": "Хорошо́. Откро́йте уче́бники на страни́це два́дцать пять.", "de": "Gut. Schlagt die Bücher auf Seite 25 auf.",
     "optionen": [
       {"text": "Извини́те, на како́й страни́це?", "de": "Entschuldigung, auf welcher Seite?", "weiter": "seite2"},
       {"text": "Что?!", "de": "Was?!", "hinweis": "Das klingt unhöflich. Höflich nachfragen: Извини́те, на како́й страни́це?"},
       {"text": "Извини́те, на како́м страни́це?", "de": "Entschuldigung, auf welcher Seite?", "hinweis": "страни́ца ist weiblich: на како́й страни́це."}]},
   "seite2": {"sprecher": "uchitelnitsa", "text": "На два́дцать пя́той. Ну, начина́ем!", "de": "Auf der fünfundzwanzigsten. Also, wir fangen an!", "weiter": "glocke"},
   "glocke": {"sprecher": "erzaehler", "text": "Прошло́ со́рок пять мину́т… Звени́т звоно́к!", "de": "45 Minuten sind vergangen … Es klingelt!",
     "aktion": "klingeln", "weiter": "ende"},
   "ende": {"sprecher": "uchitelnitsa", "text": "Уро́к око́нчен. До свида́ния, де́ти!", "de": "Die Stunde ist zu Ende. Auf Wiedersehen, Kinder!",
     "optionen": [
       {"text": "До свида́ния, Мари́я Ива́новна!", "de": "Auf Wiedersehen, Maria Iwanowna!", "ende": True},
       {"text": "Пока́, Мари́я!", "de": "Tschüss, Maria!", "hinweis": "Zur Lehrerin sagt man nicht пока́: До свида́ния, Мари́я Ива́новна!"}]},
  }},
}

# ------------------------------------------------------------------ Mathe
RECHNEN = {
  "stimme": "weiblich",
  "nomen": [  # Formen nach 1 / 2–4 / 5+ (Nominativ = Akkusativ, nur m/n – „одну́“ entfällt)
    {"id": "yabloko", "ru": ["я́блоко", "я́блока", "я́блок"], "g": "n", "de": ["Apfel", "Äpfel"], "bild": "🍎"},
    {"id": "karandash", "ru": ["каранда́ш", "карандаша́", "карандаше́й"], "g": "m", "de": ["Bleistift", "Bleistifte"], "bild": "✏️"},
    {"id": "myach", "ru": ["мяч", "мяча́", "мяче́й"], "g": "m", "de": ["Ball", "Bälle"], "bild": "⚽"},
    {"id": "grib", "ru": ["гриб", "гриба́", "грибо́в"], "g": "m", "de": ["Pilz", "Pilze"], "bild": "🍄"},
    {"id": "pirozhok", "ru": ["пирожо́к", "пирожка́", "пирожко́в"], "g": "m", "de": ["Piroschok", "Piroschki"], "bild": "🥟"},
  ],
  # [Text|schlüssel] = antippbare Grammatik-Stelle, Erklärung unter "grammatik".
  # Enthält die Stelle {a} oder {b}, hängt rechnen.js die passende Zahlregel an.
  # "person" füllt {p_de} {p_nom} {p_gen} {p_regel} in den Erklärungen – so geht es um Dima, nicht um „Oma“.
  "aufgaben": [
    {"op": "+", "nomen": ["yabloko", "karandash", "myach"], "a": [2, 9], "b": [1, 8],
     "person": {"de": "Mascha", "nom": "Ма́ша", "gen": "Ма́ши", "regel": "Aus -а wird -и: Nach ш steht nie ы (Rechtschreibregel)."},
     "text": "[У Ма́ши|u_gen] [{a}|menge_nom]. [Ма́ма дала́|dala] [ей|ej] [ещё|eshchyo] [{b}|menge_akk]. [Ско́лько {pl}|skolko] [у Ма́ши|u_gen] [тепе́рь|teper]?",
     "de": "Mascha hat {a_de}. Mama hat ihr noch {b_de} gegeben. Wie viele {pl_de} hat Mascha jetzt?"},
    {"op": "+", "nomen": ["grib"], "a": [3, 10], "b": [2, 9],
     "text": "[В корзи́не|v_prep] [{a}|menge_nom]. [Ми́ша нашёл|nashyol] [в лесу́|v_lesu] [ещё|eshchyo] [{b}|menge_akk]. [Ско́лько {pl}|skolko] в корзи́не?",
     "de": "Im Korb sind {a_de}. Mischa hat im Wald noch {b_de} gefunden. Wie viele {pl_de} sind im Korb?"},
    {"op": "−", "nomen": ["yabloko", "pirozhok"], "a": [6, 15], "b": [1, 5],
     "person": {"de": "Oma", "nom": "ба́бушка", "gen": "ба́бушки", "regel": "Aus -а wird -и: Nach к steht nie ы (Rechtschreibregel)."},
     "text": "[У ба́бушки|u_gen] [бы́ло|bylo] [{a}|menge_nom]. [Де́ти съе́ли|syeli] [{b}|menge_akk]. [Ско́лько {pl}|skolko] [оста́лось|ostalos]?",
     "de": "Oma hatte {a_de}. Die Kinder haben {b_de} gegessen. Wie viele {pl_de} sind übrig?"},
    {"op": "−", "nomen": ["karandash", "myach"], "a": [5, 12], "b": [1, 4],
     "person": {"de": "Dima", "nom": "Ди́ма", "gen": "Ди́мы", "regel": "Aus -а wird -ы – wie bei weiblichen Wörtern, obwohl Dima ein Junge ist: Es zählt die Endung."},
     "text": "[У Ди́мы|u_gen] [бы́ло|bylo] [{a}|menge_nom]. [Он отда́л|otdal] [дру́гу|drugu] [{b}|menge_akk]. [Ско́лько {pl}|skolko] [оста́лось|ostalos] [у Ди́мы|u_gen]?",
     "de": "Dima hatte {a_de}. Er hat einem Freund {b_de} gegeben. Wie viele {pl_de} hat Dima noch?"},
  ],
  # Erklärungen zu den Stellen; \n = neuer Absatz. {pl}/{pl_de}, {b}/{b_de} und {p_…} werden ersetzt,
  # {menge} in zahl_* durch die Mengenangabe (z. B. „пять я́блок“).
  "grammatik": {
    "u_gen": {"titel": "у + Genitiv = haben",
              "text": "Russisch sagt nicht „{p_de} hat …“, sondern „bei {p_de} (ist) …“: у + Genitiv. Das, was man hat, ist das Subjekt.\n{p_nom} → у {p_gen}. {p_regel}\nDas „есть“ (ist) fällt bei Mengenangaben meist weg."},
    "v_prep": {"titel": "в + Präpositiv (wo?)",
               "text": "Auf die Frage „wo?“ steht в mit dem Präpositiv: корзи́на → в корзи́не (im Korb).\nWeibliche Nomen auf -а bekommen im Präpositiv -е."},
    "v_lesu": {"titel": "в лесу́ – Präpositiv auf -у́",
               "text": "Einige männliche Nomen enden nach в/на auf ein betontes -у́ statt -е: лес → в лесу́, сад → в саду́, шкаф → в шкафу́.\nAber: о ле́се (über den Wald) – mit о bleibt es bei -е."},
    "menge_nom": {"titel": "Zahl + Nomen (Subjekt)",
                  "text": "Die ganze Mengenangabe ist hier das Subjekt. Die Zahl steht im Nominativ – das Nomen dahinter aber in der Form, die die Zahl verlangt:"},
    "menge_akk": {"titel": "Zahl + Nomen (Akkusativ)",
                  "text": "Die ganze Mengenangabe ist hier das Objekt (was?), also Akkusativ. Bei Sachen sieht der Akkusativ aus wie der Nominativ – die Zahl bleibt gleich, und das Nomen dahinter richtet sich wieder nach der Zahl:"},
    "dala": {"titel": "Vergangenheit, weiblich",
             "text": "дала́ – Vergangenheit von дать (geben). Im Präteritum richtet sich das Verb nach dem Geschlecht des Subjekts: ма́ма дала́, па́па дал, они́ да́ли."},
    "ej": {"titel": "Dativ von она́",
           "text": "ей = ihr (wem? → Dativ). дать кому́ – jemandem etwas geben: дать ей, дать ему́, дать мне."},
    "eshchyo": {"titel": "ещё = noch (dazu)",
                "text": "ещё bedeutet hier „noch, zusätzlich“: ещё {b} = noch {b_de}.\nNicht verwechseln mit ещё не = noch nicht."},
    "teper": {"titel": "тепе́рь = jetzt",
              "text": "тепе́рь heißt „jetzt, nun“ – im Gegensatz zu vorher. Für „gerade jetzt, in diesem Moment“ sagt man сейча́с."},
    "skolko": {"titel": "ско́лько + Genitiv Plural",
               "text": "Nach ско́лько (wie viele) steht bei zählbaren Dingen der Genitiv Plural: ско́лько {pl}? = wie viele {pl_de}?\nDas Verb steht dabei im Neutrum Singular: ско́лько оста́лось?"},
    "nashyol": {"titel": "Vergangenheit, männlich",
                "text": "нашёл – Vergangenheit von найти́ (finden), männlich. Ми́ша ist ein Jungenname, auch wenn er auf -а endet – darum нашёл, nicht нашла́.\nFormen: он нашёл, она́ нашла́, они́ нашли́."},
    "bylo": {"titel": "бы́ло = hatte",
             "text": "бы́ло ist die Vergangenheit von есть: у {p_gen} есть … ({p_de} hat) → у {p_gen} бы́ло … ({p_de} hatte).\nSteht eine Mengenangabe als Subjekt, nimmt man meist das Neutrum: бы́ло – nicht был oder была́."},
    "syeli": {"titel": "Plural, vollendeter Aspekt",
              "text": "съе́ли – Vergangenheit von съесть (aufessen), Plural, weil де́ти (die Kinder) Plural ist.\nVollendeter Aspekt: Es geht ums Ergebnis – die Stücke sind weg. Unvollendet wäre е́ли (aßen gerade)."},
    "ostalos": {"titel": "Vergangenheit, Neutrum",
                "text": "оста́лось – „ist übrig geblieben“, von оста́ться (übrig bleiben). Bei ско́лько und Mengenangaben steht das Verb im Neutrum Singular: ско́лько оста́лось? – оста́лось пять."},
    "otdal": {"titel": "Vergangenheit, männlich",
              "text": "отда́л – Vergangenheit von отда́ть (hergeben, weggeben), männlich: он отда́л. Weiblich: она́ отдала́."},
    "drugu": {"titel": "Dativ: wem?",
              "text": "дру́гу – Dativ von друг (dem Freund). Wem gibt er etwas? → дру́гу. Männliche Nomen bekommen im Dativ -у: брат → бра́ту, учи́тель → учи́телю."},
    "skolko_budet": {"titel": "Wie viel ergibt …?",
                     "text": "Ско́лько бу́дет …? – wörtlich „wie viel wird sein …?“. бу́дет ist die Zukunft von быть. Die feste Frage im Matheunterricht."},
    "plus_minus": {"titel": "plus, minus",
                   "text": "плюс und ми́нус funktionieren wie im Deutschen. Die Zahlen bleiben im Nominativ: семь плюс пять."},
    "umnozhit": {"titel": "умно́жить на = mal",
                 "text": "умно́жить на – „multipliziert mit“ (wörtlich „vervielfachen auf“). на steht hier mit dem Akkusativ; bei den Zahlen hört man keinen Unterschied: пять умно́жить на два."},
    "razdelit": {"titel": "раздели́ть на = geteilt durch",
                 "text": "раздели́ть на – „geteilt durch“ (wörtlich „aufteilen auf“). Wie bei умно́жить steht на mit dem Akkusativ: де́сять раздели́ть на два."},
    "tire": {"titel": "Strich statt „ist“",
             "text": "Im Präsens fällt „sein“ weg. Geschrieben steht dafür ein Gedankenstrich, gesprochen eine kleine Pause: семь плюс пять – двена́дцать.\nGanz förmlich sagt man auch равно́ + Dativ: … равно́ двена́дцати."},
    "prochitai": {"titel": "Befehlsform (du)",
                  "text": "Прочита́й – Imperativ von прочита́ть (vorlesen, durchlesen), du-Form. Zu mehreren oder höflich: Прочита́йте."},
    "primer": {"titel": "приме́р = Rechenaufgabe",
               "text": "приме́р heißt sonst „Beispiel“, in Mathe „Rechenaufgabe“. Männlich und unbelebt, darum ist der Akkusativ gleich dem Nominativ: прочита́й приме́р."},
    # Zahlregel: eine der vier Zeilen für die Zahl, danach immer zahl_alle.
    # {f1} {f2} {f5} = die drei Formen des Nomens, {eins} = оди́н/одно́ passend zum Genus.
    "zahl_1": {"text": "Nach 1 steht der Nominativ Singular: {menge}. Die Eins richtet sich nach dem Geschlecht: оди́н мяч (m), одно́ я́блоко (n), одна́ кни́га (f)."},
    "zahl_2_4": {"text": "Nach 2, 3 und 4 steht der Genitiv Singular: {menge}."},
    "zahl_5": {"text": "Nach 5 bis 20 steht der Genitiv Plural: {menge}."},
    "zahl_11_14": {"text": "Nach 5 bis 20 steht der Genitiv Plural: {menge}.\nVorsicht Falle: {zahlwort} klingt nach {klingt} – trotzdem nicht {falle}, denn 11 bis 14 gehören zu 5–20."},
    "zahl_alle": {"text": "Bis 20 also:  1 → {eins} {f1}  ·  2, 3, 4 → два {f2}  ·  5 bis 20 → пять {f5}.\nAb 21 zählt die letzte Ziffer: два́дцать {eins} {f1}, два́дцать два {f2}, два́дцать пять {f5}."},
  },
}

# ------------------------------------------------------------------ Literatur (eigene Inhaltsangaben großer Romane)
FALSCH_DE = {  # deutsche Übersetzung der falschen Antworten (Grammatikfehler erklärt der Hinweis, nicht diese Zeile)
 "Бога́тый студе́нт.": "Ein reicher Student.",
 "Сле́дователь.": "Ein Ermittler.",
 "В ма́ленькая ко́мната.": "In einem kleinen Zimmer.",
 "В большо́й кварти́ре.": "In einer großen Wohnung.",
 "Топо́р.": "Mit einem Beil.",
 "Ножо́м.": "Mit einem Messer.",
 "В Сиби́ри.": "In Sibirien.",
 "В Петербу́рг.": "Nach Petersburg.",
 "Сын.": "Söhne.",
 "Сынове́й.": "Söhne.",
 "До́брая.": "Gütig.",
 "Стра́стный.": "Leidenschaftlich.",
 "Гру́шенька.": "Gruschenka.",
 "Алёшу.": "Aljoscha.",
 "Дми́трий.": "Dmitri.",
 "Ива́н.": "Iwan.",
 "Несчастли́вые.": "Die unglücklichen.",
 "Счастли́вая.": "Die glücklichen.",
 "Ва́жная и холо́дная.": "Einen wichtigen und kalten.",
 "В вокза́ле.": "Auf dem Bahnhof.",
 "В теа́тре.": "Im Theater.",
 "Под по́ездом.": "Unter dem Zug.",
 "В ре́ку.": "In den Fluss.",
 "Про́тив Наполео́н.": "Gegen Napoleon.",
 "Про́тив А́нглии.": "Gegen England.",
 "Ста́рая и гру́стная.": "Alt und traurig.",
 "Москву́.": "Moskau.",
 "Петербу́рг.": "Petersburg.",
 "На Ната́шу.": "Natascha.",
 "На А́нне.": "Anna.",
 "До́ма.": "Zu Hause.",
 "Во всё.": "An alles.",
 "В Бо́га.": "An Gott.",
 "С Па́вел Петро́вич.": "Mit Pawel Petrowitsch.",
 "С лягу́шками.": "Mit Fröschen.",
 "В А́нне Одинцо́вой.": "In Anna Odinzowa.",
 "В Арка́дия.": "In Arkadi.",
 "В Кавка́зе.": "Im Kaukasus.",
 "В Москве́.": "In Moskau.",
 "Ску́чный.": "Langweilig.",
 "Ве́село.": "Lustig.",
 "Исто́рии.": "Geschichten.",
 "Исто́рия.": "Eine Geschichte.",
 "В дуэ́ли.": "Im Duell.",
 "На войне́.": "Im Krieg.",
 "Ма́стер.": "Der Meister.",
 "Пила́т.": "Pilatus.",
 "Больша́я и чёрная.": "Groß und schwarz.",
 "Ма́ленький и бе́лый.": "Klein und weiß.",
 "Ве́дьма.": "Eine Hexe.",
 "Писа́тельницей.": "Eine Schriftstellerin.",
 "Гори́т.": "Brennt.",
 "Пи́шут.": "Schreiben.",
}

def frage(text, de, richtig, richtig_de, falsch, zeile=None):
    # falsch: (Text, Hinweis) oder (Text, Hinweis, de); ohne drittes Element gilt FALSCH_DE
    f = {"text": text, "de": de, "richtig": {"text": richtig, "de": richtig_de},
         "falsch": [{"text": x[0], "de": x[2] if len(x) > 2 else FALSCH_DE[x[0]], "hinweis": x[1]} for x in falsch]}
    if zeile is not None:
        f["zeile"] = zeile
    return f

LITERATUR = {
  "stimme": "weiblich",
  "texte": [
    {"id": "prestuplenie", "titel": "Преступле́ние и наказа́ние", "titel_de": "Verbrechen und Strafe", "autor": "Фёдор Достое́вский", "jahr": 1866, "bild": "prestuplenie",
     "hinweis": "Dostojewskis Roman über Schuld und Gewissen. Inhalte erzählt man auf Russisch im Präsens – wie hier. преступле́ние = Verbrechen, наказа́ние = Strafe, ка́торга = Zwangsarbeit im Straflager.",
     "zeilen": [
       {"ru": "Родио́н Раско́льников – бе́дный студе́нт в Петербу́рге.", "de": "Rodion Raskolnikow ist ein armer Student in Petersburg."},
       {"ru": "Он живёт в ма́ленькой ко́мнате под са́мой кры́шей.", "de": "Er wohnt in einem kleinen Zimmer direkt unter dem Dach."},
       {"ru": "Он ду́мает, что вели́кие лю́ди мо́гут наруша́ть зако́н.", "de": "Er glaubt, dass große Menschen das Gesetz brechen dürfen."},
       {"ru": "Раско́льников убива́ет топоро́м ста́рую проце́нтщицу.", "de": "Raskolnikow erschlägt mit einem Beil eine alte Pfandleiherin."},
       {"ru": "По́сле э́того он боле́ет и всё вре́мя бои́тся.", "de": "Danach ist er krank und hat ständig Angst."},
       {"ru": "Сле́дователь Порфи́рий Петро́вич подозрева́ет его́.", "de": "Der Ermittler Porfiri Petrowitsch verdächtigt ihn."},
       {"ru": "Со́ня Мармела́дова, бе́дная и до́брая де́вушка, помога́ет ему́.", "de": "Sonja Marmeladowa, ein armes und gütiges Mädchen, hilft ihm."},
       {"ru": "В конце́ Раско́льников признаётся, и его́ отправля́ют на ка́торгу в Сиби́рь. Со́ня е́дет за ним.",
        "de": "Am Ende gesteht Raskolnikow und wird zur Zwangsarbeit nach Sibirien geschickt. Sonja folgt ihm."},
     ],
     "fragen": [
       frage("Кто тако́й Раско́льников?", "Wer ist Raskolnikow?", "Бе́дный студе́нт.", "Ein armer Student.",
             [("Бога́тый студе́нт.", "Er ist arm: бе́дный – das Gegenteil von бога́тый (reich)."),
              ("Сле́дователь.", "Der Ermittler (сле́дователь) ist Porfiri Petrowitsch. Raskolnikow ist Student.")], 0),
       frage("Где живёт Раско́льников?", "Wo wohnt Raskolnikow?", "В ма́ленькой ко́мнате.", "In einem kleinen Zimmer.",
             [("В ма́ленькая ко́мната.", "Wo? в + Präpositiv: ма́ленькая ко́мната → в ма́ленькой ко́мнате."),
              ("В большо́й кварти́ре.", "Eine Wohnung hat er nicht – nur ein kleines Zimmer direkt unter dem Dach.")], 1),
       frage("Чем Раско́льников убива́ет проце́нтщицу?", "Womit tötet Raskolnikow die Pfandleiherin?", "Топоро́м.", "Mit einem Beil.",
             [("Топо́р.", "Womit? – Instrumental: топо́р → топоро́м."),
              ("Ножо́м.", "Im Roman ist es ein Beil: топоро́м.")], 3),
       frage("Куда́ отправля́ют Раско́льникова?", "Wohin wird Raskolnikow geschickt?", "В Сиби́рь.", "Nach Sibirien.",
             [("В Сиби́ри.", "Wohin? в + Akkusativ: в Сиби́рь. в Сиби́ри heißt „wo? – in Sibirien“."),
              ("В Петербу́рг.", "In Petersburg spielt der Roman. Am Ende geht es zur Zwangsarbeit nach Sibirien.")], 7),
     ]},
    {"id": "karamazovy", "titel": "Бра́тья Карама́зовы", "titel_de": "Die Brüder Karamasow", "autor": "Фёдор Достое́вский", "jahr": 1880, "bild": "karamazovy",
     "hinweis": "Dostojewskis letzter Roman. бра́тья ist der unregelmäßige Plural von брат. Алёша ist die Koseform von Алексе́й.",
     "zeilen": [
       {"ru": "Фёдор Карама́зов – бога́тый и злой стари́к.", "de": "Fjodor Karamasow ist ein reicher und böser alter Mann."},
       {"ru": "У него́ три сы́на: Дми́трий, Ива́н и Алёша.", "de": "Er hat drei Söhne: Dmitri, Iwan und Aljoscha."},
       {"ru": "Дми́трий – стра́стный, Ива́н – у́мный, а Алёша – до́брый, он живёт в монастыре́.", "de": "Dmitri ist leidenschaftlich, Iwan klug und Aljoscha gütig; er lebt im Kloster."},
       {"ru": "Слуга́ Смердяко́в, наве́рное, то́же сын Фёдора.", "de": "Der Diener Smerdjakow ist wahrscheinlich auch Fjodors Sohn."},
       {"ru": "Дми́трий и оте́ц лю́бят одну́ же́нщину – Гру́шеньку.", "de": "Dmitri und der Vater lieben dieselbe Frau – Gruschenka."},
       {"ru": "Одна́жды но́чью кто́-то убива́ет отца́.", "de": "Eines Nachts tötet jemand den Vater."},
       {"ru": "Все ду́мают, что уби́йца – Дми́трий.", "de": "Alle glauben, dass Dmitri der Mörder ist."},
       {"ru": "Но на са́мом де́ле отца́ уби́л Смердяко́в. Суд всё равно́ осужда́ет Дми́трия.",
        "de": "In Wirklichkeit hat aber Smerdjakow den Vater getötet. Das Gericht verurteilt trotzdem Dmitri."},
     ],
     "fragen": [
       frage("У Фёдора Карама́зова три …", "Fjodor Karamasow hat drei …", "Сы́на.", "Söhne.",
             [("Сын.", "Nach 2, 3 und 4 steht der Genitiv Singular: три сы́на."),
              ("Сынове́й.", "Der Genitiv Plural kommt erst ab 5: пять сынове́й. Nach три: сы́на.")], 1),
       frage("Како́й Алёша?", "Wie ist Aljoscha?", "До́брый.", "Gütig.",
             [("До́брая.", "Алёша ist ein Mann (Koseform von Алексе́й): до́брый – auch wenn der Name auf -а endet."),
              ("Стра́стный.", "Leidenschaftlich ist Dmitri. Aljoscha ist gütig: до́брый.")], 2),
       frage("Кого́ лю́бят Дми́трий и оте́ц?", "Wen lieben Dmitri und der Vater?", "Гру́шеньку.", "Gruschenka.",
             [("Гру́шенька.", "Кого́? (wen?) – Akkusativ: Гру́шенька → Гру́шеньку."),
              ("Алёшу.", "Beide lieben dieselbe Frau: Гру́шеньку.")], 4),
       frage("Кто на са́мом де́ле уби́л отца́?", "Wer hat den Vater in Wirklichkeit getötet?", "Смердяко́в.", "Smerdjakow.",
             [("Дми́трий.", "Das glauben alle – auch das Gericht. Getötet hat aber Smerdjakow."),
              ("Ива́н.", "Iwan hat nicht selbst getötet. Der Mörder ist der Diener Smerdjakow.")], 7),
     ]},
    {"id": "karenina", "titel": "А́нна Каре́нина", "titel_de": "Anna Karenina", "autor": "Лев Толсто́й", "jahr": 1877, "bild": "karenina",
     "hinweis": "Der erste Satz gehört zu den berühmtesten der Weltliteratur. друг дру́га = einander. по-сво́ему = auf seine (eigene) Weise.",
     "zeilen": [
       {"ru": "Все счастли́вые се́мьи похо́жи друг на дру́га, ка́ждая несчастли́вая семья́ несчастли́ва по-сво́ему.",
        "de": "Alle glücklichen Familien gleichen einander, jede unglückliche Familie ist auf ihre eigene Weise unglücklich."},
       {"ru": "А́нна – краси́вая же́нщина из Петербу́рга.", "de": "Anna ist eine schöne Frau aus Petersburg."},
       {"ru": "Её муж, Алексе́й Каре́нин, – ва́жный и холо́дный челове́к.", "de": "Ihr Mann, Alexej Karenin, ist ein wichtiger und kalter Mensch."},
       {"ru": "На вокза́ле в Москве́ А́нна встреча́ет офице́ра Вро́нского.", "de": "Auf dem Bahnhof in Moskau begegnet Anna dem Offizier Wronski."},
       {"ru": "Они́ влюбля́ются друг в дру́га.", "de": "Sie verlieben sich ineinander."},
       {"ru": "А́нна ухо́дит от му́жа к Вро́нскому, но сы́на ей бо́льше не даю́т ви́деть.", "de": "Anna verlässt ihren Mann für Wronski, aber ihren Sohn darf sie nicht mehr sehen."},
       {"ru": "О́бщество её не принима́ет, и она́ о́чень одино́ка.", "de": "Die Gesellschaft nimmt sie nicht auf, und sie ist sehr einsam."},
       {"ru": "В конце́ А́нна броса́ется под по́езд.", "de": "Am Ende wirft sich Anna unter einen Zug."},
     ],
     "fragen": [
       frage("Каки́е се́мьи похо́жи друг на дру́га?", "Welche Familien gleichen einander?", "Счастли́вые.", "Die glücklichen.",
             [("Несчастли́вые.", "Unglückliche Familien sind jede auf ihre eigene Weise unglücklich. Einander gleich sind die glücklichen."),
              ("Счастли́вая.", "се́мьи ist Plural – das Adjektiv auch: счастли́вые.")], 0),
       frage("Како́й муж у А́нны?", "Was für einen Mann hat Anna?", "Ва́жный и холо́дный.", "Einen wichtigen und kalten.",
             [("Ва́жная и холо́дная.", "муж ist männlich: ва́жный и холо́дный."),
              ("Молодо́й и весёлый.", "Karenin ist wichtig und kalt: ва́жный и холо́дный.", "Einen jungen und fröhlichen.")], 2),
       frage("Где А́нна встреча́ет Вро́нского?", "Wo begegnet Anna Wronski?", "На вокза́ле.", "Auf dem Bahnhof.",
             [("В вокза́ле.", "Bahnhof steht mit на: на вокза́ле (wie на по́чте, на рабо́те)."),
              ("В теа́тре.", "Sie begegnen sich auf dem Bahnhof in Moskau: на вокза́ле.")], 3),
       frage("Куда́ броса́ется А́нна в конце́?", "Wohin wirft sich Anna am Ende?", "Под по́езд.", "Unter einen Zug.",
             [("Под по́ездом.", "Wohin? под + Akkusativ: под по́езд. под по́ездом heißt „wo? – unter dem Zug“."),
              ("В ре́ку.", "Es ist der Zug: под по́езд. Schon die erste Begegnung war auf dem Bahnhof.")], 7),
     ]},
    {"id": "voina", "titel": "Война́ и мир", "titel_de": "Krieg und Frieden", "autor": "Лев Толсто́й", "jahr": 1869, "bild": "voina",
     "hinweis": "мир heißt „Frieden“ und auch „Welt“. жени́ться на + Präpositiv = (als Mann) heiraten: Пьер же́нится на Ната́ше.",
     "zeilen": [
       {"ru": "Рома́н расска́зывает о войне́ Росси́и про́тив Наполео́на.", "de": "Der Roman erzählt vom Krieg Russlands gegen Napoleon."},
       {"ru": "Гла́вные геро́и – Пьер Безу́хов, князь Андре́й Болко́нский и Ната́ша Росто́ва.", "de": "Die Hauptfiguren sind Pierre Besuchow, Fürst Andrej Bolkonski und Natascha Rostowa."},
       {"ru": "Ната́ша молода́я, весёлая и о́чень жива́я.", "de": "Natascha ist jung, fröhlich und sehr lebhaft."},
       {"ru": "В 1812 году́ Наполео́н идёт на Москву́.", "de": "1812 zieht Napoleon gegen Moskau."},
       {"ru": "Князь Андре́й тяжело́ ра́нен в бою́ и умира́ет.", "de": "Fürst Andrej wird in der Schlacht schwer verwundet und stirbt."},
       {"ru": "Москва́ гори́т, и францу́зы ухо́дят из Росси́и.", "de": "Moskau brennt, und die Franzosen ziehen aus Russland ab."},
       {"ru": "Пьер попада́ет в плен и мно́го ду́мает о жи́зни.", "de": "Pierre gerät in Gefangenschaft und denkt viel über das Leben nach."},
       {"ru": "В конце́ Пьер же́нится на Ната́ше.", "de": "Am Ende heiratet Pierre Natascha."},
     ],
     "fragen": [
       frage("Про́тив кого́ вою́ет Росси́я?", "Gegen wen kämpft Russland?", "Про́тив Наполео́на.", "Gegen Napoleon.",
             [("Про́тив Наполео́н.", "про́тив + Genitiv: Наполео́н → Наполео́на."),
              ("Про́тив А́нглии.", "Der Gegner ist Napoleon mit seinem Frankreich: про́тив Наполео́на.")], 0),
       frage("Кака́я Ната́ша?", "Wie ist Natascha?", "Молода́я и весёлая.", "Jung und fröhlich.",
             [("Молодо́й и весёлый.", "Ната́ша ist eine Frau: молода́я и весёлая.", "Jung und fröhlich."),
              ("Ста́рая и гру́стная.", "Natascha ist jung und fröhlich: молода́я и весёлая.")], 2),
       frage("Что гори́т?", "Was brennt?", "Москва́.", "Moskau.",
             [("Москву́.", "Was brennt? – Das Subjekt steht im Nominativ: Москва́."),
              ("Петербу́рг.", "1812 brennt Moskau: Москва́ гори́т.")], 5),
       frage("На ком же́нится Пьер?", "Wen heiratet Pierre?", "На Ната́ше.", "Natascha.",
             [("На Ната́шу.", "жени́ться на + Präpositiv: на Ната́ше. (на + Akkusativ hieße „wohin?“.)"),
              ("На А́нне.", "Anna gehört in einen anderen Roman. Pierre heiratet Natascha: на Ната́ше.")], 7),
     ]},
    {"id": "otcy", "titel": "Отцы́ и де́ти", "titel_de": "Väter und Söhne", "autor": "Ива́н Турге́нев", "jahr": 1862, "bild": "otcy",
     "hinweis": "Wörtlich „Väter und Kinder“, auf Deutsch meist „Väter und Söhne“. Mit Basarow machte Turgenjew das Wort нигили́ст (Nihilist) berühmt.",
     "zeilen": [
       {"ru": "Молодо́й Арка́дий Кирса́нов приезжа́ет из Петербу́рга домо́й, в име́ние отца́.", "de": "Der junge Arkadi Kirsanow kommt aus Petersburg nach Hause, auf das Gut seines Vaters."},
       {"ru": "С ним его́ друг Евге́ний База́ров, бу́дущий врач.", "de": "Mit ihm kommt sein Freund Jewgeni Basarow, ein angehender Arzt."},
       {"ru": "База́ров – нигили́ст: он ни во что не ве́рит.", "de": "Basarow ist Nihilist: Er glaubt an nichts."},
       {"ru": "Он изуча́ет лягу́шек и всё вре́мя спо́рит с дя́дей Арка́дия, Па́влом Петро́вичем.", "de": "Er untersucht Frösche und streitet ständig mit Arkadis Onkel, Pawel Petrowitsch."},
       {"ru": "Ста́рое и но́вое поколе́ние не понима́ют друг дру́га.", "de": "Die alte und die neue Generation verstehen einander nicht."},
       {"ru": "База́ров влюбля́ется в А́нну Одинцо́ву, но она́ его́ не лю́бит.", "de": "Basarow verliebt sich in Anna Odinzowa, aber sie liebt ihn nicht."},
       {"ru": "В конце́ База́ров заболева́ет ти́фом и умира́ет.", "de": "Am Ende erkrankt Basarow an Typhus und stirbt."},
       {"ru": "А Арка́дий же́нится и ти́хо живёт в име́нии.", "de": "Arkadi aber heiratet und lebt ruhig auf dem Gut."},
     ],
     "fragen": [
       frage("Куда́ приезжа́ет Арка́дий?", "Wohin kommt Arkadi?", "Домо́й.", "Nach Hause.",
             [("До́ма.", "Wohin? – домо́й (nach Hause). до́ма heißt „wo? – zu Hause“."),
              ("В Петербу́рг.", "Aus Petersburg kommt er gerade. Er fährt nach Hause, auf das Gut des Vaters: домо́й.")], 0),
       frage("Во что ве́рит База́ров?", "Woran glaubt Basarow?", "Ни во что.", "An nichts.",
             [("Во всё.", "Ein Nihilist glaubt an nichts: ни во что. Die doppelte Verneinung (ни … не) ist im Russischen richtig."),
              ("В Бо́га.", "Basarow glaubt an nichts – er ist Nihilist.")], 2),
       frage("С кем спо́рит База́ров?", "Mit wem streitet Basarow?", "С Па́влом Петро́вичем.", "Mit Pawel Petrowitsch.",
             [("С Па́вел Петро́вич.", "с + Instrumental (mit wem?): Па́вел Петро́вич → с Па́влом Петро́вичем (das е in Па́вел fällt dabei weg)."),
              ("С лягу́шками.", "Die Frösche untersucht er nur. Streiten tut er mit Arkadis Onkel.")], 3),
       frage("В кого́ влюбля́ется База́ров?", "In wen verliebt sich Basarow?", "В А́нну Одинцо́ву.", "In Anna Odinzowa.",
             [("В А́нне Одинцо́вой.", "влюбля́ться в + Akkusativ (in wen?): А́нна Одинцо́ва → в А́нну Одинцо́ву. в А́нне hieße „wo? – in Anna“."),
              ("В Арка́дия.", "Arkadi ist sein Freund. Verliebt ist er in Anna Odinzowa.")], 5),
     ]},
    {"id": "geroi", "titel": "Геро́й на́шего вре́мени", "titel_de": "Ein Held unserer Zeit", "autor": "Михаи́л Ле́рмонтов", "jahr": 1840, "bild": "geroi",
     "hinweis": "Lermontow diente selbst als Offizier im Kaukasus und starb 1841 im Duell – mit 26 Jahren. ему́ ску́чно = ihm ist langweilig (Dativ + Wort auf -о).",
     "zeilen": [
       {"ru": "Григо́рий Печо́рин – молодо́й офице́р. Он слу́жит на Кавка́зе.", "de": "Grigori Petschorin ist ein junger Offizier. Er dient im Kaukasus."},
       {"ru": "Он у́мный и сме́лый, но ему́ всегда́ ску́чно.", "de": "Er ist klug und mutig, aber ihm ist immer langweilig."},
       {"ru": "В рома́не пять исто́рий из жи́зни Печо́рина.", "de": "Der Roman besteht aus fünf Geschichten aus Petschorins Leben."},
       {"ru": "Печо́рин лю́бит краси́вую Бэ́лу, но ско́ро она́ ему́ надоеда́ет.", "de": "Petschorin liebt die schöne Bela, aber bald ist er ihrer überdrüssig."},
       {"ru": "На куро́рте он игра́ет с чу́вствами княжны́ Ме́ри.", "de": "Im Kurort spielt er mit den Gefühlen der Fürstentochter Mary."},
       {"ru": "Он убива́ет Грушни́цкого на дуэ́ли.", "de": "Er tötet Gruschnizki im Duell."},
       {"ru": "Печо́рин нигде́ не нахо́дит сча́стья и умира́ет по доро́ге из Пе́рсии.", "de": "Petschorin findet nirgends Glück und stirbt auf dem Rückweg aus Persien."},
     ],
     "fragen": [
       frage("Где слу́жит Печо́рин?", "Wo dient Petschorin?", "На Кавка́зе.", "Im Kaukasus.",
             [("В Кавка́зе.", "Kaukasus steht mit на: на Кавка́зе (Gebirge und Regionen oft mit на)."),
              ("В Москве́.", "Petschorin dient im Kaukasus: на Кавка́зе.")], 0),
       frage("Печо́рину всегда́ …", "Petschorin ist immer …", "Ску́чно.", "Langweilig.",
             [("Ску́чный.", "Wem ist langweilig? – Dativ + Wort auf -о: ему́ ску́чно. ску́чный hieße „ein langweiliger …“."),
              ("Ве́село.", "Im Gegenteil: Ihm ist immer langweilig – ску́чно.")], 1),
       frage("В рома́не пять …", "Im Roman gibt es fünf …", "Исто́рий.", "Geschichten.",
             [("Исто́рии.", "Nach 5 steht der Genitiv Plural: пять исто́рий. исто́рии passt nach 2, 3, 4."),
              ("Исто́рия.", "Nach пять steht nie der Nominativ, sondern der Genitiv Plural: исто́рий.")], 2),
       frage("Где Печо́рин убива́ет Грушни́цкого?", "Wo tötet Petschorin Gruschnizki?", "На дуэ́ли.", "Im Duell.",
             [("В дуэ́ли.", "Duell steht mit на: на дуэ́ли (wie на войне́, на конце́рте)."),
              ("На войне́.", "Es ist kein Krieg, sondern ein Duell: на дуэ́ли.")], 5),
     ]},
    {"id": "master", "titel": "Ма́стер и Маргари́та", "titel_de": "Der Meister und Margarita", "autor": "Михаи́л Булга́ков", "jahr": "1928–1940", "bild": "master",
     "hinweis": "Bulgakow schrieb den Roman heimlich; gedruckt wurde er erst 1966/67 – gekürzt und lange nach seinem Tod (1940). „Ру́кописи не горя́т“ ist bis heute ein geflügeltes Wort.",
     "zeilen": [
       {"ru": "Одна́жды весно́й в Москву́ приезжа́ет Во́ланд – дья́вол.", "de": "Eines Frühlings kommt Woland nach Moskau – der Teufel."},
       {"ru": "С ним его́ сви́та, наприме́р большо́й чёрный кот Бегемо́т.", "de": "Mit ihm kommt sein Gefolge, zum Beispiel der große schwarze Kater Behemoth."},
       {"ru": "В го́роде начина́ются стра́нные чудеса́.", "de": "In der Stadt beginnen seltsame Wunder."},
       {"ru": "Ма́стер – писа́тель. Он написа́л рома́н о Понти́и Пила́те.", "de": "Der Meister ist ein Schriftsteller. Er hat einen Roman über Pontius Pilatus geschrieben."},
       {"ru": "Кри́тики руга́ют рома́н, и Ма́стер сжига́ет ру́копись.", "de": "Die Kritiker verreißen den Roman, und der Meister verbrennt das Manuskript."},
       {"ru": "Маргари́та лю́бит Ма́стера и ра́ди него́ стано́вится ве́дьмой.", "de": "Margarita liebt den Meister und wird für ihn zur Hexe."},
       {"ru": "Во́ланд возвраща́ет ру́копись и говори́т: «Ру́кописи не горя́т».", "de": "Woland gibt das Manuskript zurück und sagt: „Manuskripte brennen nicht.“"},
       {"ru": "В конце́ Ма́стер и Маргари́та получа́ют поко́й.", "de": "Am Ende finden der Meister und Margarita Ruhe."},
     ],
     "fragen": [
       frage("Кто приезжа́ет в Москву́?", "Wer kommt nach Moskau?", "Во́ланд.", "Woland.",
             [("Ма́стер.", "Der Meister lebt schon in Moskau. Es kommt Woland – der Teufel."),
              ("Пила́т.", "Pilatus ist eine Figur im Roman des Meisters.")], 0),
       frage("Како́й кот Бегемо́т?", "Was für ein Kater ist Behemoth?", "Большо́й и чёрный.", "Groß und schwarz.",
             [("Больша́я и чёрная.", "кот ist männlich: большо́й и чёрный."),
              ("Ма́ленький и бе́лый.", "Behemoth ist ein großer schwarzer Kater: большо́й и чёрный.")], 1),
       frage("Кем стано́вится Маргари́та?", "Was wird Margarita?", "Ве́дьмой.", "Eine Hexe.",
             [("Ве́дьма.", "станови́ться (werden) + Instrumental: ве́дьма → ве́дьмой."),
              ("Писа́тельницей.", "Schriftsteller ist der Meister. Margarita wird zur Hexe: ве́дьмой.")], 5),
       frage("Ру́кописи не …", "Manuskripte … nicht.", "Горя́т.", "Brennen.",
             [("Гори́т.", "ру́кописи ist Plural: они́ горя́т. гори́т ist Singular (Москва́ гори́т)."),
              ("Пи́шут.", "Wolands berühmter Satz: Ру́кописи не горя́т – Manuskripte brennen nicht.")], 6),
     ]},
  ],
}

# Drumherum des 3D-Raums (Block „umgebung“, Quelle: werkzeuge/shkola/umgebung.py)
from shkola import stunden, umgebung as u
fehler = u.pruefe(u.BLOCK) + [f"id '{i}' ist Wort und Drumherum" for i in {w[0] for w in W} & {x["id"] for x in u.BLOCK}]
assert not fehler, "\n".join(fehler)

inhalt = {
  "entdecken_hinweis": "Was gibt es im Klassenzimmer? Tippe auf die Tafel, die Lehrerin, die Hefte …",
  "woerter": [dict(id=i, ru=ru, de=de, genus=g, hotspot="hs-" + i, satz=satz, **({"hinweis": h} if h else {}))
              for i, ru, de, g, satz, h in W],
  "umgebung": u.BLOCK,
  "einkaufen_text": {
    "titel": "Ranzen packen",
    "anleitung": "Hör dir an, was in den Rucksack soll, und tippe die Sachen im Bild an – so oft, wie es dasteht.",
    "zettel": "Что положи́ть в рюкза́к?", "korb": "Рюкза́к", "leer": "Noch leer. Tippe im Bild auf die Schulsachen.",
    "fertig": "Der Ranzen ist gepackt!", "weiter": "Weiter zum Stundenplan", "lob": "Молоде́ц! Рюкза́к гото́в.",
    "tipp": "Tipp: Nach положи́ steht der Akkusativ: одну́ ру́чку (1), две ру́чки (2–4), пять ру́чек (ab 5).",
  },
  "kino": stunden.block(),
  "stundenplan": stundenplan,
  "rechnen": RECHNEN,
  "literatur": LITERATUR,
  "reise": {
    "neu_knopf": "Neuer Schultag →",
    "start_stufe": "einkaufen",
    "figuren": {
      "uchitelnitsa": {"name": "Мари́я Ива́новна", "stimme": "weiblich", "blase": {"x": 0.7, "y": 0.43, "seite": "links"}},
      "erzaehler": {"name": "", "stimme": "erzaehler", "blase": {"x": 0.3, "y": 0.45}},
    },
    "reisende": R,
    "szenen": szenen,
  },
}
json.dump(modul, open(os.path.join(B, "modul.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
json.dump(inhalt, open(os.path.join(B, "inhalt.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(R), "Schüler,", len(stundenplan["fragen"]), "Plan-Fragen,", len(W), "Wörter,", len(u.BLOCK), "Drumherum")
