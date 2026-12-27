"""Die Eremitage (Эрмита́ж): Jordantreppe und Bildersaal – Wörter, Drumherum, Raum, Lektionen, Aufträge, Übungen.
Grammatik: где? (на пере́днем пла́не, на за́днем пла́не, сле́ва, спра́ва), что? (Akkusativ), Vergangenheit, нельзя́ + Grundform.
Fakten: werkzeuge/petersburg/quellen.md („Newski-Prospekt, Eremitage …“ und „Eremitage: nachgeprüft“). Die Menschen im Spiel und die
Bilder außer der Fassung nach Rembrandt sind erfunden und eigens gemalt.
Raum: werkzeuge/haus_blender/ermitazh.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py ermitazh"""
from math import pi

ZIMMER = dict(titel=("Эрмита́ж", "die Eremitage"), praep="в", hin=("Я иду́ в Эрмита́ж.", "Ich gehe in die Eremitage."),
              laden="Die Türen des Winterpalasts gehen auf …", farbe="#2f6f66", nebenan=["koshki", "nevskiy"],
              hinweis="Du bist in der Eremitage: links die Jordantreppe, vorn der Bildersaal. Die Bilder sind eigene, vereinfachte Malereien – tippe alles an!")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis)
    ("kartina", "карти́на", "das Gemälde", "f", "Э́та карти́на о́чень больша́я.", "Dieses Gemälde ist sehr groß.", "больша́я – weiblich wie карти́на."),
    ("portret", "портре́т", "das Porträt", "m", "Э́то портре́т же́нщины.", "Das ist das Porträt einer Frau.", "же́нщины – Genitiv, denn wessen Porträt?"),
    ("peyzazh", "пейза́ж", "die Landschaft (Bild)", "m", "На пейза́же река́ и мост.", "Auf dem Landschaftsbild sind ein Fluss und eine Brücke.", "на пейза́же – Präpositiv, denn wo?"),
    ("natyurmort", "натюрмо́рт", "das Stillleben", "m", "На натюрмо́рте фру́кты.", "Auf dem Stillleben ist Obst.", "на натюрмо́рте – Präpositiv, denn wo?"),
    ("rama", "ра́ма", "der Bilderrahmen", "f", "Ра́ма золота́я.", "Der Rahmen ist golden.", "золота́я – weiblich wie ра́ма."),
    ("lestnitsa", "ле́стница", "die Treppe", "f", "Мы поднима́емся по ле́стнице.", "Wir gehen die Treppe hinauf.", "по ле́стнице – по verlangt den Dativ: -а → -е."),
    ("kolonna", "коло́нна", "die Säule", "f", "Коло́нны из се́рого грани́та.", "Die Säulen sind aus grauem Granit.", "из се́рого грани́та – Genitiv, denn из (aus)."),
    ("statuya", "ста́туя", "die Statue", "f", "Ста́туя стои́т у стены́.", "Die Statue steht an der Wand.", "у стены́ – Genitiv, denn у (bei)."),
    ("vaza", "ва́за", "die Vase", "f", "Кака́я огро́мная ва́за!", "Was für eine riesige Vase!", "кака́я огро́мная – weiblich wie ва́за."),
    ("chasy", "часы́", "die Uhr", "pl", "Э́ти часы́ о́чень ста́рые.", "Diese Uhr ist sehr alt.", "часы́ gibt es so nur in der Mehrzahl: э́ти часы́, ста́рые."),
    ("pavlin", "павли́н", "der Pfau", "m", "Павли́н раскрыва́ет хвост.", "Der Pfau schlägt sein Rad.", "хвост – Akkusativ, denn was? Männlich unbelebt: wie Nominativ."),
    ("petukh", "пету́х", "der Hahn", "m", "Пету́х поёт.", "Der Hahn kräht.", "Vom Hahn sagt man поёт – „er singt“."),
    ("sova", "сова́", "die Eule", "f", "Сова́ сиди́т в кле́тке.", "Die Eule sitzt im Käfig.", "в кле́тке – Präpositiv, denn wo? -а → -е."),
    ("skameyka", "скаме́йка", "die Bank (zum Sitzen)", "f", "Дава́йте посиди́м на скаме́йке.", "Setzen wir uns ein wenig auf die Bank.", "на скаме́йке – Präpositiv, denn wo?"),
    ("bilet", "биле́т", "die Eintrittskarte", "m", "Оди́н биле́т, пожа́луйста.", "Eine Karte, bitte.", "оди́н биле́т – männlich."),
    ("kassa", "ка́сса", "die Kasse", "f", "Биле́ты продаю́т в ка́ссе.", "Karten verkauft man an der Kasse.", "в ка́ссе – Präpositiv, denn wo?"),
    ("garderob", "гардеро́б", "die Garderobe", "m", "Сда́йте пальто́ в гардеро́б.", "Geben Sie den Mantel an der Garderobe ab.", "в гардеро́б – Akkusativ, denn wohin?"),
    ("smotritel", "смотри́тельница", "die Saalaufsicht", "f", "Смотри́тельница сиди́т на сту́ле.", "Die Aufseherin sitzt auf einem Stuhl.", "на сту́ле – Präpositiv, denn wo?"),
    ("ekskursovod", "экскурсово́д", "die Museumsführerin", "m", "Экскурсово́д расска́зывает о карти́не.", "Die Führerin erzählt von dem Gemälde.", "о карти́не – о (über) verlangt den Präpositiv. экскурсово́д ist grammatisch männlich, auch für eine Frau."),
]

U = [
    ("stena", "стена́", "die Wand", "f", "Карти́ны вися́т на стене́.", "Die Bilder hängen an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Потоло́к о́чень высо́кий.", "Die Decke ist sehr hoch.", "männlich: высо́кий потоло́к."),
    ("pol", "парке́т", "das Parkett", "m", "Парке́т блести́т.", "Das Parkett glänzt.", "блести́т – он/она́/оно́."),
    ("dver", "дверь", "die Tür", "f", "Дверь высо́кая.", "Die Tür ist hoch.", "дверь ist weiblich: высо́кая."),
    ("okno", "окно́", "das Fenster", "n", "За окно́м Нева́.", "Vor dem Fenster fließt die Newa.", "за окно́м – Instrumental, denn за bei „wo?“."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Подоко́нник бе́лый.", "Die Fensterbank ist weiß.", "männlich: бе́лый."),
    ("shtora", "што́ра", "der Vorhang", "f", "Што́ры кра́сные.", "Die Vorhänge sind rot.", "што́ры – Mehrzahl von што́ра."),
    ("lyustra", "лю́стра", "der Kronleuchter", "f", "Лю́стра сия́ет.", "Der Kronleuchter strahlt.", "weiblich: лю́стра."),
    ("stupenka", "ступе́нька", "die Stufe", "f", "Осторо́жно, ступе́нька!", "Vorsicht, Stufe!", "Verkleinerung von ступе́нь."),
    ("perila", "пери́ла", "das Geländer", "pl", "Держи́тесь за пери́ла.", "Halten Sie sich am Geländer fest.", "за пери́ла – Akkusativ; пери́ла gibt es nur in der Mehrzahl."),
    ("dorozhka", "ковро́вая доро́жка", "der Läufer", "f", "На ле́стнице кра́сная доро́жка.", "Auf der Treppe liegt ein roter Läufer.", "на ле́стнице – Präpositiv, denn wo?"),
    ("tablichka", "табли́чка", "das Schildchen", "f", "Прочита́йте табли́чку.", "Lesen Sie das Schildchen.", "табли́чку – Akkusativ, denn was? -а → -у."),
    ("znak", "знак «Не тро́гать!»", "das Verbotsschild „Nicht berühren“", "m", "Рука́ми не тро́гать!", "Nicht mit den Händen berühren!", "рука́ми – Instrumental, denn womit? не тро́гать – Grundform als Verbot."),
    ("ograzhdenie", "огражде́ние", "die Absperrung", "n", "Не заходи́те за огражде́ние.", "Gehen Sie nicht hinter die Absperrung.", "за огражде́ние – Akkusativ, denn wohin?"),
    ("vitrina", "витри́на", "die Vitrine", "f", "Часы́ стоя́т в витри́не.", "Die Uhr steht in der Vitrine.", "в витри́не – Präpositiv, denn wo?"),
    ("grib", "гриб", "der Pilz", "m", "На шля́пке гриба́ цифербла́т.", "Auf dem Pilzhut ist ein Zifferblatt.", "гриба́ – Genitiv, denn wessen Hut?"),
    ("stoyka", "сто́йка", "der Tresen", "f", "Биле́т лежи́т на сто́йке.", "Die Karte liegt auf dem Tresen.", "на сто́йке – Präpositiv, denn wo?"),
    ("kassir", "касси́р", "die Kassiererin", "m", "Касси́р даёт сда́чу.", "Die Kassiererin gibt das Wechselgeld.", "сда́чу – Akkusativ, denn was? касси́р ist grammatisch männlich."),
    ("nomerok", "номеро́к", "die Garderobenmarke", "m", "Вот ваш номеро́к.", "Hier ist Ihre Marke.", "Verkleinerung von но́мер."),
    ("palto", "пальто́", "der Mantel", "n", "Моё пальто́ виси́т в гардеро́бе.", "Mein Mantel hängt in der Garderobe.", "пальто́ ist sächlich und wird nie gebeugt."),
    ("shapka", "ша́пка", "die Mütze", "f", "Сними́те ша́пку.", "Nehmen Sie die Mütze ab.", "ша́пку – Akkusativ, denn was?"),
    ("zontik", "зо́нтик", "der Regenschirm", "m", "Не забу́дьте зо́нтик!", "Vergessen Sie den Schirm nicht!", "männlich unbelebt: Akkusativ wie Nominativ."),
    ("sumka", "су́мка", "die Tasche", "f", "Больши́е су́мки сдаю́т в гардеро́б.", "Große Taschen gibt man an der Garderobe ab.", "су́мки – Mehrzahl; в гардеро́б – wohin?"),
    ("veshalka", "ве́шалка", "der Kleiderhaken", "f", "Пальто́ на ве́шалке.", "Der Mantel ist am Haken.", "на ве́шалке – Präpositiv, denn wo?"),
    ("plan", "план музе́я", "der Museumsplan", "m", "Посмотри́те план музе́я.", "Schauen Sie auf den Museumsplan.", "музе́я – Genitiv, denn der Plan wovon?"),
    ("stul", "стул", "der Stuhl", "m", "Э́то стул смотри́тельницы.", "Das ist der Stuhl der Aufseherin.", "смотри́тельницы – Genitiv, denn wessen Stuhl?"),
    ("pastukh", "пасту́х", "der Hirte", "m", "Пасту́х стои́т у реки́.", "Der Hirte steht am Fluss.", "у реки́ – Genitiv, denn у (bei)."),
    ("sobaka", "соба́ка", "der Hund", "f", "Соба́ка сиди́т ря́дом.", "Der Hund sitzt daneben.", "ря́дом – daneben."),
    ("ovtsy", "о́вцы", "die Schafe", "pl", "О́вцы едя́т траву́.", "Die Schafe fressen Gras.", "траву́ – Akkusativ, denn was? -а → -у."),
    ("reka", "река́", "der Fluss", "f", "Река́ синя́я.", "Der Fluss ist blau.", "синя́я – weiche Endung, weiblich."),
    ("most", "мост", "die Brücke", "m", "Че́рез ре́ку идёт мост.", "Über den Fluss führt eine Brücke.", "че́рез ре́ку – Akkusativ, denn че́рез (über)."),
    ("gora", "го́ры", "die Berge", "pl", "Вдали́ си́ние го́ры.", "In der Ferne sind blaue Berge.", "Einzahl гора́, Mehrzahl го́ры."),
    ("zamok", "за́мок", "das Schloss (Burg)", "m", "На горе́ стои́т за́мок.", "Auf dem Berg steht ein Schloss.", "за́мок (Schloss) – замо́к (Türschloss): nur die Betonung unterscheidet."),
    ("derevo", "де́рево", "der Baum", "n", "Сле́ва большо́е де́рево.", "Links ist ein großer Baum.", "сле́ва – links; большо́е де́рево – sächlich."),
    ("nebo", "не́бо", "der Himmel", "n", "Не́бо голубо́е.", "Der Himmel ist hellblau.", "голубо́е – sächlich."),
    ("korabl", "кора́бль", "das Schiff", "m", "Кора́бль плывёт в бу́рю.", "Das Schiff fährt in den Sturm.", "в бу́рю – Akkusativ, denn wohin?"),
    ("more", "мо́ре", "das Meer", "n", "Мо́ре бу́рное.", "Das Meer ist stürmisch.", "бу́рное – sächlich."),
]

_FIG = dict(
    marina=dict(name="Мари́на", wort="ekskursovod", stimme="weiblich", frau=True, haar="#5a3424", haube="#5a3424", oben="#7a2f3a", latz="#7a2f3a", halstuch="#f0c24a", hose="#c9967a", x=3.75, z=-7.6, ry=0.4),
    nina=dict(name="Ни́на Петро́вна", wort="smotritel", stimme="weiblich", frau=True, haar="#c9c4bc", haube="#c9c4bc", oben="#35506a", latz="#24344a", halstuch="#e8e2d4", hose="#b98d74", x=9.5, z=-3.55, ry=-1.5),
    sveta=dict(name="Светла́на", wort="kassir", stimme="weiblich", frau=True, haar="#2e2018", haube="#2e2018", oben="#4f7a5f", halstuch="#d8584a", hose="#3a3a48", x=8.4, z=-0.28, ry=pi),
    ivan=dict(name="Ива́н", stimme="maennlich", haar="#4a3020", oben="#4f6f8f", hose="#3a3a48", x=6.2, z=-3.0, ry=pi, weg=True),
)

RAUM = dict(
    start=dict(x=5.6, z=-1.3, dreh=0.06, neig=-0.02),
    orte=[dict(ru="Весь зал", de="ganzer Saal"),
          dict(ru="Ле́стница", de="Jordantreppe", x=1.9, z=-1.6, dreh=0.07, neig=0.1),
          dict(ru="Блу́дный сын", de="Der verlorene Sohn", x=4.9, z=-5.9, dreh=0.0, neig=0.05),
          dict(ru="Пейза́ж", de="Landschaft", x=7.3, z=-6.4, dreh=0.0, neig=0.0),
          dict(ru="Часы́ «Павли́н»", de="Pfauenuhr", x=6.0, z=-2.4, dreh=-pi / 2 + 0.35, neig=-0.08),
          dict(ru="Ка́сса", de="Kasse", x=6.3, z=-2.2, dreh=-(pi - 0.9), neig=0.02),
          dict(ru="Гардеро́б", de="Garderobe", x=2.9, z=-2.7, dreh=pi - 0.35, neig=-0.12)],
    helligkeit=1.5, figuren=_FIG,
    hindernisse=[[3.5, -7.85, 4.0, -7.35], [9.2, -3.85, 9.75, -3.25]],      # wo Marina und Nina sind
)


def _o(x, z, ax, ay, az):
    return dict(x=x, z=z, auf=dict(x=ax, y=ay, z=az))


_GANZ = _o(5.6, -1.6, 5.4, 1.7, -8.0)
_TREPPE = _o(4.6, -2.6, 1.6, 1.3, -6.6)
_SOHN = _o(4.9, -5.8, 4.9, 2.0, -9.0)
_PEYZ = _o(7.2, -6.2, 7.2, 1.9, -9.0)
_PORT = _o(8.2, -6.4, 9.2, 1.85, -9.0)
_STURM = _o(7.0, -4.6, 10.0, 1.9, -4.5)
_OBST = _o(7.4, -7.0, 10.0, 1.7, -7.7)
_UHR = _o(6.0, -2.9, 8.2, 1.2, -3.0)
_KASSA = _o(7.7, -2.8, 8.4, 1.2, -0.5)
_GARD = _o(2.7, -2.8, 1.6, 1.1, -0.4)
_PLAN = _o(4.4, -3.0, 3.6, 1.1, -1.0)


def _s(ru, de, ort, **kw):
    return dict(ru=ru, de=de, ort=ort, **kw)


GESCHICHTEN = [
    dict(id="muzey", ru="В музе́е", de="Im Museum", zeichen="🎫", thema="Karte, Garderobe, Verbote",
         szenen=[
             _s("Ива́н прихо́дит в Эрмита́ж.", "Iwan kommt in die Eremitage.", _GANZ, figuren=dict(ivan=dict(x=5.0, z=-2.6, ry=pi))),
             _s("Здра́вствуйте! Оди́н биле́т, пожа́луйста.", "Guten Tag! Eine Karte, bitte.", _KASSA, wer="ivan", figuren=dict(ivan=dict(x=8.2, z=-1.45, ry=0.1))),
             _s("Вот ваш биле́т и сда́ча.", "Hier sind Ihre Karte und das Wechselgeld.", _KASSA, wer="sveta"),
             _s("Где гардеро́б?", "Wo ist die Garderobe?", _KASSA, wer="ivan"),
             _s("Гардеро́б напро́тив, сле́ва от вхо́да.", "Die Garderobe ist gegenüber, links vom Eingang.", _GARD, wer="sveta"),
             _s("Ива́н сдаёт пальто́ и берёт номеро́к.", "Iwan gibt den Mantel ab und nimmt die Marke.", _GARD, figuren=dict(ivan=dict(x=2.2, z=-1.5, ry=0.0))),
             _s("Он поднима́ется по ле́стнице и смо́трит на коло́нны.", "Er geht die Treppe hinauf und betrachtet die Säulen.", _TREPPE, figuren=dict(ivan=dict(x=3.6, z=-3.7, ry=-2.2))),
             _s("В за́ле он хо́чет потро́гать ва́зу.", "Im Saal will er die Vase anfassen.", _o(6.6, -2.6, 9.4, 1.0, -1.7), figuren=dict(ivan=dict(x=8.6, z=-2.0, ry=1.2))),
             _s("Молодо́й челове́к, рука́ми не тро́гать!", "Junger Mann, nicht anfassen!", _o(6.6, -2.0, 9.4, 1.3, -3.55), wer="nina", figuren=dict(ivan=dict(x=8.6, z=-2.0, ry=1.2))),
             _s("Ой, извини́те!", "Oh, entschuldigen Sie!", _o(7.2, -0.9, 8.8, 1.35, -2.2), wer="ivan"),
         ],
         fragen=[
             ("Где Ива́н покупа́ет биле́т?", "Wo kauft Iwan die Karte?", ("В ка́ссе.", "An der Kasse."),
              [("В гардеро́бе.", "An der Garderobe.", "Dort gibt man den Mantel ab."), ("В за́ле.", "Im Saal.", "Im Saal hängen die Bilder.")]),
             ("Где гардеро́б?", "Wo ist die Garderobe?", ("Сле́ва от вхо́да.", "Links vom Eingang."),
              [("Спра́ва от вхо́да.", "Rechts vom Eingang.", "Rechts ist die Kasse."), ("На ле́стнице.", "Auf der Treppe.", "Lies den fünften Satz.")]),
             ("Что берёт Ива́н в гардеро́бе?", "Was bekommt Iwan an der Garderobe?", ("Номеро́к.", "Eine Marke."),
              [("Биле́т.", "Eine Karte.", "Die Karte hat er schon an der Kasse bekommen."), ("Ва́зу.", "Eine Vase.", "Die Vase steht im Saal.")]),
             ("Что нельзя́ де́лать в за́ле?", "Was darf man im Saal nicht?", ("Тро́гать ва́зу.", "Die Vase anfassen."),
              [("Смотре́ть на карти́ны.", "Die Bilder ansehen.", "Ansehen darf man natürlich."), ("Стоя́ть у скаме́йки.", "Bei der Bank stehen.", "Davon sagt die Aufseherin nichts.")]),
         ], ordnen=[1, 2, 5, 6, 8]),
    dict(id="ekaterina", ru="Екатери́на покупа́ет карти́ны", de="Katharina kauft Bilder", zeichen="👑", thema="Geschichte: Jahreszahlen, Vergangenheit",
         szenen=[
             _s("Э́то оди́н из са́мых больши́х музе́ев ми́ра.", "Das ist eines der größten Museen der Welt.", _GANZ, wer="marina"),
             _s("Всё начало́сь в ты́сяча семьсо́т шестьдеся́т четвёртом году́.", "Alles begann im Jahr 1764.", _SOHN, wer="marina"),
             _s("Купе́ц Гоцко́вский собра́л мно́го карти́н.", "Der Kaufmann Gotzkowsky hatte viele Bilder gesammelt.", _PORT, wer="marina"),
             _s("Он собира́л их для коро́ля Фри́дриха.", "Er hatte sie für König Friedrich gesammelt.", _PORT, wer="marina"),
             _s("Но купи́ла их Екатери́на Втора́я.", "Aber gekauft hat sie Katharina die Zweite.", _SOHN, wer="marina"),
             _s("Снача́ла в Петербу́рг привезли́ две́сти два́дцать пять карти́н.", "Zuerst kamen 225 Bilder nach Petersburg.", _PEYZ, wer="marina"),
             _s("Пото́м колле́кция росла́ и росла́.", "Dann wuchs die Sammlung immer weiter.", _STURM, wer="marina"),
             _s("Сего́дня в Эрмита́же о́коло трёх миллио́нов экспона́тов.", "Heute hat die Eremitage etwa drei Millionen Objekte.", _UHR, wer="marina"),
         ],
         fragen=[
             ("Когда́ всё начало́сь?", "Wann begann alles?", ("В ты́сяча семьсо́т шестьдеся́т четвёртом году́.", "1764."),
              [("В ты́сяча восемьсо́т шестьдеся́т четвёртом году́.", "1864.", "Das ist ein Jahrhundert zu spät."), ("В ты́сяча семьсо́т со́рок пя́том году́.", "1745.", "Lies den zweiten Satz.")]),
             ("Для кого́ Гоцко́вский собира́л карти́ны?", "Für wen sammelte Gotzkowsky die Bilder?", ("Для коро́ля Фри́дриха.", "Für König Friedrich."),
              [("Для Петра́ Пе́рвого.", "Für Peter den Ersten.", "Peter kommt hier nicht vor."), ("Для Ива́на.", "Für Iwan.", "Iwan ist ein Besucher von heute.")]),
             ("Кто купи́л карти́ны?", "Wer kaufte die Bilder?", ("Екатери́на Втора́я.", "Katharina die Zweite."),
              [("Коро́ль Фри́дрих.", "König Friedrich.", "Für ihn waren sie gedacht, gekauft hat sie jemand anders."), ("Экскурсово́д.", "Die Führerin.", "Sie erzählt nur davon.")]),
             ("Ско́лько карти́н привезли́ снача́ла?", "Wie viele Bilder kamen zuerst?", ("Две́сти два́дцать пять.", "225."),
              [("Три миллио́на.", "Drei Millionen.", "So viele Objekte hat das Museum heute."), ("Два́дцать пять.", "25.", "Es waren viel mehr.")]),
         ], ordnen=[1, 2, 4, 5, 7]),
    dict(id="opisanie", ru="Опиши́ карти́ну", de="Ein Bild beschreiben", zeichen="🖼️", thema="Ortsangaben: vorn, hinten, links, rechts",
         szenen=[
             _s("Дава́йте опи́шем э́ту карти́ну.", "Beschreiben wir dieses Bild.", _PEYZ, wer="marina"),
             _s("Что вы ви́дите на пере́днем пла́не?", "Was sehen Sie im Vordergrund?", _PEYZ, wer="marina"),
             _s("Я ви́жу пастуха́, соба́ку и ове́ц.", "Ich sehe einen Hirten, einen Hund und Schafe.", _PEYZ, wer="ivan", figuren=dict(ivan=dict(x=8.7, z=-7.7, ry=2.8), marina=dict(x=5.9, z=-7.7, ry=0.5))),
             _s("Сле́ва стои́т большо́е де́рево.", "Links steht ein großer Baum.", _PEYZ, wer="ivan"),
             _s("А что в це́нтре?", "Und was ist in der Mitte?", _PEYZ, wer="marina"),
             _s("В це́нтре река́ и мост.", "In der Mitte sind ein Fluss und eine Brücke.", _PEYZ, wer="ivan"),
             _s("Хорошо́! А на за́днем пла́не?", "Gut! Und im Hintergrund?", _PEYZ, wer="marina"),
             _s("На за́днем пла́не го́ры.", "Im Hintergrund sind Berge.", _PEYZ, wer="ivan"),
             _s("Спра́ва стои́т за́мок.", "Rechts steht ein Schloss.", _PEYZ, wer="ivan"),
             _s("Карти́на споко́йная и све́тлая.", "Das Bild ist ruhig und hell.", _PEYZ, wer="ivan"),
         ],
         fragen=[
             ("Кто на пере́днем пла́не?", "Wer ist im Vordergrund?", ("Пасту́х, соба́ка и о́вцы.", "Der Hirte, der Hund und die Schafe."),
              [("Коро́ль и короле́ва.", "König und Königin.", "Lies den dritten Satz."), ("Два кота́.", "Zwei Katzen.", "Katzen sind hier nicht gemalt.")]),
             ("Где большо́е де́рево?", "Wo ist der große Baum?", ("Сле́ва.", "Links."),
              [("Спра́ва.", "Rechts.", "Rechts steht das Schloss."), ("В це́нтре.", "In der Mitte.", "In der Mitte ist der Fluss.")]),
             ("Что на за́днем пла́не?", "Was ist im Hintergrund?", ("Го́ры.", "Berge."),
              [("Мо́ре.", "Das Meer.", "Das Meer ist auf einem anderen Bild."), ("Ове́ц мно́го.", "Viele Schafe.", "Die Schafe sind vorn.")]),
             ("Кака́я э́то карти́на?", "Was für ein Bild ist das?", ("Споко́йная и све́тлая.", "Ruhig und hell."),
              [("Тёмная и стра́шная.", "Dunkel und unheimlich.", "Iwan sagt das Gegenteil."), ("Бу́рная.", "Stürmisch.", "Stürmisch ist das Meerbild.")]),
         ], ordnen=[1, 2, 5, 7, 9]),
    dict(id="syn", ru="Блу́дный сын", de="Rembrandts verlorener Sohn", zeichen="🤲", thema="Eine Geschichte in der Vergangenheit",
         szenen=[
             _s("Э́то карти́на по моти́вам Ре́мбрандта.", "Dieses Bild ist nach Rembrandt gemalt.", _SOHN, wer="marina"),
             _s("Настоя́щий оригина́л то́же здесь, в Эрмита́же.", "Das echte Original ist ebenfalls hier in der Eremitage.", _SOHN, wer="marina"),
             _s("Екатери́на купи́ла его́ в ты́сяча семьсо́т шестьдеся́т шесто́м году́.", "Katharina kaufte es im Jahr 1766.", _SOHN, wer="marina"),
             _s("Жил оте́ц, и бы́ло у него́ два сы́на.", "Es war einmal ein Vater, der hatte zwei Söhne.", _SOHN, wer="marina"),
             _s("Мла́дший сын взял де́ньги и ушёл из до́ма.", "Der jüngere Sohn nahm Geld und ging von zu Hause fort.", _SOHN, wer="marina"),
             _s("Он всё истра́тил и стал голода́ть.", "Er gab alles aus und begann zu hungern.", _SOHN, wer="marina"),
             _s("Тогда́ он реши́л верну́ться домо́й.", "Da beschloss er, nach Hause zurückzukehren.", _SOHN, wer="marina"),
             _s("Сын стои́т на коле́нях пе́ред отцо́м.", "Der Sohn kniet vor dem Vater.", _SOHN, wer="marina"),
             _s("Оте́ц не руга́ет его́: он обнима́ет сы́на.", "Der Vater schimpft nicht: Er umarmt den Sohn.", _SOHN, wer="marina"),
             _s("А ста́рший брат стои́т в стороне́ и молчи́т.", "Der ältere Bruder aber steht abseits und schweigt.", _SOHN, wer="marina"),
         ],
         fragen=[
             ("Кто ушёл из до́ма?", "Wer ging von zu Hause fort?", ("Мла́дший сын.", "Der jüngere Sohn."),
              [("Ста́рший брат.", "Der ältere Bruder.", "Er blieb zu Hause."), ("Оте́ц.", "Der Vater.", "Der Vater wartet zu Hause.")]),
             ("Почему́ сын верну́лся?", "Warum kehrte der Sohn zurück?", ("Он всё истра́тил и голода́л.", "Er hatte alles ausgegeben und hungerte."),
              [("Он стал о́чень бога́тым.", "Er war sehr reich geworden.", "Das Gegenteil ist der Fall."), ("Брат позва́л его́.", "Der Bruder hatte ihn gerufen.", "Davon steht nichts da.")]),
             ("Что де́лает оте́ц?", "Was tut der Vater?", ("Обнима́ет сы́на.", "Er umarmt den Sohn."),
              [("Руга́ет сы́на.", "Er schimpft mit dem Sohn.", "не руга́ет – er schimpft nicht."), ("Даёт ему́ де́ньги.", "Er gibt ihm Geld.", "Das Geld hatte der Sohn am Anfang genommen.")]),
             ("Когда́ Екатери́на купи́ла карти́ну?", "Wann kaufte Katharina das Bild?", ("В ты́сяча семьсо́т шестьдеся́т шесто́м году́.", "1766."),
              [("В ты́сяча семьсо́т шестьдеся́т четвёртом году́.", "1764.", "Damals kam die erste große Sammlung."), ("В про́шлом году́.", "Letztes Jahr.", "Lies den dritten Satz.")]),
         ], ordnen=[3, 4, 5, 6, 8]),
    dict(id="pavlin", ru="Часы́ «Павли́н»", de="Die Pfauenuhr", zeichen="🦚", thema="Tiere und Uhr",
         szenen=[
             _s("Посмотри́те на э́ти знамени́тые часы́!", "Sehen Sie sich diese berühmte Uhr an!", _UHR, wer="marina", figuren=dict(marina=dict(x=7.4, z=-4.6, ry=0.4))),
             _s("Их сде́лал англи́йский ма́стер Джеймс Кокс.", "Gemacht hat sie der englische Meister James Cox.", _UHR, wer="marina"),
             _s("Потёмкин заказа́л их для Екатери́ны.", "Potjomkin bestellte sie für Katharina.", _UHR, wer="marina"),
             _s("Часы́ привезли́ в Петербу́рг в ты́сяча семьсо́т во́семьдесят пе́рвом году́.", "Die Uhr kam 1781 nach Petersburg.", _UHR, wer="marina"),
             _s("Здесь живу́т три пти́цы: павли́н, пету́х и сова́.", "Hier leben drei Vögel: Pfau, Hahn und Eule.", _UHR, wer="marina"),
             _s("А где цифербла́т?", "Und wo ist das Zifferblatt?", _UHR, wer="ivan", figuren=dict(ivan=dict(x=7.1, z=-1.9, ry=2.2))),
             _s("Он на шля́пке гриба́.", "Es ist auf dem Hut eines Pilzes.", _UHR, wer="marina"),
             _s("Когда́ часы́ заво́дят, павли́н раскрыва́ет хвост.", "Wenn man die Uhr aufzieht, schlägt der Pfau sein Rad.", _UHR, wer="marina"),
         ],
         fragen=[
             ("Кто сде́лал часы́?", "Wer hat die Uhr gemacht?", ("Англи́йский ма́стер Джеймс Кокс.", "Der englische Meister James Cox."),
              [("Ре́мбрандт.", "Rembrandt.", "Rembrandt malte Bilder."), ("Потёмкин сам.", "Potjomkin selbst.", "Er hat sie bestellt, nicht gebaut.")]),
             ("Для кого́ заказа́ли часы́?", "Für wen wurde die Uhr bestellt?", ("Для Екатери́ны.", "Für Katharina."),
              [("Для коро́ля Фри́дриха.", "Für König Friedrich.", "Er gehört zur Geschichte der Bilder."), ("Для Елизаве́ты.", "Für Elisabeth.", "Lies den dritten Satz.")]),
             ("Ско́лько здесь птиц?", "Wie viele Vögel sind es?", ("Три.", "Drei."),
              [("Две.", "Zwei.", "Pfau, Hahn und Eule."), ("Пять.", "Fünf.", "Lies den fünften Satz.")]),
             ("Где цифербла́т?", "Wo ist das Zifferblatt?", ("На шля́пке гриба́.", "Auf dem Pilzhut."),
              [("На хвосте́ павли́на.", "Auf dem Pfauenschweif.", "Der Schweif ist nur Schmuck."), ("На стене́.", "An der Wand.", "Das Zifferblatt gehört zur Uhr selbst.")]),
         ], ordnen=[1, 2, 3, 4, 8]),
]

# Wenn Marina spricht, steht sie so, dass man sie sieht.
_PLATZ = [(_PORT, dict(x=7.7, z=-7.8, ry=0.3)), (_PEYZ, dict(x=5.9, z=-7.7, ry=0.5)), (_STURM, dict(x=9.2, z=-4.15, ry=-1.0)), (_UHR, dict(x=8.0, z=-4.35, ry=-0.4))]
for _g in GESCHICHTEN:
    for _szene in _g["szenen"]:
        if _szene.get("wer") == "marina":
            for _ort, _wo in _PLATZ:
                if _szene["ort"] is _ort:
                    _szene.setdefault("figuren", {}).setdefault("marina", _wo)


def _a(ru, de, ziel, hinweis, danach, **falsch):
    return dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach, falsch=falsch)


AUFTRAG = dict(stufe="Im Museum", titel="Найди́ в музе́е", text="Marina führt dich durch den Saal. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    _a("Купи́ биле́т в ка́ссе.", "Kauf eine Karte an der Kasse.", "kassa", "ка́сса: rechts neben dem Eingang.", ("Вот ваш биле́т.", "Hier ist Ihre Karte."), garderob="Das ist die Garderobe. Karten gibt es an der ка́сса."),
    _a("Сдай пальто́ в гардеро́б.", "Gib den Mantel an der Garderobe ab.", "garderob", "в гардеро́б – Akkusativ, denn wohin? Links neben dem Eingang.", ("Вот ваш номеро́к.", "Hier ist Ihre Marke."), kassa="Das ist die Kasse. Der Mantel gehört in die Garderobe."),
    _a("Покажи́ план музе́я.", "Zeig den Museumsplan.", "plan", "план: die Tafel auf dem Ständer beim Eingang.", ("Мы вот здесь.", "Wir sind genau hier.")),
    _a("Найди́ пейза́ж.", "Finde das Landschaftsbild.", "peyzazh", "пейза́ж: Baum, Fluss und Berge an der Stirnwand.", ("Како́й споко́йный вид!", "Was für ein ruhiger Anblick!"), portret="Das ist das Porträt. Gesucht ist die Landschaft."),
    _a("Где портре́т?", "Wo ist das Porträt?", "portret", "портре́т: ein Gesicht im Rahmen.", ("Кака́я краси́вая да́ма!", "Was für eine schöne Dame!"), kartina="Das ist das große Gemälde. Gesucht ist ein Porträt."),
    _a("Найди́ натюрмо́рт.", "Finde das Stillleben.", "natyurmort", "натюрмо́рт: Obst und Trauben, an der rechten Wand hinten.", ("Фру́кты как настоя́щие!", "Das Obst sieht aus wie echt!")),
    _a("Покажи́ пастуха́.", "Zeig den Hirten.", "pastukh", "пастуха́ – Akkusativ, denn wen? Auf dem Landschaftsbild vorn.", ("Вот он, у реки́.", "Da ist er, am Fluss."), sobaka="Das ist der Hund. Gesucht ist der Hirte."),
    _a("Где кора́бль?", "Wo ist das Schiff?", "korabl", "кора́бль: auf dem Meerbild an der rechten Wand.", ("Он плывёт в бу́рю.", "Es fährt in den Sturm.")),
    _a("Найди́ сову́.", "Finde die Eule.", "sova", "сову́ – Akkusativ, denn wen? In der Pfauenuhr, im Käfig.", ("Сова́ поверну́ла го́лову.", "Die Eule hat den Kopf gedreht."), petukh="Das ist der Hahn. Die Eule sitzt im Käfig.", pavlin="Das ist der Pfau. Gesucht ist die Eule."),
    _a("Покажи́ петуха́.", "Zeig den Hahn.", "petukh", "петуха́ – Akkusativ, denn wen? In der Pfauenuhr, rechts.", ("Ку-ка-реку́!", "Kikeriki!"), pavlin="Das ist der Pfau. Gesucht ist der Hahn."),
    _a("Посиди́ на скаме́йке.", "Setz dich auf die Bank.", "skameyka", "на скаме́йке – Präpositiv, denn wo? Mitten im Saal.", ("Как хорошо́!", "Wie schön!")),
    _a("Покажи́ знак «Не тро́гать!».", "Zeig das Verbotsschild.", "znak", "Das Schild auf dem Ständer vor dem großen Gemälde.", ("Пра́вильно, рука́ми нельзя́.", "Richtig, anfassen darf man nicht."), tablichka="Das ist das Schildchen mit dem Bildtitel."),
    _a("Держи́сь за пери́ла.", "Halt dich am Geländer fest.", "perila", "за пери́ла: das helle Geländer an der Treppe.", ("Тепе́рь не упадёшь.", "Jetzt fällst du nicht.")),
    _a("Найди́ коло́нну.", "Finde eine Säule.", "kolonna", "коло́нну – Akkusativ. Die grauen Säulen an der Treppe.", ("Э́то се́рый грани́т.", "Das ist grauer Granit."), statuya="Das ist die Statue. Gesucht ist eine Säule."),
    _a("Где лю́стра?", "Wo ist der Kronleuchter?", "lyustra", "лю́стра: oben an der Decke.", ("Ско́лько свече́й!", "Wie viele Kerzen!")),
])

REGEL_PLAN = ("<p><b>где?</b> на пере́днем пла́не – im Vordergrund; на за́днем пла́не – im Hintergrund; в це́нтре – in der Mitte; "
              "сле́ва – links; спра́ва – rechts.</p><p>на und в antworten auf „wo?“ mit dem Präpositiv: пла́н → на пла́не, центр → в це́нтре.</p>")
REGEL_VIZHU = ("<p><b>Я ви́жу … (кого́? что?)</b> Akkusativ. Weiblich -а → <b>-у</b> (река́ → ре́ку). Männlich und belebt wie Genitiv "
               "(пасту́х → пастуха́). Männlich unbelebt und sächlich bleiben gleich (мост, де́рево).</p>")
REGEL_NELZYA = ("<p><b>мо́жно / нельзя́ / ну́жно</b> + Grundform: мо́жно фотографи́ровать – man darf fotografieren; "
                "нельзя́ тро́гать – man darf nicht anfassen; ну́жно купи́ть биле́т – man muss eine Karte kaufen.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="plan", titel="Wo auf dem Bild?", zeichen="🖼️", art="luecke", regel=REGEL_PLAN, runde=6, aufgaben=[
        _l("На … пла́не стои́т пасту́х.", "Im Vordergrund steht der Hirte.", "пере́днем", "на како́м пла́не? Präpositiv männlich: -ем.", ("пере́дний", "vorderer (Grundform)", "Nach на (wo?) steht der Präpositiv."), ("за́днем", "hinteren", "Der Hirte steht vorn, nicht hinten."), blick="pastukh"),
        _l("На за́днем пла́не …", "Im Hintergrund sind Berge.", "го́ры", "Nominativ Mehrzahl: was ist dort?", ("гора́х", "Bergen (Präpositiv)", "Gefragt ist „was ist dort?“ – Nominativ."), ("о́вцы", "Schafe", "Die Schafe sind vorn."), blick="gora"),
        _l("В … карти́ны река́.", "In der Mitte des Bildes ist ein Fluss.", "це́нтре", "в + Präpositiv, denn wo?", ("центр", "Mitte (Grundform)", "Nach в (wo?) steht der Präpositiv."), ("це́нтра", "der Mitte (Genitiv)", "в verlangt bei „wo?“ den Präpositiv."), blick="reka"),
        _l("… стои́т большо́е де́рево.", "Links steht ein großer Baum.", "Сле́ва", "сле́ва – links.", ("Спра́ва", "Rechts", "Rechts steht das Schloss."), ("Ле́вый", "Linker (Eigenschaftswort)", "Gebraucht wird das Umstandswort: сле́ва."), blick="derevo"),
        _l("… стои́т за́мок.", "Rechts steht ein Schloss.", "Спра́ва", "спра́ва – rechts.", ("Сле́ва", "Links", "Links steht der Baum."), ("Пра́во", "Recht (Jura)", "пра́во heißt „Recht“, спра́ва heißt „rechts“."), blick="zamok"),
        _l("Пасту́х стои́т у …", "Der Hirte steht am Fluss.", "реки́", "у + Genitiv: река́ → реки́.", ("река́", "Fluss (Grundform)", "Nach у steht der Genitiv."), ("реке́", "dem Fluss (Dativ/Präpositiv)", "у verlangt den Genitiv."), blick="reka"),
    ]),
    dict(id="vizhu", titel="Was siehst du?", zeichen="👁️", art="luecke", regel=REGEL_VIZHU, runde=6, aufgaben=[
        _l("Я ви́жу …", "Ich sehe einen Hirten.", "пастуха́", "belebt männlich: Akkusativ wie Genitiv.", ("пасту́х", "Hirte (Nominativ)", "Nach ви́жу steht der Akkusativ."), ("пастуху́", "dem Hirten (Dativ)", "ви́деть verlangt den Akkusativ."), blick="pastukh"),
        _l("Я ви́жу …", "Ich sehe einen Hund.", "соба́ку", "weiblich: -а → -у.", ("соба́ка", "Hund (Nominativ)", "Nach ви́жу: -а wird -у."), ("соба́ки", "des Hundes (Genitiv)", "ви́деть verlangt den Akkusativ."), blick="sobaka"),
        _l("Я ви́жу …", "Ich sehe eine Brücke.", "мост", "Akkusativ, denn was? Männlich unbelebt: wie Nominativ.", ("моста́", "der Brücke (Genitiv)", "Akkusativ, denn was sehe ich? Eine Brücke ist unbelebt, darum wie der Nominativ. Die Endung -а steht nur bei Lebewesen."), ("мосту́", "der Brücke (Dativ)", "Nach ви́жу steht der Akkusativ."), blick="most"),
        _l("Я ви́жу …", "Ich sehe eine Eule.", "сову́", "weiblich: сова́ → сову́.", ("сова́", "Eule (Nominativ)", "Nach ви́жу: -а wird -у."), ("сове́", "der Eule (Dativ)", "ви́деть verlangt den Akkusativ."), blick="sova"),
        _l("Я ви́жу …", "Ich sehe ein Schiff.", "кора́бль", "Akkusativ, denn was? Männlich unbelebt: wie Nominativ.", ("корабля́", "des Schiffes (Genitiv)", "Akkusativ, denn was sehe ich? Ein Schiff ist unbelebt, darum wie der Nominativ. Die Endung -а steht nur bei Lebewesen."), ("кораблю́", "dem Schiff (Dativ)", "Nach ви́жу steht der Akkusativ."), blick="korabl"),
        _l("Я ви́жу …", "Ich sehe eine Vase.", "ва́зу", "weiblich: -а → -у.", ("ва́за", "Vase (Nominativ)", "Nach ви́жу: -а wird -у."), ("ва́зой", "mit der Vase (Instrumental)", "ви́деть verlangt den Akkusativ."), blick="vaza"),
    ]),
    dict(id="nelzya", titel="Darf man das?", zeichen="🚫", art="bauen", runde=6, regel=REGEL_NELZYA, aufgaben=[
        dict(ru="Рука́ми тро́гать нельзя́.", de="Mit den Händen anfassen darf man nicht.", dazu=["тро́гаю"], namen=[], auch=["Нельзя́ тро́гать рука́ми.", "Тро́гать рука́ми нельзя́."], erkl="нельзя́ + Grundform; рука́ми – Instrumental, denn womit?"),
        dict(ru="Ну́жно купи́ть биле́т.", de="Man muss eine Karte kaufen.", dazu=["куплю́"], namen=[], auch=["Биле́т ну́жно купи́ть."], erkl="ну́жно + Grundform; биле́т – Akkusativ, denn was?"),
        dict(ru="Пальто́ мо́жно сдать в гардеро́б.", de="Den Mantel kann man an der Garderobe abgeben.", dazu=["гардеро́бе"], namen=[], auch=["Мо́жно сдать пальто́ в гардеро́б."], erkl="в гардеро́б – Akkusativ, denn wohin?"),
        dict(ru="Где мо́жно посиде́ть?", de="Wo kann man sich setzen?", dazu=["сижу́"], namen=[], auch=["Где посиде́ть мо́жно?"], erkl="мо́жно + Grundform посиде́ть (ein Weilchen sitzen)."),
        dict(ru="Здесь нельзя́ есть.", de="Hier darf man nicht essen.", dazu=["ем"], namen=[], auch=["Есть здесь нельзя́.", "Нельзя́ здесь есть."], erkl="нельзя́ + Grundform есть (essen)."),
        dict(ru="Мо́жно посмотре́ть план?", de="Darf man den Plan ansehen?", dazu=["пла́на"], namen=[], auch=["План посмотре́ть мо́жно?"], erkl="план – Akkusativ, denn was? Männlich unbelebt: wie Nominativ."),
    ]),
    dict(id="slova", titel="Kunstwörter", zeichen="🎨", art="paare", runde=3,
         regel="<p>Wörter, um über Bilder zu sprechen. Tippe links eine russische Zeile und rechts die passende deutsche an.</p>", aufgaben=[
        dict(titel="Bilder", paare=[["портре́т", "Porträt"], ["пейза́ж", "Landschaftsbild"], ["натюрмо́рт", "Stillleben"], ["ра́ма", "Rahmen"], ["худо́жник", "Maler"]]),
        dict(titel="Wo?", paare=[["на пере́днем пла́не", "im Vordergrund"], ["на за́днем пла́не", "im Hintergrund"], ["в це́нтре", "in der Mitte"], ["сле́ва", "links"], ["спра́ва", "rechts"]]),
        dict(titel="Wie ist das Bild?", paare=[["све́тлая", "hell"], ["тёмная", "dunkel"], ["споко́йная", "ruhig"], ["бу́рная", "stürmisch"], ["я́ркая", "leuchtend bunt"]]),
    ]),
]
