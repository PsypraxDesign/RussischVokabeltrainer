"""Filmatelier in Petersburg (Panzerkreuzer „Potemkin“, Sergej Eisenstein): Wörter, Raum, sieben Lektionen, Aufträge, Übungen.
Raum: werkzeuge/haus_blender/kinoatelye.py · Fakten: werkzeuge/petersburg/quellen.md · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py kinoatelye"""
from math import pi

ZIMMER = dict(titel=("Киносту́дия", "Filmatelier: Potemkin und Eisenstein"), praep="на", hin=("Я иду́ на киносту́дию.", "Ich gehe ins Filmatelier."),
              laden="Licht, Kamera …", farbe="#8a3a32", nebenan=["nevskiy"],
              hinweis="Ein Filmatelier in Petersburg. Hier studierte Sergej Eisenstein. Sein berühmtes Schiff, der Panzerkreuzer „Potemkin“, "
                      "gehört eigentlich ans Schwarze Meer (Odessa) – hier steht sein Deck als Kulisse. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("kamera", "кинока́мера", "die Filmkamera", "f", "Кинока́мера стои́т на штати́ве.", "Die Filmkamera steht auf dem Stativ.", "на штати́ве – Präpositiv, denn wo? Kurz sagt man ка́мера."),
    ("khlopushka", "хлопу́шка", "die Filmklappe", "f", "Хлопу́шка гро́мко щёлкает.", "Die Filmklappe klappt laut.", "von хло́пать – klatschen, klappen."),
    ("prozhektor", "проже́ктор", "der Scheinwerfer", "m", "Проже́ктор све́тит на па́лубу.", "Der Scheinwerfer leuchtet auf das Deck.", "на па́лубу – Akkusativ, denn wohin leuchtet er?"),
    ("montazhny_stol", "монта́жный стол", "der Schneidetisch", "m", "На монта́жном столе́ лежи́т плёнка.", "Auf dem Schneidetisch liegt Film.", "на монта́жном столе́ – Präpositiv, denn wo? Adjektiv -ом, Nomen -е́."),
    ("plyonka", "плёнка", "der Film (das Band)", "f", "Он ре́жет плёнку.", "Er schneidet den Film.", "плёнку – Akkusativ, denn was schneidet er? Endung -а → -у."),
    ("ekran", "экра́н", "die Leinwand, der Bildschirm", "m", "На экра́не мо́ре.", "Auf der Leinwand ist das Meer.", "на экра́не – Präpositiv, denn wo?"),
    ("dekoratsiya", "декора́ция", "die Kulisse", "f", "Э́то не мо́ре, а декора́ция.", "Das ist nicht das Meer, sondern eine Kulisse.", "не …, а … – nicht …, sondern …"),
    ("lestnitsa", "ле́стница", "die Treppe", "f", "Ле́стница идёт вверх.", "Die Treppe führt nach oben.", "Die berühmte Treppe in Odessa heißt Потёмкинская ле́стница."),
    ("paluba", "па́луба", "das Deck", "f", "Матро́сы стоя́т на па́лубе.", "Die Matrosen stehen an Deck.", "на па́лубе – Präpositiv, denn wo? Man sagt на, nicht в."),
    ("bashnya", "оруди́йная ба́шня", "der Geschützturm", "f", "Ору́дия стоя́т в ба́шне.", "Die Geschütze sind im Turm.", "в ба́шне – Präpositiv."),
    ("pushka", "пу́шка", "die Kanone", "f", "Пу́шка смо́трит на го́род.", "Die Kanone zeigt auf die Stadt.", "на го́род – Akkusativ, denn wohin?"),
    ("truba", "труба́", "der Schornstein", "f", "Из трубы́ идёт дым.", "Aus dem Schornstein kommt Rauch.", "из трубы́ – Genitiv, denn из verlangt ihn. Mehrzahl: тру́бы."),
    ("flag", "фла́г", "die Fahne", "m", "Кра́сный фла́г на ма́чте.", "Die rote Fahne ist am Mast.", "на ма́чте – Präpositiv."),
    ("borshch", "борщ", "der Borschtsch (Rote-Bete-Suppe)", "m", "Матро́сы не хоте́ли борща́.", "Die Matrosen wollten keinen Borschtsch.", "борща́ – Genitiv, denn nach не хоте́ть steht oft der Genitiv."),
    ("plakat", "плака́т", "das Plakat", "m", "На стене́ виси́т плака́т.", "An der Wand hängt ein Plakat.", "на стене́ – Präpositiv."),
    ("portret", "портре́т", "das Porträt", "m", "Э́то портре́т Эйзенште́йна.", "Das ist ein Porträt Eisensteins.", "Эйзенште́йна – Genitiv, denn wessen Porträt?"),
    ("kreslo", "режиссёрское кре́сло", "der Regiestuhl", "n", "Режиссёр сиди́т в кре́сле.", "Der Regisseur sitzt im Stuhl.", "в кре́сле – Präpositiv, denn wo?"),
    ("rupor", "ру́пор", "das Megafon", "m", "Режиссёр кричи́т в ру́пор.", "Der Regisseur ruft ins Megafon.", "в ру́пор – Akkusativ, denn wohin ruft er?"),
]

U = [
    ("pol", "пол", "der Fußboden", "m", "Пол деревя́нный.", "Der Fußboden ist aus Holz.", "на полу́ – auf dem Boden, mit betontem -у́."),
    ("stena", "стена́", "die Wand", "f", "Стена́ из кирпича́.", "Die Wand ist aus Ziegeln.", "из кирпича́ – Genitiv nach из."),
    ("potolok", "потоло́к", "die Decke (im Raum)", "m", "Потоло́к высо́кий.", "Die Decke ist hoch.", "на потолке́ – an der Decke."),
    ("dver", "дверь", "die Tür", "f", "Дверь закры́та.", "Die Tür ist zu.", "дверь ist weiblich: закры́та."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Schalter ist bei der Tür.", "у две́ри – Genitiv nach у."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка о́коло две́ри.", "Die Steckdose ist neben der Tür.", "о́коло + Genitiv."),
    ("machta", "ма́чта", "der Mast", "f", "Ма́чта высо́кая.", "Der Mast ist hoch.", "на ма́чте – am Mast."),
    ("kanat", "кана́т", "das Tau, das Seil", "m", "Матро́с тя́нет кана́т.", "Der Matrose zieht am Seil.", "кана́т – Akkusativ, denn was zieht er?"),
    ("perila", "пери́ла", "das Geländer, die Reling", "pl", "Не сади́тесь на пери́ла!", "Setzt euch nicht auf das Geländer!", "пери́ла gibt es nur in der Mehrzahl."),
    ("krug", "спаса́тельный круг", "der Rettungsring", "m", "Спаса́тельный круг виси́т на пери́лах.", "Der Rettungsring hängt an der Reling.", "на пери́лах – Präpositiv Mehrzahl."),
    ("stol", "стол", "der Tisch", "m", "Стол накры́т для обе́да.", "Der Tisch ist zum Essen gedeckt.", "для обе́да – Genitiv nach для."),
    ("skameyka", "скаме́йка", "die Bank", "f", "Матро́сы сидя́т на скаме́йке.", "Die Matrosen sitzen auf der Bank.", "на скаме́йке – Präpositiv."),
    ("kastryulya", "кастрю́ля", "der Kochtopf", "f", "Борщ в кастрю́ле.", "Der Borschtsch ist im Topf.", "в кастрю́ле – Präpositiv."),
    ("lozhka", "ло́жка", "der Löffel", "f", "Ло́жка лежи́т у таре́лки.", "Der Löffel liegt beim Teller.", "у таре́лки – Genitiv nach у."),
    ("khleb", "хлеб", "das Brot", "m", "Матро́с ест хлеб.", "Der Matrose isst Brot.", "хлеб – Akkusativ, sieht bei Dingen wie der Nominativ aus."),
    ("bochka", "бо́чка", "das Fass", "f", "В бо́чке вода́.", "Im Fass ist Wasser.", "в бо́чке – Präpositiv."),
    ("yakor", "я́корь", "der Anker", "m", "Кора́бль стои́т на я́коре.", "Das Schiff liegt vor Anker.", "я́корь ist männlich: на я́коре."),
    ("brezent", "брезе́нт", "die Persenning, die Plane", "m", "Под брезе́нтом темно́.", "Unter der Plane ist es dunkel.", "под брезе́нтом – Instrumental, denn wo? под."),
    ("kolokol", "ко́локол", "die Schiffsglocke", "m", "Ко́локол гро́мко звони́т.", "Die Glocke läutet laut.", "Auf Schiffen sagt man auch ры́нда."),
    ("lestnichka", "трап", "die Schiffsleiter", "m", "Матро́с поднима́ется по тра́пу.", "Der Matrose steigt die Leiter hoch.", "по тра́пу – по + Dativ."),
    ("shtativ", "штати́в", "das Stativ", "m", "Ка́мера на штати́ве.", "Die Kamera ist auf dem Stativ.", "на штати́ве – Präpositiv."),
    ("yashchik", "я́щик", "die Kiste", "m", "В я́щике лежа́т ла́мпы.", "In der Kiste liegen Lampen.", "в я́щике – Präpositiv."),
    ("katushka", "кату́шка", "die Filmspule", "f", "Плёнка на кату́шке.", "Der Film ist auf der Spule.", "на кату́шке – Präpositiv."),
    ("verevka", "верёвка", "die Schnur, die Leine", "f", "Ка́дры вися́т на верёвке.", "Die Bilder hängen an der Leine.", "на верёвке – Präpositiv."),
    ("nozhnitsy", "но́жницы", "die Schere", "pl", "Монтажёр берёт но́жницы.", "Die Cutterin nimmt die Schere.", "но́жницы gibt es nur in der Mehrzahl."),
    ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа гори́т на столе́.", "Die Lampe brennt auf dem Tisch.", "на столе́ – Präpositiv."),
    ("stul", "стул", "der Stuhl", "m", "Стул стои́т у стола́.", "Der Stuhl steht am Tisch.", "у стола́ – Genitiv nach у."),
    ("polka", "по́лка", "das Regalbrett", "f", "Коро́бки стоя́т на по́лке.", "Die Dosen stehen im Regal.", "на по́лке – Präpositiv."),
    ("korobka", "коро́бка", "die Filmdose", "f", "В коро́бке ста́рый фильм.", "In der Dose ist ein alter Film.", "в коро́бке – Präpositiv."),
    ("proektor", "кинопрое́ктор", "der Filmprojektor", "m", "Кинопрое́ктор пока́зывает фильм.", "Der Projektor zeigt den Film.", "фильм – Akkusativ, denn was zeigt er?"),
    ("balka", "фе́рма", "das Lichtgerüst (Traverse)", "f", "Проже́кторы вися́т на фе́рме.", "Die Scheinwerfer hängen am Gerüst.", "на фе́рме – Präpositiv. Achtung: фе́рма heißt auch „Bauernhof“."),
    ("lyustra", "софи́т", "der Deckenscheinwerfer", "m", "Софи́т све́тит све́рху.", "Der Deckenscheinwerfer leuchtet von oben.", "све́рху – von oben."),
    ("devochka", "де́вочка", "das Mädchen", "f", "Де́вочка смо́трит на кинока́меру.", "Das Mädchen schaut auf die Filmkamera.", "на кинока́меру – Akkusativ, denn wohin schaut sie?"),
    ("operator", "опера́тор", "der Kameramann", "m", "Опера́тор крути́т ру́чку.", "Der Kameramann dreht die Kurbel.", "ру́чку – Akkusativ, denn was dreht er?"),
    ("montazhyor", "монтажёр", "die Cutterin, der Cutter", "m", "Монтажёр кле́ит плёнку.", "Die Cutterin klebt den Film.", "Монтажёр ist grammatisch männlich, auch für eine Frau."),
]

NINA = dict(name="Ни́на", stimme="weiblich", frau=True, haar="#4a2c1c", oben="#5a7f6a", hose="#3a3a46", wort="montazhyor")
PAVEL = dict(name="Па́вел", stimme="maennlich", haar="#b59a6a", oben="#6b5a48", hose="#2f3440", wort="operator")
MASHA = dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, wort="devochka")

RAUM = dict(
    helligkeit=1.5,     # Umgebungslicht für die Menschen im endgültig gebackenen Raum
    start=dict(x=5.6, z=-0.7, dreh=0.0, neig=0.02),
    orte=[dict(ru="Киносту́дия", de="das ganze Atelier"),
          dict(ru="Па́луба", de="Schiffsdeck mit Borschtsch", x=5.8, z=-4.5, dreh=-0.15, neig=-0.1),
          dict(ru="Ле́стница", de="Treppenkulisse", x=4.2, z=-2.9, dreh=1.05, neig=0.0),
          dict(ru="Кинока́мера", de="Kamera und Klappe", x=5.0, z=-0.8, dreh=0.25, neig=-0.1),
          dict(ru="Монта́жный стол", de="Schneidetisch", x=8.8, z=-2.5, dreh=-0.94, neig=-0.25),
          dict(ru="Плака́т", de="Plakat", x=3.7, z=-1.6, dreh=pi, neig=0.08)],
    spiegel=[5.5, 2.0, -4.0],
    figuren=dict(
        nina=dict(NINA, x=9.6, z=-4.75, ry=-0.3),
        pavel=dict(PAVEL, x=5.35, z=-3.05, ry=-2.1),
        masha=dict(MASHA, x=7.4, z=-1.3, ry=-2.4)),
)

Q_AIF = ["aif.ru: Борщ раздора", "https://aif.ru/society/history/borshch_razdora_13_maloizvestnyh_detaley_vosstaniya_na_bronenosce_potemkin"]
Q_FILM = ["ru.wikipedia.org: Броненосец «Потёмкин»", "https://ru.wikipedia.org/wiki/Броненосец_«Потёмкин»_(фильм)"]
Q_EN = ["en.wikipedia.org: Battleship Potemkin", "https://en.wikipedia.org/wiki/Battleship_Potemkin"]
Q_EIS = ["ru.wikipedia.org: Эйзенштейн, Сергей Михайлович", "https://ru.wikipedia.org/wiki/Эйзенштейн,_Сергей_Михайлович"]
Q_IVAN = ["soviethistory.msu.edu: Beschluss zu „Iwan der Schreckliche“", "https://soviethistory.msu.edu/1943/cult-of-leadership/cult-of-leadership-texts/central-committee-resolution-on-ivan-the-terrible/"]

Q_KUL = ["en.wikipedia.org: Kuleshov effect", "https://en.wikipedia.org/wiki/Kuleshov_effect"]
Q_MONT = ["en.wikipedia.org: Soviet montage theory", "https://en.wikipedia.org/wiki/Soviet_montage_theory"]

GESCHICHTEN = [
    dict(id="borshch", ru="Борщ с червя́ми", de="Borschtsch mit Würmern", zeichen="🥣", thema="Der Aufstand von 1905: Warum?", quellen=[Q_AIF],
         szenen=[
             dict(ru="Идёт ию́нь ты́сяча девятьсо́т пя́того го́да.", de="Es ist Juni 1905.", wer="nina", ort=1),
             dict(ru="На Чёрном мо́ре стои́т кора́бль «Потёмкин».", de="Auf dem Schwarzen Meer liegt das Schiff „Potemkin“.", blick="paluba", ort=1),
             dict(ru="На обе́д матро́сам даю́т борщ.", de="Zu Mittag bekommen die Matrosen Borschtsch.", blick="borshch", ort=1),
             dict(ru="Но мя́со в борще́ плохо́е: в нём че́рви.", de="Aber das Fleisch im Borschtsch ist schlecht: Es hat Würmer.", blick="kastryulya", ort=1),
             dict(ru="Врач говори́т: «Мя́со мо́жно есть».", de="Der Arzt sagt: „Das Fleisch kann man essen.“", wer="nina", ort=1),
             dict(ru="Матро́сы не хотя́т борща́.", de="Die Matrosen wollen keinen Borschtsch.", blick="borshch", ort=1),
             dict(ru="Они́ едя́т то́лько хлеб.", de="Sie essen nur Brot.", blick="khleb", ort=1),
             dict(ru="Начина́ется восста́ние.", de="Ein Aufstand beginnt.", wer="nina", ort=1),
             dict(ru="Матро́с Вакуленчу́к погиба́ет в пе́рвый день.", de="Der Matrose Wakulentschuk stirbt am ersten Tag.", wer="nina", ort=1),
         ],
         fragen=[
             ("Где стои́т кора́бль?", "Wo liegt das Schiff?", ("На Чёрном мо́ре.", "Auf dem Schwarzen Meer."),
              [("На Неве́.", "Auf der Newa.", "Die Newa fließt durch Petersburg – der Aufstand war im Süden."), ("На Во́лге.", "Auf der Wolga.", "Der zweite Satz nennt ein Meer.")]),
             ("Что на обе́д плохо́е?", "Was ist zu Mittag schlecht?", ("Мя́со.", "Das Fleisch."),
              [("Хлеб.", "Das Brot.", "Das Brot essen die Matrosen."), ("Чай.", "Der Tee.", "Von Tee ist keine Rede.")]),
             ("Что говори́т врач?", "Was sagt der Arzt?", ("Мя́со мо́жно есть.", "Das Fleisch kann man essen."),
              [("Мя́со нельзя́ есть.", "Das Fleisch darf man nicht essen.", "Hör genau hin: мо́жно, nicht нельзя́."), ("Борщ вку́сный.", "Der Borschtsch ist lecker.", "Er spricht vom Fleisch.")]),
             ("Чего́ не хотя́т матро́сы?", "Was wollen die Matrosen nicht?", ("Борща́.", "Keinen Borschtsch."),
              [("Хле́ба.", "Kein Brot.", "Brot essen sie."), ("Мо́ря.", "Kein Meer.", "Es geht ums Essen.")]),
         ], ordnen=[2, 3, 4, 6, 8]),
    dict(id="more", ru="Оди́ннадцать дней", de="Elf Tage auf See", zeichen="⚓", thema="Bewegungsverben: kommen, fahren, weggehen", quellen=[Q_AIF, Q_FILM],
         szenen=[
             dict(ru="Четы́рнадцатого ию́ня матро́сы захвати́ли кора́бль.", de="Am 14. Juni (alter Stil) brachten die Matrosen das Schiff in ihre Gewalt.", wer="nina", ort=1),
             dict(ru="По но́вому сти́лю э́то два́дцать седьмо́е ию́ня.", de="Nach neuem Stil ist das der 27. Juni.", wer="nina", ort=1),
             dict(ru="«Потёмкин» пришёл в Оде́ссу.", de="Die „Potemkin“ kam nach Odessa.", blick="paluba", ort=1),
             dict(ru="Пото́м кора́бль ушёл в мо́ре.", de="Dann lief das Schiff aufs Meer aus.", blick="dekoratsiya", ort=1),
             dict(ru="Он плыл по Чёрному мо́рю.", de="Es fuhr über das Schwarze Meer.", blick="dekoratsiya", ort=1),
             dict(ru="Матро́сы не зна́ли, куда́ идти́.", de="Die Matrosen wussten nicht, wohin.", wer="pavel", ort=1),
             dict(ru="Наконе́ц они́ пришли́ в Румы́нию.", de="Schließlich kamen sie nach Rumänien.", wer="pavel", ort=1),
             dict(ru="В Конста́нце матро́сы сошли́ на бе́рег.", de="In Constanța gingen die Matrosen an Land.", wer="pavel", ort=1),
             dict(ru="Э́то бы́ло восьмо́го ию́ля по но́вому сти́лю.", de="Das war am 8. Juli nach neuem Stil.", wer="nina", ort=1),
             dict(ru="Пото́м кора́бль верну́ли в Росси́ю.", de="Dann gab man das Schiff an Russland zurück.", wer="nina", ort=1),
         ],
         fragen=[
             ("Куда́ пришёл кора́бль снача́ла?", "Wohin kam das Schiff zuerst?", ("В Оде́ссу.", "Nach Odessa."),
              [("В Петербу́рг.", "Nach Petersburg.", "Petersburg liegt an der Ostsee."), ("В Москву́.", "Nach Moskau.", "Moskau hat kein Meer.")]),
             ("Где матро́сы сошли́ на бе́рег?", "Wo gingen die Matrosen an Land?", ("В Конста́нце.", "In Constanța."),
              [("В Оде́ссе.", "In Odessa.", "Dorthin kam das Schiff, verließ es aber nicht dort."), ("В Севасто́поле.", "In Sewastopol.", "Der Satz nennt eine Stadt in Rumänien.")]),
             ("Ско́лько дней плыл кора́бль?", "Wie viele Tage war das Schiff unterwegs?", ("Оди́ннадцать дней.", "Elf Tage."),
              [("Два дня.", "Zwei Tage.", "Zähle vom 27. Juni bis zum 8. Juli."), ("Сто дней.", "Hundert Tage.", "Zähle vom 27. Juni bis zum 8. Juli.")]),
             ("Что пото́м сде́лали с корабле́м?", "Was machte man dann mit dem Schiff?", ("Верну́ли в Росси́ю.", "Gab es an Russland zurück."),
              [("Оста́вили в Оде́ссе.", "Ließ es in Odessa.", "Es war zuletzt in Rumänien."), ("Подари́ли Румы́нии.", "Schenkte es Rumänien.", "Es kehrte heim.")]),
         ], ordnen=[1, 3, 4, 7, 10]),
    dict(id="rezhissyor", ru="Режиссёру два́дцать семь лет", de="Ein Regisseur mit 27", zeichen="🎬", thema="Eisenstein und die Entstehung des Films", quellen=[Q_EIS, Q_FILM],
         szenen=[
             dict(ru="Э́то Серге́й Эйзенште́йн.", de="Das ist Sergej Eisenstein.", blick="portret", ort=5),
             dict(ru="Он роди́лся в Ри́ге в ты́сяча восемьсо́т девяно́сто восьмо́м году́.", de="Er wurde 1898 in Riga geboren.", blick="portret", ort=5),
             dict(ru="В Петрогра́де он учи́лся на инжене́ра.", de="In Petrograd studierte er Ingenieurwesen.", wer="nina", ort=5),
             dict(ru="Пото́м он рабо́тал в теа́тре.", de="Dann arbeitete er am Theater.", wer="nina", ort=5),
             dict(ru="Ему́ два́дцать семь лет, когда́ он снима́ет «Потёмкина».", de="Er ist siebenundzwanzig, als er „Potemkin“ dreht.", blick="plakat", ort=5),
             dict(ru="Снима́ют фильм в Оде́ссе.", de="Gedreht wird der Film in Odessa.", wer="pavel", ort=3),
             dict(ru="Опера́тор – Эдуа́рд Тиссэ́.", de="Der Kameramann ist Eduard Tisse.", blick="kamera", ort=3),
             dict(ru="Сцена́рий пи́шет Ни́на Агаджа́нова.", de="Das Drehbuch schreibt Nina Agadschanowa.", wer="nina", ort=3),
             dict(ru="Роль корабля́ игра́ет ста́рый бронено́сец «Двена́дцать апо́столов».", de="Die Rolle des Schiffes spielt das alte Panzerschiff „Zwölf Apostel“.", blick="paluba", ort=1),
         ],
         fragen=[
             ("Где роди́лся Эйзенште́йн?", "Wo wurde Eisenstein geboren?", ("В Ри́ге.", "In Riga."),
              [("В Оде́ссе.", "In Odessa.", "In Odessa drehte er."), ("В Москве́.", "In Moskau.", "Der zweite Satz nennt die Stadt.")]),
             ("Ско́лько ему́ лет во вре́мя съёмок?", "Wie alt ist er beim Dreh?", ("Два́дцать семь.", "Siebenundzwanzig."),
              [("Со́рок семь.", "Siebenundvierzig.", "Er war jung."), ("Семна́дцать.", "Siebzehn.", "Hör auf два́дцать.")]),
             ("Кто тако́й Тиссэ́?", "Wer ist Tisse?", ("Опера́тор.", "Der Kameramann."),
              [("Врач.", "Ein Arzt.", "Der Arzt gehört zur Geschichte von 1905."), ("Матро́с.", "Ein Matrose.", "Er steht hinter der Kamera.")]),
             ("Где снима́ют фильм?", "Wo wird der Film gedreht?", ("В Оде́ссе.", "In Odessa."),
              [("В Ри́ге.", "In Riga.", "Dort wurde er geboren."), ("В Петрогра́де.", "In Petrograd.", "Dort studierte er.")]),
         ], ordnen=[1, 2, 3, 4, 5]),
    dict(id="montazh", ru="Что тако́е монта́ж?", de="Was ist Montage?", zeichen="✂️", thema="Der Kuleschow-Effekt: zwei Bilder, ein neuer Sinn", quellen=[Q_KUL, Q_MONT],
         szenen=[
             dict(ru="Фильм де́лают из ма́леньких кусо́чков.", de="Ein Film wird aus kleinen Stücken gemacht.", wer="nina", ort=4),
             dict(ru="Ка́ждый кусо́чек – э́то кадр.", de="Jedes Stück ist eine Einstellung.", blick="plyonka", ort=4),
             dict(ru="Монтажёр ре́жет и кле́ит плёнку.", de="Die Cutterin schneidet und klebt den Film.", blick="nozhnitsy", ort=4),
             dict(ru="Режиссёр Лев Кулешо́в показа́л споко́йное лицо́ актёра.", de="Der Regisseur Lew Kuleschow zeigte das ruhige, ausdruckslose Gesicht eines Schauspielers.", blick="ekran", ort=4),
             dict(ru="По́сле лица́ – таре́лка су́па.", de="Nach dem Gesicht kommt ein Teller Suppe.", blick="ekran", ort=4),
             dict(ru="Зри́тель ду́мает: «Он го́лоден».", de="Der Zuschauer denkt: „Er hat Hunger.“", wer="masha", ort=4),
             dict(ru="По́сле того́ же лица́ – печа́льная карти́на.", de="Nach demselben Gesicht kommt ein trauriges Bild.", blick="ekran", ort=4),
             dict(ru="Зри́тель ду́мает: «Ему́ гру́стно».", de="Der Zuschauer denkt: „Er ist traurig.“", wer="masha", ort=4),
             dict(ru="Лицо́ то же са́мое, а смысл друго́й.", de="Das Gesicht ist dasselbe, aber der Sinn ist ein anderer.", wer="nina", ort=4),
             dict(ru="Э́то называ́ют эффе́ктом Кулешо́ва.", de="Das nennt man den Kuleschow-Effekt.", wer="nina", ort=4),
             dict(ru="Эйзенште́йн пошёл да́льше: два ка́дра вме́сте даю́т но́вую мысль.", de="Eisenstein ging weiter: Zwei Bilder zusammen ergeben einen neuen Gedanken.", blick="portret", ort=4),
         ],
         fragen=[
             ("Из чего́ де́лают фильм?", "Woraus macht man einen Film?", ("Из кусо́чков плёнки.", "Aus Filmstücken."),
              [("Из бума́ги.", "Aus Papier.", "Es geht um плёнка, den Filmstreifen."), ("Из воды́.", "Aus Wasser.", "Das Meer ist nur Kulisse.")]),
             ("Кто ре́жет плёнку?", "Wer schneidet den Film?", ("Монтажёр.", "Die Cutterin."),
              [("Опера́тор.", "Der Kameramann.", "Der Kameramann filmt."), ("Матро́с.", "Ein Matrose.", "Matrosen schneiden keine Filme.")]),
             ("Что ду́мает зри́тель по́сле су́па?", "Was denkt der Zuschauer nach der Suppe?", ("Он го́лоден.", "Er hat Hunger."),
              [("Ему́ гру́стно.", "Er ist traurig.", "So denkt man nach dem traurigen Bild."), ("Он бо́лен.", "Er ist krank.", "Davon ist keine Rede.")]),
             ("Что меня́ется?", "Was ändert sich?", ("Смысл.", "Der Sinn."),
              [("Лицо́.", "Das Gesicht.", "Das Gesicht bleibt gleich."), ("Ка́мера.", "Die Kamera.", "Die Kamera spielt hier keine Rolle.")]),
         ], ordnen=[1, 2, 4, 5, 6]),
    dict(id="lestnitsa", ru="Ле́стница: фильм и́ли пра́вда?", de="Die Treppe: Film oder Wahrheit?", zeichen="🪜", thema="Was der Film zeigt und was geschah", quellen=[Q_EN, Q_AIF],
         szenen=[
             dict(ru="Ле́стница – са́мая изве́стная сце́на фи́льма.", de="Die Treppe ist die berühmteste Szene des Films.", blick="lestnitsa", ort=2),
             dict(ru="В фи́льме солда́ты стреля́ют на ле́стнице.", de="Im Film schießen Soldaten auf der Treppe.", blick="lestnitsa", ort=2),
             dict(ru="Лю́ди бегу́т вниз по ступе́ням.", de="Die Menschen laufen die Stufen hinunter.", blick="lestnitsa", ort=2),
             dict(ru="А на са́мом де́ле тако́й сце́ны на ле́стнице не́ было.", de="In Wirklichkeit gab es so eine Szene auf der Treppe nicht.", wer="nina", ort=2),
             dict(ru="Но в Оде́ссе в те дни стреля́ли.", de="Aber in Odessa wurde in jenen Tagen geschossen.", wer="nina", ort=2),
             dict(ru="Бы́ли беспоря́дки и мно́го поги́бших.", de="Es gab Unruhen und viele Tote.", wer="pavel", ort=2),
             dict(ru="Фильм – э́то не уче́бник исто́рии.", de="Ein Film ist kein Geschichtsbuch.", wer="nina", ort=2),
             dict(ru="Режиссёр пока́зывает чу́вства, а не все фа́кты.", de="Der Regisseur zeigt Gefühle, nicht alle Tatsachen.", wer="pavel", ort=2),
             dict(ru="Пра́вда и кино́ – ра́зные ве́щи.", de="Wahrheit und Kino sind verschiedene Dinge.", wer="masha", ort=2),
         ],
         fragen=[
             ("Где стреля́ют в фи́льме?", "Wo wird im Film geschossen?", ("На ле́стнице.", "Auf der Treppe."),
              [("В теа́тре.", "Im Theater.", "Die berühmte Szene spielt draußen."), ("На ма́чте.", "Am Mast.", "Die Szene hat Stufen.")]),
             ("Была́ ли така́я сце́на на са́мом де́ле?", "Gab es diese Szene wirklich?", ("Нет, так не́ было.", "Nein, so war es nicht."),
              [("Да, то́чно так.", "Ja, genau so.", "Im vierten Satz steht не́ было."), ("Да, но в Москве́.", "Ja, aber in Moskau.", "Die Treppe steht in Odessa.")]),
             ("Что бы́ло в Оде́ссе?", "Was geschah in Odessa?", ("Беспоря́дки и стрельба́.", "Unruhen und Schüsse."),
              [("Ничего́.", "Nichts.", "Der fünfte Satz widerspricht."), ("Пра́здник.", "Ein Fest.", "Es gab Tote.")]),
             ("Что тако́е фильм?", "Was ist ein Film?", ("Не уче́бник исто́рии.", "Kein Geschichtsbuch."),
              [("Фотоальбо́м.", "Ein Fotoalbum.", "Siehe den siebten Satz."), ("Газе́та.", "Eine Zeitung.", "Siehe den siebten Satz.")]),
         ], ordnen=[1, 2, 4, 5, 7]),
    dict(id="flag", ru="Кра́сный флаг", de="Die rote Fahne", zeichen="🚩", thema="Farbe in einem Schwarzweißfilm", quellen=[Q_FILM],
         szenen=[
             dict(ru="Фильм чёрно-бе́лый.", de="Der Film ist schwarzweiß.", blick="ekran", ort=4),
             dict(ru="Кра́сный цвет на плёнке вы́глядит чёрным.", de="Rot sieht auf dem Film schwarz aus.", blick="plyonka", ort=4),
             dict(ru="Поэ́тому снима́ют бе́лый флаг.", de="Deshalb filmt man eine weiße Fahne.", blick="flag", ort=1),
             dict(ru="Пото́м флаг кра́сят кра́сной кра́ской.", de="Dann wird die Fahne mit roter Farbe bemalt.", blick="flag", ort=1),
             dict(ru="Кра́сят от руки́ сто во́семь ка́дров.", de="Von Hand werden 108 Einzelbilder bemalt.", blick="plyonka", ort=4),
             dict(ru="Два́дцать четвёртого декабря́ ты́сяча девятьсо́т два́дцать пя́того го́да фильм пока́зывают в Большо́м теа́тре.", de="Am 24. Dezember 1925 wird der Film im Bolschoi-Theater gezeigt.", wer="nina", ort=4),
             dict(ru="Зри́тели ви́дят кра́сный флаг.", de="Die Zuschauer sehen die rote Fahne.", blick="flag", ort=1),
             dict(ru="Они́ аплоди́руют.", de="Sie klatschen.", wer="masha", ort=4),
         ],
         fragen=[
             ("Како́й фильм?", "Was für ein Film ist es?", ("Чёрно-бе́лый.", "Schwarzweiß."),
              [("Цветно́й.", "Farbig.", "Der erste Satz sagt das Gegenteil."), ("Мультипликацио́нный.", "Ein Zeichentrickfilm.", "Es ist ein Spielfilm.")]),
             ("Како́й флаг снима́ют?", "Welche Fahne wird gefilmt?", ("Бе́лый.", "Eine weiße."),
              [("Кра́сный.", "Eine rote.", "Rot sähe schwarz aus."), ("Зелёный.", "Eine grüne.", "Siehe den dritten Satz.")]),
             ("Ско́лько ка́дров кра́сят?", "Wie viele Bilder werden bemalt?", ("Сто во́семь.", "108."),
              [("Во́семь.", "Acht.", "Es sind über hundert."), ("Ты́сячу во́семь.", "1008.", "Die Zahl ist kleiner.")]),
             ("Где пока́зывают фильм?", "Wo wird der Film gezeigt?", ("В Большо́м теа́тре.", "Im Bolschoi-Theater."),
              [("В Эрмита́же.", "In der Eremitage.", "Das ist ein Museum."), ("На корабле́.", "Auf dem Schiff.", "Siehe den sechsten Satz.")]),
         ], ordnen=[1, 2, 3, 4, 7]),
    dict(id="stalin", ru="Эйзенште́йн и Ста́лин", de="Eisenstein und Stalin", zeichen="📽️", thema="Lob, Verbot und ein später Film", quellen=[Q_EIS, Q_IVAN],
         szenen=[
             dict(ru="Эйзенште́йн рабо́тал, когда́ страно́й пра́вил Ста́лин.", de="Eisenstein arbeitete, als Stalin das Land regierte.", blick="portret", ort=5),
             dict(ru="Фильм «Бе́жин луг» запрети́ли.", de="Der Film „Die Beschin-Wiese“ wurde verboten.", wer="nina", ort=4),
             dict(ru="В ты́сяча девятьсо́т три́дцать восьмо́м году́ он снял «Алекса́ндра Не́вского».", de="1938 drehte er „Alexander Newski“.", blick="proektor", ort=4),
             dict(ru="Му́зыку написа́л Серге́й Проко́фьев.", de="Die Musik schrieb Sergej Prokofjew.", wer="nina", ort=4),
             dict(ru="Пе́рвая часть «Ива́на Гро́зного» получи́ла Ста́линскую пре́мию.", de="Der erste Teil von „Iwan der Schreckliche“ bekam den Stalinpreis.", wer="pavel", ort=4),
             dict(ru="Втору́ю часть в ты́сяча девятьсо́т со́рок шесто́м году́ запрети́ли.", de="Den zweiten Teil verbot man 1946.", wer="pavel", ort=4),
             dict(ru="Ста́лину не понра́вилось, как пока́зан царь.", de="Stalin gefiel nicht, wie der Zar dargestellt war.", wer="nina", ort=4),
             dict(ru="Зри́тели уви́дели э́ту часть то́лько в пятьдеся́т восьмо́м году́.", de="Die Zuschauer sahen diesen Teil erst 1958.", wer="nina", ort=4),
             dict(ru="Эйзенште́йн у́мер в со́рок восьмо́м году́.", de="Eisenstein starb 1948.", blick="portret", ort=5),
         ],
         fragen=[
             ("Кто написа́л му́зыку к «Алекса́ндру Не́вскому»?", "Wer schrieb die Musik zu „Alexander Newski“?", ("Проко́фьев.", "Prokofjew."),
              [("Чайко́вский.", "Tschaikowski.", "Er lebte lange davor."), ("Эйзенште́йн.", "Eisenstein.", "Er war der Regisseur.")]),
             ("Что получи́ла пе́рвая часть?", "Was bekam der erste Teil?", ("Ста́линскую пре́мию.", "Den Stalinpreis."),
              [("Запре́т.", "Ein Verbot.", "Das traf den zweiten Teil."), ("О́скар.", "Den Oscar.", "Siehe den fünften Satz.")]),
             ("Когда́ запрети́ли втору́ю часть?", "Wann verbot man den zweiten Teil?", ("В со́рок шесто́м году́.", "1946."),
              [("В со́рок восьмо́м году́.", "1948.", "In dem Jahr starb Eisenstein."), ("В пятьдеся́т восьмо́м году́.", "1958.", "Da wurde der Teil gezeigt.")]),
             ("Когда́ зри́тели уви́дели втору́ю часть?", "Wann sahen die Zuschauer den zweiten Teil?", ("Че́рез мно́го лет, в пятьдеся́т восьмо́м.", "Viele Jahre später, 1958."),
              [("Сра́зу.", "Sofort.", "Er war verboten."), ("В три́дцать восьмо́м.", "1938.", "Damals entstand „Newski“.")]),
         ], ordnen=[3, 5, 6, 8, 9]),
]

# Kameras je Satz: (Standort, Platz der sprechenden Person), damit das Gemeinte und wer spricht zusammen im Bild sind
_BLICK = dict(
    T=(dict(x=8.8, z=-2.5, dreh=-0.94, neig=-0.25), (9.6, -4.75, -0.3)),       # Schneidetisch
    P=(dict(x=8.2, z=-1.9, dreh=pi, neig=0.03), (7.5, -0.55, pi)),             # Eisensteins Porträt
    A=(dict(x=3.7, z=-1.6, dreh=pi, neig=0.08), (4.4, -0.55, pi)),             # Plakat
    C=(dict(x=5.0, z=-0.8, dreh=0.25, neig=-0.1), (5.35, -3.05, -0.4)),        # Kinokamera
    B=(dict(x=6.4, z=-4.5, dreh=-0.2, neig=-0.2), (8.0, -6.7, -0.6)),          # Back mit Borschtsch
    U=(dict(x=4.6, z=-5.0, dreh=0.2, neig=-0.05), (5.3, -6.8, -0.4)),          # Geschützturm
    G=(dict(x=5.6, z=-6.0, dreh=0.0, neig=0.02), (6.6, -7.6, -0.55)),          # Glocke
    F=(dict(x=5.8, z=-4.3, dreh=-0.15, neig=0.28), (5.0, -6.4, 0.35)),         # Fahne am Mast
    R=(dict(x=3.6, z=-3.0, dreh=0.0, neig=-0.2), (4.2, -5.3, -0.25)),          # Rettungsring an der Reling
    D=(dict(x=5.8, z=-4.5, dreh=-0.15, neig=-0.1), (8.0, -6.7, -0.75)),        # das ganze Deck
    S=(dict(x=3.0, z=-4.1, dreh=1.0, neig=-0.02), (2.4, -5.6, 0.4)),           # Treppenkulisse
)
_FOLGE = dict(borshch="FUBBUBBFG", more="FGURDGRUGF", rezhissyor="PPPPAACAU", montazh="TTTTTTTTTTP",
              lestnitsa="SSSSSSSSS", flag="TTFFTAFA", stalin="PTAAATTAP")

for _g in GESCHICHTEN:
    assert len(_FOLGE[_g["id"]]) == len(_g["szenen"]), (_g["id"], len(_g["szenen"]))
    for _s, _k in zip(_g["szenen"], _FOLGE[_g["id"]]):
        _ort, (_x, _z, _ry) = _BLICK[_k]
        _s.pop("blick", None)
        _s["ort"] = _ort
        _s["figuren"] = {n: dict(x=_x, z=_z, ry=_ry, weg=False) if n == _s.get("wer") else dict(x=_x, z=_z, ry=_ry, weg=True)
                         for n in ("nina", "pavel", "masha")}


AUFTRAG = dict(stufe="Dreharbeiten", titel="На съёмочной площа́дке", text="Heute wird gedreht. Hör genau zu und tippe das Richtige an.", runde=8, aufgaben=[
    dict(ru="Возьми́те хлопу́шку!", de="Nehmen Sie die Filmklappe!", ziel="khlopushka", hinweis="Auf dem Tisch vor der Kamera.", danach=("Мото́р!", "Kamera läuft!"), falsch=dict(plakat="Das ist das Plakat, es hängt an der Wand.", korobka="Das ist eine Filmdose.")),
    dict(ru="Посмотри́те в кинока́меру.", de="Schauen Sie in die Filmkamera.", ziel="kamera", hinweis="Auf dem Holzstativ in der Mitte.", danach=("Всё ви́дно!", "Man sieht alles!"), falsch=dict(proektor="Das ist der Projektor, er zeigt Filme.")),
    dict(ru="Включи́те проже́ктор!", de="Schalten Sie den Scheinwerfer ein!", ziel="prozhektor", hinweis="Auf einem Stativ links oder rechts.", danach=("Как я́рко!", "Wie hell!"), falsch=dict(lampa="Das ist die kleine Lampe am Schneidetisch.")),
    dict(ru="Ся́дьте в режиссёрское кре́сло.", de="Setzen Sie sich in den Regiestuhl.", ziel="kreslo", hinweis="в кре́сло – Akkusativ, denn wohin?", danach=("Тепе́рь вы режиссёр!", "Jetzt sind Sie der Regisseur!"), falsch=dict(stul="Das ist ein gewöhnlicher Stuhl.", skameyka="Das ist die Bank der Matrosen.")),
    dict(ru="Кри́кните в ру́пор!", de="Rufen Sie ins Megafon!", ziel="rupor", hinweis="Es liegt auf der Kiste vorne links.", danach=("Тишина́ на площа́дке!", "Ruhe am Set!")),
    dict(ru="Принеси́те борщ.", de="Bringen Sie den Borschtsch.", ziel="borshch", hinweis="Auf dem Tisch der Matrosen.", danach=("Осторо́жно, горя́чий!", "Vorsicht, heiß!"), falsch=dict(kastryulya="Das ist der Topf. Gesucht sind die Teller mit Borschtsch.")),
    dict(ru="Покажи́те ле́стницу!", de="Zeigen Sie die Treppe!", ziel="lestnitsa", hinweis="Links, vor der gemalten Stadt.", danach=("Вот она́ – знамени́тая сце́на.", "Da ist sie – die berühmte Szene."), falsch=dict(lestnichka="Das ist die Schiffsleiter am Schornstein.")),
    dict(ru="Подними́тесь на па́лубу.", de="Gehen Sie an Deck.", ziel="paluba", hinweis="Die hölzerne Fläche hinten.", danach=("Добро́ пожа́ловать на борт!", "Willkommen an Bord!")),
    dict(ru="Покажи́те пу́шку.", de="Zeigen Sie die Kanone.", ziel="pushka", hinweis="Am runden Turm.", danach=("Ого́нь!", "Feuer!")),
    dict(ru="Возьми́те но́жницы.", de="Nehmen Sie die Schere.", ziel="nozhnitsy", hinweis="Auf dem Schneidetisch.", danach=("Ре́жьте аккура́тно!", "Schneiden Sie vorsichtig!")),
    dict(ru="Найди́те плёнку.", de="Finden Sie den Film.", ziel="plyonka", hinweis="Streifen mit kleinen Bildern am Schneidetisch.", danach=("Э́то сто́ит до́рого!", "Das ist teuer!"), falsch=dict(katushka="Das ist die Spule.", verevka="Das ist die Leine.")),
    dict(ru="Положи́те ла́мпу в я́щик.", de="Legen Sie die Lampe in die Kiste.", ziel="yashchik", hinweis="в я́щик – Akkusativ, denn wohin?", danach=("Спаси́бо!", "Danke!")),
    dict(ru="Пове́сьте спаса́тельный круг.", de="Hängen Sie den Rettungsring auf.", ziel="krug", hinweis="An der Reling vorne links.", danach=("Молоде́ц!", "Prima!")),
    dict(ru="Уда́рьте в ко́локол!", de="Schlagen Sie die Glocke!", ziel="kolokol", hinweis="Hinten am Deck, golden.", danach=("Бом!", "Bong!")),
    dict(ru="Посмотри́те на экра́н.", de="Schauen Sie auf die Leinwand.", ziel="ekran", hinweis="на экра́н – Akkusativ, denn wohin schaut man?", danach=("Начина́ем пока́з.", "Die Vorführung beginnt.")),
], auch_ziele=["flag", "truba", "bashnya", "dekoratsiya", "portret", "montazhny_stol", "yakor", "bochka", "brezent"])


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="shnit", titel="Am Schneidetisch", zeichen="✂️", art="bauen", runde=6,
         regel="<p><b>Монта́ж:</b> Die Reihenfolge der Bilder ergibt den Sinn. Ordne die Stücke zu einem Satz.</p><p><b>снача́ла</b> (zuerst) · <b>пото́м</b> (dann) · <b>наконе́ц</b> (schließlich)</p>",
         aufgaben=[
             dict(ru="Снача́ла мя́со, пото́м че́рви, наконе́ц бунт.", de="Zuerst das Fleisch, dann die Würmer, schließlich der Aufstand.", dazu=["борщ"], erkl="So erzählt der Schnitt eine Ursache: Fleisch – Würmer – Aufstand."),
             dict(ru="Снача́ла челове́к, пото́м суп.", de="Zuerst der Mensch, dann die Suppe.", dazu=["ребёнок"], erkl="Das Gesicht bleibt ruhig, aber mit der Suppe denkt der Zuschauer an Hunger (Kuleschow-Effekt)."),
             dict(ru="Снача́ла челове́к, пото́м печа́льная карти́на.", de="Zuerst der Mensch, dann ein trauriges Bild.", dazu=["суп"], erkl="Dasselbe ruhige Gesicht, aber jetzt denkt der Zuschauer an Trauer."),
             dict(ru="Снача́ла солда́ты, пото́м лю́ди на ле́стнице.", de="Zuerst die Soldaten, dann die Menschen auf der Treppe.", dazu=["мо́ре"], erkl="Die Reihenfolge zeigt: Die Soldaten bedrohen die Menschen."),
             dict(ru="Снача́ла бе́лый флаг, пото́м кра́сная кра́ска.", de="Zuerst die weiße Fahne, dann die rote Farbe.", dazu=["чёрный"], erkl="So entstand die rote Fahne: erst filmen, dann bemalen."),
             dict(ru="Снача́ла восста́ние, пото́м Румы́ния.", de="Zuerst der Aufstand, dann Rumänien.", dazu=["Ри́га"], erkl="Nach dem Aufstand fuhr das Schiff nach Rumänien."),
         ]),
    dict(id="smysl", titel="Was sagt der Schnitt?", zeichen="🎞️", art="luecke", runde=6,
         regel="<p>Zwei Bilder nebeneinander ergeben einen Gedanken. <b>ду́мать</b> (denken) · <b>он</b>, <b>она́</b>, <b>они́</b> + Kurzform: <b>го́лоден</b>, <b>голодна́</b>, <b>го́лодны</b>.</p>",
         aufgaben=[
             _l("Споко́йное лицо́ и суп: он …", "Ruhiges Gesicht und Suppe: er …", "го́лоден", "Kurzform männlich: го́лоден.", ("голодна́", "sie hat Hunger", "Das ist die weibliche Form: он → го́лоден."), ("го́лодны", "sie haben Hunger", "Mehrzahl; hier geht es um einen Mann.")),
             _l("Споко́йное лицо́ и печа́льная карти́на: ему́ …", "Ruhiges Gesicht und trauriges Bild: ihm ist …", "гру́стно", "Nach ему́ steht die Form auf -о: ему́ гру́стно.", ("гру́стный", "traurig (männlich)", "Nach ему́ steht die Form auf -о."), ("гру́стная", "traurig (weiblich)", "Nach ему́ steht die Form auf -о.")),
             _l("Пу́шка и го́род: кора́бль …", "Kanone und Stadt: das Schiff …", "угрожа́ет", "угрожа́ть – drohen: die Kanone zielt auf die Stadt.", ("спит", "schläft", "Eine Kanone macht wach, nicht schläfrig."), ("отдыха́ет", "ruht sich aus", "Das passt nicht zum Bild.")),
             _l("Ча́йки и бе́лое не́бо: у́тро …", "Möwen und weißer Himmel: der Morgen …", "ти́хое", "у́тро ist sächlich: ти́хое.", ("ти́хий", "(still, männlich)", "у́тро ist sächlich, also -ое."), ("ти́хая", "(still, weiblich)", "у́тро ist sächlich, also -ое.")),
             _l("Матро́сы и флаг: они́ …", "Matrosen und Fahne: sie …", "сме́лые", "Mehrzahl: сме́лые.", ("сме́лый", "mutig (ein Mann)", "Bei они́ die Mehrzahl -ые."), ("сме́лая", "mutig (eine Frau)", "Bei они́ die Mehrzahl -ые.")),
             _l("Пусто́й стул и по́лная таре́лка: кто́-то …", "Ein leerer Stuhl und ein voller Teller: Jemand …", "ушёл", "кто́-то ist männlich: ушёл.", ("ушла́", "ging weg (weiblich)", "Nach кто́-то steht die männliche Form."), ("пришёл", "ist gekommen", "Der Stuhl ist leer: Jemand ist weg.")),
         ]),
    dict(id="genitiv", titel="Ohne Borschtsch", zeichen="🥣", art="luecke", runde=7,
         regel="<p>Nach <b>нет</b> und oft nach <b>не хоте́ть</b>, <b>без</b> steht der <b>Genitiv</b>: мя́со → мя́са, борщ → борща́, ло́жка → ло́жки.</p>",
         aufgaben=[
             _l("Матро́сы не хотя́т … (борщ).", "Die Matrosen wollen keinen Borschtsch.", "борща́", "не хоте́ть + Genitiv: борщ → борща́.", ("борщ", "den Borschtsch", "Nach der Verneinung steht hier der Genitiv."), ("борщу́", "dem Borschtsch", "Das ist der Dativ.")),
             _l("У нас нет … (мя́со).", "Wir haben kein Fleisch.", "мя́са", "нет + Genitiv: -о → -а.", ("мя́со", "das Fleisch", "Nach нет steht der Genitiv."), ("мя́сом", "mit Fleisch", "Instrumental; нет braucht den Genitiv.")),
             _l("Суп без … (мя́со).", "Suppe ohne Fleisch.", "мя́са", "без + Genitiv.", ("мя́со", "das Fleisch", "без verlangt den Genitiv."), ("мя́су", "dem Fleisch", "Dativ; без will den Genitiv.")),
             _l("На столе́ нет … (ло́жка).", "Auf dem Tisch ist kein Löffel.", "ло́жки", "нет + Genitiv: -ка → -ки.", ("ло́жка", "der Löffel", "Nach нет steht der Genitiv."), ("ло́жку", "den Löffel", "Akkusativ; нет will den Genitiv.")),
             _l("В Конста́нце нет … (флаг).", "In Constanța ist keine Fahne.", "фла́га", "нет + Genitiv: флаг → фла́га.", ("флаг", "die Fahne", "Nach нет steht der Genitiv."), ("фла́гу", "der Fahne (Dativ)", "Dativ; нет will den Genitiv.")),
             _l("Обе́д без … (хлеб) – не обе́д.", "Ein Mittagessen ohne Brot ist kein Mittagessen.", "хле́ба", "без + Genitiv: хле́ба.", ("хлеб", "das Brot", "без verlangt den Genitiv."), ("хле́бом", "mit Brot", "Instrumental; без will den Genitiv.")),
             _l("У врача́ нет … (лека́рство).", "Der Arzt hat keine Arznei.", "лека́рства", "нет + Genitiv: -во → -ва.", ("лека́рство", "die Arznei", "Nach нет steht der Genitiv."), ("лека́рством", "mit Arznei", "Instrumental.")),
         ]),
    dict(id="korabl", titel="Kommen und wegfahren", zeichen="🚢", art="luecke", runde=7,
         regel="<p><b>прийти́ / пришёл</b> (ankommen, zu Fuß oder mit dem Schiff) · <b>уйти́ / ушёл</b> (weggehen) · <b>плыть / плыл</b> (schwimmen, mit dem Schiff fahren) · <b>при-</b> = her, <b>у-</b> = weg</p>",
         aufgaben=[
             _l("Кора́бль … в Оде́ссу.", "Das Schiff kam in Odessa an.", "пришёл", "при- + шёл: ankommen.", ("ушёл", "ging weg", "Wegfahren wäre ушёл; hier kommt es an."), ("пришла́", "kam an (weiblich)", "кора́бль ist männlich.")),
             _l("Пото́м он … в мо́ре.", "Dann fuhr es aufs Meer hinaus.", "ушёл", "у- heißt „weg“: у- + шёл = ging weg.", ("пришёл", "kam an", "Vom Hafen weg heißt ушёл."), ("ушла́", "ging weg (weiblich)", "он ist männlich.")),
             _l("Матро́сы … по Чёрному мо́рю.", "Die Matrosen fuhren über das Schwarze Meer.", "плы́ли", "Mehrzahl von плыть.", ("плыл", "fuhr (ein Mann)", "Matrosen sind Mehrzahl."), ("е́хали", "fuhren (mit dem Auto)", "Auf dem Wasser: плыть.")),
             _l("Они́ … в Румы́нию.", "Sie kamen nach Rumänien.", "пришли́", "Mehrzahl von прийти́.", ("пришёл", "kam (ein Mann)", "они́ ist Mehrzahl."), ("ушли́", "gingen weg", "Hier kommen sie an.")),
             _l("Матро́сы … на бе́рег.", "Die Matrosen gingen an Land.", "сошли́", "с- heißt hinunter: сойти́ с корабля́ на бе́рег.", ("взошли́", "gingen hinauf", "Vom Schiff hinunter heißt сойти́."), ("вошли́", "gingen hinein", "Sie verlassen das Schiff.")),
             _l("Режиссёр … в Оде́ссу.", "Der Regisseur fuhr nach Odessa.", "пое́хал", "Mit einem Fahrzeug: пое́хать.", ("пошёл пешко́м", "ging zu Fuß", "Von Petrograd nach Odessa geht man nicht zu Fuß."), ("пое́хала", "fuhr (weiblich)", "Der Regisseur ist männlich.")),
             _l("Плёнка … из Москвы́ в Ри́гу.", "Der Film kam aus Moskau nach Riga.", "пришла́", "плёнка ist weiblich: пришла́.", ("пришёл", "kam (männlich)", "плёнка ist weiblich."), ("пришли́", "kamen", "Mehrzahl; hier ist es nur eine Sendung.")),
         ]),
]
