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
 # Zum Bolschoi: ab der Universität mit der roten Linie, dann zu Fuß zur Station «Театра́льная» (Plan: werkzeuge/bolschoi/quellen.md)
 {"id": "bolshoi", "ab": "universitet", "ab_name": "Университе́т", "richtung": "к Большо́му теа́тру", "richtung_de": "zum Bolschoi-Theater", "ru": "Большо́й теа́тр", "zusatz": "от ста́нции «Университе́т» · перехо́д на «Театра́льную»", "zusatz_de": "ab der Universität, Übergang zur Theaterstation", "de": "Zum Bolschoi-Theater", "icon": "🎭",
  "anfahrt": {"ru": "Снача́ла – на ста́нцию «Университе́т». Там начина́ется пое́здка.", "de": "Zuerst zur Station Universität. Dort beginnt die Fahrt."},
  "danach": {"st": "teatralnaya", "name": "Театра́льная", "knopf": "Zur Station «Театра́льная»", "ru": "Переходи́те на ста́нцию «Театра́льная».", "de": "Gehen Sie hinüber zur Station Teatralnaja.",
             "info": {"ru": "Здесь есть ма́ленькие фарфо́ровые фигу́ры в национа́льных костю́мах.", "de": "Hier gibt es kleine Porzellanfiguren in Nationaltrachten."}},
  "ankunft": "Вы́ход к Большо́му теа́тру.", "ankunft_de": "Ausgang zum Bolschoi-Theater.", "satz": "Я иду́ в Большо́й теа́тр.", "satz_de": "Ich gehe ins Bolschoi-Theater.",
  "linien": [{"farbe": ROT, "nr": 1, "halte": [
    ("universitet", "Университе́т", "Э́та ста́нция рабо́тает с 1959 го́да.", "Diese Station ist seit 1959 in Betrieb."),
    ("vorobyovy", "Воробьёвы го́ры", "Э́та ста́нция нахо́дится на мосту́. Из о́кон видна́ Москва́-река́.", "Diese Station liegt auf einer Brücke. Aus den Fenstern sieht man die Moskwa."),
    (None, "…", "По́езд проезжа́ет Спорти́вную, Фру́нзенскую и ещё не́сколько ста́нций.", "Der Zug fährt an Sportiwnaja, Frunsenskaja und ein paar weiteren Stationen vorbei."),
    ("okhotny", "Охо́тный Ряд", "Здесь перехо́д на ста́нцию «Театра́льная».", "Hier ist der Übergang zur Station Teatralnaja."),
  ]}]},
 # Zurück zur Universität: vom Theater zu Fuß zur roten Linie
 {"id": "vysotka", "ab": "teatralnaya", "ab_name": "Театра́льная", "richtung": "к университе́ту", "richtung_de": "zur Universität", "ru": "Университе́т", "zusatz": "от ста́нции «Театра́льная» · перехо́д на «Охо́тный Ряд»", "zusatz_de": "ab der Theaterstation, Übergang zur roten Linie", "de": "Zur Universität", "icon": "🎓",
  "davor": {"st": "teatralnaya", "name": "Театра́льная", "knopf": "Zur roten Linie", "ru": "Переходи́те на ста́нцию «Охо́тный Ряд».", "de": "Gehen Sie hinüber zur Station Ochotny Rjad."},
  "ankunft": "Вы́ход к университе́ту.", "ankunft_de": "Ausgang zur Universität.", "satz": "Я иду́ в университе́т.", "satz_de": "Ich gehe in die Universität.",
  "linien": [{"farbe": ROT, "nr": 1, "halte": [
    ("okhotny", "Охо́тный Ряд", "Э́та ста́нция рабо́тает с 1935 го́да.", "Diese Station ist seit 1935 in Betrieb."),
    (None, "…", "По́езд проезжа́ет Парк культу́ры, Фру́нзенскую и ещё не́сколько ста́нций.", "Der Zug fährt an Park Kultury, Frunsenskaja und ein paar weiteren Stationen vorbei."),
    ("vorobyovy", "Воробьёвы го́ры", "Э́та ста́нция нахо́дится на мосту́. Из о́кон видна́ Москва́-река́.", "Diese Station liegt auf einer Brücke. Aus den Fenstern sieht man die Moskwa."),
    ("universitet", "Университе́т", "Ря́дом Моско́вский университе́т.", "In der Nähe ist die Moskauer Universität."),
  ]}]},
]

# Stationsnamen auf Deutsch (Bedeutung des Namens)
NAMEN_DE = {"Охо́тный Ряд": "Ochotny Rjad („Wildbret-Reihe“)", "Лубя́нка": "Lubjanka", "Чи́стые пруды́": "Tschistyje Prudy („Saubere Teiche“)",
 "Кра́сные Воро́та": "Krasnyje Worota („Rotes Tor“)", "Комсомо́льская": "Komsomolskaja", "Пло́щадь Револю́ции": "Ploschtschad Rewoljuzii („Platz der Revolution“)",
 "Арба́тская": "Arbatskaja (am Arbat)", "Смоле́нская": "Smolenskaja (nach Smolensk)", "Ки́евская": "Kijewskaja (nach Kiew)", "Парк Побе́ды": "Park Pobedy („Siegespark“)",
 "Ми́нская": "Minskaja (nach Minsk)", "Со́лнцево": "Solnzewo", "Аэропо́рт Вну́ково": "Flughafen Wnukowo", "…": "weitere Stationen",
 "Университе́т": "Universitet („Universität“)", "Воробьёвы го́ры": "Worobjowy Gory („Sperlingsberge“)", "Театра́льная": "Teatralnaja („Theaterstation“)"}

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
