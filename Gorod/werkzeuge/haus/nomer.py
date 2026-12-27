"""Hotelzimmer 305 mit Bad: Mängel melden, Zimmerservice, Extrawünsche und Weckruf.
Raum: werkzeuge/haus_blender/nomer.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py nomer · Hotel, Personen und Preise erfunden"""
from math import pi

ZIMMER = dict(titel=("Но́мер 305", "Hotelzimmer"), praep="в", hin=("Я иду́ в но́мер.", "Ich gehe ins Zimmer."),
              laden="Die Betten werden gemacht …", farbe="#7e2a32", nebenan=["gostinitsa", "restoran_gost"],
              hinweis="Schau dich im Zimmer um. Tippe alles an: Jedes Ding hat einen Namen. Das Bad ist rechts hinten.")

W = [
    ("krovat", "крова́ть", "das Bett", "f", "Крова́ть широ́кая и мя́гкая.", "Das Bett ist breit und weich.", "крова́ть ist weiblich, obwohl sie auf -ь endet: широ́кая."),
    ("podushka", "поду́шка", "das Kissen", "f", "Мо́жно ещё одну́ поду́шку?", "Noch ein Kissen, bitte?", "ещё одну́ поду́шку – Akkusativ, denn was? Weiblich: -у."),
    ("odeyalo", "одея́ло", "die Bettdecke", "n", "Под одея́лом тепло́.", "Unter der Decke ist es warm.", "под одея́лом – Instrumental bei „wo?“."),
    ("tumbochka", "ту́мбочка", "der Nachttisch", "f", "Телефо́н стои́т на ту́мбочке.", "Das Telefon steht auf dem Nachttisch.", "на ту́мбочке – Präpositiv, denn wo?"),
    ("lampa", "ла́мпа", "die Nachttischlampe", "f", "Включи́те ла́мпу.", "Machen Sie die Lampe an.", "ла́мпу – Akkusativ, denn was? Endung -а → -у."),
    ("shkaf", "шкаф", "der Schrank", "m", "Пове́сьте пальто́ в шкаф.", "Hängen Sie den Mantel in den Schrank.", "в шкаф – Akkusativ, denn wohin?"),
    ("seyf", "сейф", "der Safe", "m", "Па́спорт лежи́т в се́йфе.", "Der Pass liegt im Safe.", "в се́йфе – Präpositiv, denn wo?"),
    ("minibar", "ми́ни-ба́р", "die Minibar", "m", "В ми́ни-ба́ре вода́ и сок.", "In der Minibar sind Wasser und Saft.", "в ми́ни-ба́ре – Präpositiv, denn wo?"),
    ("televizor", "телеви́зор", "der Fernseher", "m", "Телеви́зор не включа́ется.", "Der Fernseher geht nicht an.", "включа́ется – reflexiv: er „schaltet sich ein“."),
    ("pult", "пульт", "die Fernbedienung", "m", "Где пульт от телеви́зора?", "Wo ist die Fernbedienung vom Fernseher?", "пульт от телеви́зора – от + Genitiv."),
    ("konditsioner", "кондиционе́р", "die Klimaanlage", "m", "Кондиционе́р не рабо́тает.", "Die Klimaanlage funktioniert nicht.", "не рабо́тает – „funktioniert nicht“."),
    ("halat", "хала́т", "der Bademantel", "m", "Хала́т виси́т в ва́нной.", "Der Bademantel hängt im Bad.", "в ва́нной – ва́нная ist wie ein Adjektiv gebeugt."),
    ("tapochki", "та́почки", "die Hausschuhe", "pl", "Та́почки стоя́т у крова́ти.", "Die Hausschuhe stehen am Bett.", "у крова́ти – Genitiv, denn у (bei, an)."),
    ("polotentse", "полоте́нце", "das Handtuch", "n", "Мне нужны́ чи́стые полоте́нца.", "Ich brauche saubere Handtücher.", "нужны́ passt zur Mehrzahl полоте́нца. мне – Dativ: „mir sind nötig“."),
    ("dush", "душ", "die Dusche", "m", "В ду́ше нет горя́чей воды́.", "In der Dusche gibt es kein heißes Wasser.", "нет горя́чей воды́ – нет verlangt den Genitiv."),
    ("tablichka", "табли́чка «Не беспоко́ить!»", "das Bitte-nicht-stören-Schild", "f", "Пове́сьте табли́чку на дверь.", "Hängen Sie das Schild an die Tür.", "на дверь – Akkusativ, denn wohin hängen?"),
    ("telefon", "телефо́н", "das Telefon", "m", "Позвони́те по телефо́ну.", "Rufen Sie an.", "по телефо́ну – Dativ nach по."),
    ("utyug", "утю́г", "das Bügeleisen", "m", "Мо́жно утю́г?", "Kann ich ein Bügeleisen bekommen?", "утю́г – Akkusativ wie Nominativ, unbelebt."),
]

U = [
    ("anna", "го́стья", "der Gast (eine Frau)", "f", "Го́стья живёт в но́мере три́ста пять.", "Die Gästin wohnt in Zimmer 305.", "гость – der Gast, го́стья – die weibliche Form. Nicht mit гости́ница (Hotel) verwechseln."),
    ("pol", "пол", "der Boden", "m", "Пол деревя́нный.", "Der Boden ist aus Holz.", "деревя́нный – „hölzern“."),
    ("potolok", "потоло́к", "die Decke", "m", "Потоло́к бе́лый.", "Die Decke ist weiß.", "потоло́к, потолка́."),
    ("stena", "стена́", "die Wand", "f", "За стено́й шу́мно.", "Hinter der Wand ist es laut.", "за стено́й – Instrumental, denn за bei „wo?“."),
    ("okno", "окно́", "das Fenster", "n", "Из окна́ ви́ден Кремль.", "Aus dem Fenster sieht man den Kreml.", "из окна́ – из + Genitiv. ви́ден: „ist zu sehen“."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "На подоко́ннике ничего́ нет.", "Auf der Fensterbank ist nichts.", "ничего́ нет – doppelte Verneinung."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус ко́ричневый.", "Die Fußleiste ist braun.", "ко́ричневый – braun."),
    ("dver", "дверь", "die Tür", "f", "Кто́-то стучи́т в дверь.", "Jemand klopft an die Tür.", "в дверь – Akkusativ, denn wohin klopft man?"),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Закро́йте што́ры.", "Ziehen Sie die Vorhänge zu.", "што́ры – Akkusativ Mehrzahl, wie Nominativ."),
    ("kreml", "Кремль", "der Kreml", "m", "Из но́мера ви́ден Кремль.", "Vom Zimmer aus sieht man den Kreml.", "из но́мера – из + Genitiv."),
    ("kovyor", "ковёр", "der Teppich", "m", "Ковёр лежи́т у крова́ти.", "Der Teppich liegt am Bett.", "ковёр → ковра́ (das ё fällt weg)."),
    ("kartina", "карти́на", "das Bild", "f", "Над крова́тью виси́т карти́на.", "Über dem Bett hängt ein Bild.", "над крова́тью – Instrumental, denn над (über) bei „wo?“."),
    ("svetilnik", "свети́льник", "die Deckenlampe", "m", "Выключи́те свети́льник.", "Machen Sie die Deckenlampe aus.", "свети́льник – Akkusativ wie Nominativ."),
    ("stol", "стол", "der Schreibtisch", "m", "За столо́м мо́жно рабо́тать.", "Am Tisch kann man arbeiten.", "за столо́м – Instrumental."),
    ("stul", "стул", "der Stuhl", "m", "Стул стои́т пе́ред столо́м.", "Der Stuhl steht vor dem Tisch.", "пе́ред столо́м – Instrumental, denn пе́ред (vor) bei „wo?“."),
    ("kreslo", "кре́сло", "der Sessel", "n", "В кре́сле удо́бно.", "Im Sessel ist es bequem.", "удо́бно – unpersönlich: „es ist bequem“."),
    ("stolik", "сто́лик", "das Tischchen", "m", "Фру́кты лежа́т на сто́лике.", "Die Früchte liegen auf dem Tischchen.", "на сто́лике – Präpositiv."),
    ("frukty", "фру́кты", "das Obst", "pl", "Э́то фру́кты от гости́ницы.", "Das ist Obst vom Hotel.", "от гости́ницы – от + Genitiv: „vom Hotel“."),
    ("chaynik", "ча́йник", "der Wasserkocher", "m", "Вскипяти́те ча́йник.", "Setzen Sie den Wasserkocher auf.", "ча́йник – Akkusativ wie Nominativ."),
    ("chashka", "ча́шка", "die Tasse", "f", "Две ча́шки стоя́т на столе́.", "Zwei Tassen stehen auf dem Tisch.", "две ча́шки – nach две der Genitiv Einzahl."),
    ("stakan", "стака́н", "das Glas", "m", "Стака́н воды́, пожа́луйста.", "Ein Glas Wasser, bitte.", "стака́н воды́ – Genitiv: ein Glas „von“ Wasser."),
    ("menyu", "меню́ услу́г", "das Serviceblatt", "n", "Меню́ услу́г лежи́т на столе́.", "Das Serviceblatt liegt auf dem Tisch.", "меню́ ist sächlich und wird nicht gebeugt. услу́г – Genitiv: „der Dienste“."),
    ("tsennik", "це́нник", "die Preisliste", "m", "Це́нник стои́т на ми́ни-ба́ре.", "Die Preisliste steht auf der Minibar.", "на ми́ни-ба́ре – Präpositiv."),
    ("butylka", "буты́лка", "die Flasche", "f", "Буты́лка воды́ сто́ит сто пятьдеся́т рубле́й.", "Eine Flasche Wasser kostet 150 Rubel.", "буты́лка воды́ – Genitiv. сто пятьдеся́т рубле́й."),
    ("plan", "план эвакуа́ции", "der Fluchtplan", "m", "План эвакуа́ции виси́т на стене́.", "Der Fluchtplan hängt an der Wand.", "эвакуа́ции – Genitiv: Plan „der Evakuierung“."),
    ("chemodan", "чемода́н", "der Koffer", "m", "Чемода́н лежи́т на подста́вке.", "Der Koffer liegt auf der Ablage.", "на подста́вке – Präpositiv."),
    ("taburet", "подста́вка для чемода́на", "die Kofferablage", "f", "Поста́вьте чемода́н на подста́вку.", "Stellen Sie den Koffer auf die Ablage.", "на подста́вку – Akkusativ, denn wohin stellen?"),
    ("polka", "по́лка", "das Regalbrett", "f", "Сейф стои́т на по́лке.", "Der Safe steht auf dem Brett.", "на по́лке – Präpositiv."),
    ("korzina", "корзи́на для белья́", "der Wäschekorb", "f", "Бельё — в корзи́ну!", "Die Wäsche in den Korb!", "в корзи́ну – Akkusativ, denn wohin?"),
    ("pled", "плед", "die Wolldecke", "m", "Плед лежи́т на крова́ти.", "Die Wolldecke liegt auf dem Bett.", "на крова́ти – Präpositiv der weiblichen -ь-Wörter: -и."),
    ("gladilnaya_doska", "глади́льная доска́", "das Bügelbrett", "f", "Глади́льная доска́ у окна́.", "Das Bügelbrett ist am Fenster.", "у окна́ – Genitiv nach у."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Schalter ist an der Tür.", "у две́ри – Genitiv."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка у стола́ не рабо́тает.", "Die Steckdose am Tisch geht nicht.", "у стола́ – Genitiv: стол → стола́."),
    ("batareya", "батаре́я", "die Heizung", "f", "Батаре́я о́чень горя́чая.", "Die Heizung ist sehr heiß.", "горя́чая passt zu weiblich."),
    ("karniz", "карни́з", "die Gardinenstange", "m", "Карни́з лату́нный.", "Die Stange ist aus Messing.", "лату́нный – aus Messing, von лату́нь."),
    ("rastenie", "расте́ние", "die Pflanze", "n", "Расте́ние стои́т в углу́.", "Die Pflanze steht in der Ecke.", "в углу́ – Lokativ auf -у."),
    ("rakovina", "ра́ковина", "das Waschbecken", "f", "Ра́ковина бе́лая.", "Das Waschbecken ist weiß.", "бе́лая passt zu weiblich."),
    ("kran", "кран", "der Wasserhahn", "m", "Из кра́на ка́пает вода́.", "Aus dem Hahn tropft Wasser.", "из кра́на – из + Genitiv."),
    ("zerkalo", "зе́ркало", "der Spiegel", "n", "Посмотри́те в зе́ркало.", "Schauen Sie in den Spiegel.", "в зе́ркало – Akkusativ, denn wohin schaut man?"),
    ("mylo", "мы́ло", "die Seife", "n", "В ва́нной нет мы́ла.", "Im Bad gibt es keine Seife.", "нет мы́ла – Genitiv nach нет."),
    ("shampun", "шампу́нь", "das Shampoo", "m", "Шампу́нь стои́т на ра́ковине.", "Das Shampoo steht auf dem Becken.", "шампу́нь ist männlich (-ь)."),
    ("fen", "фен", "der Föhn", "m", "Фен виси́т на стене́.", "Der Föhn hängt an der Wand.", "на стене́ – Präpositiv."),
    ("unitaz", "унита́з", "die Toilette", "m", "Унита́з стои́т у стены́.", "Die Toilette steht an der Wand.", "у стены́ – Genitiv."),
    ("bumaga", "туале́тная бума́га", "das Toilettenpapier", "f", "Туале́тная бума́га зако́нчилась.", "Das Toilettenpapier ist zu Ende.", "зако́нчилась – Vergangenheit, weiblich."),
    ("plitka", "пли́тка", "die Fliesen", "f", "Пли́тка в ва́нной холо́дная.", "Die Fliesen im Bad sind kalt.", "пли́тка ist im Russischen ein Sammelwort, Einzahl."),
    ("kovrik", "ко́врик", "die Badematte", "m", "Ко́врик лежи́т на полу́.", "Die Matte liegt auf dem Boden.", "на полу́ – Lokativ auf -у."),
    ("nomer", "номеро́к на двери́", "das Türschild", "m", "На двери́ номеро́к три́ста пять.", "An der Tür steht die Nummer 305.", "на двери́ – Präpositiv: -и, hier betont."),
]

RAUM = dict(
    helligkeit=1.5, start=dict(x=1.2, z=-1.0, dreh=-0.55, neig=-0.14), boden="pol",
    orte=[dict(ru="Весь но́мер", de="ganzes Zimmer"), dict(ru="Крова́ть", de="Bett", x=3.3, z=-3.3, dreh=pi / 2, neig=-0.25),
          dict(ru="Стол", de="Schreibtisch und Minibar", x=5.3, z=-4.3, dreh=-pi / 2, neig=-0.15),
          dict(ru="Шкаф", de="Schrank und Koffer", x=3.4, z=-2.5, dreh=pi, neig=-0.15), dict(ru="Ва́нная", de="Bad", x=5.95, z=-1.25, dreh=-2.0, neig=-0.3),
          dict(ru="Окно́", de="Fenster mit Kreml", x=3.7, z=-4.3, dreh=0, neig=-0.02)],
    spiegel=[4.0, 1.5, -3.2],
    figuren=dict(
        anna=dict(name="А́нна", stimme="weiblich", frau=True, haar="#c9a35a", oben="#2f6a62", hose="#4f6f8f", x=0.45, z=-1.4, ry=1.2),
        ofitsiant=dict(name="Серге́й", stimme="maennlich", haar="#3a2a20", oben="#1c1e22", hose="#1c1e22", x=1.05, z=-0.85, ry=pi, weg=True),
        master=dict(name="Бори́с Ива́нович", stimme="maennlich", haar="#6a5a4a", oben="#3a4a6a", hose="#2c3038", x=6.4, z=-3.0, ry=pi, weg=True),
        gornichnaya=dict(name="Зи́на", stimme="weiblich", frau=True, haar="#4a3424", oben="#6a1f30", hose="#23262d", x=1.6, z=-1.2, ry=pi, weg=True)),
)

AT_A = dict(x=0.45, z=-1.4, ry=1.2, weg=False)
AT_T = dict(x=4.6, z=-4.5, ry=-pi / 2, weg=False)
AT_TUER = dict(x=1.05, z=-0.85, ry=pi, weg=False)

GESCHICHTEN = [
    dict(id="mangel", ru="Здесь что-то не так", de="Hier stimmt etwas nicht", zeichen="🔧", thema="Beschwerden: не рабо́тает, нет + Genitiv",
         szenen=[
             dict(ru="А́нна захо́дит в но́мер три́ста пять.", de="Anna betritt Zimmer 305.", blick="dver", figuren=dict(anna=dict(AT_A), ofitsiant=dict(weg=True), master=dict(weg=True), gornichnaya=dict(weg=True))),
             dict(ru="Но́мер краси́вый, из окна́ ви́ден Кремль.", de="Das Zimmer ist schön, aus dem Fenster sieht man den Kreml.", ort=5),
             dict(ru="Но в ко́мнате о́чень жа́рко.", de="Aber im Zimmer ist es sehr heiß.", blick="konditsioner"),
             dict(ru="Кондиционе́р не включа́ется.", de="Die Klimaanlage geht nicht an.", blick="konditsioner"),
             dict(ru="В ду́ше нет горя́чей воды́.", de="In der Dusche gibt es kein heißes Wasser.", ort=4),
             dict(ru="А́нна берёт телефо́н и набира́ет ноль.", de="Anna nimmt das Telefon und wählt die Null.", blick="telefon"),
             dict(ru="Алло́! У меня́ не рабо́тает кондиционе́р.", de="Hallo! Meine Klimaanlage funktioniert nicht.", wer="anna"),
             dict(ru="И нет горя́чей воды́.", de="Und es gibt kein heißes Wasser.", wer="anna"),
             dict(ru="Че́рез де́сять мину́т прихо́дит ма́стер.", de="Zehn Minuten später kommt der Handwerker.", blick="konditsioner", figuren=dict(master=dict(x=6.4, z=-4.2, ry=0, weg=False))),
             dict(ru="Ма́стер нажима́ет кно́пку на пу́льте.", de="Der Handwerker drückt einen Knopf auf der Fernbedienung.", blick="pult"),
             dict(ru="Ну вот: он был вы́ключен с пу́льта.", de="Na also: Sie war über die Fernbedienung aus.", wer="master", blick="konditsioner"),
             dict(ru="А вода́? Вода́ у нас горя́чая спра́ва.", de="Und das Wasser? Bei uns ist rechts warm.", wer="master", blick="kran"),
         ],
         fragen=[
             ("Что не рабо́тает в но́мере?", "Was funktioniert im Zimmer nicht?", ("Кондиционе́р.", "Die Klimaanlage."),
              [("Телеви́зор.", "Der Fernseher.", "Vom Fernseher ist nicht die Rede."), ("Лифт.", "Der Aufzug.", "Lies den vierten Satz.")]),
             ("Чего́ нет в ду́ше?", "Was fehlt in der Dusche?", ("Горя́чей воды́.", "Heißes Wasser."),
              [("Мы́ла.", "Seife.", "Es geht ums Wasser."), ("Полоте́нца.", "Ein Handtuch.", "Lies den fünften Satz.")]),
             ("Почему́ кондиционе́р не рабо́тал?", "Warum ging die Klimaanlage nicht?", ("Он был вы́ключен с пу́льта.", "Sie war über die Fernbedienung aus."),
              [("Он был слома́н.", "Sie war kaputt.", "Der Handwerker findet keinen Defekt."), ("В но́мере нет све́та.", "Im Zimmer gibt es keinen Strom.", "Davon ist nicht die Rede.")]),
         ], ordnen=[1, 4, 6, 9, 11]),
    dict(id="room", ru="Обслу́живание в номера́х", de="Der Zimmerservice", zeichen="🥞", thema="Bestellen: принеси́те + Akkusativ, Trinkgeld, aufs Zimmer",
         szenen=[
             dict(ru="Ве́чером А́нна о́чень голо́дная.", de="Am Abend ist Anna sehr hungrig.", licht="abend", blick="krovat", figuren=dict(anna=dict(x=3.0, z=-3.0, ry=pi / 2, weg=False), master=dict(weg=True), ofitsiant=dict(weg=True))),
             dict(ru="Она́ чита́ет меню́ услу́г.", de="Sie liest das Serviceblatt.", blick="menyu", figuren=dict(anna=dict(AT_T))),
             dict(ru="До́брый ве́чер! Э́то но́мер три́ста пять.", de="Guten Abend! Hier ist Zimmer 305.", wer="anna", blick="telefon", figuren=dict(anna=dict(x=1.7, z=-4.0, ry=-pi / 2, weg=False))),
             dict(ru="Принеси́те, пожа́луйста, блины́ и чай.", de="Bringen Sie bitte Pfannkuchen und Tee.", wer="anna"),
             dict(ru="С мёдом и́ли с варе́ньем?", de="Mit Honig oder mit Marmelade?", wer="ofitsiant"),
             dict(ru="С мёдом, пожа́луйста, и ещё буты́лку воды́.", de="Mit Honig, bitte, und noch eine Flasche Wasser.", wer="anna"),
             dict(ru="Че́рез два́дцать мину́т стуча́т в дверь.", de="Zwanzig Minuten später klopft es an die Tür.", ort=dict(x=2.6, z=-2.6, dreh=2.5, neig=-0.1), figuren=dict(anna=dict(x=1.7, z=-2.2, ry=0, weg=False), ofitsiant=dict(AT_TUER))),
             dict(ru="Обслу́живание в номера́х! Мо́жно войти́?", de="Zimmerservice! Darf ich eintreten?", wer="ofitsiant"),
             dict(ru="Поста́вьте, пожа́луйста, на стол.", de="Stellen Sie es bitte auf den Tisch.", wer="anna", blick="stol"),
             dict(ru="Официа́нт ста́вит подно́с на стол.", de="Der Kellner stellt das Tablett auf den Tisch.", blick="stol", figuren=dict(ofitsiant=dict(x=6.3, z=-4.9, ry=-pi / 2, weg=False))),
             dict(ru="Запиши́те на мой но́мер, пожа́луйста.", de="Schreiben Sie es bitte aufs Zimmer.", wer="anna", figuren=dict(anna=dict(x=5.3, z=-4.3, ry=-pi / 2, weg=False))),
             dict(ru="Вот вам на чай. Спаси́бо!", de="Hier ist Trinkgeld für Sie. Danke!", wer="anna"),
         ],
         fragen=[
             ("Что зака́зывает А́нна?", "Was bestellt Anna?", ("Блины́ и чай.", "Pfannkuchen und Tee."),
              [("Суп и хлеб.", "Suppe und Brot.", "Lies den vierten Satz."), ("Ка́шу и ко́фе.", "Brei und Kaffee.", "Kaffee wird nicht bestellt.")]),
             ("С чем блины́?", "Womit gibt es die Pfannkuchen?", ("С мёдом.", "Mit Honig."),
              [("С варе́ньем.", "Mit Marmelade.", "Der Kellner fragt danach, aber Anna wählt Honig."), ("Со смета́ной.", "Mit saurer Sahne.", "Die kommt nicht vor.")]),
             ("Куда́ официа́нт ста́вит подно́с?", "Wohin stellt der Kellner das Tablett?", ("На стол.", "Auf den Tisch."),
              [("На крова́ть.", "Aufs Bett.", "Anna bittet um den Tisch."), ("На пол.", "Auf den Boden.", "Lies den neunten Satz.")]),
         ], ordnen=[2, 4, 7, 9, 12]),
    dict(id="extra", ru="Разбуди́те меня́!", de="Wecken Sie mich!", zeichen="⏰", thema="Extrawünsche: Weckruf, Handtücher, Bügeleisen",
         szenen=[
             dict(ru="За́втра А́нна встаёт о́чень ра́но.", de="Morgen steht Anna sehr früh auf.", blick="krovat", licht="abend", figuren=dict(anna=dict(x=3.0, z=-3.0, ry=pi / 2, weg=False), ofitsiant=dict(weg=True))),
             dict(ru="Она́ звони́т администра́тору.", de="Sie ruft an der Rezeption an.", blick="telefon", figuren=dict(anna=dict(x=1.7, z=-4.0, ry=-pi / 2, weg=False))),
             dict(ru="Разбуди́те меня́, пожа́луйста, в семь утра́.", de="Wecken Sie mich bitte um sieben Uhr morgens.", wer="anna"),
             dict(ru="И принеси́те ещё одну́ поду́шку.", de="Und bringen Sie noch ein Kissen.", wer="anna", blick="podushka"),
             dict(ru="Го́рничная несёт поду́шку и чи́стые полоте́нца.", de="Das Zimmermädchen bringt das Kissen und saubere Handtücher.", blick="polotentse", figuren=dict(gornichnaya=dict(x=1.1, z=-1.0, ry=pi, weg=False))),
             dict(ru="Вам ну́жен утю́г?", de="Brauchen Sie ein Bügeleisen?", wer="gornichnaya", blick="utyug"),
             dict(ru="Да, и глади́льная доска́.", de="Ja, und ein Bügelbrett.", wer="anna", blick="gladilnaya_doska"),
             dict(ru="Они́ уже́ стоя́т у окна́.", de="Die stehen schon am Fenster.", wer="gornichnaya", blick="gladilnaya_doska"),
             dict(ru="А́нна гла́дит пла́тье и ждёт звонка́.", de="Anna bügelt ihr Kleid und wartet auf den Anruf.", blick="utyug", figuren=dict(anna=dict(x=1.4, z=-4.9, ry=0, weg=False))),
             dict(ru="У́тром звони́т телефо́н: «Семь часо́в!»", de="Am Morgen klingelt das Telefon: „Sieben Uhr!“", blick="telefon", licht="morgen", figuren=dict(anna=dict(weg=True))),
             dict(ru="Спаси́бо! Я уже́ давно́ не сплю.", de="Danke! Ich bin schon lange wach.", wer="anna", figuren=dict(anna=dict(x=1.7, z=-4.0, ry=-pi / 2, weg=False))),
         ],
         fragen=[
             ("Во ско́лько А́нну ну́жно разбуди́ть?", "Um wie viel Uhr soll Anna geweckt werden?", ("В семь утра́.", "Um sieben morgens."),
              [("В де́вять утра́.", "Um neun.", "Lies den dritten Satz."), ("В семь ве́чера.", "Um sieben abends.", "утра́ heißt morgens.")]),
             ("Что го́рничная несёт?", "Was bringt das Zimmermädchen?", ("Поду́шку и полоте́нца.", "Kissen und Handtücher."),
              [("Одея́ло и чай.", "Decke und Tee.", "Lies den fünften Satz."), ("Чемода́н и ключ.", "Koffer und Schlüssel.", "Das passt zum Gepäckträger, nicht zu ihr.")]),
             ("Что де́лает А́нна с утюго́м?", "Was macht Anna mit dem Bügeleisen?", ("Она́ гла́дит пла́тье.", "Sie bügelt ihr Kleid."),
              [("Она́ ста́вит его́ в сейф.", "Sie stellt es in den Safe.", "Lies den neunten Satz."), ("Она́ гото́вит за́втрак.", "Sie macht Frühstück.", "Frühstück gibt es unten im Saal.")]),
         ], ordnen=[2, 3, 5, 7, 10]),
]

AUFTRAG = dict(stufe="Im Zimmer", titel="В но́мере", text="Du kommst ins Zimmer. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Ля́гте на крова́ть.", de="Legen Sie sich aufs Bett.", ziel="krovat", hinweis="Das große Bett links.", danach=("Ах, как мя́гко!", "Ach, wie weich!"), falsch=dict(pled="Das ist die Wolldecke auf dem Bett.", kreslo="Das ist der Sessel.")),
    dict(ru="Положи́те па́спорт в сейф.", de="Legen Sie den Pass in den Safe.", ziel="seyf", hinweis="Im offenen Schrank unten.", danach=("Сейф закры́т.", "Der Safe ist zu."), falsch=dict(shkaf="Das ist der Schrank. Der Safe ist der kleine Kasten darin.", minibar="Das ist die Minibar.")),
    dict(ru="Вы́ключите кондиционе́р.", de="Schalten Sie die Klimaanlage aus.", ziel="konditsioner", hinweis="Der weiße Kasten oben an der Wand.", danach=("Ста́ло ти́ше.", "Es ist leiser geworden."), falsch=dict(batareya="Das ist die Heizung.", televizor="Das ist der Fernseher.")),
    dict(ru="Возьми́те пульт от телеви́зора.", de="Nehmen Sie die Fernbedienung.", ziel="pult", hinweis="Das schmale Gerät auf dem Schreibtisch.", danach=("Пе́рвый кана́л!", "Erster Kanal!"), falsch=dict(telefon="Das ist das Telefon.")),
    dict(ru="Пове́сьте табли́чку на ру́чку две́ри.", de="Hängen Sie das Schild an den Türgriff.", ziel="tablichka", hinweis="Ein rotes Schild an der Tür.", danach=("Тепе́рь никто́ не войдёт.", "Jetzt kommt niemand herein."), falsch=dict(nomer="Das ist die Zimmernummer an der Tür.")),
    dict(ru="Возьми́те буты́лку воды́ из ми́ни-ба́ра.", de="Nehmen Sie eine Flasche Wasser aus der Minibar.", ziel="butylka", hinweis="Flaschen stehen unten in der Minibar.", danach=("Э́то сто пятьдеся́т рубле́й.", "Das macht 150 Rubel."), falsch=dict(stakan="Das ist das Glas.", tsennik="Das ist die Preisliste.")),
    dict(ru="Наде́ньте хала́т.", de="Ziehen Sie den Bademantel an.", ziel="halat", hinweis="Er hängt an der Wand neben dem Bad.", danach=("Как на куро́рте!", "Wie im Kurort!"), falsch=dict(polotentse="Das ist ein Handtuch.", tapochki="Das sind die Hausschuhe.")),
    dict(ru="Наде́ньте та́почки.", de="Ziehen Sie die Hausschuhe an.", ziel="tapochki", hinweis="Sie stehen vor dem Bett.", danach=("Нога́м тепло́.", "Die Füße haben es warm."), falsch=dict(kovrik="Das ist die Badematte.")),
    dict(ru="Прими́те душ.", de="Duschen Sie.", ziel="dush", hinweis="Hinten im Bad, mit Vorhang.", danach=("Вода́ горя́чая!", "Das Wasser ist heiß!"), falsch=dict(rakovina="Das ist das Waschbecken.")),
    dict(ru="Посмотри́те в зе́ркало.", de="Schauen Sie in den Spiegel.", ziel="zerkalo", hinweis="Über dem Waschbecken.", danach=("Всё хорошо́.", "Alles gut."), falsch=dict(okno="Das ist das Fenster.", kartina="Das ist das Bild über dem Bett.")),
    dict(ru="Посмотри́те на Кремль.", de="Schauen Sie auf den Kreml.", ziel="kreml", hinweis="Draußen vor dem Fenster.", danach=("Краси́во!", "Schön!"), falsch=dict(okno="Das ist der Fensterrahmen. Der Kreml ist draußen.", kartina="Das ist das Bild an der Wand.")),
    dict(ru="Закро́йте што́ры.", de="Ziehen Sie die Vorhänge zu.", ziel="shtory", hinweis="Die roten Stoffe neben dem Fenster.", danach=("Ти́хо и темно́.", "Still und dunkel."), falsch=dict(karniz="Das ist die Stange.")),
    dict(ru="Поста́вьте чемода́н на подста́вку.", de="Stellen Sie den Koffer auf die Ablage.", ziel="taburet", hinweis="Das Gestell mit den roten Gurten.", danach=("Удо́бно!", "Praktisch!"), falsch=dict(chemodan="Das ist der Koffer. Gesucht ist das Gestell darunter.", stul="Das ist der Stuhl.")),
    dict(ru="Возьми́те утю́г.", de="Nehmen Sie das Bügeleisen.", ziel="utyug", hinweis="Auf dem Bügelbrett beim Fenster.", danach=("Осторо́жно, горячо́!", "Vorsicht, heiß!"), falsch=dict(gladilnaya_doska="Das ist das Brett. Gesucht ist das Eisen.")),
])

REGEL_PRINESI = ("<p><b>Bitten</b> mit Imperativ (vollendet): <b>принеси́те</b>, <b>разбуди́те</b>, <b>поста́вьте</b>. Was man bringen soll, steht im <b>Akkusativ</b>: принеси́те <b>поду́шку</b>.</p>"
                 "<p>Sehr höflich: <b>Не могли́ бы вы</b> принести́ …? oder <b>Мо́жно</b> мне …?</p>")
REGEL_NET = ("<p><b>Нет</b> verlangt den <b>Genitiv</b>: нет <b>горя́чей</b> <b>воды́</b>, нет <b>мы́ла</b>, нет <b>полоте́нца</b>.</p>"
             "<p>Mit <b>есть</b> (es gibt) steht der Nominativ: есть горя́чая вода́.</p>")
REGEL_DATIV = ("<p><b>Wem?</b> Dativ: мне, тебе́, ему́, ей, нам, вам, им; го́стю, А́нне. <b>Was?</b> Akkusativ: поду́шку, чай.</p>"
               "<p>Мне <b>ну́жен</b> утю́г, мне <b>нужна́</b> поду́шка, мне нужны́ полоте́нца: <b>ну́жен</b> passt zur Sache, nicht zur Person.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="net", titel="Was fehlt?", zeichen="🔧", art="luecke", runde=8, regel=REGEL_NET, aufgaben=[
        _l("В но́мере нет …!", "Im Zimmer gibt es kein heißes Wasser!", "горя́чей воды́", "нет + Genitiv.", ("горя́чая вода́", "heißes Wasser", "Nach нет steht der Genitiv."), ("горя́чую во́ду", "heißes Wasser (Akk.)", "Nach нет steht der Genitiv, nicht der Akkusativ."), blick="dush"),
        _l("Здесь нет ….", "Hier gibt es keine Seife.", "мы́ла", "мы́ло → мы́ла (Genitiv).", ("мы́ло", "die Seife", "Nach нет steht der Genitiv."), ("мы́лом", "mit Seife", "Das ist der Instrumental."), blick="mylo"),
        _l("У меня́ нет ….", "Ich habe keinen Föhn.", "фе́на", "Nach нет steht der Genitiv: фен → фе́на.", ("фен", "der Föhn", "Nach нет steht der Genitiv."), ("фе́ном", "mit dem Föhn", "Das ist der Instrumental."), blick="fen"),
        _l("В ва́нной нет ….", "Im Bad ist kein Toilettenpapier.", "туале́тной бума́ги", "Adjektiv und Nomen im Genitiv: -ой, -и.", ("туале́тная бума́га", "Toilettenpapier", "Nach нет steht der Genitiv."), ("туале́тную бума́гу", "das Papier (Akk.)", "Genitiv, nicht Akkusativ."), blick="bumaga"),
        _l("В ми́ни-ба́ре … вода́.", "In der Minibar ist Wasser.", "есть", "есть + Nominativ: es gibt.", ("нет", "kein", "Nach нет stünde der Genitiv воды́."), ("был", "war", "Das passt nicht zu weiblich вода́."), blick="minibar"),
        _l("Телеви́зор не ….", "Der Fernseher funktioniert nicht.", "рабо́тает", "Er funktioniert nicht: телеви́зор → он, also -ет.", ("рабо́таю", "ich arbeite", "1. Person passt nicht."), ("рабо́тают", "sie funktionieren", "Телеви́зор ist Einzahl."), blick="televizor"),
        _l("Здесь о́чень …, откро́йте окно́.", "Hier ist es sehr heiß, öffnen Sie das Fenster.", "жа́рко", "жа́рко: unpersönlich.", ("жа́ркий", "heiß (Adjektiv)", "Ohne Nomen steht das Adverb."), ("жа́ра", "die Hitze", "Nach о́чень steht hier das Adverb."), blick="konditsioner"),
        _l("Мне … одея́ло.", "Ich brauche eine Decke.", "ну́жно", "одея́ло ist sächlich: ну́жно.", ("ну́жен", "nötig (männlich)", "одея́ло ist sächlich."), ("нужна́", "nötig (weiblich)", "Passt zu weiblichen Wörtern."), blick="odeyalo"),
        _l("Мне … утю́г.", "Ich brauche ein Bügeleisen.", "ну́жен", "утю́г ist männlich: ну́жен.", ("ну́жно", "nötig (sächlich)", "утю́г ist männlich."), ("нужны́", "nötig (Mehrzahl)", "Nur ein Eisen."), blick="utyug"),
    ]),
    dict(id="komu", titel="Wem was bringen?", zeichen="🛎️", art="luecke", runde=8, regel=REGEL_DATIV, aufgaben=[
        _l("Принеси́те … чай.", "Bringen Sie mir Tee.", "мне", "wem? Dativ: мне.", ("меня́", "mich", "меня́ ist Akkusativ/Genitiv. Wem? мне."), ("я", "ich", "я ist der Nominativ."), blick="chashka"),
        _l("Отнеси́те поду́шку ….", "Bringen Sie das Kissen dem Gast.", "го́стю", "Dativ männlich -ю (гость → го́стю).", ("гость", "der Gast", "Wem? Dativ."), ("го́стя", "den Gast", "Das ist Akkusativ/Genitiv."), blick="podushka"),
        _l("Официа́нт несёт блины́ ….", "Der Kellner bringt Anna Pfannkuchen.", "А́нне", "А́нна → А́нне (Dativ).", ("А́нна", "Anna", "Wem? Dativ."), ("А́нну", "Anna (Akk.)", "Wem, nicht wen."), blick="chaynik"),
        _l("… ну́жен фен.", "Er braucht einen Föhn.", "Ему́", "ну́жен mit Dativ: ему́.", ("Его́", "ihn", "Mit ну́жен steht der Dativ."), ("Он", "er", "Mit ну́жен steht der Dativ."), blick="fen"),
        _l("… нужны́ полоте́нца?", "Brauchen Sie Handtücher?", "Вам", "Вам ist der Dativ von вы.", ("Вы", "Sie", "Mit ну́жен braucht man den Dativ."), ("Вас", "Sie (Akk.)", "Dativ: вам."), blick="polotentse"),
        _l("Принеси́те нам ….", "Bringen Sie uns zwei Flaschen Wasser.", "две буты́лки воды́", "nach две: Genitiv Einzahl.", ("два буты́лки воды́", "zwei Flaschen (falsches Geschlecht)", "буты́лка ist weiblich: две."), ("две буты́лок воды́", "zwei Flaschen (falsche Form)", "буты́лок steht erst ab 5."), blick="butylka"),
        _l("Дава́йте я покажу́ … но́мер.", "Ich zeige Ihnen das Zimmer.", "вам", "Dativ (wem zeigen?): показа́ть кому́? вам.", ("вас", "Sie (Akk.)", "Wem zeigt man? Dativ."), ("вы", "Sie", "Nominativ passt nicht."), blick="nomer"),
        _l("Позвони́те администра́тору: он помо́жет ….", "Rufen Sie an: Er hilft uns.", "нам", "помо́чь кому́? Dativ.", ("нас", "uns (Akk.)", "помо́чь verlangt den Dativ."), ("мы", "wir", "Nominativ passt nicht."), blick="telefon"),
    ]),
    dict(id="vezh", titel="Höflich bitten", zeichen="🙏", art="bauen", runde=7, regel=REGEL_PRINESI, aufgaben=[
        dict(ru="Принеси́те, пожа́луйста, чи́стое полоте́нце.", de="Bringen Sie bitte ein sauberes Handtuch.", dazu=["чи́стая"], erkl="полоте́нце ist sächlich: чи́стое."),
        dict(ru="Не могли́ бы вы разбуди́ть меня́ в семь?", de="Könnten Sie mich um sieben wecken?", dazu=["мне"], erkl="Sehr höflich: не могли́ бы вы …?"),
        dict(ru="Мо́жно ещё одну́ поду́шку?", de="Noch ein Kissen, bitte?", dazu=["оди́н"], erkl="одну́ поду́шку – Akkusativ weiblich."),
        dict(ru="Поста́вьте подно́с на стол, пожа́луйста.", de="Stellen Sie das Tablett bitte auf den Tisch.", dazu=["на столе́"], erkl="на стол – wohin?"),
        dict(ru="Запиши́те, пожа́луйста, на мой но́мер.", de="Schreiben Sie es bitte aufs Zimmer.", dazu=["моём"], erkl="на + Akkusativ: мой но́мер."),
        dict(ru="Вы́зовите ма́стера, кран ка́пает.", de="Holen Sie den Handwerker, der Hahn tropft.", dazu=["ма́стер"], erkl="ма́стера – Akkusativ belebt = Genitiv."),
        dict(ru="Скажи́те, где мо́жно погла́дить пла́тье?", de="Sagen Sie, wo kann man das Kleid bügeln?", dazu=["куда́"], erkl="где – wo?"),
    ]),
    dict(id="paare", titel="Wörter im Zimmer", zeichen="🛏️", art="paare", runde=3, regel="<p>Die Wörter rund ums Zimmer. Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Schlafen", paare=[["крова́ть", "das Bett"], ["поду́шка", "das Kissen"], ["одея́ло", "die Decke"], ["ту́мбочка", "der Nachttisch"], ["та́почки", "die Hausschuhe"]]),
        dict(titel="Bad", paare=[["душ", "die Dusche"], ["кран", "der Hahn"], ["мы́ло", "die Seife"], ["хала́т", "der Bademantel"], ["полоте́нце", "das Handtuch"]]),
        dict(titel="Technik", paare=[["телеви́зор", "der Fernseher"], ["пульт", "die Fernbedienung"], ["кондиционе́р", "die Klimaanlage"], ["сейф", "der Safe"], ["утю́г", "das Bügeleisen"]]),
        dict(titel="Bitten", paare=[["принести́", "bringen"], ["разбуди́ть", "wecken"], ["пове́сить", "aufhängen"], ["вы́ключить", "ausschalten"], ["позвони́ть", "anrufen"]]),
    ]),
]
