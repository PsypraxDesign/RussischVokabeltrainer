"""Stufe „Fälle am Bahnhof“ (Baustein static/bausteine/kasus.js): welcher Fall nach welcher Wendung?

Sechs Themen mit Lückensätzen – von … nach, Gleis, Uhrzeit, Verspätung, Wagen und Platz, an der Kasse – und ein
gemischter Schritt. Jede Aufgabe: Satz mit Lücke (…), deutsche Übersetzung, richtige Form mit Erklärung (zuerst der
Fall und warum: „Genitiv, denn: woher?“), falsche Formen mit Übersetzung und Hinweis.
Eingebunden von werkzeuge/vokzal_inhalt.py → module/vokzal/inhalt.json, Block „kasus“.
Prüfen: python werkzeuge/vokzal_kasus.py (zählt und listet alle Sätze).
"""

# ------------------------------------------------------------------ Formen
# Städte: Nominativ, Genitiv, Akkusativ, Präpositiv, deutsch, Endung im Genitiv, Endung im Akkusativ
# (Со́чи ändert sich nie – deshalb nicht dabei)
ORTE = [
    ("Москва́", "Москвы́", "Москву́", "Москве́", "Moskau", "weiblich auf -а → -ы", "weiblich auf -а → -у"),
    ("Каза́нь", "Каза́ни", "Каза́нь", "Каза́ни", "Kasan", "weiblich auf -ь → -и", "weiblich auf -ь: bleibt gleich"),
    ("Яросла́вль", "Яросла́вля", "Яросла́вль", "Яросла́вле", "Jaroslawl", "männlich auf -ь → -я", "männliche Sache: bleibt gleich"),
    ("Санкт-Петербу́рг", "Санкт-Петербу́рга", "Санкт-Петербу́рг", "Санкт-Петербу́рге", "St. Petersburg", "männlich: + -а", "männliche Sache: bleibt gleich"),
    ("Екатеринбу́рг", "Екатеринбу́рга", "Екатеринбу́рг", "Екатеринбу́рге", "Jekaterinburg", "männlich: + -а", "männliche Sache: bleibt gleich"),
    ("Тверь", "Твери́", "Тверь", "Твери́", "Twer", "weiblich auf -ь → -и", "weiblich auf -ь: bleibt gleich"),
    ("Сама́ра", "Сама́ры", "Сама́ру", "Сама́ре", "Samara", "weiblich auf -а → -ы", "weiblich auf -а → -у"),
    ("Берли́н", "Берли́на", "Берли́н", "Берли́не", "Berlin", "männlich: + -а", "männliche Sache: bleibt gleich"),
]

# Ordnungszahlen, männlich: Nominativ (= Akkusativ bei Sachen), Genitiv, Präpositiv
ORD = {
    1: ("пе́рвый", "пе́рвого", "пе́рвом"), 2: ("второ́й", "второ́го", "второ́м"), 3: ("тре́тий", "тре́тьего", "тре́тьем"),
    4: ("четвёртый", "четвёртого", "четвёртом"), 5: ("пя́тый", "пя́того", "пя́том"), 6: ("шесто́й", "шесто́го", "шесто́м"),
    7: ("седьмо́й", "седьмо́го", "седьмо́м"), 8: ("восьмо́й", "восьмо́го", "восьмо́м"), 9: ("девя́тый", "девя́того", "девя́том"),
}
# weiblich (платфо́рма): Nominativ, Akkusativ, Genitiv = Präpositiv
ORD_F = {1: ("пе́рвая", "пе́рвую", "пе́рвой"), 2: ("втора́я", "втору́ю", "второ́й"), 3: ("тре́тья", "тре́тью", "тре́тьей")}
GRUND = {1: "оди́н", 2: "два", 3: "три", 4: "четы́ре", 5: "пять", 6: "шесть", 7: "семь", 8: "во́семь", 9: "де́вять"}

# Minuten im Akkusativ (nach на / че́рез): richtige Form, Regel, zwei falsche Formen mit Hinweis
MINUTEN = {
    1: ("одну́ мину́ту", "мину́та ist weiblich: одна́ мину́та → Akkusativ одну́ мину́ту.",
        [("одна́ мину́та", "Nach на / че́рез steht der Akkusativ: одна́ мину́та → одну́ мину́ту."),
         ("одну́ мину́т", "Nach 1 bleibt мину́та im Singular: одну́ мину́ту.")]),
    2: ("две мину́ты", "Nach 2, 3, 4 steht der Genitiv Singular; мину́та ist weiblich, also две: две мину́ты.",
        [("два мину́ты", "мину́та ist weiblich: „zwei“ heißt hier две, nicht два."),
         ("две мину́т", "Nach 2, 3, 4 steht der Genitiv Singular: две мину́ты.")]),
    5: ("пять мину́т", "Ab 5 steht der Genitiv Plural: пять мину́т.",
        [("пять мину́ты", "Ab 5 steht der Genitiv Plural: пять мину́т."),
         ("пять мину́ту", "Ab 5 steht der Genitiv Plural: пять мину́т.")]),
    10: ("де́сять мину́т", "Ab 5 steht der Genitiv Plural: де́сять мину́т.",
         [("де́сять мину́ты", "Ab 5 steht der Genitiv Plural: де́сять мину́т."),
          ("де́сять мину́та", "Ab 5 steht der Genitiv Plural: де́сять мину́т.")]),
    15: ("пятна́дцать мину́т", "11 bis 19 gehen wie ab 5: Genitiv Plural – пятна́дцать мину́т.",
         [("пятна́дцать мину́ты", "11 bis 19 gehen wie ab 5: Genitiv Plural – пятна́дцать мину́т."),
          ("пятна́дцать мину́ту", "11 bis 19 gehen wie ab 5: Genitiv Plural – пятна́дцать мину́т.")]),
    20: ("два́дцать мину́т", "Bei 20 entscheidet die Null wie bei 5: Genitiv Plural – два́дцать мину́т.",
         [("два́дцать мину́ты", "Bei 20 entscheidet die Null wie bei 5: Genitiv Plural – два́дцать мину́т."),
          ("два́дцать мину́ту", "Bei 20 entscheidet die Null wie bei 5: Genitiv Plural – два́дцать мину́т.")]),
    21: ("два́дцать одну́ мину́ту", "Es zählt die letzte Zahl: …одну́ → мину́ту im Singular (Akkusativ).",
         [("два́дцать одну́ мину́т", "Es zählt die letzte Zahl: …одну́ → мину́ту im Singular."),
          ("два́дцать одна́ мину́та", "Nach на / че́рез steht der Akkusativ: одна́ мину́та → одну́ мину́ту.")]),
    22: ("два́дцать две мину́ты", "Es zählt die letzte Zahl: …две → Genitiv Singular мину́ты.",
         [("два́дцать две мину́т", "Es zählt die letzte Zahl: …две → Genitiv Singular мину́ты."),
          ("два́дцать два мину́ты", "мину́та ist weiblich: …две, nicht …два.")]),
    40: ("со́рок мину́т", "Bei 40 entscheidet die Null wie bei 5: Genitiv Plural – со́рок мину́т.",
         [("со́рок мину́ты", "Bei 40 entscheidet die Null wie bei 5: Genitiv Plural – со́рок мину́т."),
          ("со́рок мину́та", "Bei 40 entscheidet die Null wie bei 5: Genitiv Plural – со́рок мину́т.")]),
}


def minuten_de(n):
    return f"{n} Minute" if n == 1 else f"{n} Minuten"


def gross(t):
    return t[0].upper() + t[1:]


AUFGABEN = []


def A(schritt, text, de, richtig, richtig_de, erkl, falsch, vor=None, anzeige=None):
    """Eine Aufgabe. text mit Lücke „…“; falsch = [(text, de, hinweis)]; vor = (Satz der Durchsage/Kassiererin, de)."""
    assert text.count("…") == 1, text
    satz = text.replace("…", richtig)
    if text.startswith("…"):
        satz = gross(satz)
    a = {"schritt": schritt, "text": text, "de": de,
         "richtig": {"text": richtig, "de": richtig_de, "satz": satz, "erklaerung": erkl},
         "falsch": [{"text": t, "de": d, "hinweis": h} for t, d, h in falsch]}
    # Eine Durchsage, die die Lösung schon enthält, verrät sie – dann nur ohne Durchsage
    if vor and richtig.rstrip(".").lower() not in vor[0].lower():
        a["vor"] = {"text": vor[0], "de": vor[1]}
    if anzeige:
        a["anzeige"] = anzeige
    AUFGABEN.append(a)


def tafel(zeit, nr, ziel, weg, status="ПО РАСПИСАНИЮ"):
    return {"art": "tafel", "zeit": zeit, "nr": nr, "ziel": ziel, "weg": weg, "status": status}


def ticket(wagen, platz="020", datum="05.05", zeit="10:25"):
    return {"art": "ticket", "von": "МОСКВА", "bis": "КАЗАНЬ", "datum": datum, "zeit": zeit, "wagen": f"{wagen:02d}", "platz": platz}


# ================================================================== 1. Von … nach
for nom, gen, akk, praep, de, end_gen, end_akk in ORTE:
    A("richtung", "Я е́ду …", f"Ich fahre nach {de}.", f"в {akk}.", f"nach {de}",
      f"Akkusativ, denn: wohin? в + Akkusativ. {nom} → в {akk} ({end_akk}).",
      [(f"в {praep}.", f"in {de} (wo?)", f"в {praep} heißt „in {de}“ – dort sein (wo? Präpositiv). Wer hinfährt, braucht wohin? → в + Akkusativ: в {akk}."),
       (f"из {gen}.", f"aus {de}", f"из + Genitiv heißt „aus“ (woher?). Gefragt ist das Ziel: в {akk}."),
       (f"{nom}.", f"{de} (ohne „nach“)", f"Ohne Präposition fehlt das „nach“. Wohin? → в + Akkusativ: в {akk}.")]
      if akk != praep else
      [(f"из {gen}.", f"aus {de}", f"из + Genitiv heißt „aus“ (woher?). Gefragt ist das Ziel: в {akk}."),
       (f"{nom}.", f"{de} (ohne „nach“)", f"Ohne Präposition fehlt das „nach“. Wohin? → в + Akkusativ: в {akk}."),
       (f"на {akk}.", f"auf {de}", f"Städte sind в-Wörter: в {akk}.")])
    A("richtung", "По́езд … прибыва́ет на второ́й путь.", f"Der Zug aus {de} kommt auf Gleis 2 an.", f"из {gen}", f"aus {de}",
      f"Genitiv, denn: woher? из + Genitiv. {nom} → из {gen} ({end_gen}).",
      [(f"из {nom}", f"aus {de}", f"Nach из steht immer der Genitiv: {nom} → из {gen}."),
       (f"в {akk}", f"nach {de}", f"в {akk} heißt „nach {de}“ (wohin?). Der Zug kommt aber aus {de}: из {gen}."),
       (f"с {gen}", f"von {de}", f"Städte sind в-Wörter (в {akk}). Gegenstück zu в ist из: из {gen}.")],
      vor=(f"По́езд из {gen} прибыва́ет на второ́й путь.", f"Der Zug aus {de} kommt auf Gleis 2 an."))
    if nom != "Москва́" and nom != "Берли́н":
        A("richtung", "Ско́лько часо́в е́хать от Москвы́ …?", f"Wie viele Stunden fährt man von Moskau bis {de}?", f"до {gen}", f"bis {de}",
          f"Genitiv, denn: bis wohin? до + Genitiv. от … до … = von … bis … – beide mit Genitiv: от Москвы́ до {gen}.",
          [(f"до {nom}", f"bis {de}", f"Nach до steht immer der Genitiv: до {gen}."),
           (f"из {gen}", f"aus {de}", f"из + Genitiv heißt „aus“ (woher?). Gefragt ist das Ende der Strecke: от Москвы́ до {gen}.")]
          + ([(f"до {praep}", f"bis {de}", f"{praep} ist Präpositiv. Nach до steht der Genitiv: до {gen}.")] if praep != gen else []))

for wort, hin, aus, wo, de_aus, de_hin, de_wo, falsch_aus in [
    ("вокза́л", "на вокза́л", "с вокза́ла", "на вокза́ле", "vom Bahnhof", "zum Bahnhof", "am Bahnhof", "из вокза́ла"),
    ("платфо́рма", "на платфо́рму", "с платфо́рмы", "на платфо́рме", "vom Bahnsteig", "auf den Bahnsteig", "auf dem Bahnsteig", "из платфо́рмы"),
    ("ста́нция", "на ста́нцию", "со ста́нции", "на ста́нции", "von der Station", "zur Station", "an der Station", "из ста́нции"),
]:
    A("richtung", "Мы е́дем … домо́й.", f"Wir fahren {de_aus} nach Hause.", aus, de_aus,
      f"Genitiv, denn: woher? {wort} ist ein на-Wort (hin: {hin}). Das Gegenstück zu на ist с: с + Genitiv – {aus}."
      + (" Vor ст- wird с zu со." if aus.startswith("со") else ""),
      [(falsch_aus, de_aus, f"из passt zu в-Wörtern (в Москву́ → из Москвы́). {wort} ist ein на-Wort: на → с, also {aus}."),
       (wo, de_wo, f"{wo} heißt „wo?“ (Präpositiv). Gefragt ist woher? → с + Genitiv: {aus}."),
       (hin, de_hin, f"{hin} heißt „wohin?“ (Akkusativ). Wir fahren aber weg: woher? → {aus}.")])
A("richtung", "Пассажи́ры выхо́дят …", "Die Fahrgäste steigen aus dem Wagen aus.", "из ваго́на.", "aus dem Wagen",
  "Genitiv, denn: woher? ваго́н ist ein в-Wort (в ваго́н – hinein). Das Gegenstück zu в ist из: из + Genitiv – ваго́н → из ваго́на.",
  [("на ваго́н.", "auf den Wagen", "на ваго́н heißt „auf den Wagen (hinauf)“. Wer aussteigt, kommt aus dem Wagen heraus: из ваго́на."),
   ("из ваго́н.", "aus dem Wagen", "Nach из steht der Genitiv: ваго́н → из ваго́на."),
   ("в ваго́не.", "im Wagen", "в ваго́не heißt „im Wagen“ (wo?). Wer aussteigt, kommt heraus: из ваго́на.")])
A("richtung", "Пассажи́ры садя́тся …", "Die Fahrgäste steigen in den Zug ein.", "в по́езд.", "in den Zug",
  "Akkusativ, denn: wohin? сади́ться в + Akkusativ = einsteigen. по́езд ist eine Sache und bleibt im Akkusativ gleich: в по́езд. (Auch сесть на по́езд ist üblich – hier üben wir в.)",
  [("в по́езде.", "im Zug", "в по́езде heißt „im Zug“ (wo?). Einsteigen ist hinein, wohin? → в по́езд."),
   ("с по́езда.", "vom Zug (herunter)", "с по́езда heißt „vom Zug herunter“ – das ist aussteigen (сойти́ с по́езда). Einsteigen: в по́езд."),
   ("из по́езда.", "aus dem Zug", "из по́езда heißt „aus dem Zug“ – das ist aussteigen. Einsteigen: в по́езд.")])

# ================================================================== 2. Gleis und Bahnsteig
ZEILEN = [("08:15", "002", "МОСКВА"), ("09:40", "018", "С.-ПЕТЕРБУРГ"), ("10:25", "102", "КАЗАНЬ"), ("12:50", "058", "СОЧИ"),
          ("14:05", "064", "Н. НОВГОРОД"), ("16:30", "076", "ЯРОСЛАВЛЬ"), ("18:45", "001", "ВЛАДИВОСТОК"), ("21:10", "090", "ЕКАТЕРИНБУРГ")]
for n in range(1, 9):
    nom, gen, praep = ORD[n]
    s = "со" if n == 2 else "с"
    tf = tafel(*ZEILEN[n - 1], n)
    A("gleis", "По́езд прибыва́ет …", f"Der Zug kommt auf Gleis {n} an.", f"на {nom} путь.", f"auf Gleis {n}",
      f"Akkusativ, denn: wohin? прибыва́ть на + Akkusativ – der Zug fährt auf das Gleis. путь ist eine männliche Sache: Akkusativ = Nominativ, на {nom} путь.",
      [(f"на {praep} пути́.", f"auf Gleis {n} (wo?)", f"на {praep} пути́ heißt „auf Gleis {n}“, wo er steht (Präpositiv). Ankommen ist eine Bewegung: wohin? → на {nom} путь."),
       (f"{s} {gen} пути́.", f"von Gleis {n}", f"{s} {gen} пути́ heißt „von Gleis {n}“ – so fährt ein Zug ab (отправля́ется). Ankommen: на {nom} путь."),
       (f"на {nom} пути́.", f"auf Gleis {n}", f"Der Akkusativ von путь ist путь (wie der Nominativ): на {nom} путь.")],
      anzeige=tf)
    A("gleis", "По́езд стои́т …", f"Der Zug steht auf Gleis {n}.", f"на {praep} пути́.", f"auf Gleis {n}",
      f"Präpositiv, denn: wo? стоя́ть на + Präpositiv. путь ist unregelmäßig: Präpositiv пути́ (nicht путе́); die Ordnungszahl endet auf -ом/-ем: на {praep} пути́.",
      [(f"на {nom} путь.", f"auf Gleis {n} (wohin?)", f"на {nom} путь antwortet auf wohin? (Akkusativ). Der Zug steht schon: wo? → на {praep} пути́."),
       (f"на {praep} путе́.", f"auf Gleis {n}", f"путь ist unregelmäßig: Präpositiv пути́, nicht путе́ – на {praep} пути́."),
       (f"{s} {gen} пути́.", f"von Gleis {n}", f"{s} + Genitiv heißt „von … ab“. Stehen: wo? → на {praep} пути́.")])
    A("gleis", "По́езд отправля́ется …", f"Der Zug fährt von Gleis {n} ab.", f"{s} {gen} пути́.", f"von Gleis {n}",
      f"Genitiv, denn: woher? отправля́ться с + Genitiv – der Zug fährt vom Gleis weg. путь ist unregelmäßig: Genitiv пути́. "
      + ("Vor вт- wird с zu со: со второ́го пути́." if n == 2 else f"Die Ordnungszahl bekommt die Genitivendung (-ого, bei тре́тий: -ьего): {gen}."),
      [(f"{s} {nom} путь.", f"von Gleis {n}", f"Nach с („von“) steht der Genitiv: {s} {gen} пути́."),
       (f"на {praep} пути́.", f"auf Gleis {n}", f"на {praep} пути́ heißt „auf Gleis {n}“ (wo?). Abfahren = woher? → {s} {gen} пути́."),
       (f"{s} {gen} путя́.", f"von Gleis {n}", "путь ist unregelmäßig: Genitiv пути́, nicht путя́.")],
      anzeige=tf)
for n in (1, 2, 3):
    nom, akk, gp = ORD_F[n]
    A("gleis", "Пройди́те, пожа́луйста, …", f"Gehen Sie bitte auf Bahnsteig {n}.", f"на {akk} платфо́рму.", f"auf Bahnsteig {n}",
      f"Akkusativ, denn: wohin? на + Akkusativ. платфо́рма ist weiblich: {nom} → {akk}, -а → -у: на {akk} платфо́рму.",
      [(f"на {gp} платфо́рме.", f"auf Bahnsteig {n} (wo?)", f"на {gp} платфо́рме heißt „auf dem Bahnsteig“ (wo?). Hingehen: wohin? → на {akk} платфо́рму."),
       (f"на {nom} платфо́рма.", f"auf Bahnsteig {n}", f"Nach на steht hier der Akkusativ: {nom} платфо́рма → на {akk} платфо́рму."),
       (f"с {gp} платфо́рмы.", f"von Bahnsteig {n}", f"с + Genitiv heißt „von … weg“. Gefragt ist wohin?: на {akk} платфо́рму.")],
      vor=("Внима́ние! Начина́ется поса́дка на по́езд.", "Achtung! Das Einsteigen auf den Zug beginnt."))
    A("gleis", "Мы ждём по́езд …", f"Wir warten auf Bahnsteig {n} auf den Zug.", f"на {gp} платфо́рме.", f"auf Bahnsteig {n}",
      f"Präpositiv, denn: wo? на + Präpositiv. Weiblich: {nom} → {gp}, -а → -е: на {gp} платфо́рме.",
      [(f"на {akk} платфо́рму.", f"auf Bahnsteig {n} (wohin?)", f"на {akk} платфо́рму heißt „auf den Bahnsteig“ (wohin?). Warten tut man an einem Ort: wo? → на {gp} платфо́рме."),
       (f"на {gp} платфо́рмы.", f"auf Bahnsteig {n}", f"платфо́рмы ist Genitiv. Nach на (wo?) steht der Präpositiv: на {gp} платфо́рме."),
       (f"в {gp} платфо́рме.", f"im Bahnsteig {n}", f"платфо́рма ist ein на-Wort (man steht darauf): на {gp} платфо́рме.")])
A("gleis", "— С како́го пути́ отправля́ется наш по́езд? — …", "— Von welchem Gleis fährt unser Zug ab? — Gleis drei.", "Тре́тий путь.", "Gleis drei",
  "Nominativ, denn die kurze Antwort nennt nur das Gleis, ohne Präposition: тре́тий путь. Der ganze Satz wäre: с тре́тьего пути́.",
  [("Тре́тьем пути́.", "auf Gleis drei", "тре́тьем пути́ ist Präpositiv und braucht на davor. Ohne Präposition steht der Nominativ: тре́тий путь."),
   ("Тре́тьего путя́.", "von Gleis drei", "путь ist unregelmäßig (Genitiv пути́), und ohne с steht der Nominativ: тре́тий путь.")],
  anzeige=tafel("10:25", "102", "КАЗАНЬ", 3))

# ================================================================== 3. Uhrzeit
for zeit, zeit_ru, ziel, ziel_de in [
    ("08:15", "во́семь пятна́дцать", "в Москву́", "Moskau"), ("09:40", "де́вять со́рок", "в Санкт-Петербу́рг", "St. Petersburg"),
    ("10:25", "де́сять два́дцать пять", "в Каза́нь", "Kasan"), ("14:05", "четы́рнадцать ноль пять", "в Ни́жний Но́вгород", "Nischni Nowgorod"),
    ("16:30", "шестна́дцать три́дцать", "в Яросла́вль", "Jaroslawl"), ("21:10", "два́дцать оди́н де́сять", "в Екатеринбу́рг", "Jekaterinburg"),
]:
    A("zeit", f"По́езд {ziel} отправля́ется …", f"Der Zug nach {ziel_de} fährt um {zeit} Uhr ab.", f"в {zeit_ru}.", f"um {zeit} Uhr",
      f"Akkusativ, denn: wann? „Um … Uhr“ = в + Akkusativ. Die Zahlen bleiben dabei wie im Nominativ: в {zeit_ru}.",
      [(f"{zeit_ru}.", f"{zeit} (ohne „um“)", f"„Um … Uhr“ braucht в: в {zeit_ru}."),
       (f"на {zeit_ru}.", f"für {zeit} Uhr", f"на + Zeit heißt „für“ (биле́т на за́втра). „Um … Uhr“ heißt в: в {zeit_ru}."),
       (f"че́рез {zeit_ru}.", f"in {zeit} (als Zeitspanne)", f"че́рез heißt „in …“ nach Ablauf einer Zeitspanne (че́рез пять мину́т). Eine Uhrzeit: в {zeit_ru}.")],
      anzeige={"art": "uhr", "zeit": zeit})

STUNDE = [  # Stunde, Satzanfang, deutsch, Tageszeit (ru, de), richtig, Regel, falsche Formen
    (7, "Ка́сса открыва́ется", "Die Kasse öffnet", ("утра́", "morgens"), "в семь часо́в",
     "Ab 5 steht час im Genitiv Plural: часо́в.", [("в семь часа́", "часа́ steht nur nach 2, 3, 4. Ab 5: часо́в."), ("в семь час", "Ab 5 steht der Genitiv Plural: часо́в.")]),
    (5, "Пе́рвая электри́чка отправля́ется", "Die erste S-Bahn fährt", ("утра́", "morgens"), "в пять часо́в",
     "Ab 5 steht час im Genitiv Plural: часо́в.", [("в пять часа́", "часа́ steht nur nach 2, 3, 4. Ab 5: часо́в."), ("в пять час", "Ab 5 steht der Genitiv Plural: часо́в.")]),
    (1, "По́езд прибыва́ет", "Der Zug kommt", ("но́чи", "nachts"), "в час",
     "Bei 1 Uhr sagt man nur в час – das оди́н fällt weg.", [("в оди́н часа́", "Nach 1 bleibt час im Singular, und meist fällt оди́н weg: в час."), ("час", "Ohne в fehlt das „um“. Uhrzeit: в + Akkusativ – в час.")]),
    (2, "По́езд прибыва́ет", "Der Zug kommt", ("но́чи", "nachts"), "в два часа́",
     "Nach 2, 3, 4 steht час im Genitiv Singular: часа́.", [("в два часо́в", "часо́в steht ab 5. Nach 2, 3, 4: часа́."), ("в два час", "Nach 2, 3, 4 steht der Genitiv Singular: часа́.")]),
    (4, "По́езд прибыва́ет", "Der Zug kommt", ("утра́", "morgens"), "в четы́ре часа́",
     "Nach 2, 3, 4 steht час im Genitiv Singular: часа́.", [("в четы́ре часо́в", "часо́в steht ab 5. Nach 2, 3, 4: часа́."), ("в четы́ре час", "Nach 2, 3, 4 steht der Genitiv Singular: часа́.")]),
    (21, "Ка́сса закрыва́ется", "Die Kasse schließt", None, "в два́дцать оди́н час",
     "Es zählt die letzte Zahl: …оди́н → час bleibt im Singular.", [("в два́дцать оди́н часо́в", "Endet die Zahl auf оди́н, bleibt час im Singular: два́дцать оди́н час."), ("в два́дцать оди́н часа́", "Endet die Zahl auf оди́н, bleibt час im Singular (nicht Genitiv): два́дцать оди́н час.")]),
    (22, "Ка́сса закрыва́ется", "Die Kasse schließt", None, "в два́дцать два часа́",
     "Es zählt die letzte Zahl: …два → Genitiv Singular часа́.", [("в два́дцать два часо́в", "Es zählt die letzte Zahl (два): часа́, nicht часо́в."), ("в два́дцать два час", "Nach …2 steht der Genitiv Singular: часа́.")]),
    (23, "Буфе́т закрыва́ется", "Das Büfett schließt", None, "в два́дцать три часа́",
     "Es zählt die letzte Zahl: …три → Genitiv Singular часа́.", [("в два́дцать три часо́в", "Es zählt die letzte Zahl (три): часа́, nicht часо́в."), ("в два́дцать три час", "Nach …3 steht der Genitiv Singular: часа́.")]),
]
for h, anfang, anfang_de, tz, richtig, regel, falsch in STUNDE:
    rest = f" {tz[0]}" if tz else ""
    de_tz = f" {tz[1]}" if tz else ""
    uhr = "ein Uhr" if h == 1 else f"{h} Uhr"
    verb_de = " an" if anfang.startswith("По́езд") else (" ab" if "отправля́ется" in anfang else "")
    A("zeit", f"{anfang} …{rest}.", f"{anfang_de} um {uhr}{de_tz}{verb_de}.", richtig, f"um {uhr}",
      f"Akkusativ, denn: wann? „Um … Uhr“ = в + Akkusativ. {regel}",
      [(t, f"um {uhr}", hw) for t, hw in falsch] + [(richtig.replace("в ", "на ", 1), f"für {uhr}", f"„Um … Uhr“ heißt в, nicht на: {richtig}.")],
      anzeige={"art": "uhr", "zeit": f"{h:02d}:00"})

for n in (1, 2, 5, 10, 15, 22):
    richtig, regel, fehler = MINUTEN[n]
    A("zeit", "По́езд отправля́ется че́рез …", f"Der Zug fährt in {minuten_de(n)} ab.", f"{richtig}.", f"in {minuten_de(n)}",
      f"Akkusativ, denn: че́рез + Akkusativ = „in …“ (nach Ablauf von). {regel}",
      [(f"{t}.", f"in {minuten_de(n)}", h) for t, h in fehler],
      vor=(f"Внима́ние! По́езд отправля́ется че́рез {richtig}.", f"Achtung! Der Zug fährt in {minuten_de(n)} ab."))

for von, von_g, bis_g, von_de, bis_de in [
    ("семь", "семи́", "десяти́", "7", "10"), ("во́семь", "восьми́", "девяти́", "8", "9"), ("шесть", "шести́", "оди́ннадцати", "6", "11"),
]:
    A("zeit", f"Ка́сса рабо́тает … до {bis_g} ве́чера.", f"Die Kasse ist von {von_de} Uhr morgens bis {bis_de} Uhr abends geöffnet.",
      f"с {von_g} утра́", f"von {von_de} Uhr morgens",
      f"Genitiv, denn: ab wann? с + Genitiv. Auch die Zahl steht im Genitiv: {von} → {von_g}. Das Gegenstück до („bis“) braucht ebenfalls den Genitiv: до {bis_g}.",
      [(f"с {von} утра́", f"ab {von_de} Uhr morgens", f"Nach с steht der Genitiv – auch die Zahl ändert sich: {von} → {von_g}."),
       (f"в {von} утра́", f"um {von_de} Uhr morgens", f"в {von} heißt „um {von_de} Uhr“ (ein Zeitpunkt). Für „von … bis …“ braucht man с + Genitiv: с {von_g} утра́."),
       (f"к {von_g} утра́", f"gegen {von_de} Uhr morgens", f"к + Dativ heißt „(bis) gegen / zu“ einem Zeitpunkt. „Ab {von_de} Uhr“ heißt с + Genitiv: с {von_g} утра́.")],
      anzeige={"art": "schild", "zeilen": ["КАССА", f"{int(von_de):02d}:00 – {int(bis_de) + 12}:00"]})
A("zeit", "Переры́в …", "Pause von 2 bis 3 Uhr.", "с двух до трёх.", "von 2 bis 3",
  "Genitiv, denn: von wann bis wann? с + Genitiv … до + Genitiv. Die Zahlen stehen im Genitiv: два → двух, три → трёх.",
  [("с два до три.", "von 2 bis 3", "Nach с und до stehen auch die Zahlen im Genitiv: с двух до трёх."),
   ("в два до три.", "um 2 bis 3", "в два heißt „um 2“ (ein Zeitpunkt). Für eine Zeitspanne: с двух до трёх."),
   ("че́рез два до трёх.", "in zwei, bis drei", "че́рез + Akkusativ heißt „in …“ (nach Ablauf einer Zeitspanne). Für „von … bis …“: с двух до трёх.")],
  anzeige={"art": "schild", "zeilen": ["ПЕРЕРЫВ", "14:00 – 15:00"]})
for wort, nom, dat, de in [("отправле́ния", "отправле́ние", "отправле́нию", "Abfahrt"), ("прибы́тия", "прибы́тие", "прибы́тию", "Ankunft")]:
    A("zeit", "… оста́лось де́сять мину́т.", f"Bis zur {de} sind es noch zehn Minuten.", f"До {wort}", f"bis zur {de}",
      f"Genitiv, denn: bis wann? до + Genitiv. Sächliche Wörter auf -ие bekommen -ия: {nom} → до {wort}.",
      [(f"До {nom}", f"bis zur {de}", f"Nach до steht immer der Genitiv: {nom} → {wort}."),
       (f"До {dat}", f"bis zur {de}", f"{dat} ist Dativ. до braucht den Genitiv: до {wort}.")])

# ================================================================== 4. Verspätung
for n in (5, 10, 15, 20, 40, 21):
    richtig, regel, fehler = MINUTEN[n]
    verb = "опа́здывает" if n in (5, 15, 40) else "заде́рживается"
    de_satz = f"Der Zug hat {minuten_de(n)} Verspätung." if verb == "опа́здывает" else f"Der Zug verspätet sich um {minuten_de(n)}."
    A("spaet", f"По́езд {verb} …", de_satz, f"на {richtig}.", f"um {minuten_de(n)}",
      f"Akkusativ, denn: um wie viel? {verb.replace('ет', 'ть').replace('ется', 'ться')} на + Akkusativ. {regel}",
      [(f"на {fehler[0][0]}.", f"um {minuten_de(n)}", fehler[0][1]),
       (f"в {richtig}.", f"in {minuten_de(n)}", f"в steht bei Uhrzeiten („um … Uhr“). Wie viel Verspätung? → на + Akkusativ: на {richtig}."),
       (f"че́рез {richtig}.", f"in {minuten_de(n)}", f"че́рез {richtig} heißt „in {minuten_de(n)}“ (dann geht es los). Die Verspätung selbst: на {richtig}.")],
      anzeige=tafel("12:50", "058", "СОЧИ", 2, f"ОПАЗДЫВАЕТ НА {n} МИН"))
for h, form, regel, falsch in [
    (1, "час", "Eine Stunde: на час (ohne оди́н).",
     [("на одного́ ча́са.", "Nach на steht der Akkusativ: на час."), ("на часа́.", "Eine Stunde: на час (Akkusativ = Nominativ).")]),
    (2, "два часа́", "Nach 2, 3, 4 steht der Genitiv Singular: часа́.",
     [("на два часо́в.", "Nach 2, 3, 4: часа́ – на два часа́."), ("на два час.", "Nach 2, 3, 4 steht der Genitiv Singular: часа́.")]),
    (3, "три часа́", "Nach 2, 3, 4 steht der Genitiv Singular: часа́.",
     [("на три часо́в.", "Nach 2, 3, 4: часа́ – на три часа́."), ("на три ча́сом.", "ча́сом ist Instrumental. Nach 3 steht часа́.")]),
    (5, "пять часо́в", "Ab 5 steht der Genitiv Plural: часо́в.",
     [("на пять часа́.", "Ab 5 steht der Genitiv Plural: часо́в."), ("на пять час.", "Ab 5 steht der Genitiv Plural: часо́в.")]),
]:
    dauer = "einer Stunde" if h == 1 else f"{h} Stunden"
    A("spaet", "По́езд опа́здывает …", f"Der Zug hat {'eine Stunde' if h == 1 else f'{h} Stunden'} Verspätung.", f"на {form}.", f"um {dauer}",
      f"Akkusativ, denn: um wie viel? опа́здывать на + Akkusativ. {regel}",
      [(t, f"um {dauer}", hw) for t, hw in falsch]
      + [(f"в {form}.", "um ein Uhr" if h == 1 else f"um {h} Uhr", f"в {form} heißt „um {'ein' if h == 1 else h} Uhr“ (Uhrzeit). Die Verspätung: на {form}.")])
A("spaet", "По́езд прибу́дет … на пятна́дцать мину́т.", "Der Zug kommt mit 15 Minuten Verspätung an.", "с опозда́нием", "mit Verspätung",
  "Instrumental, denn: mit was? с + Instrumental = mit. опозда́ние → с опозда́нием (sächlich: -ие → -ием). Wie viel? folgt mit на + Akkusativ.",
  [("с опозда́ние", "mit Verspätung", "Nach с („mit“) steht der Instrumental: с опозда́нием."),
   ("с опозда́ния", "seit der Verspätung", "с + Genitiv heißt „von … ab“. „Mit“ = с + Instrumental: с опозда́нием."),
   ("в опозда́нии", "in der Verspätung", "„Mit Verspätung“ heißt с опозда́нием (с + Instrumental).")],
  vor=("По́езд но́мер пятьдеся́т во́семь прибу́дет с опозда́нием на пятна́дцать мину́т.", "Zug Nummer 58 kommt mit 15 Minuten Verspätung an."))
A("spaet", "По́езд прибыва́ет …", "Der Zug kommt ohne Verspätung an.", "без опозда́ния.", "ohne Verspätung",
  "Genitiv, denn: без („ohne“) + Genitiv. опозда́ние → без опозда́ния (sächlich: -ие → -ия).",
  [("без опозда́ние.", "ohne Verspätung", "Nach без steht immer der Genitiv: без опозда́ния."),
   ("без опозда́нием.", "ohne Verspätung", "опозда́нием ist Instrumental (с опозда́нием = mit Verspätung). без + Genitiv: без опозда́ния."),
   ("с опозда́нием.", "mit Verspätung", "с опозда́нием heißt „mit Verspätung“. Gesucht ist „ohne“: без опозда́ния.")])
A("spaet", "По́езд идёт …", "Der Zug fährt pünktlich (nach Fahrplan).", "по расписа́нию.", "nach Fahrplan",
  "Dativ, denn: по + Dativ = nach, gemäß. расписа́ние → по расписа́нию (sächlich: -ие → -ию).",
  [("по расписа́ние.", "nach Fahrplan", "Nach по („gemäß“) steht der Dativ: по расписа́нию."),
   ("по расписа́нии.", "nach Fahrplan", "расписа́нии ist Präpositiv (в расписа́нии = im Fahrplan). по + Dativ: по расписа́нию."),
   ("в расписа́нии.", "im Fahrplan", "в расписа́нии heißt „im Fahrplan“ (wo steht es?). Pünktlich fahren: идти́ по расписа́нию.")],
  anzeige=tafel("08:15", "002", "МОСКВА", 1))
A("spaet", "Мы опозда́ли …", "Wir haben den Zug verpasst.", "на по́езд.", "den Zug (verpasst)",
  "Akkusativ, denn: опозда́ть на + Akkusativ = zu spät kommen zu …, verpassen. по́езд ist eine Sache und bleibt gleich: на по́езд.",
  [("на по́езде.", "mit dem Zug", "на по́езде heißt „mit dem Zug“ (womit fahren?). Verpassen: опозда́ть на + Akkusativ – на по́езд."),
   ("в по́езд.", "in den Zug", "в по́езд heißt „in den Zug (hinein)“. Zu spät kommen zu etwas: опозда́ть на по́езд."),
   ("по́езда.", "des Zuges", "Ohne Präposition geht es nicht: опозда́ть на + Akkusativ – на по́езд.")])

# ================================================================== 5. Wagen und Platz
for n in (3, 5, 7, 9):
    nom, gen, praep = ORD[n]
    A("wagen", "Ва́ше ме́сто …", f"Ihr Platz ist im {n}. Wagen.", f"в {praep} ваго́не.", f"im {n}. Wagen",
      f"Präpositiv, denn: wo? в + Präpositiv. Die Ordnungszahl endet auf -ом/-ем, und ваго́н bekommt -е: в {praep} ваго́не.",
      [(f"в {nom} ваго́н.", f"in den {n}. Wagen", f"в {nom} ваго́н antwortet auf wohin? (Akkusativ). Der Platz ist dort: wo? → в {praep} ваго́не."),
       (f"в {gen} ваго́на.", f"im {n}. Wagen", f"{gen} ваго́на ist Genitiv. Nach в (wo?) steht der Präpositiv: в {praep} ваго́не."),
       (f"на {praep} ваго́не.", f"auf dem {n}. Wagen", f"на ваго́не hieße „oben auf dem Wagen“. Drinnen: в {praep} ваго́не.")],
      anzeige=ticket(n))
    A("wagen", "Сади́тесь, пожа́луйста, …", f"Steigen Sie bitte in den {n}. Wagen ein.", f"в {nom} ваго́н.", f"in den {n}. Wagen",
      f"Akkusativ, denn: wohin? сади́ться в + Akkusativ. ваго́н ist eine männliche Sache: Akkusativ = Nominativ, в {nom} ваго́н.",
      [(f"в {praep} ваго́не.", f"im {n}. Wagen", f"в {praep} ваго́не heißt „im Wagen“ (wo?). Einsteigen ist wohin? → в {nom} ваго́н."),
       (f"в {gen} ваго́на.", f"in den {n}. Wagen", f"Bei Sachen ist der Akkusativ gleich dem Nominativ: в {nom} ваго́н (nicht Genitiv)."),
       (f"на {nom} ваго́н.", f"auf den {n}. Wagen", f"In einen Wagen steigt man ein: в {nom} ваго́н.")],
      anzeige=ticket(n))
    A("wagen", "— Како́й у вас ваго́н? — Ваго́н но́мер …", f"— Welcher Wagen ist Ihrer? — Wagen Nummer {n}.", f"{GRUND[n]}.", f"{n}",
      f"Nominativ der Grundzahl, denn nach но́мер („Nummer“) steht die Zahl einfach so: ваго́н но́мер {GRUND[n]}. Ohne но́мер sagt man: {nom} ваго́н.",
      [(f"{nom}.", f"der {n}.", f"Nach но́мер steht die Grundzahl: но́мер {GRUND[n]}. Die Ordnungszahl nimmt man ohne но́мер: {nom} ваго́н."),
       (f"{gen}.", f"des {n}.", f"Nach но́мер steht die Grundzahl im Nominativ: но́мер {GRUND[n]}.")],
      anzeige=ticket(n))
A("wagen", "Я сплю …", "Ich schlafe auf dem unteren Bett.", "на ни́жней по́лке.", "auf dem unteren Bett",
  "Präpositiv, denn: wo? на + Präpositiv. Weiblich: ни́жняя → ни́жней, по́лка → по́лке.",
  [("на ни́жнюю по́лку.", "auf das untere Bett (wohin?)", "на ни́жнюю по́лку heißt „auf das untere Bett“ (wohin?). Schlafen ist ein Zustand: wo? → на ни́жней по́лке."),
   ("на ни́жняя по́лка.", "auf dem unteren Bett", "Nach на steht nie der Nominativ. Wo? → на ни́жней по́лке."),
   ("в ни́жней по́лке.", "im unteren Bett", "Auf einer Liege liegt man oben drauf: на ни́жней по́лке.")])
A("wagen", "Положи́те чемода́н …", "Legen Sie den Koffer auf die obere Ablage.", "на ве́рхнюю по́лку.", "auf die obere Ablage",
  "Akkusativ, denn: wohin? положи́ть на + Akkusativ. Weiblich: ве́рхняя → ве́рхнюю, по́лка → по́лку.",
  [("на ве́рхней по́лке.", "auf der oberen Ablage (wo?)", "на ве́рхней по́лке antwortet auf wo?. Hinlegen ist eine Bewegung: wohin? → на ве́рхнюю по́лку."),
   ("на ве́рхняя по́лка.", "auf die obere Ablage", "Nach на steht nie der Nominativ: на ве́рхнюю по́лку."),
   ("под ве́рхнюю по́лку.", "unter die obere Ablage", "под heißt „unter“. Der Koffer kommt auf die Ablage: на ве́рхнюю по́лку.")])
A("wagen", "Я иду́ …", "Ich gehe in den Speisewagen.", "в ваго́н-рестора́н.", "in den Speisewagen",
  "Akkusativ, denn: wohin? в + Akkusativ. Beide Teile sind männliche Sachen und bleiben gleich: в ваго́н-рестора́н.",
  [("в ваго́не-рестора́не.", "im Speisewagen", "в ваго́не-рестора́не heißt „im Speisewagen“ (wo?). Hingehen: в ваго́н-рестора́н."),
   ("на ваго́н-рестора́н.", "auf den Speisewagen", "In einen Wagen geht man hinein: в ваго́н-рестора́н.")])
A("wagen", "Мы обе́даем …", "Wir essen im Speisewagen zu Mittag.", "в ваго́не-рестора́не.", "im Speisewagen",
  "Präpositiv, denn: wo? в + Präpositiv. Beide Teile werden gebeugt: ваго́н → ваго́не, рестора́н → рестора́не.",
  [("в ваго́н-рестора́н.", "in den Speisewagen", "в ваго́н-рестора́н heißt „in den Speisewagen“ (wohin?). Essen tut man dort: в ваго́не-рестора́не."),
   ("в ваго́не-рестора́н.", "im Speisewagen", "Beide Teile werden gebeugt: в ваго́не-рестора́не.")])
A("wagen", "На́ше ме́сто …", "Unser Platz ist im dritten Abteil.", "в тре́тьем купе́.", "im dritten Abteil",
  "Präpositiv, denn: wo? в + Präpositiv. купе́ ist sächlich und ändert sich nie; nur die Zahl zeigt den Fall: тре́тье → в тре́тьем купе́.",
  [("в тре́тье купе́.", "ins dritte Abteil", "в тре́тье купе́ heißt „ins dritte Abteil“ (wohin?). Der Platz ist dort: в тре́тьем купе́."),
   ("в тре́тьем купе́е.", "im dritten Abteil", "купе́ ist ein Fremdwort und bekommt keine Endung: в тре́тьем купе́."),
   ("в тре́тий купе́.", "ins dritte Abteil", "купе́ ist sächlich: тре́тье купе́, wo? в тре́тьем купе́.")])

# ================================================================== 6. An der Kasse
for nom, gen, akk, praep, de, end_gen, _ in ORTE[1:6]:
    A("kasse", "Мне ну́жен биле́т …", f"Ich brauche eine Fahrkarte nach {de}.", f"до {gen}.", f"nach {de}",
      f"Genitiv, denn: bis wohin? биле́т до + Genitiv – die Fahrkarte gilt bis {de}. {nom} → до {gen} ({end_gen}).",
      [(f"до {nom}.", f"nach {de}", f"Nach до steht immer der Genitiv: до {gen}."),
       (f"в {praep}.", f"in {de}", f"в {praep} heißt „in {de}“ (wo?). Die Fahrkarte bis zum Ziel: биле́т до {gen}.")]
      + [(f"из {gen}.", f"aus {de}", f"из {gen} heißt „aus {de}“ (Abfahrtsort). Gesucht ist das Ziel: биле́т до {gen}.")],
      vor=("Здра́вствуйте! Куда́ вы е́дете?", "Guten Tag! Wohin fahren Sie?"))
for n, form, menge, regel, falsch in [
    (1, "оди́н биле́т", "eine Fahrkarte", "Akkusativ, denn: was? да́йте + Akkusativ. биле́т ist eine männliche Sache: Akkusativ = Nominativ – оди́н биле́т.",
     [("оди́н биле́та", "Nach 1 bleibt das Wort, wie es ist: оди́н биле́т."), ("одного́ биле́та", "Eine Sache im Akkusativ ist gleich dem Nominativ: оди́н биле́т.")]),
    (2, "два биле́та", "zwei Fahrkarten", "Akkusativ, denn: was? да́йте + Akkusativ – nach 2, 3, 4 steht dann der Genitiv Singular: два биле́та.",
     [("два биле́тов", "Nach 2, 3, 4 steht der Genitiv Singular: два биле́та."), ("два биле́ты", "Nach 2, 3, 4 steht der Genitiv Singular: два биле́та.")]),
    (3, "три биле́та", "drei Fahrkarten", "Akkusativ, denn: was? да́йте + Akkusativ – nach 2, 3, 4 steht dann der Genitiv Singular: три биле́та.",
     [("три биле́тов", "Nach 2, 3, 4 steht der Genitiv Singular: три биле́та."), ("три биле́т", "Nach 2, 3, 4 steht der Genitiv Singular: три биле́та.")]),
    (5, "пять биле́тов", "fünf Fahrkarten", "Akkusativ, denn: was? да́йте + Akkusativ – ab 5 steht dann der Genitiv Plural: пять биле́тов.",
     [("пять биле́та", "Ab 5 steht der Genitiv Plural: пять биле́тов."), ("пять биле́ты", "Ab 5 steht der Genitiv Plural: пять биле́тов.")]),
]:
    A("kasse", "Да́йте, пожа́луйста, … до Каза́ни.", f"Geben Sie mir bitte {menge} nach Kasan.", form, menge, regel,
      [(t, menge, h) for t, h in falsch])
A("kasse", "Биле́т …, пожа́луйста.", "Eine Fahrkarte für morgen, bitte.", "на за́втра", "für morgen",
  "Akkusativ, denn: für wann? на + Akkusativ – биле́т на за́втра, на суббо́ту, на пя́тое ма́я. за́втра ändert sich nicht.",
  [("с за́втра", "ab morgen", "с + Genitiv heißt „ab / seit“ (с за́втрашнего дня). Die Fahrkarte für einen Tag: на за́втра."),
   ("до за́втра", "bis morgen", "до за́втра heißt „bis morgen“ (auch: Bis morgen! zum Abschied). Für morgen: на за́втра."),
   ("в за́втра", "in morgen", "„Für morgen“ heißt на за́втра.")])
A("kasse", "Биле́т на … ма́я, пожа́луйста.", "Eine Fahrkarte für den 5. Mai, bitte.", "пя́тое", "den fünften",
  "Akkusativ, denn: für welchen Tag? на + Akkusativ. Das Datum ist sächlich (das Wort число́ ist mitgedacht): пя́тое – Akkusativ = Nominativ. Der Monat steht im Genitiv: ма́я.",
  [("пя́того", "am fünften", "пя́того ма́я (Genitiv, ohne Präposition) heißt „am 5. Mai“: Я е́ду пя́того ма́я. Mit на („für“) steht der Akkusativ: на пя́тое ма́я."),
   ("пя́том", "am fünften", "пя́том ist Präpositiv. Nach на („für“) steht hier der Akkusativ: на пя́тое ма́я."),
   ("пя́тый", "den fünften", "Das Datum ist sächlich: пя́тое, nicht пя́тый.")],
  anzeige=ticket(7, "015"))
A("kasse", "Я е́ду … ма́я.", "Ich fahre am 5. Mai.", "пя́того", "am fünften",
  "Genitiv ohne Präposition, denn: an welchem Tag? Das Datum steht im Genitiv: пя́того ма́я = am 5. Mai.",
  [("на пя́тое", "für den fünften", "на пя́тое ма́я heißt „für den 5. Mai“ (биле́т на пя́тое ма́я). „Am 5. Mai“: пя́того ма́я."),
   ("в пя́тое", "am fünften", "Beim Datum steht kein в: пя́того ма́я."),
   ("пя́тое", "der fünfte", "пя́тое ма́я ist der Nominativ: Сего́дня пя́тое ма́я. = Heute ist der 5. Mai. „Am 5. Mai“: пя́того ма́я.")])
A("kasse", "Биле́т …, пожа́луйста. Обра́тно не на́до.", "Eine einfache Fahrkarte, bitte. Zurück brauche ich nicht.", "в оди́н коне́ц", "einfach (nur hin)",
  "Akkusativ, denn: wohin? в + Akkusativ – биле́т в оди́н коне́ц ist eine feste Wendung: „in ein Ende“, also nur hin. коне́ц ist eine männliche Sache: Akkusativ = Nominativ.",
  [("в одно́м конце́", "an einem Ende", "в одно́м конце́ heißt „an einem Ende“ (wo?). Die feste Wendung: биле́т в оди́н коне́ц."),
   ("на оди́н коне́ц", "für ein Ende", "Die feste Wendung heißt биле́т в оди́н коне́ц."),
   ("туда́ и обра́тно", "hin und zurück", "туда́ и обра́тно heißt „hin und zurück“. Hier will jemand nur hin: в оди́н коне́ц.")])
A("kasse", "Я заплачу́ …", "Ich zahle mit Karte.", "ка́ртой.", "mit Karte",
  "Instrumental, denn: womit? Das Mittel steht im Instrumental, ohne Präposition: ка́рта → ка́ртой (weiblich -а → -ой).",
  [("ка́рта.", "die Karte", "ка́рта ist der Nominativ. Womit? → Instrumental: ка́ртой."),
   ("с ка́ртой.", "zusammen mit der Karte", "с + Instrumental heißt „zusammen mit“. Bezahlen womit? – ohne с: ка́ртой."),
   ("на ка́рте.", "auf der Karte", "на ка́рте heißt „auf der Karte“ (wo?). Womit zahlen? → ка́ртой.")],
  vor=("С вас две ты́сячи четы́реста рубле́й. Как бу́дете плати́ть?", "Das macht 2400 Rubel. Wie zahlen Sie?"))
A("kasse", "Я заплачу́ …", "Ich zahle bar.", "нали́чными.", "bar",
  "Instrumental, denn: womit? нали́чные (Bargeld) gibt es nur im Plural: Instrumental нали́чными.",
  [("нали́чные.", "das Bargeld", "нали́чные ist der Nominativ. Womit zahlen? → Instrumental: нали́чными."),
   ("в нали́чных.", "im Bargeld", "Womit zahlen? → Instrumental ohne Präposition: нали́чными."),
   ("с нали́чными.", "zusammen mit dem Bargeld", "с + Instrumental heißt „zusammen mit“. Bezahlen womit? – ohne с: нали́чными.")],
  vor=("С вас ты́сяча восемьсо́т рубле́й. Как бу́дете плати́ть?", "Das macht 1800 Rubel. Wie zahlen Sie?"))


# ------------------------------------------------------------------ Schritte mit Regelkarte
def tab(zeilen):
    return ("<table><tr><th>Frage</th><th>Wendung</th><th>Fall</th></tr>"
            + "".join(f"<tr><td>{a}</td><td><b>{b}</b><br><span>{c}</span></td><td>{d}</td></tr>" for a, b, c, d in zeilen)
            + "</table>")


SCHRITTE = [
    {"id": "richtung", "titel": "Von … nach",
     "info": "<p>Wer reist, fragt: <b>wohin?</b> – <b>woher?</b> – <b>von … bis?</b></p>" + tab([
         ("wohin?", "в Москву́ · на вокза́л", "nach Moskau · zum Bahnhof", "Akkusativ"),
         ("woher?", "из Москвы́ · с вокза́ла", "aus Moskau · vom Bahnhof", "Genitiv"),
         ("von … bis", "от Москвы́ до Каза́ни", "von Moskau bis Kasan", "Genitiv"),
         ("wo?", "в Москве́ · на вокза́ле", "in Moskau · am Bahnhof", "Präpositiv")])
     + "<p>Paare: <b>в → из</b>, <b>на → с</b>. Ein на-Wort (вокза́л, платфо́рма, ста́нция) nimmt für „woher?“ immer <b>с</b>.</p>"},
    {"id": "gleis", "titel": "Gleis und Bahnsteig",
     "info": "<p>Ein Zug kommt <b>auf</b> ein Gleis, steht <b>auf</b> dem Gleis und fährt <b>von</b> ihm ab.</p>" + tab([
         ("wohin?", "прибыва́ет на тре́тий путь", "kommt auf Gleis 3 an", "Akkusativ"),
         ("wo?", "стои́т на тре́тьем пути́", "steht auf Gleis 3", "Präpositiv"),
         ("woher?", "отправля́ется с тре́тьего пути́", "fährt von Gleis 3 ab", "Genitiv")])
     + "<p><b>путь</b> ist unregelmäßig: Genitiv, Dativ, Präpositiv = <b>пути́</b> (nicht путя́, nicht путе́). "
       "Vor вт- wird с zu <b>со</b>: со второ́го пути́.</p>"
       "<p>Bahnsteig (weiblich): на пе́рвую платфо́рму · на пе́рвой платфо́рме · с пе́рвой платфо́рмы.</p>"},
    {"id": "zeit", "titel": "Uhrzeit",
     "info": tab([
         ("um … Uhr", "в де́вять со́рок · в три часа́", "um 9:40 · um 3 Uhr", "Akkusativ"),
         ("in … (Zeitspanne)", "че́рез пять мину́т", "in fünf Minuten", "Akkusativ"),
         ("von … bis", "с восьми́ до девяти́", "von 8 bis 9", "Genitiv"),
         ("bis zu …", "до отправле́ния", "bis zur Abfahrt", "Genitiv")])
     + "<p>Nach Zahlen: <b>1</b> час · мину́ту – <b>2, 3, 4</b> часа́ · мину́ты (две!) – <b>ab 5</b> часо́в · мину́т. "
       "Bei 21, 22 … zählt die letzte Ziffer; 11 bis 19 gehen wie ab 5.</p>"},
    {"id": "spaet", "titel": "Verspätung",
     "info": tab([
         ("um wie viel?", "опа́здывает на два́дцать мину́т", "hat 20 Minuten Verspätung", "Akkusativ"),
         ("mit was?", "с опозда́нием на час", "mit einer Stunde Verspätung", "Instrumental"),
         ("ohne was?", "без опозда́ния", "ohne Verspätung", "Genitiv"),
         ("gemäß", "по расписа́нию", "nach Fahrplan, pünktlich", "Dativ"),
         ("verpassen", "опозда́ть на по́езд", "den Zug verpassen", "Akkusativ")])
     + "<p>Vorsicht: <b>че́рез</b> два́дцать мину́т = „in 20 Minuten“ – das ist keine Verspätung.</p>"},
    {"id": "wagen", "titel": "Wagen und Platz",
     "info": tab([
         ("wo?", "в пя́том ваго́не · на ни́жней по́лке", "im 5. Wagen · auf dem unteren Bett", "Präpositiv"),
         ("wohin?", "в пя́тый ваго́н · на ве́рхнюю по́лку", "in den 5. Wagen · auf die obere Ablage", "Akkusativ"),
         ("Nummer", "ваго́н но́мер пять", "Wagen Nummer 5", "Nominativ")])
     + "<p><b>купе́</b> (Abteil) ändert sich nie – den Fall zeigt nur die Zahl davor: в тре́тьем купе́.</p>"},
    {"id": "kasse", "titel": "An der Kasse",
     "info": tab([
         ("bis wohin?", "биле́т до Каза́ни", "Fahrkarte nach Kasan", "Genitiv"),
         ("für wann?", "биле́т на за́втра · на пя́тое ма́я", "für morgen · für den 5. Mai", "Akkusativ"),
         ("an welchem Tag?", "пя́того ма́я", "am 5. Mai", "Genitiv"),
         ("wie viele?", "два биле́та · пять биле́тов", "zwei · fünf Fahrkarten", "Genitiv"),
         ("womit?", "ка́ртой · нали́чными", "mit Karte · bar", "Instrumental")])},
    {"id": "alles", "titel": "Alles gemischt", "runde": 10,
     "info": "<p>Jetzt kommt alles durcheinander. Erst fragen: <b>wohin? wo? woher? wann? womit?</b> – dann den Fall wählen.</p>"},
]


def kasus():
    for a in AUFGABEN:
        for o in a["falsch"]:
            assert o["text"] != a["richtig"]["text"], a["text"]
    return {"titel": "Fälle am Bahnhof", "schritte": SCHRITTE, "aufgaben": AUFGABEN}


if __name__ == "__main__":
    from collections import Counter
    k = kasus()
    print(len(k["aufgaben"]), "Aufgaben", dict(Counter(a["schritt"] for a in k["aufgaben"])))
    for a in k["aufgaben"]:
        print(a["schritt"], "|", a["richtig"]["satz"], "|", a["de"], "|", " / ".join(o["text"] for o in a["falsch"]))
