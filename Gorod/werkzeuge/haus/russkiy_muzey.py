"""Das Russische Museum (Ру́сский музе́й) im Michailowski-Palais: Wörter, Drumherum, Raum, Lektionen, Aufträge, Übungen.
Grammatik: на карти́не / на пере́днем пла́не (Präpositiv), Partizipien als Eigenschaft (плыву́щий, стоя́щий – nur erklärt), Akkusativ nach ви́деть.
Fakten: werkzeuge/petersburg/quellen.md („Russisches Museum“). Die Menschen sind erfunden, alle Bilder eigene Andeutungen gemeinfreier Werke.
Raum: werkzeuge/haus_blender/russkiy_muzey.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py russkiy_muzey"""
from math import pi

ZIMMER = dict(titel=("Ру́сский музе́й", "das Russische Museum"), praep="в", hin=("Я иду́ в Ру́сский музе́й.", "Ich gehe ins Russische Museum."),
              laden="Im Michailowski-Palais geht das Licht an …", farbe="#8a6a2f", nebenan=["nevskiy"],
              hinweis="Du bist im Russischen Museum, im Michailowski-Palais. Alle Bilder sind eigene, vereinfachte Andeutungen – tippe sie an, auch Welle, Pferd und Stein!")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis)
    ("kartina", "карти́на", "das Gemälde", "f", "На карти́не го́род и лю́ди.", "Auf dem Gemälde sind eine Stadt und Menschen.", "на карти́не – Präpositiv, denn wo?"),
    ("ikona", "ико́на", "die Ikone", "f", "Э́та ико́на о́чень дре́вняя.", "Diese Ikone ist sehr alt.", "дре́вняя – weiche Endung, weiblich."),
    ("angel", "а́нгел", "der Engel", "m", "У а́нгела золоты́е во́лосы.", "Der Engel hat goldenes Haar.", "у а́нгела – Genitiv, denn у (bei). во́лосы ist Mehrzahl."),
    ("more", "мо́ре", "das Meer", "n", "Мо́ре зелёное и бу́рное.", "Das Meer ist grün und stürmisch.", "зелёное – sächlich wie мо́ре."),
    ("volna", "волна́", "die Welle", "f", "Идёт больша́я волна́.", "Eine große Welle kommt.", "больша́я волна́ – Nominativ, denn was kommt?"),
    ("moryaki", "моряки́", "die Seeleute", "pl", "Моряки́ де́ржатся за ма́чту.", "Die Seeleute halten sich am Mast fest.", "за ма́чту – Akkusativ, denn держа́ться за (sich festhalten an)."),
    ("solntse", "со́лнце", "die Sonne", "n", "Со́лнце встаёт над мо́рем.", "Die Sonne geht über dem Meer auf.", "над мо́рем – Instrumental, denn над (über)."),
    ("burlaki", "бурлаки́", "die Treidler", "pl", "Бурлаки́ тя́нут ба́ржу.", "Die Treidler ziehen den Lastkahn.", "ба́ржу – Akkusativ, denn was ziehen sie? -а → -у."),
    ("barzha", "ба́ржа", "der Lastkahn", "f", "Ба́ржа больша́я и тяжёлая.", "Der Lastkahn ist groß und schwer.", "тяжёлая – weiblich wie ба́ржа."),
    ("reka", "река́", "der Fluss", "f", "Э́то река́ Во́лга.", "Das ist der Fluss Wolga.", "река́ Во́лга – beide im Nominativ."),
    ("bereg", "бе́рег", "das Ufer", "m", "Они́ иду́т по бе́регу.", "Sie gehen am Ufer entlang.", "по бе́регу – по verlangt den Dativ."),
    ("vityaz", "ви́тязь", "der Recke (Ritter)", "m", "Ви́тязь смо́трит на ка́мень.", "Der Recke blickt auf den Stein.", "на ка́мень – Akkusativ, denn смотре́ть на (ansehen)."),
    ("kon", "конь", "das Ross", "m", "Под ви́тязем бе́лый конь.", "Der Recke sitzt auf einem weißen Ross.", "под ви́тязем – Instrumental, denn под bei „wo?“. конь ist das feierliche Wort für ло́шадь."),
    ("kamen", "ка́мень", "der Stein", "m", "На ка́мне на́дпись.", "Auf dem Stein steht eine Inschrift.", "на ка́мне – Präpositiv; das е fällt aus: ка́мень → на ка́мне."),
    ("kvadrat", "квадра́т", "das Quadrat", "m", "Квадра́т соверше́нно чёрный.", "Das Quadrat ist völlig schwarz.", "чёрный – männlich wie квадра́т."),
    ("molbert", "мольбе́рт", "die Staffelei", "m", "Карти́на стои́т на мольбе́рте.", "Das Bild steht auf der Staffelei.", "на мольбе́рте – Präpositiv, denn wo?"),
    ("kist", "кисть", "der Pinsel", "f", "Она́ берёт кисть.", "Sie nimmt den Pinsel.", "кисть ist weiblich; der Akkusativ ist wie der Nominativ."),
    ("palitra", "пали́тра", "die Palette", "f", "На пали́тре пять цвето́в.", "Auf der Palette sind fünf Farben.", "пять цвето́в – nach пять der Genitiv Mehrzahl."),
    ("kraski", "кра́ски", "die Farben (Tuben)", "pl", "Кра́ски лежа́т на сту́ле.", "Die Farben liegen auf dem Hocker.", "на сту́ле – Präpositiv, denn wo?"),
    ("khudozhnitsa", "худо́жница", "die Malerin", "f", "Худо́жница пи́шет мо́ре.", "Die Malerin malt das Meer.", "Bilder „schreibt“ man: писа́ть карти́ну."),
    ("ekskursovod", "экскурсово́д", "die Museumsführerin", "m", "Экскурсово́д пока́зывает на карти́ну.", "Die Führerin zeigt auf das Bild.", "на карти́ну – Akkusativ, denn wohin? экскурсово́д ist grammatisch männlich."),
]

U = [
    ("stena", "стена́", "die Wand", "f", "Ико́ны вися́т на стене́.", "Die Ikonen hängen an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Потоло́к высо́кий и бе́лый.", "Die Decke ist hoch und weiß.", "männlich: высо́кий, бе́лый."),
    ("pol", "парке́т", "das Parkett", "m", "Парке́т ста́рый и краси́вый.", "Das Parkett ist alt und schön.", "männlich."),
    ("dver", "дверь", "die Tür", "f", "Дверь открыва́ется.", "Die Tür geht auf.", "открыва́ется – sie öffnet sich."),
    ("okno", "окно́", "das Fenster", "n", "За окно́м сад.", "Vor dem Fenster ist ein Garten.", "за окно́м – Instrumental, denn за bei „wo?“."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Не сади́тесь на подоко́нник!", "Setzen Sie sich nicht auf die Fensterbank!", "на подоко́нник – Akkusativ, denn wohin?"),
    ("shtora", "што́ра", "der Vorhang", "f", "Што́ры све́тлые.", "Die Vorhänge sind hell.", "све́тлые – Mehrzahl."),
    ("lyustra", "лю́стра", "der Kronleuchter", "f", "Лю́стра о́чень краси́вая.", "Der Kronleuchter ist sehr schön.", "weiblich."),
    ("kolonna", "коло́нна", "die Säule", "f", "В за́ле бе́лые коло́нны.", "Im Saal stehen weiße Säulen.", "в за́ле – Präpositiv, denn wo?"),
    ("rama", "ра́ма", "der Bilderrahmen", "f", "Ра́ма золота́я.", "Der Rahmen ist golden.", "weiblich: золота́я."),
    ("tablichka", "табли́чка", "das Schildchen", "f", "На табли́чке фами́лия худо́жника.", "Auf dem Schildchen steht der Name des Malers.", "худо́жника – Genitiv, denn wessen Name?"),
    ("skameyka", "скаме́йка", "die Bank (zum Sitzen)", "f", "Мо́жно посиде́ть на скаме́йке.", "Man kann sich auf die Bank setzen.", "мо́жно + Grundform."),
    ("ograzhdenie", "огражде́ние", "die Absperrung", "n", "За огражде́ние нельзя́.", "Hinter die Absperrung darf man nicht.", "нельзя́ – man darf nicht."),
    ("znak", "знак «Не тро́гать!»", "das Verbotsschild „Nicht berühren“", "m", "Здесь напи́сано: «Не тро́гать!»", "Hier steht: „Nicht berühren!“", "не тро́гать – Grundform als Verbot."),
    ("stul", "табуре́т", "der Hocker", "m", "Пали́тра на табуре́те.", "Die Palette liegt auf dem Hocker.", "на табуре́те – Präpositiv, denn wo?"),
    ("stoyka", "сто́йка", "der Info-Tisch", "f", "Спроси́те у сто́йки.", "Fragen Sie am Info-Tisch.", "у сто́йки – Genitiv, denn у (bei)."),
    ("audiogid", "аудиоги́д", "der Audioguide", "m", "Мо́жно взять аудиоги́д?", "Kann ich einen Audioguide bekommen?", "взять аудиоги́д – Akkusativ, unbelebt."),
    ("naushniki", "нау́шники", "die Kopfhörer", "pl", "Наде́ньте нау́шники.", "Setzen Sie die Kopfhörer auf.", "нау́шники – nur in der Mehrzahl gebräuchlich."),
    ("buklet", "букле́т", "das Faltblatt", "m", "Букле́т беспла́тный.", "Das Faltblatt ist kostenlos.", "männlich."),
    ("vyveska", "вы́веска", "das große Schild", "f", "На вы́веске напи́сано «Ру́сский музе́й».", "Auf dem Schild steht „Russisches Museum“.", "на вы́веске – Präpositiv."),
    ("plan", "план музе́я", "der Museumsplan", "m", "План музе́я стои́т у вхо́да.", "Der Museumsplan steht am Eingang.", "у вхо́да – Genitiv, denn у."),
    ("molniya", "мо́лния", "der Blitz", "f", "В не́бе сверка́ет мо́лния.", "Am Himmel zuckt ein Blitz.", "в не́бе – Präpositiv, denn wo?"),
    ("lyudi", "лю́ди", "die Menschen", "pl", "Лю́ди бегу́т из го́рода.", "Die Menschen fliehen aus der Stadt.", "из го́рода – Genitiv, denn из."),
    ("dom", "дом", "das Haus", "m", "Дома́ па́дают.", "Die Häuser stürzen ein.", "Mehrzahl: дом → дома́."),
    ("nebo", "не́бо", "der Himmel", "n", "Не́бо ро́зовое и жёлтое.", "Der Himmel ist rosa und gelb.", "sächlich: ро́зовое."),
    ("kopyo", "копьё", "die Lanze", "n", "Ви́тязь де́ржит копьё.", "Der Recke hält eine Lanze.", "копьё – Akkusativ wie Nominativ (sächlich)."),
    ("voron", "во́рон", "der Rabe", "m", "Над по́лем лета́ют во́роны.", "Über dem Feld fliegen Raben.", "над по́лем – Instrumental, denn над."),
    ("pole", "по́ле", "das Feld", "n", "Вокру́г по́ле.", "Ringsum ist Feld.", "sächlich."),
]

_FIG = dict(
    anna=dict(name="А́нна Серге́евна", wort="ekskursovod", stimme="weiblich", frau=True, haar="#8a8078", haube="#8a8078", oben="#2f5a5a", latz="#2f5a5a", halstuch="#e8b43a", hose="#c9967a",
              x=3.55, z=-7.0, ry=0.35),
    katya=dict(name="Ка́тя", wort="khudozhnitsa", stimme="weiblich", frau=True, haar="#a8582a", tuch="#3a6ab0", oben="#d8cfc0", latz="#8a3a4a", hose="#4a4a58", x=8.45, z=-4.3, ry=-2.62, arme="vor"),
    petr=dict(name="Пётр", stimme="maennlich", haar="#4a3020", oben="#5a7a4a", hose="#3a3a48", x=5.2, z=-3.2, ry=pi, weg=True),
)

RAUM = dict(
    helligkeit=1.5,     # Umgebungslicht für die Menschen im endgültig gebackenen Raum
    start=dict(x=5.5, z=-1.7, dreh=0.02, neig=-0.01),
    orte=[dict(ru="Весь зал", de="ganzer Saal"),
          dict(ru="Помпе́я", de="Pompeji", x=2.2, z=-5.6, dreh=0.0, neig=0.02),
          dict(ru="Девя́тый вал", de="Die neunte Woge", x=5.65, z=-5.4, dreh=0.0, neig=0.03),
          dict(ru="Бурлаки́", de="Die Treidler", x=8.9, z=-6.3, dreh=-0.05, neig=0.02),
          dict(ru="Ви́тязь", de="Der Recke", x=3.0, z=-6.6, dreh=pi / 2, neig=0.02),
          dict(ru="Ико́ны", de="Ikonen", x=2.6, z=-3.3, dreh=pi / 2, neig=0.0),
          dict(ru="Квадра́т", de="Das Quadrat", x=8.0, z=-3.5, dreh=-pi / 2 + 0.2, neig=0.03),
          dict(ru="Мольбе́рт", de="Staffelei", x=7.0, z=-3.0, dreh=-0.5, neig=-0.22)],
    figuren=_FIG,
    hindernisse=[[3.3, -7.25, 3.8, -6.75], [8.2, -4.55, 8.7, -4.05]],      # wo Anna und Katja stehen
)


def _o(x, z, ax, ay, az):
    return dict(x=x, z=z, auf=dict(x=ax, y=ay, z=az))


_GANZ = _o(5.5, -1.8, 5.5, 1.7, -9.0)
_POMP = _o(2.2, -5.6, 2.0, 1.8, -9.0)
_VOLN = _o(5.65, -5.3, 5.65, 1.9, -9.0)
_BURL = _o(8.9, -6.2, 9.2, 1.75, -9.0)
_VITY = _o(3.0, -6.6, 0.0, 1.75, -6.6)
_ICON = _o(2.7, -3.3, 0.0, 1.65, -3.3)
_QUAD = _o(8.7, -3.6, 11.0, 1.7, -4.3)
_STUD = _o(7.0, -2.9, 8.2, 1.0, -4.9)
_INFO = _o(7.6, -3.4, 9.0, 1.2, -1.1)


def _s(ru, de, ort, **kw):
    return dict(ru=ru, de=de, ort=ort, **kw)


GESCHICHTEN = [
    dict(id="dva", ru="Два музе́я", de="Zwei Museen", zeichen="🏛️", thema="Eremitage oder Russisches Museum? Jahreszahlen",
         szenen=[
             _s("Пётр говори́т: «Я уже́ был в Эрмита́же».", "Pjotr sagt: „Ich war schon in der Eremitage.“", _GANZ, figuren=dict(petr=dict(x=4.6, z=-4.0, ry=pi))),
             _s("Ру́сский музе́й — э́то друго́й музе́й.", "Das Russische Museum ist ein anderes Museum.", _GANZ, wer="anna"),
             _s("В Эрмита́же карти́ны из ра́зных стран.", "In der Eremitage hängen Bilder aus verschiedenen Ländern.", _GANZ, wer="anna"),
             _s("А здесь — ру́сское иску́сство.", "Und hier ist russische Kunst.", _ICON, wer="anna"),
             _s("Мы в Миха́йловском дворце́.", "Wir sind im Michailowski-Palais.", _GANZ, wer="anna"),
             _s("Его́ постро́ил архите́ктор Ка́рло Ро́сси.", "Gebaut hat es der Architekt Carlo Rossi.", _POMP, wer="anna"),
             _s("Музе́й основа́л Никола́й Второ́й в ты́сяча восемьсо́т девяно́сто пя́том году́.", "Nikolaus der Zweite gründete das Museum 1895.", _VOLN, wer="anna"),
             _s("Откры́ли музе́й в ты́сяча восемьсо́т девяно́сто восьмо́м году́.", "Eröffnet wurde das Museum 1898.", _VOLN, wer="anna"),
             _s("Сего́дня здесь бо́лее четырёхсо́т ты́сяч экспона́тов.", "Heute gibt es hier mehr als 400 000 Objekte.", _BURL, wer="anna"),
         ],
         fragen=[
             ("Где уже́ был Пётр?", "Wo war Pjotr schon?", ("В Эрмита́же.", "In der Eremitage."),
              [("В Третьяко́вке.", "In der Tretjakow-Galerie.", "Lies den ersten Satz."), ("В Кремле́.", "Im Kreml.", "Davon ist nicht die Rede.")]),
             ("Како́е иску́сство в э́том музе́е?", "Welche Kunst gibt es in diesem Museum?", ("Ру́сское.", "Russische."),
              [("То́лько италья́нское.", "Nur italienische.", "Der Name des Museums verrät es."), ("Англи́йское.", "Englische.", "Die Pfauenuhr aus England steht in der Eremitage.")]),
             ("Кто постро́ил дворе́ц?", "Wer hat den Palast gebaut?", ("Ка́рло Ро́сси.", "Carlo Rossi."),
              [("Никола́й Второ́й.", "Nikolaus der Zweite.", "Er hat das Museum gegründet, nicht den Palast gebaut."), ("Ре́пин.", "Repin.", "Repin war Maler.")]),
             ("Когда́ откры́ли музе́й?", "Wann wurde das Museum eröffnet?", ("В ты́сяча восемьсо́т девяно́сто восьмо́м году́.", "1898."),
              [("В ты́сяча восемьсо́т девяно́сто пя́том году́.", "1895.", "Das ist das Jahr der Gründung. Eröffnet wurde später."), ("В про́шлом году́.", "Letztes Jahr.", "Lies den achten Satz.")]),
         ], ordnen=[1, 2, 5, 7, 8]),
    dict(id="val", ru="Девя́тый вал", de="Die neunte Woge", zeichen="🌊", thema="Ein Bild beschreiben: на карти́не …",
         szenen=[
             _s("Э́то Айвазо́вский, «Девя́тый вал».", "Das ist Aiwasowski, „Die neunte Woge“.", _VOLN, wer="anna"),
             _s("Он написа́л э́ту карти́ну в ты́сяча восемьсо́т пятидеся́том году́.", "Er malte das Bild 1850.", _VOLN, wer="anna"),
             _s("Что вы ви́дите на карти́не?", "Was sehen Sie auf dem Bild?", _VOLN, wer="anna"),
             _s("Я ви́жу мо́ре и огро́мную волну́.", "Ich sehe das Meer und eine riesige Welle.", _VOLN, wer="petr", figuren=dict(petr=dict(x=4.5, z=-7.55, ry=0.4))),
             _s("Моряки́ де́ржатся за ма́чту.", "Die Seeleute halten sich am Mast fest.", _VOLN, wer="petr"),
             _s("Им о́чень стра́шно.", "Sie haben große Angst.", _VOLN, wer="petr"),
             _s("Но посмотри́те: встаёт со́лнце.", "Aber sehen Sie: Die Sonne geht auf.", _VOLN, wer="anna"),
             _s("Э́то карти́на о наде́жде.", "Das ist ein Bild über die Hoffnung.", _VOLN, wer="anna"),
         ],
         fragen=[
             ("Кто написа́л карти́ну?", "Wer hat das Bild gemalt?", ("Айвазо́вский.", "Aiwasowski."),
              [("Ре́пин.", "Repin.", "Repin malte die Treidler."), ("Васнецо́в.", "Wasnezow.", "Wasnezow malte den Recken.")]),
             ("Что де́лают моряки́?", "Was tun die Seeleute?", ("Де́ржатся за ма́чту.", "Sie halten sich am Mast fest."),
              [("Ло́вят ры́бу.", "Sie fangen Fische.", "Bei diesem Sturm fischt niemand."), ("Спят.", "Sie schlafen.", "Lies den fünften Satz.")]),
             ("Что встаёт?", "Was geht auf?", ("Со́лнце.", "Die Sonne."),
              [("Луна́.", "Der Mond.", "Es wird Morgen."), ("Ту́ча.", "Eine Wolke.", "Lies den siebten Satz.")]),
             ("О чём э́та карти́на?", "Wovon handelt das Bild?", ("О наде́жде.", "Von der Hoffnung."),
              [("О войне́.", "Vom Krieg.", "Es gibt keinen Kampf."), ("О любви́.", "Von der Liebe.", "Lies den letzten Satz.")]),
         ], ordnen=[1, 3, 4, 7, 8]),
    dict(id="burlaki", ru="Бурлаки́ на Во́лге", de="Die Wolgatreidler", zeichen="🚣", thema="Mehrzahl: они́ тя́нут, они́ иду́т",
         szenen=[
             _s("А э́то Илья́ Ре́пин, «Бурлаки́ на Во́лге».", "Und das ist Ilja Repin, „Die Wolgatreidler“.", _BURL, wer="anna"),
             _s("Ре́пин писа́л карти́ну не́сколько лет.", "Repin malte mehrere Jahre an dem Bild.", _BURL, wer="anna"),
             _s("Бурлаки́ иду́т по бе́регу.", "Die Treidler gehen am Ufer entlang.", _BURL, wer="anna"),
             _s("Они́ тя́нут тяжёлую ба́ржу.", "Sie ziehen einen schweren Lastkahn.", _BURL, wer="anna"),
             _s("Како́й тру́дный труд!", "Was für eine schwere Arbeit!", _BURL, wer="petr", figuren=dict(petr=dict(x=9.8, z=-7.95, ry=-0.6))),
             _s("Им жа́рко, и они́ о́чень уста́ли.", "Ihnen ist heiß, und sie sind sehr müde.", _BURL, wer="petr"),
             _s("Карти́ну купи́л вели́кий князь Влади́мир.", "Gekauft hat das Bild Großfürst Wladimir.", _BURL, wer="anna"),
             _s("С ты́сяча девятьсо́т восемна́дцатого го́да она́ здесь, в музе́е.", "Seit 1918 ist es hier im Museum.", _BURL, wer="anna"),
         ],
         fragen=[
             ("Где иду́т бурлаки́?", "Wo gehen die Treidler?", ("По бе́регу.", "Am Ufer entlang."),
              [("По мосту́.", "Über eine Brücke.", "Eine Brücke gibt es nicht."), ("По у́лице.", "Auf der Straße.", "Lies den dritten Satz.")]),
             ("Что они́ тя́нут?", "Was ziehen sie?", ("Ба́ржу.", "Den Lastkahn."),
              [("Теле́гу.", "Einen Karren.", "Sie ziehen etwas, das schwimmt."), ("Ма́чту.", "Einen Mast.", "Der Mast gehört zum Aiwasowski-Bild.")]),
             ("Кто купи́л карти́ну?", "Wer kaufte das Bild?", ("Вели́кий князь Влади́мир.", "Großfürst Wladimir."),
              [("Никола́й Второ́й.", "Nikolaus der Zweite.", "Er gründete das Museum."), ("Екатери́на.", "Katharina.", "Sie kaufte Bilder für die Eremitage.")]),
             ("С како́го го́да карти́на в музе́е?", "Seit welchem Jahr ist das Bild im Museum?", ("С ты́сяча девятьсо́т восемна́дцатого.", "Seit 1918."),
              [("С ты́сяча восемьсо́т девяно́сто восьмо́го.", "Seit 1898.", "Damals wurde das Museum eröffnet; das Bild kam später."), ("С про́шлого го́да.", "Seit letztem Jahr.", "Lies den letzten Satz.")]),
         ], ordnen=[1, 3, 4, 7, 8]),
    dict(id="vityaz", ru="Ви́тязь на распу́тье", de="Der Recke am Scheideweg", zeichen="🐎", thema="Напра́во, нале́во, пря́мо – rechts, links, geradeaus",
         szenen=[
             _s("Э́то Васнецо́в, «Ви́тязь на распу́тье».", "Das ist Wasnezow, „Der Recke am Scheideweg“.", _VITY, wer="anna"),
             _s("Э́та карти́на ты́сяча восемьсо́т во́семьдесят второ́го го́да.", "Dieses Bild stammt aus dem Jahr 1882.", _VITY, wer="anna"),
             _s("Ви́тязь на бе́лом коне́ стои́т у ка́мня.", "Der Recke auf dem weißen Ross steht am Stein.", _VITY, wer="anna"),
             _s("Куда́ ему́ е́хать?", "Wohin soll er reiten?", _VITY, wer="anna"),
             _s("Нале́во, напра́во и́ли пря́мо?", "Nach links, nach rechts oder geradeaus?", _VITY, wer="anna"),
             _s("Я бы пое́хал домо́й!", "Ich würde nach Hause reiten!", _VITY, wer="petr", figuren=dict(petr=dict(x=1.0, z=-8.0, ry=1.1))),
             _s("Но ска́зочный ви́тязь так не де́лает.", "Aber ein Märchenheld tut so etwas nicht.", _VITY, wer="anna"),
             _s("Он до́лго ду́мает.", "Er denkt lange nach.", _VITY, wer="anna"),
         ],
         fragen=[
             ("Где стои́т ви́тязь?", "Wo steht der Recke?", ("У ка́мня.", "Am Stein."),
              [("У реки́.", "Am Fluss.", "Einen Fluss gibt es hier nicht."), ("У две́ри.", "An der Tür.", "Lies den dritten Satz.")]),
             ("Како́й у него́ конь?", "Wie sieht sein Ross aus?", ("Бе́лый.", "Weiß."),
              [("Чёрный.", "Schwarz.", "Schwarz sind die Raben."), ("Ры́жий.", "Fuchsrot.", "Schau auf das Bild.")]),
             ("Куда́ мо́жно е́хать?", "Wohin kann man reiten?", ("Нале́во, напра́во и́ли пря́мо.", "Links, rechts oder geradeaus."),
              [("То́лько наза́д.", "Nur zurück.", "Lies den fünften Satz."), ("То́лько наве́рх.", "Nur nach oben.", "Ein Pferd kann nicht fliegen.")]),
             ("Кто хо́чет домо́й?", "Wer will nach Hause?", ("Пётр.", "Pjotr."),
              [("Ви́тязь.", "Der Recke.", "Er überlegt noch."), ("А́нна Серге́евна.", "Anna Sergejewna.", "Sie erzählt nur.")]),
         ], ordnen=[1, 3, 4, 6, 8]),
    dict(id="kvadrat", ru="Ико́на и квадра́т", de="Ikone und Quadrat", zeichen="⬛", thema="Alt und neu: века́",
         szenen=[
             _s("Вот са́мая дре́вняя ико́на музе́я.", "Hier ist die älteste Ikone des Museums.", _ICON, wer="anna"),
             _s("Э́то «А́нгел Златы́е власы́», двена́дцатый век.", "Das ist der „Engel mit dem goldenen Haar“, 12. Jahrhundert.", _ICON, wer="anna"),
             _s("«Власы́» — э́то ста́рое сло́во: во́лосы.", "„Wlasy“ ist ein altes Wort für „wolosy“, Haare.", _ICON, wer="anna"),
             _s("А там — «Чёрный квадра́т» Мале́вича.", "Und dort ist das „Schwarze Quadrat“ von Malewitsch.", _QUAD, wer="anna"),
             _s("Э́то всё? Про́сто квадра́т?", "Ist das alles? Einfach ein Quadrat?", _QUAD, wer="petr", figuren=dict(petr=dict(x=10.5, z=-3.2, ry=-1.7))),
             _s("Пе́рвый квадра́т худо́жник написа́л в ты́сяча девятьсо́т пятна́дцатом году́.", "Das erste Quadrat malte der Künstler 1915.", _QUAD, wer="anna"),
             _s("Тот виси́т в Москве́, в Третьяко́вке.", "Jenes hängt in Moskau, in der Tretjakow-Galerie.", _QUAD, wer="anna"),
             _s("Здесь — бо́лее по́здний вариа́нт.", "Hier ist eine spätere Fassung.", _QUAD, wer="anna"),
             _s("Одни́м он нра́вится, други́м нет.", "Den einen gefällt es, den anderen nicht.", _QUAD, wer="anna"),
         ],
         fragen=[
             ("Како́го ве́ка ико́на?", "Aus welchem Jahrhundert ist die Ikone?", ("Двена́дцатого.", "Aus dem 12."),
              [("Двадца́того.", "Aus dem 20.", "Aus dem 20. ist das Quadrat."), ("Восемна́дцатого.", "Aus dem 18.", "Lies den zweiten Satz.")]),
             ("Что зна́чит «власы́»?", "Was bedeutet „wlasy“?", ("Во́лосы.", "Haare."),
              [("Глаза́.", "Augen.", "Schau auf den dritten Satz."), ("Кры́лья.", "Flügel.", "Flügel heißen anders.")]),
             ("Где пе́рвый «Чёрный квадра́т»?", "Wo hängt das erste „Schwarze Quadrat“?", ("В Третьяко́вке.", "In der Tretjakow-Galerie."),
              [("Здесь.", "Hier.", "Hier hängt eine spätere Fassung."), ("В Эрмита́же.", "In der Eremitage.", "Lies den siebten Satz.")]),
             ("Всем нра́вится квадра́т?", "Gefällt das Quadrat allen?", ("Нет, не всем.", "Nein, nicht allen."),
              [("Да, всем.", "Ja, allen.", "Lies den letzten Satz."), ("Никому́.", "Niemandem.", "Einigen gefällt es doch.")]),
         ], ordnen=[1, 2, 4, 6, 8]),
]

# Wenn Anna Sergejewna spricht, steht sie so, dass man sie sieht.
_PLATZ = [(_POMP, dict(x=3.5, z=-7.4, ry=0.2)), (_VOLN, dict(x=6.85, z=-7.55, ry=-0.4)), (_BURL, dict(x=8.35, z=-7.9, ry=0.3)),
          (_VITY, dict(x=0.9, z=-5.2, ry=1.9)), (_ICON, dict(x=0.9, z=-1.9, ry=2.0)), (_QUAD, dict(x=10.45, z=-5.1, ry=-0.9))]
for _g in GESCHICHTEN:
    for _szene in _g["szenen"]:
        if _szene.get("wer") == "anna":
            for _ort, _wo in _PLATZ:
                if _szene["ort"] is _ort:
                    _szene.setdefault("figuren", {}).setdefault("anna", _wo)


def _a(ru, de, ziel, hinweis, danach, **falsch):
    return dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach, falsch=falsch)


AUFTRAG = dict(stufe="Im Saal", titel="Найди́ на карти́не", text="Anna Sergejewna fragt dich. Hör zu und tippe das Richtige an – auch mitten in den Bildern.", runde=8, aufgaben=[
    _a("Покажи́ волну́.", "Zeig die Welle.", "volna", "волну́ – Akkusativ, denn was? Links im mittleren Bild.", ("Кака́я огро́мная!", "Wie riesig!"), more="Das ist das Meer. Gesucht ist die große Welle links."),
    _a("Где моряки́?", "Wo sind die Seeleute?", "moryaki", "моряки́: auf dem Mast im Meer, unten rechts.", ("Они́ де́ржатся.", "Sie halten sich fest.")),
    _a("Найди́ со́лнце.", "Finde die Sonne.", "solntse", "со́лнце: über dem Meer.", ("Наступа́ет у́тро.", "Es wird Morgen.")),
    _a("Покажи́ ба́ржу.", "Zeig den Lastkahn.", "barzha", "ба́ржу – Akkusativ: -а → -у. Rechts im Bild mit den Treidlern.", ("Она́ тяжёлая.", "Er ist schwer."), burlaki="Das sind die Treidler. Gesucht ist das Schiff, das sie ziehen."),
    _a("Где бурлаки́?", "Wo sind die Treidler?", "burlaki", "бурлаки́: die Männer am Ufer.", ("Они́ уста́ли.", "Sie sind müde."), bereg="Das ist das Ufer. Gesucht sind die Männer."),
    _a("Найди́ коня́.", "Finde das Ross.", "kon", "коня́ – Akkusativ, denn wen? Belebt wie Genitiv. Links an der Wand.", ("Бе́лый конь!", "Ein weißes Ross!"), vityaz="Das ist der Reiter. Gesucht ist sein Pferd."),
    _a("Покажи́ ка́мень.", "Zeig den Stein.", "kamen", "ка́мень: der graue Stein vor dem Reiter.", ("На нём на́дпись.", "Darauf ist eine Inschrift.")),
    _a("Где а́нгел?", "Wo ist der Engel?", "angel", "а́нгел: die große Ikone mit dem goldenen Haar.", ("Ему́ мно́го веко́в.", "Er ist viele Jahrhunderte alt."), ikona="Das ist eine andere Ikone. Gesucht ist der Engel mit dem goldenen Haar."),
    _a("Найди́ квадра́т.", "Finde das Quadrat.", "kvadrat", "квадра́т: an der rechten Wand, zwischen den Fenstern.", ("Чёрный, как ночь.", "Schwarz wie die Nacht.")),
    _a("Покажи́ мо́лнию.", "Zeig den Blitz.", "molniya", "мо́лнию – Akkusativ: -я → -ю. Auf dem dunklen Bild links.", ("Гроза́!", "Ein Gewitter!")),
    _a("Возьми́ аудиоги́д.", "Nimm einen Audioguide.", "audiogid", "аудиоги́д: auf dem Info-Tisch rechts vom Eingang.", ("Тепе́рь слу́шайте.", "Jetzt hören Sie zu."), naushniki="Das sind die Kopfhörer. Gesucht ist der Audioguide."),
    _a("Найди́ пали́тру.", "Finde die Palette.", "palitra", "пали́тру – Akkusativ. Auf dem Hocker neben der Staffelei.", ("Ско́лько цвето́в!", "So viele Farben!"), kraski="Das sind die Farbtuben. Gesucht ist die runde Palette."),
    _a("Где кисть?", "Wo ist der Pinsel?", "kist", "кисть: im Becher auf dem Hocker.", ("Ка́тя берёт кисть.", "Katja nimmt den Pinsel.")),
    _a("Посиди́ на скаме́йке.", "Setz dich auf die Bank.", "skameyka", "на скаме́йке – Präpositiv, denn wo? Mitten im Saal.", ("Мо́жно отдохну́ть.", "Man kann sich ausruhen.")),
    _a("Найди́ мольбе́рт.", "Finde die Staffelei.", "molbert", "мольбе́рт: das Holzgestell mit dem Bild der Studentin.", ("Э́то Ка́тина рабо́та.", "Das ist Katjas Arbeit."), kartina="Das ist das Bild selbst. Gesucht ist das Gestell."),
])

REGEL_NA = ("<p><b>где?</b> на карти́не – auf dem Bild; на пере́днем пла́не – im Vordergrund; в мо́ре – im Meer; у ка́мня – am Stein.</p>"
            "<p>на und в mit „wo?“ verlangen den Präpositiv (meist -е), у verlangt den Genitiv.</p>")
REGEL_KUDA = ("<p><b>куда́?</b> нале́во – nach links, напра́во – nach rechts, пря́мо – geradeaus, наза́д – zurück, домо́й – nach Hause.</p>"
              "<p><b>где?</b> сле́ва – links, спра́ва – rechts. Wohin und wo sind verschiedene Wörter.</p>")
REGEL_VIZHU = ("<p><b>Я ви́жу … (что? кого́?)</b> Akkusativ. Weiblich -а → <b>-у</b>, -я → <b>-ю</b>. Männlich belebt wie Genitiv (конь → коня́). "
               "Männlich unbelebt und sächlich bleiben gleich.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="na", titel="Wo auf dem Bild?", zeichen="🖼️", art="luecke", regel=REGEL_NA, runde=6, aufgaben=[
        _l("На … стои́т ви́тязь на коне́.", "Auf dem Bild steht ein Recke auf einem Ross.", "карти́не", "на + Präpositiv, denn wo?", ("карти́на", "Bild (Grundform)", "Nach на (wo?) steht der Präpositiv."), ("карти́ну", "auf das Bild (wohin?)", "Gefragt ist wo, nicht wohin."), blick="vityaz"),
        _l("Ви́тязь стои́т у …", "Der Recke steht am Stein.", "ка́мня", "у + Genitiv: ка́мень → ка́мня.", ("ка́мень", "Stein (Grundform)", "Nach у steht der Genitiv."), ("ка́мне", "dem Stein (Präpositiv)", "Der Präpositiv steht nach на und в, nicht nach у."), blick="kamen"),
        _l("Моряки́ в …", "Die Seeleute sind im Meer.", "мо́ре", "в + Präpositiv: мо́ре bleibt мо́ре.", ("мо́ря", "des Meeres", "Das ist der Genitiv. в verlangt hier den Präpositiv."), ("мо́рем", "mit dem Meer", "Das ist der Instrumental."), blick="moryaki"),
        _l("Бурлаки́ иду́т по …", "Die Treidler gehen am Ufer entlang.", "бе́регу", "по + Dativ: бе́рег → бе́регу.", ("бе́рег", "Ufer (Grundform)", "Nach по steht der Dativ."), ("бе́рега", "des Ufers", "по verlangt den Dativ, nicht den Genitiv."), blick="bereg"),
        _l("Карти́на стои́т на …", "Das Bild steht auf der Staffelei.", "мольбе́рте", "на + Präpositiv, denn wo?", ("мольбе́рт", "Staffelei (Grundform)", "Nach на (wo?) steht der Präpositiv."), ("мольбе́рту", "zur Staffelei", "Das ist der Dativ."), blick="molbert"),
        _l("Пали́тра лежи́т на …", "Die Palette liegt auf dem Hocker.", "табуре́те", "на + Präpositiv: табуре́т → на табуре́те.", ("табуре́т", "Hocker (Grundform)", "Nach на (wo?) steht der Präpositiv."), ("табуре́та", "des Hockers", "Das ist der Genitiv."), blick="palitra"),
    ]),
    dict(id="vizhu", titel="Was siehst du?", zeichen="👁️", art="luecke", regel=REGEL_VIZHU, runde=6, aufgaben=[
        _l("Я ви́жу …", "Ich sehe eine Welle.", "волну́", "weiblich: волна́ → волну́.", ("волна́", "Welle (Nominativ)", "Nach ви́жу: -а wird -у."), ("волны́", "der Welle (Genitiv)", "ви́деть verlangt den Akkusativ."), blick="volna"),
        _l("Я ви́жу …", "Ich sehe ein Ross.", "коня́", "belebt männlich: wie Genitiv.", ("конь", "Ross (Nominativ)", "Ein Pferd ist belebt: Akkusativ wie Genitiv."), ("коню́", "dem Ross (Dativ)", "ви́деть verlangt den Akkusativ."), blick="kon"),
        _l("Я ви́жу …", "Ich sehe einen Stein.", "ка́мень", "männlich unbelebt: wie Nominativ.", ("ка́мня", "des Steines (Genitiv)", "Ein Stein ist unbelebt."), ("ка́мнем", "mit dem Stein", "Das ist der Instrumental."), blick="kamen"),
        _l("Я ви́жу …", "Ich sehe einen Engel.", "а́нгела", "belebt männlich: wie Genitiv.", ("а́нгел", "Engel (Nominativ)", "Ein Engel gilt als belebt."), ("а́нгелу", "dem Engel (Dativ)", "ви́деть verlangt den Akkusativ."), blick="angel"),
        _l("Я ви́жу …", "Ich sehe einen Blitz.", "мо́лнию", "weiblich auf -я: -ю.", ("мо́лния", "Blitz (Nominativ)", "Nach ви́жу: -я wird -ю."), ("мо́лнии", "des Blitzes (Genitiv)", "ви́деть verlangt den Akkusativ."), blick="molniya"),
        _l("Я ви́жу …", "Ich sehe die Sonne.", "со́лнце", "sächlich: wie Nominativ.", ("со́лнца", "der Sonne (Genitiv)", "Sächliche Wörter bleiben im Akkusativ gleich."), ("со́лнцу", "an die Sonne (Dativ)", "ви́деть verlangt den Akkusativ."), blick="solntse"),
    ]),
    dict(id="kuda", titel="Wohin reitet er?", zeichen="🧭", art="bauen", runde=6, regel=REGEL_KUDA, aufgaben=[
        dict(ru="Ви́тязь е́дет нале́во.", de="Der Recke reitet nach links.", dazu=["сле́ва"], namen=[], auch=["Нале́во е́дет ви́тязь."], erkl="нале́во – wohin? (сле́ва wäre: wo?)"),
        dict(ru="Ка́мень сле́ва.", de="Der Stein ist links.", dazu=["нале́во"], namen=[], auch=["Сле́ва ка́мень."], erkl="сле́ва – wo?"),
        dict(ru="Иди́те пря́мо.", de="Gehen Sie geradeaus.", dazu=["прямо́й"], namen=[], auch=["Пря́мо иди́те."], erkl="пря́мо – geradeaus."),
        dict(ru="Окно́ спра́ва.", de="Das Fenster ist rechts.", dazu=["напра́во"], namen=[], auch=["Спра́ва окно́."], erkl="спра́ва – wo?"),
        dict(ru="Поверни́те напра́во.", de="Biegen Sie rechts ab.", dazu=["спра́ва"], namen=[], auch=["Напра́во поверни́те."], erkl="напра́во – wohin?"),
        dict(ru="Я хочу́ домо́й.", de="Ich will nach Hause.", dazu=["до́ма"], namen=[], auch=["Домо́й я хочу́."], erkl="домо́й – wohin? (до́ма – wo?)"),
    ]),
    dict(id="slova", titel="Wörter im Museum", zeichen="🎨", art="paare", runde=3,
         regel="<p>Wörter rund um die Kunst. Tippe links eine russische Zeile und rechts die passende deutsche an.</p>", aufgaben=[
        dict(titel="Die Malerin", paare=[["кисть", "Pinsel"], ["кра́ски", "Farben"], ["пали́тра", "Palette"], ["мольбе́рт", "Staffelei"], ["писа́ть карти́ну", "ein Bild malen"]]),
        dict(titel="Alt und neu", paare=[["ико́на", "Ikone"], ["век", "Jahrhundert"], ["дре́вний", "uralt"], ["по́здний", "spät"], ["совреме́нный", "modern"]]),
        dict(titel="Meer", paare=[["волна́", "Welle"], ["моря́к", "Seemann"], ["ма́чта", "Mast"], ["бу́ря", "Sturm"], ["наде́жда", "Hoffnung"]]),
    ]),
]
