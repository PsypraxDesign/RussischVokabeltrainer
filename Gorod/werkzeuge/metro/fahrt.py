"""Die Fahrten der Metro: Ziele, Linien, Halte mit einem einfachen Satz zu jeder Station (Stufe „Fahrt“, static/bausteine/metro.js).

Halt: (Modell st_<id> oder None = Strecke ohne Halt im Spiel, Name, Satz ru, Satz de). Die Sätze sagen nur Belegtes:
Wikipedia (Ploschtschad Rewoljuzii, Arbatskaja, Kijewskaja, Park Pobedy, Komsomolskaja), lgz.ru, archi.ru, msk1.ru (Wnukowo)."""
ROT, BLAU, GELB = "#e42313", "#0072ba", "#f2c200"

ZIELE = [
 {"id": "vokzal", "richtung": "к вокза́лам", "richtung_de": "zu den Bahnhöfen", "ru": "Комсомо́льская", "zusatz": "Ленингра́дский · Яросла́вский · Каза́нский вокза́л", "zusatz_de": "Leningrader, Jaroslawler und Kasaner Bahnhof", "de": "Zu den drei Bahnhöfen", "icon": "🚆",
  "ankunft": "Вы́ход к вокза́лам.", "ankunft_de": "Ausgang zu den Bahnhöfen.", "satz": "Я иду́ на вокза́л.", "satz_de": "Ich gehe zum Bahnhof.",
  "linien": [{"farbe": ROT, "nr": 1, "halte": [
    ("okhotny", "Охо́тный Ряд", "Э́та ста́нция рабо́тает с 1935 го́да.", "Diese Station ist seit 1935 in Betrieb."),
    ("lubyanka", "Лубя́нка", "Э́та ста́нция нахо́дится в це́нтре Москвы́.", "Diese Station liegt im Zentrum von Moskau."),
    ("chistye", "Чи́стые пруды́", "Чи́стые пруды́ – э́то краси́вое ме́сто в Москве́. Там есть пруд.", "Tschistyje Prudy („Saubere Teiche“) ist ein schöner Ort in Moskau. Dort gibt es einen Teich."),
    ("krasnye", "Кра́сные Воро́та", "Пило́ны здесь кра́сные, как и назва́ние ста́нции.", "Die Pfeiler hier sind rot – wie der Name der Station."),
    ("komsomol", "Комсомо́льская", "Здесь ря́дом три вокза́ла.", "Hier in der Nähe sind drei Bahnhöfe."),
  ]}]},
 {"id": "aeroport", "richtung": "в аэропо́рт", "richtung_de": "zum Flughafen", "ru": "Аэропо́рт Вну́ково", "zusatz": "переса́дка на ста́нции «Парк Побе́ды»", "zusatz_de": "Umsteigen an der Station Park Pobedy", "de": "Zum Flughafen Wnukowo", "icon": "✈️",
  "ankunft": "Вы́ход к аэропо́рту.", "ankunft_de": "Ausgang zum Flughafen.", "satz": "Я иду́ в аэропо́рт.", "satz_de": "Ich gehe in den Flughafen.",
  "linien": [
   {"farbe": BLAU, "nr": 3, "halte": [
    ("revolution", "Пло́щадь Револю́ции", "На э́той ста́нции мно́го бро́нзовых фигу́р.", "In dieser Station stehen viele Bronzefiguren."),
    ("arbat", "Арба́тская", "Арба́т – э́то ста́рая у́лица в це́нтре Москвы́.", "Der Arbat ist eine alte Straße im Zentrum von Moskau."),
    ("smolensk", "Смоле́нская", "Смоле́нск – э́то го́род на за́паде Росси́и.", "Smolensk ist eine Stadt im Westen Russlands."),
    ("kiev", "Ки́евская", "Здесь ря́дом Ки́евский вокза́л.", "Hier in der Nähe ist der Kiewer Bahnhof."),
    ("pobeda", "Парк Побе́ды", "Э́та ста́нция о́чень глубо́кая: 84 ме́тра.", "Diese Station liegt sehr tief: 84 Meter."),
   ]},
   {"farbe": GELB, "nr": 8, "halte": [
    ("pobeda", "Парк Побе́ды", "", ""),
    ("minsk", "Ми́нская", "Минск – э́то столи́ца Белару́си.", "Minsk ist die Hauptstadt von Belarus."),
    (None, "…", "По́езд проезжа́ет ещё не́сколько ста́нций.", "Der Zug fährt an noch ein paar Stationen vorbei."),
    ("solntsevo", "Со́лнцево", "Э́та ста́нция све́тлая, как со́лнце.", "Diese Station ist hell wie die Sonne."),
    (None, "…", "По́езд проезжа́ет ещё не́сколько ста́нций.", "Der Zug fährt an noch ein paar Stationen vorbei."),
    ("vnukovo", "Аэропо́рт Вну́ково", "Э́та ста́нция рабо́тает с 2023 го́да.", "Diese Station ist seit 2023 in Betrieb."),
   ]}]},
]

# Stationsnamen auf Deutsch (Bedeutung des Namens)
NAMEN_DE = {"Охо́тный Ряд": "Ochotny Rjad („Wildbret-Reihe“)", "Лубя́нка": "Lubjanka", "Чи́стые пруды́": "Tschistyje Prudy („Saubere Teiche“)",
 "Кра́сные Воро́та": "Krasnyje Worota („Rotes Tor“)", "Комсомо́льская": "Komsomolskaja", "Пло́щадь Револю́ции": "Ploschtschad Rewoljuzii („Platz der Revolution“)",
 "Арба́тская": "Arbatskaja (am Arbat)", "Смоле́нская": "Smolenskaja (nach Smolensk)", "Ки́евская": "Kijewskaja (nach Kiew)", "Парк Побе́ды": "Park Pobedy („Siegespark“)",
 "Ми́нская": "Minskaja (nach Minsk)", "Со́лнцево": "Solnzewo", "Аэропо́рт Вну́ково": "Flughafen Wnukowo", "…": "weitere Stationen"}

# Texte rund um die Fahrt; {st} = Name der Station
TEXTE = {
 "wohin": ("Куда́ вы е́дете?", "Wohin fahren Sie?"),
 "uebergang": ("Перехо́д на ста́нцию «{st}».", "Übergang zur Station {st}."),
 "zug_kommt": ("По́езд прибыва́ет. Отойди́те от кра́я платфо́рмы!", "Der Zug fährt ein. Treten Sie von der Bahnsteigkante zurück!"),
 "zug_da": ("Две́ри открыва́ются. Проходи́те в ваго́н!", "Die Türen öffnen sich. Gehen Sie in den Wagen!"),
 "ab": ("Осторо́жно, две́ри закрыва́ются! Сле́дующая ста́нция – «{st}».", "Vorsicht, die Türen schließen! Nächste Station: {st}."),
 "an": ("Ста́нция «{st}».", "Station {st}."),
 "umsteigen": ("Ста́нция «{st}». Переса́дка на жёлтую ли́нию.", "Station {st}. Umsteigen in die gelbe Linie."),
 "drueben": ("Жёлтая ли́ния – на друго́й стороне́ платфо́рмы.", "Die gelbe Linie ist auf der anderen Seite des Bahnsteigs."),
}
