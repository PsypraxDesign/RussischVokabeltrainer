"""Erzeugt module/vokzal/modul.json und inhalt.json (Bahnhof).

Fahrplan, Fahraufträge und Antworten (mit typischen Fehlern) entstehen hier aus
wenigen Tabellen, damit alle Formen einheitlich sind. Alle Reisenden sind erfunden.
Aufruf aus dem Gorod-Ordner:
    python werkzeuge/vokzal_inhalt.py
"""
import json, os
from wege import fragen as wege_fragen    # Stufe „Gehen & Fahren“ (werkzeuge/wege.py)
from vokzal_kasus import kasus            # Stufe „Fälle am Bahnhof“ (werkzeuge/vokzal_kasus.py)
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "module", "vokzal")
os.makedirs(os.path.join(B, "grafik"), exist_ok=True)

modul = {
  # Vorortzug ab dem Belorussischen Bahnhof zum Schlachtfeld (zurück: Knopf „zum Bahnhof“ in borodino)
  "nebenan": [{"id": "borodino", "zeichen": "🚆", "ru": "С Белору́сского вокза́ла в Бородино́", "de": "mit dem Vorortzug nach Borodino"}],
  "titel": {"ru": "вокза́л", "de": "Bahnhof"},
  "praeposition": "на",
  "satz_hin": "Я иду́ на вокза́л.",
  "satz_hin_de": "Ich gehe zum Bahnhof.",
  "stufen": ["entdecken", "hoeren", "fahrplan", "fahrkarte", "zug", "durchsagen", "wege", "kasus"],
  "grafik": {"aussen": "grafik/aussen.svg", "innen": "grafik/innen.svg", "raum3d": "raum3d.js",
             "raum3d_laden": {"zeichen": "🚆", "text": "Der Bahnhof wird aufgebaut …"}},
  "farbe": "#b8392b",
  "breite": 270
}

W = [
 ("vokzal", "вокза́л", "der Bahnhof", "m", "Вокза́л большо́й и краси́вый.", "на вокза́ле – am Bahnhof (mit на!)"),
 ("kassa", "ка́сса", "der Fahrkartenschalter", "f", "Ка́сса откры́та.", "биле́тная ка́сса; Plural: ка́ссы"),
 ("kassirsha", "касси́рша", "die Kassiererin", "f", "Касси́рша продаёт биле́ты.", "männlich: касси́р"),
 ("bilet", "биле́т", "die Fahrkarte", "m", "Биле́т лежи́т в око́шке.", "биле́т на по́езд – die Zugfahrkarte"),
 ("raspisanie", "расписа́ние", "der Fahrplan", "n", "Расписа́ние виси́т на стене́.", "по расписа́нию – planmäßig, pünktlich"),
 ("chasy", "часы́", "die Bahnhofsuhr", "pl", "Часы́ вися́т под потолко́м.", "nur im Plural: часы́"),
 ("poezd", "по́езд", "der Zug", "m", "По́езд стои́т у платфо́рмы.", "Plural: поезда́ – Betonung auf der Endung"),
 ("vagon", "ваго́н", "der Waggon", "m", "Ваго́н зелёный.", "купе́ – Abteilwagen, плацка́рт – offener Schlafwagen"),
 ("provodnitsa", "проводни́ца", "die Schaffnerin", "f", "Проводни́ца стои́т у ваго́на.", "Sie betreut einen Wagen und bringt Tee. Männlich: проводни́к"),
 ("platforma", "платфо́рма", "der Bahnsteig", "f", "Пассажи́ры ждут на платфо́рме.", "на платфо́рме – auf dem Bahnsteig"),
 ("put", "путь", "das Gleis", "m", "По́езд стои́т на пе́рвом пути́.", "unregelmäßig: на пути́, с пути́ – Endung wie bei weiblichen Wörtern"),
 ("skameyka", "скаме́йка", "die Bank", "f", "Скаме́йка стои́т в за́ле ожида́ния.", "зал ожида́ния – der Wartesaal"),
 ("passazhir", "пассажи́р", "der Fahrgast", "m", "Пассажи́р идёт с чемода́ном.", "weiblich: пассажи́рка"),
 ("svetofor", "светофо́р", "das Signal", "m", "Светофо́р зелёный – мо́жно е́хать.", "auch: die Ampel"),
 ("podstakannik", "подстака́нник", "der Glashalter", "m", "В по́езде пьют чай из стака́на в подстака́ннике.", "стака́н – das Glas; typisch für russische Züge"),
]

# ------------------------------------------------------------------ Städte
STADT = {  # Tafel, Nominativ, до + Gen, в(о) + Akk, в(о) + Präp, deutsch
 "moskva": ("МОСКВА", "Москва́", "Москвы́", "в Москву́", "в Москве́", "Moskau"),
 "spb": ("С.-ПЕТЕРБУРГ", "Санкт-Петербу́рг", "Санкт-Петербу́рга", "в Санкт-Петербу́рг", "в Санкт-Петербу́рге", "St. Petersburg"),
 "kazan": ("КАЗАНЬ", "Каза́нь", "Каза́ни", "в Каза́нь", "в Каза́ни", "Kasan"),
 "sochi": ("СОЧИ", "Со́чи", "Со́чи", "в Со́чи", "в Со́чи", "Sotschi"),
 "nn": ("Н. НОВГОРОД", "Ни́жний Но́вгород", "Ни́жнего Но́вгорода", "в Ни́жний Но́вгород", "в Ни́жнем Но́вгороде", "Nischni Nowgorod"),
 "yar": ("ЯРОСЛАВЛЬ", "Яросла́вль", "Яросла́вля", "в Яросла́вль", "в Яросла́вле", "Jaroslawl"),
 "vlad": ("ВЛАДИВОСТОК", "Владивосто́к", "Владивосто́ка", "во Владивосто́к", "во Владивосто́ке", "Wladiwostok"),
 "ekb": ("ЕКАТЕРИНБУРГ", "Екатеринбу́рг", "Екатеринбу́рга", "в Екатеринбу́рг", "в Екатеринбу́рге", "Jekaterinburg"),
}
GLEIS_GEN = {1: "пе́рвого", 2: "второ́го", 3: "тре́тьего", 4: "четвёртого", 5: "пя́того", 6: "шесто́го", 7: "седьмо́го", 8: "восьмо́го"}
GLEIS_NOM = {1: "пе́рвый", 2: "второ́й", 3: "тре́тий", 4: "четвёртый", 5: "пя́тый", 6: "шесто́й", 7: "седьмо́й", 8: "восьмо́й"}

# Zug: id, Nr., Stadt, Zeit, Zeit in Worten, Gleis, Verspätung in Min. (Worte, Fehlform)
ZUEGE = [
 ("z1", "002", "moskva", "08:15", "во́семь пятна́дцать", 1, None),
 ("z2", "018", "spb", "09:40", "де́вять со́рок", 3, None),
 ("z3", "102", "kazan", "10:25", "де́сять два́дцать пять", 5, None),
 ("z4", "058", "sochi", "12:50", "двена́дцать пятьдеся́т", 2, (20, "два́дцать мину́т", "два́дцать мину́ты")),
 ("z5", "064", "nn", "14:05", "четы́рнадцать ноль пять", 4, None),
 ("z6", "076", "yar", "16:30", "шестна́дцать три́дцать", 6, (15, "пятна́дцать мину́т", "пятна́дцать мину́ты")),
 ("z7", "001", "vlad", "18:45", "восемна́дцать со́рок пять", 7, None),
 ("z8", "090", "ekb", "21:10", "два́дцать оди́н де́сять", 8, None),
]
def gross(t): return t[0].upper() + t[1:]
def vom_gleis(n): return ("со " if n == 2 else "с ") + GLEIS_GEN[n]   # со второ́го: vor вт- wird с zu со
ZUG = {z[0]: z for z in ZUEGE}

def zug_fragen():
    fragen = []
    for n, (zid, nr, st, zeit, zeit_ru, weg, spaet) in enumerate(ZUEGE):
        tafel, nom, gen, akk, praep, de = STADT[st]
        nachbarn = [ZUEGE[(n + 1) % len(ZUEGE)], ZUEGE[(n + 3) % len(ZUEGE)]]
        # Abfahrtszeit
        fragen.append({"zug": zid, "text": f"Во ско́лько отправля́ется по́езд {akk}?",
          "de": f"Um wie viel Uhr fährt der Zug nach {de} ab?",
          "richtig": {"text": f"В {zeit_ru}.", "de": f"Um {zeit} Uhr."},
          "falsch": [{"text": f"В {x[4]}.", "de": f"Um {x[3]} Uhr.", "hinweis": f"Um {x[3]} fährt der Zug nach {STADT[x[2]][5]}. Schau in die Zeile {tafel}: {zeit}."} for x in nachbarn]})
        # Gleis
        anderes = nachbarn[0][5]
        fragen.append({"zug": zid, "text": f"С како́го пути́ отправля́ется по́езд {akk}?",
          "de": f"Von welchem Gleis fährt der Zug nach {de} ab?",
          "richtig": {"text": f"{gross(vom_gleis(weg))} пути́.", "de": f"Von Gleis {weg}."},
          "falsch": [
            {"text": f"{gross(vom_gleis(anderes))} пути́.", "de": f"Von Gleis {anderes}.", "hinweis": f"{GLEIS_NOM[anderes]} = Gleis {anderes}. Laut Tafel fährt der Zug nach {de} von Gleis {weg}."},
            {"text": f"{gross(vom_gleis(weg).split()[0])} {GLEIS_NOM[weg]} путь.", "de": f"Von Gleis {weg}.", "hinweis": f"Nach с („von“) steht der Genitiv: {vom_gleis(weg)} пути́."},
            {"text": f"{gross(vom_gleis(weg))} путя́.", "de": f"Von Gleis {weg}.", "hinweis": "путь ist unregelmäßig: Genitiv пути́, nicht путя́."}]})
        # Wohin? (bei Со́чи sind alle Formen gleich – dort nicht fragen)
        if st != "sochi":
            falsch = [{"text": f"{gross(praep)}.", "de": f"In {de}.", "hinweis": f"{praep} heißt „in {de}“ (wo?). Wohin? в + Akkusativ: {akk}."}]
            if nom.endswith("а́"):
                falsch.append({"text": f"В {nom}.", "de": f"Nach {de}.", "hinweis": f"в + Akkusativ: {nom} → {akk}."})
            x = nachbarn[1]
            falsch.append({"text": f"{gross(STADT[x[2]][3])}.", "de": f"Nach {STADT[x[2]][5]}.", "hinweis": f"Der Zug nach {STADT[x[2]][5]} fährt um {x[3]}. Gefragt war der Zug um {zeit}."})
            fragen.append({"zug": zid, "text": f"Куда́ идёт по́езд, кото́рый отправля́ется в {zeit_ru}?",
              "de": f"Wohin fährt der Zug, der um {zeit} Uhr abfährt?",
              "richtig": {"text": f"{gross(akk)}.", "de": f"Nach {de}."}, "falsch": falsch})
        # Pünktlich?
        if spaet:
            minuten, wort, fehl = spaet
            fragen.append({"zug": zid, "text": f"По́езд {akk} идёт по расписа́нию?",
              "de": f"Fährt der Zug nach {de} pünktlich?",
              "richtig": {"text": f"Нет, он опа́здывает на {wort}.", "de": f"Nein, er hat {minuten} Minuten Verspätung."},
              "falsch": [
                {"text": "Да, по расписа́нию.", "de": "Ja, pünktlich.", "hinweis": "Schau in die Spalte Примеча́ние: опа́здывает heißt „hat Verspätung“."},
                {"text": f"Нет, он опа́здывает на {fehl}.", "de": f"Nein, er hat {minuten} Minuten Verspätung.", "hinweis": f"Nach {minuten} steht der Genitiv Plural: {wort}."}]})
        elif zid in ("z1", "z3", "z5"):
            fragen.append({"zug": zid, "text": f"По́езд {akk} опа́здывает?",
              "de": f"Hat der Zug nach {de} Verspätung?",
              "richtig": {"text": "Нет, он идёт по расписа́нию.", "de": "Nein, er fährt pünktlich."},
              "falsch": [{"text": "Да, на два́дцать мину́т.", "de": "Ja, 20 Minuten Verspätung.", "hinweis": f"20 Minuten Verspätung hat der Zug nach Sotschi. Der Zug nach {de} fährt по расписа́нию."},
                         {"text": "Нет, он идёт по расписа́ние.", "de": "Nein, er fährt pünktlich.", "hinweis": "по + Dativ: по расписа́нию."}]})
    return fragen

fahrplan = {
  "titel": "ОТПРАВЛЕ́НИЕ",
  "zuege": [{"id": zid, "nr": nr, "ziel": STADT[st][0], "zeit": zeit, "weg": weg,
             "status": f"ОПАЗДЫВАЕТ НА {spaet[0]} МИН" if spaet else ("ПОСАДКА" if zid == "z2" else "ПО РАСПИСАНИЮ"),
             **({"verspaetet": True} if spaet else {})}
            for zid, nr, st, zeit, zeit_ru, weg, spaet in ZUEGE],
  "fragen": zug_fragen(),
}

# ------------------------------------------------------------------ Fahraufträge
MONAT = {5: ("ма́я", "май", "Mai"), 6: ("ию́ня", "ию́нь", "Juni"), 7: ("ию́ля", "ию́ль", "Juli"),
         8: ("а́вгуста", "а́вгуст", "August"), 9: ("сентября́", "сентя́брь", "September"), 10: ("октября́", "октя́брь", "Oktober")}
TEE = {
 "zitrone": ("с лимо́ном", "mit Zitrone", [("с лимо́н", "с + Instrumental: лимо́н → с лимо́ном.", "mit Zitrone"),
                                           ("без лимо́ном", "без heißt „ohne“ und verlangt den Genitiv. „Mit“: с лимо́ном.", "ohne Zitrone")]),
 "zucker": ("с са́харом", "mit Zucker", [("с са́хар", "с + Instrumental: са́хар → с са́харом.", "mit Zucker"),
                                          ("без са́хара", "без са́хара heißt „ohne Zucker“. Laut Zettel: mit Zucker – с са́харом.", "ohne Zucker")]),
 "ohne": ("без са́хара", "ohne Zucker", [("без са́харом", "без + Genitiv: без са́хара.", "ohne Zucker"),
                                          ("без са́хар", "без + Genitiv: са́хар → без са́хара.", "ohne Zucker")]),
 "milch": ("с молоко́м", "mit Milch", [("с молоко́", "с + Instrumental: молоко́ → с молоко́м.", "mit Milch"),
                                         ("без молока́", "без молока́ heißt „ohne Milch“. Laut Zettel: mit Milch – с молоко́м.", "ohne Milch")]),
}

def auftrag(id, g, zug, tag, tag_gen, monat, hin_zurueck, kupe, unten, preis_einfach, zahlart, wagen, platz, ankunft, tee):
    zid, nr, st, zeit, zeit_ru, weg, _ = ZUG[zug]
    tafel, nom, gen, akk, praep, de = STADT[st]
    tag_ord, _, tag_de = tag
    mon_gen, mon_nom, mon_de = MONAT[monat]
    preis = preis_einfach * (2 if hin_zurueck else 1)
    platz_ru, platz_m, platz_falsch, platz_falsch_nr, _ = platz
    tee_ru, tee_de, tee_falsch = TEE[tee]
    polka, polka_m, polka_de = ("ни́жнее", "ни́жний", "unten") if unten else ("ве́рхнее", "ве́рхний", "oben")
    polka_ander, polka_ander_de = ("ве́рхнее", "oben") if unten else ("ни́жнее", "unten")
    klasse = ("Купе́", "Abteil") if kupe else ("Плацка́рт", "offener Schlafwagen")
    felder = {
      "ziel": {"richtig": {"text": f"Оди́н биле́т до {gen}, пожа́луйста.", "de": f"Eine Fahrkarte nach {de}, bitte."},
        "falsch": [{"text": f"Оди́н биле́т до {nom}, пожа́луйста.", "de": f"Eine Fahrkarte nach {de}, bitte.", "hinweis": f"до + Genitiv: {nom} → до {gen}."},
                   {"text": f"Оди́н биле́т из {gen}, пожа́луйста.", "de": f"Eine Fahrkarte aus {de}, bitte.", "hinweis": f"из {gen} heißt „aus {de}“. Du willst nach {de}: до {gen}."}]},
      "datum": {"richtig": {"text": f"На {tag_ord} {mon_gen}.", "de": f"Für den {tag_de} {mon_de}."},
        "falsch": [{"text": f"На {tag_gen} {mon_gen}.", "de": f"Für den {tag_de} {mon_de}.", "hinweis": f"Mit на steht das Datum im Akkusativ: на {tag_ord} {mon_gen}. Ohne на hieße es {tag_gen} {mon_gen} („am {tag_de} {mon_de}“)."},
                   {"text": f"На {tag_ord} {mon_nom}.", "de": f"Für den {tag_de} {mon_de}.", "hinweis": f"Der Monat steht im Genitiv: {mon_gen}, nicht {mon_nom}."}]},
      "richtung": ({"richtig": {"text": "Туда́ и обра́тно.", "de": "Hin und zurück."},
        "falsch": [{"text": "В одну́ сто́рону.", "de": "Nur hin.", "hinweis": "в одну́ сто́рону heißt „nur hin“. Laut Zettel: hin und zurück – туда́ и обра́тно."},
                   {"text": "Туда́ и сюда́.", "de": "Hin und her.", "hinweis": "туда́ и сюда́ heißt „hin und her“. Die Rückfahrkarte: туда́ и обра́тно."}]}
        if hin_zurueck else
        {"richtig": {"text": "В одну́ сто́рону.", "de": "Nur hin."},
        "falsch": [{"text": "Туда́ и обра́тно.", "de": "Hin und zurück.", "hinweis": "Das heißt „hin und zurück“. Laut Zettel: nur hin – в одну́ сто́рону."},
                   {"text": "В оди́н сто́рону.", "de": "Nur hin.", "hinweis": "сторона́ ist weiblich: в одну́ сто́рону."}]}),
      "klasse": {"richtig": {"text": f"{klasse[0]}, пожа́луйста.", "de": f"{klasse[1]}, bitte."},
        "falsch": [({"text": "Плацка́рт, пожа́луйста.", "de": "Offener Schlafwagen, bitte.", "hinweis": "плацка́рт ist der offene Schlafwagen. Laut Zettel: Abteil – купе́."} if kupe else
                    {"text": "Купе́, пожа́луйста.", "de": "Abteil, bitte.", "hinweis": "купе́ ist das Abteil mit Tür. Laut Zettel: offener Schlafwagen – плацка́рт."}),
                   {"text": "Би́знес-класс, пожа́луйста.", "de": "Businessklasse, bitte.", "hinweis": "Die gibt es im Flugzeug. Im Zug wählt man купе́ (Abteil) oder плацка́рт (offener Schlafwagen)."}]},
      "polka": {"richtig": {"text": f"{gross(polka)}, пожа́луйста.", "de": f"{gross(polka_de)}, bitte."},
        "falsch": [{"text": f"{gross(polka_ander)}, пожа́луйста.", "de": f"{gross(polka_ander_de)}, bitte.", "hinweis": f"{polka_ander} heißt {polka_ander_de}. Laut Zettel: {polka_de} – {polka}."},
                   {"text": f"{gross(polka_m)}, пожа́луйста.", "de": f"{gross(polka_de)}, bitte.", "hinweis": f"Gemeint ist ме́сто (sächlich): {polka} ме́сто."}]},
      "bestaetigen": {"richtig": {"text": f"Да, до {gen}.", "de": f"Ja, bis {de}."},
        "falsch": [{"text": f"Да, до {nom}.", "de": f"Ja, bis {de}.", "hinweis": f"до + Genitiv: до {gen}."},
                   {"text": f"Да, {praep}.", "de": f"Ja, in {de}.", "hinweis": f"{praep} heißt „in {de}“ (wo?). Gefragt ist: bis wohin – до {gen}."}]},
      "mesto_nr": {"richtig": {"text": f"{gross(platz_ru)}.", "de": f"Platz {wagen_platz(platz)}."},
        "falsch": [{"text": f"{gross(platz_m)}.", "de": f"Platz {wagen_platz(platz)}.", "hinweis": f"ме́сто ist sächlich: {platz_ru}."},
                   {"text": f"{gross(platz_falsch)}.", "de": f"Platz {platz_falsch_nr}.", "hinweis": f"{platz_falsch} = Platz {platz_falsch_nr}. Auf deiner Fahrkarte steht Platz {wagen_platz(platz)}."}]},
      "tee": {"richtig": {"text": f"Да, {tee_ru}, пожа́луйста.", "de": f"Ja, {tee_de}, bitte."},
        "falsch": [{"text": f"Да, {t}, пожа́луйста.", "de": f"Ja, {d}, bitte.", "hinweis": h} for t, h, d in tee_falsch]},
    }
    return {
      "id": id, "geschlecht": g, "preis": preis, "zahlart": zahlart,
      "posten": f"биле́т до {gen}" + (" и обра́тно" if hin_zurueck else ""),
      "bilet": {"poezd": nr, "abfahrt": zeit, "datum": f"{int(tag_de[:-1]):02d}.{monat:02d}.", "ziel": nom,
                "wagen": f"{wagen:02d}", "mesto": f"{wagen_platz(platz):03d}", "klasse": "КУПЕ" if kupe else "ПЛАЦКАРТ", "preis": preis},
      "p": {"gen": gen, "akk": akk, "praep": praep, "zeit_ru": zeit_ru, "weg_gen": GLEIS_GEN[weg], "vom_gleis": vom_gleis(weg),
            "zeit": zeit, "weg": str(weg), "stadt_de": de,
            "ankunft": ankunft[0], "ankunft_de": ankunft[1]},
      "zettel": {
        "fahrkarte": [f"Fahrkarte nach {de}", f"für den {tag_de} {mon_de}", "hin und zurück" if hin_zurueck else "nur hin",
                      f"{klasse[1]}, {polka_de}", f"Bezahlen: {'bar' if zahlart == 'bar' else 'mit Karte'}"],
        "zug": [f"Du fährst nach {de}", f"Du möchtest Tee {tee_de}"],
      },
      "felder": felder,
    }

def wagen_platz(platz): return platz[4]

# Platz: (Ordnungszahl Neutrum, Fehlform maskulin, andere Zahl, deren Wert, eigener Wert)
R = [
 auftrag("moskva", "f", "z1", ("пя́тое", "пя́тый", "5."), "пя́того", 5, True, True, True, 2400, "karte", 7,
         ("два́дцать тре́тье", "два́дцать тре́тий", "трина́дцатое", 13, 23),
         ("Сего́дня в семь часо́в ве́чера.", "Heute um sieben Uhr abends."), "zitrone"),
 auftrag("piter", "m", "z2", ("двена́дцатое", "двена́дцатый", "12."), "двена́дцатого", 6, False, False, False, 1650, "bar", 3,
         ("шестна́дцатое", "шестна́дцатый", "шесто́е", 6, 16),
         ("Сего́дня в шесть часо́в ве́чера.", "Heute um sechs Uhr abends."), "zucker"),
 auftrag("kazan", "f", "z3", ("пе́рвое", "пе́рвый", "1."), "пе́рвого", 7, True, False, True, 1450, "bar", 9,
         ("тре́тье", "тре́тий", "трина́дцатое", 13, 3),
         ("За́втра в пять часо́в утра́.", "Morgen um fünf Uhr früh."), "ohne"),
 auftrag("nn", "m", "z5", ("деся́тое", "деся́тый", "10."), "деся́того", 8, False, True, True, 1900, "karte", 5,
         ("оди́ннадцатое", "оди́ннадцатый", "пе́рвое", 1, 11),
         ("Сего́дня в оди́ннадцать часо́в ве́чера.", "Heute um elf Uhr abends."), "milch"),
 auftrag("yar", "f", "z6", ("тре́тье", "тре́тий", "3."), "тре́тьего", 9, True, True, False, 1200, "bar", 2,
         ("восемна́дцатое", "восемна́дцатый", "восьмо́е", 8, 18),
         ("Сего́дня в де́вять часо́в ве́чера.", "Heute um neun Uhr abends."), "zitrone"),
 auftrag("vlad", "m", "z7", ("двадца́тое", "двадца́тый", "20."), "двадца́того", 10, False, True, True, 4900, "karte", 10,
         ("пе́рвое", "пе́рвый", "оди́ннадцатое", 11, 1),
         ("Че́рез шесть дней! Э́то Транссиби́рская магистра́ль.", "In sechs Tagen! Das ist die Transsibirische Eisenbahn."), "zucker"),
]

szenen = {
 "fahrkarte": {
  "titel": "Fahrkarte", "zettel_titel": "Dein Auftrag", "bilet_drucken": True,
  "geschafft": "Fahrkarte gekauft – gute Reise!",
  "start": "ziel",
  "knoten": {
   "ziel": {"sprecher": "kassirsha", "text": "Здра́вствуйте! Слу́шаю вас.", "de": "Guten Tag! Was kann ich für Sie tun?", "feld": "ziel", "weiter": "datum"},
   "datum": {"sprecher": "kassirsha", "text": "На како́е число́?", "de": "Für welches Datum?", "feld": "datum", "weiter": "richtung"},
   "richtung": {"sprecher": "kassirsha", "text": "В одну́ сто́рону и́ли туда́ и обра́тно?", "de": "Einfach oder hin und zurück?", "feld": "richtung", "weiter": "klasse"},
   "klasse": {"sprecher": "kassirsha", "text": "Купе́ и́ли плацка́рт?", "de": "Abteil oder offener Schlafwagen?", "feld": "klasse", "weiter": "polka"},
   "polka": {"sprecher": "kassirsha", "text": "Ве́рхнее и́ли ни́жнее ме́сто?", "de": "Oberes oder unteres Bett?", "feld": "polka", "weiter": "zahlart"},
   "zahlart": {"sprecher": "kassirsha", "text": "Как бу́дете плати́ть: нали́чными и́ли ка́ртой?", "de": "Wie zahlen Sie: bar oder mit Karte?",
     "optionen": [
       {"text": "Нали́чными.", "de": "Bar.", "zahlart": "bar", "weiter": "summe"},
       {"text": "Ка́ртой.", "de": "Mit Karte.", "zahlart": "karte", "weiter": "summe"}]},
   "summe": {"sprecher": "kassirsha", "text": "С вас {summe}.", "de": "Das macht {summe_de}.", "aktion": "bezahlen", "weiter": "drucken"},
   "drucken": {"sprecher": "kassirsha", "text": "Вот ваш биле́т. По́езд отправля́ется в {zeit_ru} {vom_gleis} пути́.",
     "de": "Hier ist Ihre Fahrkarte. Der Zug fährt um {zeit} Uhr von Gleis {weg} ab.", "aktion": "drucken",
     "optionen": [
       {"text": "Спаси́бо! До свида́ния!", "de": "Danke! Auf Wiedersehen!", "ende": True},
       {"text": "Пожа́луйста!", "de": "Bitte!", "hinweis": "Du bekommst etwas – also bedankst du dich: Спаси́бо!"}]},
  }},
 "zug": {
  "titel": "Im Zug", "zettel_titel": "Deine Fahrt",
  "geschafft": "Du sitzt im Zug – счастли́вого пути́!",
  "danach": {"modul": "poezd", "knopf": "🚆 Einsteigen – в ваго́н", "ru": "Я сажу́сь в по́езд.", "de": "Ich steige in den Zug."},
  "start": "bahnsteig",
  "knoten": {
   "bahnsteig": {"sprecher": "erzaehler", "text": "Вы на платфо́рме. Ваш по́езд уже́ стои́т.", "de": "Sie sind auf dem Bahnsteig. Ihr Zug steht schon da.", "pause": 400, "weiter": "kontrolle"},
   "kontrolle": {"sprecher": "provodnitsa", "text": "Здра́вствуйте! Ваш биле́т и па́спорт, пожа́луйста.", "de": "Guten Tag! Ihre Fahrkarte und Ihren Pass, bitte.",
     "optionen": [
       {"text": "Вот, пожа́луйста.", "de": "Hier, bitte.", "weiter": "bestaetigen"},
       {"text": "Вот мой биле́т в теа́тр.", "de": "Hier ist meine Theaterkarte.", "hinweis": "Das ist eine Theaterkarte – gefragt sind Fahrkarte und Pass."},
       {"text": "Спаси́бо, не на́до.", "de": "Danke, nicht nötig.", "hinweis": "Damit lehnst du ab – die Schaffnerin will Fahrkarte und Pass sehen."}]},
   "bestaetigen": {"sprecher": "provodnitsa", "text": "Вы е́дете до {gen}?", "de": "Sie fahren bis {stadt_de}?", "feld": "bestaetigen", "weiter": "mesto"},
   "mesto": {"sprecher": "provodnitsa", "text": "Како́е у вас ме́сто?", "de": "Welchen Platz haben Sie?", "feld": "mesto_nr", "weiter": "tee"},
   "tee": {"sprecher": "provodnitsa", "text": "Проходи́те. Чай бу́дете?", "de": "Bitte einsteigen. Möchten Sie Tee?", "feld": "tee", "weiter": "frage"},
   "frage": {"sprecher": "erzaehler", "text": "Вы хоти́те знать, когда́ по́езд прие́дет.", "de": "Sie möchten wissen, wann der Zug ankommt.",
     "optionen": [
       {"text": "Скажи́те, пожа́луйста, когда́ мы прие́дем {akk}?", "de": "Sagen Sie bitte, wann wir in {stadt_de} ankommen.", "weiter": "ankunft"},
       {"text": "Скажи́те, пожа́луйста, где мы прие́дем {akk}?", "de": "Sagen Sie bitte, wo wir in {stadt_de} ankommen.", "hinweis": "где heißt „wo“. „Wann“ heißt когда́."},
       {"text": "Скажи́те, пожа́луйста, когда́ мы прие́дем {praep}?", "de": "Sagen Sie bitte, wann wir in {stadt_de} ankommen.", "hinweis": "Wohin? Nach прие́хать steht в + Akkusativ: {akk}."}]},
   "ankunft": {"sprecher": "provodnitsa", "text": "{ankunft}", "de": "{ankunft_de}", "weiter": "gute_reise"},
   "gute_reise": {"sprecher": "provodnitsa", "text": "Счастли́вого пути́!", "de": "Gute Reise!",
     "optionen": [
       {"text": "Спаси́бо!", "de": "Danke!", "ende": True},
       {"text": "Счастли́вого пути́!", "de": "Gute Reise!", "hinweis": "Das wünscht dir die Schaffnerin – du bedankst dich einfach: Спаси́бо!"},
       {"text": "До́брое у́тро!", "de": "Guten Morgen!", "hinweis": "Das ist eine Begrüßung. Hier bedankst du dich: Спаси́бо!"}]},
  }},
}

# Das Drumherum der 3D-Halle und des Bahnsteigs (module/vokzal/raum3d*.js: k.zone('<id>', …), Boden: boden: 'pol' bzw. 'perron').
# Jedes Ding und jede Fläche hat einen Namen – auch Boden, Wand, Decke, Lampen, Fenster, Schienen, Himmel.
# (id, Russisch, Deutsch, Genus, Beispielsatz, Hinweis)
U = [
 # Halle
 ("pol", "пол", "der Boden, der Fußboden", "m", "Пол в за́ле чи́стый.", "на полу́ – auf dem Boden (Sonderendung -у)"),
 ("stena", "стена́", "die Wand", "f", "Стена́ высо́кая.", "на стене́ – an der Wand"),
 ("potolok", "потоло́к", "die Decke", "m", "Ла́мпы вися́т под потолко́м.", "на потолке́ – an der Decke (das о fällt aus)"),
 ("lyustra", "лю́стра", "der Kronleuchter", "f", "В за́ле виси́т больша́я лю́стра.", None),
 ("okno", "окно́", "das Fenster", "n", "В за́ле больши́е о́кна.", "Mehrzahl: о́кна – die Betonung wandert nach vorn"),
 ("dver", "дверь", "die Tür", "f", "Дверь в зал откры́та.", "weiblich, obwohl auf -ь: э́та дверь"),
 ("vykhod", "вы́ход", "der Ausgang", "m", "Вы́ход в го́род – напра́во.", "на вы́ходе – am Ausgang (Schild: ВЫХОД В ГОРОД)"),
 ("arka", "а́рка", "der Torbogen, der Durchgang", "f", "Че́рез а́рку мо́жно пройти́ на перро́н.", None),
 ("ukazatel", "указа́тель", "der Wegweiser", "m", "Указа́тель пока́зывает доро́гу к поезда́м.", "endet auf -ь und ist männlich (Plural: указа́тели)"),
 ("okoshko", "око́шко", "das Schalterfenster", "n", "В око́шке продаю́т биле́ты.", "Verkleinerungsform von окно́ – das kleine Fenster"),
 ("kolonna", "коло́нна", "die Säule", "f", "Коло́нна стои́т в за́ле.", None),
 ("gromkogovoritel", "громкоговори́тель", "der Lautsprecher", "m", "Из громкоговори́теля слы́шен го́лос.", "endet auf -ь und ist männlich; из + Genitiv: из громкоговори́теля"),
 ("urna", "у́рна", "der Abfalleimer", "f", "У́рна стои́т у скаме́йки.", "му́сор – der Müll"),
 ("chemodan", "чемода́н", "der Koffer", "m", "Чемода́н тяжёлый.", "с чемода́ном – mit dem Koffer"),
 ("sumka", "су́мка", "die Tasche", "f", "Су́мка лежи́т на скаме́йке.", None),
 ("passazhirka", "пассажи́рка", "die Reisende", "f", "Пассажи́рка ждёт по́езд.", "männlich: пассажи́р"),
 ("kiosk", "кио́ск", "der Kiosk", "m", "В кио́ске продаю́т чай и пирожки́.", "в кио́ске – im Kiosk"),
 ("prodavshchitsa", "продавщи́ца", "die Verkäuferin", "f", "Продавщи́ца продаёт чай и пирожки́.", "männlich: продаве́ц"),
 ("samovar", "самова́р", "der Samowar", "m", "На столе́ стои́т самова́р.", None),
 ("rastenie", "расте́ние", "die Pflanze", "n", "Расте́ние стои́т у окна́.", "Mehrzahl: расте́ния"),
 ("plakat", "плака́т", "das Plakat", "m", "На плака́те нарисо́ван по́езд.", None),
 ("zal_ozhidaniya", "зал ожида́ния", "der Wartesaal", "m", "В за́ле ожида́ния тепло́.", "Das zweite Wort steht im Genitiv: зал ожида́ния"),
 ("karta", "ка́рта", "die Landkarte", "f", "На ка́рте мо́жно найти́ Москву́.", "Streckenkarte an der Wand; ка́рта heißt auch die Spielkarte"),
 # Bahnsteig
 ("perron", "перро́н", "der Bahnsteig (draußen, der Boden)", "m", "Перро́н широ́кий и чи́стый.", "bedeutet dasselbe wie платфо́рма"),
 ("naves", "наве́с", "das Vordach", "m", "Наве́с защища́ет от дождя́.", None),
 ("stolb", "столб", "der Pfosten, der Mast", "m", "Теле́жка стои́т у столба́.", "Plural: столбы́"),
 ("fonar", "фона́рь", "die Laterne", "m", "Фона́рь гори́т но́чью.", "endet auf -ь und ist männlich"),
 ("relsy", "ре́льсы", "die Schienen", "pl", "Ре́льсы блестя́т на со́лнце.", "Einzahl: рельс (männlich)"),
 ("nebo", "не́бо", "der Himmel", "n", "Не́бо си́нее.", None),
 ("koleso", "колесо́", "das Rad", "n", "Колесо́ по́езда большо́е.", "Mehrzahl: колёса – die Betonung wandert"),
 ("nomer", "но́мер", "die Nummer", "m", "Ваго́н но́мер семь.", "ваго́н но́мер семь – die Zahl bleibt im Nominativ; Mehrzahl: номера́"),
 ("telezhka", "теле́жка", "der Gepäckkarren", "f", "Теле́жка с чемода́нами стои́т у ваго́на.", None),
 ("golub", "го́лубь", "die Taube", "m", "Го́лубь сиди́т на наве́се.", "endet auf -ь und ist männлich; Mehrzahl: го́луби"),
]

# Übersetzung der falschen Antworten der Durchsagen (nach Text; gleicher Text = gleiche Bedeutung)
FALSCH_DE = {
 "На по́езд но́мер пять.": "Auf Zug Nummer fünf.", "На по́езд но́мер двух.": "Auf Zug Nummer zwei.",
 "На пе́рвом путе́.": "Auf dem ersten Gleis.", "В пе́рвом пути́.": "Auf dem ersten Gleis.",
 "Пять мину́ты.": "Fünf Minuten.", "Пятна́дцать мину́т.": "Fünfzehn Minuten.",
 "Пассажи́ров.": "Die Fahrgäste.", "Провожа́ющие.": "Die Begleitpersonen.",
 "С пя́того пути́.": "Von Gleis fünf.", "С девя́того путь.": "Von Gleis neun.", "С девя́того пути́.": "Von Gleis neun.",
 "С пя́тый пути́.": "Von Gleis fünf.",
 "На со́рок мину́ты.": "Vierzig Minuten.", "На четы́рнадцать мину́т.": "Vierzehn Minuten.",
 "До Каза́ни.": "Bis Kasan.", "Из Со́чи.": "Aus Sotschi.",
 "Он опа́здывает.": "Er hat Verspätung.", "Она́ отменена́.": "Er ist gestrichen.",
 "Из-за плохо́й пого́ды.": "Wegen schlechten Wetters.", "По техни́ческие причи́ны.": "Aus technischen Gründen.",
 "Нет, он опа́здывает.": "Nein, er hat Verspätung.", "Да, по расписа́ние.": "Ja, pünktlich.",
 "В шестна́дцать пятна́дцать.": "Um sechzehn Uhr fünfzehn.", "На шестна́дцать три́дцать.": "Um sechzehn Uhr dreißig.",
 "На шесто́й путь.": "Auf Gleis sechs.", "На седьмо́м пути́.": "Auf Gleis sieben.",
 "С хвоста́ по́езда.": "Vom Ende des Zuges an.", "С голова́ по́езда.": "Vom Kopf des Zuges an.",
 "На второ́м пути́.": "Auf Gleis zwei.", "Со второ́го пути́.": "Von Gleis zwei.",
 "Подойти́ к кра́ю платфо́рмы.": "Zum Bahnsteigrand hintreten.", "Пойти́ на платфо́рму.": "Auf den Bahnsteig gehen.",
 "Свою́ вещь.": "Die eigene Sache.", "Свои́х дете́й.": "Die eigenen Kinder.",
 "Без присмо́тр.": "Ohne Aufsicht.", "Без присмо́тре.": "Ohne Aufsicht.",
 "В гла́вный зал вокза́ла.": "In die Haupthalle des Bahnhofs.", "В гла́вном за́ла вокза́ла.": "In der Haupthalle des Bahnhofs.",
 "По вто́рникам.": "Dienstags.", "Круглосу́точные.": "Die rund um die Uhr geöffneten (Adjektiv).",
 "Граждани́н Соколо́в.": "Herrn Sokolow.", "Гражда́нку Соколо́ву.": "Frau Sokolowa.",
 "В спра́вочное бюро́.": "In die Auskunft.", "У спра́вочное бюро́.": "An der Auskunft.",
 "На вокза́ла и в поезда́х.": "Am Bahnhof und in den Zügen.", "На вокза́ле и в по́езд.": "Am Bahnhof und in den Zügen.",
 "Есть.": "Essen.", "Спать.": "Schlafen.",
}

def frage(text, de, richtig, richtig_de, *falsch):
    return {"text": text, "de": de, "richtig": {"text": richtig, "de": richtig_de},
            "falsch": [{"text": t, "de": FALSCH_DE[t], "hinweis": h} for t, h in falsch]}

# Durchsagen am Bahnhof: Stufe „durchsagen“ (static/bausteine/durchsage.js) und Lautsprecher in der 3D-Halle.
# Die Schlüssel heißen wie beim Flughafen (fluege, gate); gate = Gleisnummer.
DURCHSAGEN = [
 dict(id="msk_posadka", flug="z1", status={"text": "ПОСАДКА"},
  ru="Уважа́емые пассажи́ры! Начина́ется поса́дка на по́езд но́мер два до Москвы́. По́езд стои́т на пе́рвом пути́.",
  de="Sehr geehrte Fahrgäste! Das Einsteigen in den Zug Nummer zwei nach Moskau beginnt. Der Zug steht auf dem ersten Gleis.",
  fragen=[
   frage("На како́й по́езд начина́ется поса́дка?", "Für welchen Zug beginnt das Einsteigen?",
         "На по́езд но́мер два.", "Auf Zug Nummer zwei.",
         ("На по́езд но́мер пять.", "пять = fünf. Angesagt war два – zwei."),
         ("На по́езд но́мер двух.", "Nach но́мер steht die Zahl im Nominativ: но́мер два.")),
   frage("Где стои́т по́езд?", "Wo steht der Zug?",
         "На пе́рвом пути́.", "Auf dem ersten Gleis.",
         ("На пе́рвом путе́.", "Der Präpositiv von путь ist пути́ (unregelmäßig), nicht путе́."),
         ("В пе́рвом пути́.", "Bei Gleisen steht на: на пе́рвом пути́. в пути́ heißt „unterwegs“.")),
  ]),
 dict(id="spb_otpravlenie", flug="z2", status={"text": "ОТПРАВЛЯЕТСЯ"},
  ru="Внима́ние! До отправле́ния по́езда но́мер восемна́дцать до Санкт-Петербу́рга остаётся пять мину́т. Провожа́ющих про́сим вы́йти из ваго́нов.",
  de="Achtung! Bis zur Abfahrt des Zuges Nummer achtzehn nach Sankt Petersburg bleiben noch fünf Minuten. Begleitpersonen bitten wir, aus den Waggons zu steigen.",
  fragen=[
   frage("Ско́лько мину́т остаётся до отправле́ния?", "Wie viele Minuten bleiben bis zur Abfahrt?",
         "Пять мину́т.", "Fünf Minuten.",
         ("Пять мину́ты.", "Nach пять steht der Genitiv Plural: пять мину́т."),
         ("Пятна́дцать мину́т.", "пятна́дцать = fünfzehn. Angesagt waren fünf Minuten: пять мину́т.")),
   frage("Кого́ про́сят вы́йти из ваго́нов?", "Wen bittet man, aus den Waggons zu steigen?",
         "Провожа́ющих.", "Die Begleitpersonen.",
         ("Пассажи́ров.", "Gemeint sind nicht die Reisenden, sondern die Begleitpersonen: провожа́ющих."),
         ("Провожа́ющие.", "Belebt im Akkusativ wie im Genitiv: провожа́ющих (кого́?).")),
  ]),
 dict(id="kazan_put", flug="z3", status={"text": "ПУТЬ ИЗМЕНЁН", "gate": 9},
  ru="Внима́ние! По́езд но́мер сто два до Каза́ни отпра́вится с девя́того пути́, а не с пя́того.",
  de="Achtung! Der Zug Nummer hundertzwei nach Kasan fährt von Gleis neun ab, nicht von Gleis fünf.",
  fragen=[
   frage("С како́го пути́ отпра́вится по́езд до Каза́ни?", "Von welchem Gleis fährt der Zug nach Kasan ab?",
         "С девя́того пути́.", "Von Gleis neun.",
         ("С пя́того пути́.", "Das ist das alte Gleis. Neu ist es: с девя́того пути́."),
         ("С девя́того путь.", "Nach с steht der Genitiv: пути́.")),
   frage("С како́го пути́ отправля́лся по́езд ра́ньше?", "Von welchem Gleis fuhr der Zug früher ab?",
         "С пя́того пути́.", "Von Gleis fünf.",
         ("С девя́того пути́.", "Das ist das neue Gleis: с девя́того пути́."),
         ("С пя́тый пути́.", "Nach с steht der Genitiv: пя́того пути́ (Ordnungszahl).")),
  ]),
 dict(id="sochi_opozdanie", flug="z4", status={"text": "ОПАЗДЫВАЕТ НА 40 МИН", "zeit": "13:30"},
  ru="Уважа́емые пассажи́ры! По́езд но́мер пятьдеся́т во́семь до Со́чи опа́здывает на со́рок мину́т. Прино́сим извине́ния за неудо́бства.",
  de="Sehr geehrte Fahrgäste! Der Zug Nummer achtundfünfzig nach Sotschi hat vierzig Minuten Verspätung. Wir bitten um Entschuldigung für die Unannehmlichkeiten.",
  fragen=[
   frage("На ско́лько мину́т опа́здывает по́езд до Со́чи?", "Um wie viele Minuten hat der Zug nach Sotschi Verspätung?",
         "На со́рок мину́т.", "Vierzig Minuten.",
         ("На со́рок мину́ты.", "Nach 40 steht der Genitiv Plural: со́рок мину́т."),
         ("На четы́рнадцать мину́т.", "четы́рнадцать = vierzehn. Angesagt waren со́рок – vierzig.")),
   frage("До како́го го́рода идёт по́езд но́мер пятьдеся́т во́семь?", "Bis zu welcher Stadt fährt der Zug Nummer achtundfünfzig?",
         "До Со́чи.", "Bis Sotschi.",
         ("До Каза́ни.", "Nach Kasan fährt ein anderer Zug. Angesagt war: до Со́чи."),
         ("Из Со́чи.", "из Со́чи heißt „aus Sotschi“. Der Zug fährt dorthin: до Со́чи.")),
  ]),
 dict(id="nn_otmena", flug="z5", status={"text": "ОТМЕНЁН"},
  ru="Внима́ние! По́езд но́мер шестьдеся́т четы́ре до Ни́жнего Но́вгорода отменён по техни́ческим причи́нам.",
  de="Achtung! Der Zug Nummer vierundsechzig nach Nischni Nowgorod ist aus technischen Gründen gestrichen.",
  fragen=[
   frage("Что с по́ездом до Ни́жнего Но́вгорода?", "Was ist mit dem Zug nach Nischni Nowgorod?",
         "Он отменён.", "Er ist gestrichen.",
         ("Он опа́здывает.", "опа́здывает heißt „hat Verspätung“. Angesagt war отменён – er fällt aus."),
         ("Она́ отменена́.", "по́езд ist männlich: он отменён.")),
   frage("По каки́м причи́нам по́езд отменён?", "Aus welchen Gründen ist der Zug gestrichen?",
         "По техни́ческим причи́нам.", "Aus technischen Gründen.",
         ("Из-за плохо́й пого́ды.", "Das heißt „wegen schlechten Wetters“. Angesagt waren technische Gründe: по техни́ческим причи́нам."),
         ("По техни́ческие причи́ны.", "по + Dativ Plural: по техни́ческим причи́нам.")),
  ]),
 dict(id="yar_vovremya", flug="z6", status={"text": "ПО РАСПИСАНИЮ"},
  ru="Уважа́емые пассажи́ры! По́езд но́мер се́мьдесят шесть до Яросла́вля отпра́вится по расписа́нию, в шестна́дцать три́дцать.",
  de="Sehr geehrte Fahrgäste! Der Zug Nummer sechsundsiebzig nach Jaroslawl fährt planmäßig um sechzehn Uhr dreißig ab.",
  fragen=[
   frage("Идёт ли по́езд до Яросла́вля по расписа́нию?", "Fährt der Zug nach Jaroslawl planmäßig?",
         "Да, по расписа́нию.", "Ja, pünktlich.",
         ("Нет, он опа́здывает.", "Angesagt war: по расписа́нию – er ist pünktlich."),
         ("Да, по расписа́ние.", "по + Dativ: по расписа́нию.")),
   frage("Во ско́лько отпра́вится по́езд до Яросла́вля?", "Um wie viel Uhr fährt der Zug nach Jaroslawl ab?",
         "В шестна́дцать три́дцать.", "Um sechzehn Uhr dreißig.",
         ("В шестна́дцать пятна́дцать.", "Angesagt war 16:30 – шестна́дцать три́дцать."),
         ("На шестна́дцать три́дцать.", "Uhrzeiten stehen mit в: в шестна́дцать три́дцать.")),
  ]),
 dict(id="vlad_podacha", flug="z7", status={"text": "ПОДАЁТСЯ"},
  ru="Уважа́емые пассажи́ры! На седьмо́й путь подаётся по́езд но́мер оди́н до Владивосто́ка. Нумера́ция ваго́нов начина́ется с головы́ по́езда.",
  de="Sehr geehrte Fahrgäste! Auf das siebte Gleis wird der Zug Nummer eins nach Wladiwostok bereitgestellt. Die Nummerierung der Waggons beginnt am Kopf des Zuges.",
  fragen=[
   frage("На како́й путь подаётся по́езд?", "Auf welches Gleis wird der Zug bereitgestellt?",
         "На седьмо́й путь.", "Auf Gleis sieben.",
         ("На шесто́й путь.", "шесто́й = sechster. Angesagt war седьмо́й – der siebte."),
         ("На седьмо́м пути́.", "Wohin? на + Akkusativ: на седьмо́й путь. На + Präpositiv (wo?) passt hier nicht.")),
   frage("С чего́ начина́ется нумера́ция ваго́нов?", "Womit beginnt die Nummerierung der Waggons?",
         "С головы́ по́езда.", "Vom Kopf des Zuges an (vorn).",
         ("С хвоста́ по́езда.", "Das ist das Ende des Zuges. Angesagt war голова́ – der Kopf."),
         ("С голова́ по́езда.", "с + Genitiv: с головы́ по́езда.")),
  ]),
 dict(id="pribytie",
  ru="Внима́ние! На второ́й путь прибыва́ет по́езд из Ми́нска. Бу́дьте осторо́жны: отойди́те от кра́я платфо́рмы.",
  de="Achtung! Auf das zweite Gleis kommt der Zug aus Minsk. Seien Sie vorsichtig: treten Sie vom Bahnsteigrand zurück.",
  fragen=[
   frage("Куда́ прибыва́ет по́езд из Ми́нска?", "Auf welches Gleis kommt der Zug aus Minsk?",
         "На второ́й путь.", "Auf Gleis zwei.",
         ("На второ́м пути́.", "Wohin? на + Akkusativ: на второ́й путь. На второ́м пути́ wäre „auf dem Gleis“ (wo?)."),
         ("Со второ́го пути́.", "со второ́го пути́ heißt „von Gleis zwei“ – so fährt ein Zug ab. Dieser Zug kommt an: на второ́й путь.")),
   frage("Что на́до сде́лать пассажи́рам?", "Was sollen die Fahrgäste tun?",
         "Отойти́ от кра́я платфо́рмы.", "Vom Bahnsteigrand zurücktreten.",
         ("Подойти́ к кра́ю платфо́рмы.", "подойти́ heißt herantreten. Angesagt war отойти́ – zurücktreten."),
         ("Пойти́ на платфо́рму.", "пойти́ на платфо́рму = auf den Bahnsteig gehen. Angesagt war: отойти́ от кра́я – vom Rand zurücktreten.")),
  ]),
 dict(id="veshchi",
  ru="Уважа́емые пассажи́ры! Не оставля́йте свои́ ве́щи без присмо́тра.",
  de="Sehr geehrte Fahrgäste! Lassen Sie Ihre Sachen nicht unbeaufsichtigt.",
  fragen=[
   frage("Что нельзя́ оставля́ть без присмо́тра?", "Was darf man nicht unbeaufsichtigt lassen?",
         "Свои́ ве́щи.", "Die eigenen Sachen.",
         ("Свою́ вещь.", "свою́ вещь = die eigene Sache (Einzahl). Angesagt war die Mehrzahl: свои́ ве́щи."),
         ("Свои́х дете́й.", "свои́х дете́й = die eigenen Kinder. Angesagt waren die Sachen: свои́ ве́щи.")),
   frage("Без чего́ нельзя́ оставля́ть ве́щи?", "Ohne was darf man die Sachen nicht lassen?",
         "Без присмо́тра.", "Ohne Aufsicht.",
         ("Без присмо́тр.", "Nach без steht der Genitiv: присмо́тра."),
         ("Без присмо́тре.", "без + Genitiv: присмо́тра. Der Präpositiv passt nur nach в und на.")),
  ]),
 dict(id="kassy",
  ru="Биле́тные ка́ссы нахо́дятся в гла́вном за́ле вокза́ла. Ка́ссы рабо́тают круглосу́точно.",
  de="Die Fahrkartenschalter befinden sich in der Haupthalle des Bahnhofs. Die Schalter sind rund um die Uhr geöffnet.",
  fragen=[
   frage("Где нахо́дятся биле́тные ка́ссы?", "Wo befinden sich die Fahrkartenschalter?",
         "В гла́вном за́ле вокза́ла.", "In der Haupthalle des Bahnhofs.",
         ("В гла́вный зал вокза́ла.", "Wo? в + Präpositiv: в гла́вном за́ле. В + Akkusativ wäre „wohin“."),
         ("В гла́вном за́ла вокза́ла.", "Präpositiv von зал: в за́ле, nicht за́ла.")),
   frage("Когда́ рабо́тают ка́ссы?", "Wann sind die Schalter geöffnet?",
         "Круглосу́точно.", "Rund um die Uhr.",
         ("По вто́рникам.", "Angesagt war круглосу́точно – rund um die Uhr."),
         ("Круглосу́точные.", "Das ist das Adjektiv. Die Antwort auf „Wann?“ ist das Adverb: круглосу́точно.")),
  ]),
 dict(id="vstrecha",
  ru="Граждани́н Соколо́в, прибы́вший из Каза́ни! Вас ожида́ют у спра́вочного бюро́.",
  de="Herr Sokolow, angekommen aus Kasan! Sie werden an der Auskunft erwartet.",
  fragen=[
   frage("Кого́ ожида́ют у спра́вочного бюро́?", "Wen erwartet man am Auskunftsbüro?",
         "Граждани́на Соколо́ва.", "Herrn Sokolow (граждани́н = Bürger, amtliche Anrede).",
         ("Граждани́н Соколо́в.", "ожида́ть verlangt den Akkusativ (Кого́?). Bei belebten männlichen Wörtern ist er wie der Genitiv: граждани́на Соколо́ва."),
         ("Гражда́нку Соколо́ву.", "гражда́нка Соколо́ва wäre eine Frau. Gemeint ist ein Mann: граждани́на Соколо́ва.")),
   frage("Где вас ожида́ют?", "Wo erwartet man Sie?",
         "У спра́вочного бюро́.", "An der Auskunft.",
         ("В спра́вочное бюро́.", "Wo? → у + Genitiv: у спра́вочного бюро́. В + Akkusativ wäre „wohin“."),
         ("У спра́вочное бюро́.", "у verlangt den Genitiv: у спра́вочного бюро́. бюро́ bleibt unverändert.")),
  ]),
 dict(id="kurenie",
  ru="Уважа́емые пассажи́ры! На вокза́ле и в поезда́х кури́ть запрещено́.",
  de="Sehr geehrte Fahrgäste! Im Bahnhof und in den Zügen ist Rauchen verboten.",
  fragen=[
   frage("Где нельзя́ кури́ть?", "Wo darf man nicht rauchen?",
         "На вокза́ле и в поезда́х.", "Am Bahnhof und in den Zügen.",
         ("На вокза́ла и в поезда́х.", "Wo? на + Präpositiv: на вокза́ле."),
         ("На вокза́ле и в по́езд.", "Wo? в + Präpositiv Plural: в поезда́х.")),
   frage("Что запрещено́?", "Was ist verboten?",
         "Кури́ть.", "Rauchen.",
         ("Есть.", "есть = essen. Verboten ist кури́ть – rauchen."),
         ("Спать.", "спать = schlafen. Verboten ist кури́ть – rauchen.")),
  ]),
]

inhalt = {
  "entdecken_hinweis": "Was gibt es am Bahnhof? Tippe auf den Zug, die Kasse, die Uhr …",
  "umgebung": [dict(id=i, ru=ru, de=de, genus=g, satz=satz, **({"hinweis": h} if h else {}))
               for i, ru, de, g, satz, h in U],
  "durchsagen": {
    "titel": "ОТПРАВЛЕНИЕ", "titel_de": "Abfahrt",
    "stufe_titel": "Durchsagen am Bahnhof",
    "spalten": ["Вре́мя", "По́езд", "Куда́", "Путь", "Примеча́ние"],
    "klassen": {"ОПАЗДЫВАЕТ НА 20 МИН": "spaet", "ОПАЗДЫВАЕТ НА 15 МИН": "spaet", "ОПАЗДЫВАЕТ НА 40 МИН": "spaet",
                "ОТМЕНЁН": "aus", "ПОСАДКА": "los", "ОТПРАВЛЯЕТСЯ": "los", "ПОДАЁТСЯ": "los", "ПУТЬ ИЗМЕНЁН": "neu"},
    "stimme_ersatz": [],
    "fluege": [dict(id=z["id"], nr=z["nr"], ziel=z["ziel"], zeit=z["zeit"], gate=z["weg"], status=z["status"])
               for z in fahrplan["zuege"]],
    "ansagen": [{k: v for k, v in d.items() if v is not None} for d in DURCHSAGEN],
  },
  "woerter": [dict(id=i, ru=ru, de=de, genus=g, hotspot="hs-" + i, satz=satz, hinweis=h, **({"de_zahl": "sg"} if i == "chasy" else {}))
              for i, ru, de, g, satz, h in W],
  "fahrplan": fahrplan,
  "wege": wege_fragen(),
  "kasus": kasus(),
  "reise": {
    "neu_knopf": "Neue Reise →",
    "figuren": {
      "kassirsha": {"name": "Касси́рша", "stimme": "weiblich", "blase": {"x": 0.11, "y": 0.5}},
      "provodnitsa": {"name": "Проводни́ца", "stimme": "weiblich", "blase": {"x": 0.7, "y": 0.66, "seite": "links"}},
      "erzaehler": {"name": "", "stimme": "erzaehler", "blase": {"x": 0.47, "y": 0.2}},
    },
    "reisende": R,
    "szenen": szenen,
  },
}
json.dump(modul, open(os.path.join(B, "modul.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
json.dump(inhalt, open(os.path.join(B, "inhalt.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(R), "Fahraufträge,", len(fahrplan["fragen"]), "Tafel-Fragen,", len(W), "Wörter")
