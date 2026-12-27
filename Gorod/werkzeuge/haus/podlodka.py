"""U-Boot-Museum (подво́дная ло́дка): „Geheime Mission“ – Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen.
Raum: werkzeuge/haus_blender/podlodka.py · Fundstellen: werkzeuge/murmansk/plan.md und die quellen der Geschichten · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py podlodka"""
from math import pi

ZIMMER = dict(titel=("Подво́дная ло́дка", "U-Boot"), praep="на", hin=("Я иду́ на подво́дную ло́дку.", "Ich gehe auf das U-Boot."),
              laden="Die Luke wird geöffnet …", farbe="#2f5b73", nebenan=["prichal"],
              klang=dict(titel="Motor", spuren=[                                      # der Motor springt an, dann läuft er leise weiter
                  dict(datei="klang/anlassen.ogg", laut=0.22, erstmals=1.5, pause=[90000, 90001]),
                  dict(datei="klang/motor.ogg", laut=0.1, erstmals=22)]),
              hinweis="Ein altes U-Boot, heute ein Museum. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("periskop", "периско́п", "das Periskop", "m", "Команди́р смо́трит в периско́п.", "Der Kommandant schaut durch das Periskop.", "в периско́п – Akkusativ, denn wohin schaut man? Männlich und unbelebt: unverändert."),
    ("lyuk", "люк", "die Luke", "m", "Закро́йте люк!", "Schließt die Luke!", "люк – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("trap", "трап", "die Schiffsleiter", "m", "Матро́с поднима́ется по тра́пу.", "Der Matrose steigt die Leiter hinauf.", "по тра́пу – Dativ, denn по (auf, entlang) verlangt ihn. Endung -у."),
    ("shturval", "штурва́л", "das Steuerrad", "m", "Матро́с стои́т у штурва́ла.", "Der Matrose steht am Steuerrad.", "у штурва́ла – Genitiv, denn у (an, bei) verlangt ihn. Endung -а."),
    ("kompas", "ко́мпас", "der Kompass", "m", "Ко́мпас пока́зывает на се́вер.", "Der Kompass zeigt nach Norden.", "на се́вер – Akkusativ, denn wohin zeigt er?"),
    ("karta", "морска́я ка́рта", "die Seekarte", "f", "На морско́й ка́рте Ба́ренцево мо́ре.", "Auf der Seekarte ist die Barentssee.", "на морско́й ка́рте – Präpositiv, denn wo? Endungen -ой und -е."),
    ("manometr", "мано́метр", "das Manometer", "m", "Прове́рь мано́метр!", "Prüf das Manometer!", "мано́метр – Akkusativ, denn was? Unbelebt: unverändert."),
    ("ventil", "ве́нтиль", "das Ventil", "m", "Откро́йте ве́нтиль!", "Öffnet das Ventil!", "ве́нтиль – männlich, obwohl er auf -ь endet. Akkusativ = Nominativ."),
    ("truby", "тру́бы", "die Rohre", "pl", "Тру́бы иду́т по всей ло́дке.", "Die Rohre laufen durch das ganze Boot.", "по всей ло́дке – Dativ, denn по verlangt ihn."),
    ("koika", "ко́йка", "die Koje", "f", "Матро́с спит на ко́йке.", "Der Matrose schläft in der Koje.", "на ко́йке – Präpositiv, denn wo? Endung -а → -е."),
    ("dizel", "ди́зель", "der Dieselmotor", "m", "Ди́зель о́чень гро́мко гуди́т.", "Der Diesel brummt sehr laut.", "ди́зель ist männlich, obwohl er auf -ь endet."),
    ("torpeda", "торпе́да", "der Torpedo", "f", "Э́то ста́рая торпе́да из музе́я.", "Das ist ein alter Torpedo aus dem Museum.", "из музе́я – Genitiv, denn из (aus) verlangt ihn."),
    ("torpedny_apparat", "торпе́дный аппара́т", "das Torpedorohr", "m", "Торпе́дный аппара́т давно́ не рабо́тает.", "Das Torpedorohr arbeitet schon lange nicht mehr.", "Männliches Adjektiv auf -ый, denn аппара́т ist männlich."),
    ("plita", "плита́", "der Herd", "f", "Кастрю́ля стои́т на плите́.", "Der Topf steht auf dem Herd.", "на плите́ – Präpositiv, denn wo? Die Betonung bleibt am Ende."),
    ("kastryulya", "кастрю́ля", "der Kochtopf", "f", "В кастрю́ле вари́тся борщ.", "Im Topf kocht der Borschtsch.", "в кастрю́ле – Präpositiv, denn wo? Endung -я → -е."),
    ("kot", "кот", "der Kater", "m", "Кот Ми́чман спит на ко́йке.", "Kater Mitschman schläft in der Koje.", "на ко́йке – Präpositiv, denn wo?"),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают по́лдень.", "Die Uhr zeigt Mittag.", "часы́ steht immer in der Mehrzahl, deshalb пока́зывают."),
    ("kolokol", "ко́локол", "die Schiffsglocke", "m", "Команди́р звони́т в ко́локол.", "Der Kommandant läutet die Glocke.", "звони́ть в + Akkusativ: в ко́локол."),
]

U = [
    ("pereborka", "перебо́рка", "das Schott (Trennwand)", "f", "В перебо́рке есть люк.", "Im Schott ist eine Luke.", "в перебо́рке – Präpositiv, denn wo?"),
    ("tablichka", "табли́чка", "das Schild", "f", "На табли́чке напи́сано «Ка́мбуз».", "Auf dem Schild steht „Kombüse“.", "на табли́чке – Präpositiv, denn wo?"),
    ("shpangout", "шпанго́ут", "der Spant (Rippe des Rumpfs)", "m", "Шпанго́уты де́ржат ко́рпус.", "Die Spanten halten den Rumpf.", "ко́рпус – Akkusativ, denn was? Unbelebt: unverändert."),
    ("rychag", "рыча́г", "der Hebel", "m", "Не тро́гайте рыча́г!", "Fasst den Hebel nicht an!", "рыча́г – Akkusativ, denn was? Unbelebt: unverändert."),
    ("instrumenty", "инструме́нты", "das Werkzeug", "pl", "Инструме́нты вися́т на стене́.", "Das Werkzeug hängt an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("ognetushitel", "огнетуши́тель", "der Feuerlöscher", "m", "Огнетуши́тель виси́т у две́ри.", "Der Feuerlöscher hängt an der Tür.", "у две́ри – Genitiv, denn у verlangt ihn: дверь → две́ри."),
    ("spasatelny_krug", "спаса́тельный круг", "der Rettungsring", "m", "Спаса́тельный круг кра́сный и бе́лый.", "Der Rettungsring ist rot-weiß.", "круг ist männlich: кра́сный и бе́лый."),
    ("vedro", "ведро́", "der Eimer", "n", "Ведро́ стои́т в углу́.", "Der Eimer steht in der Ecke.", "в углу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("dukhovka", "духо́вка", "der Backofen", "f", "Хлеб в духо́вке.", "Das Brot ist im Backofen.", "в духо́вке – Präpositiv, denn wo?"),
    ("chainik", "ча́йник", "der Wasserkessel", "m", "Ча́йник уже́ горя́чий.", "Der Kessel ist schon heiß.", "ча́йник ist männlich: горя́чий."),
    ("polka", "по́лка", "das Wandbrett", "f", "На по́лке лежа́т о́вощи.", "Auf dem Brett liegt Gemüse.", "на по́лке – Präpositiv, denn wo?"),
    ("sol", "соль", "das Salz", "f", "В борще́ нет со́ли.", "Im Borschtsch fehlt Salz.", "нет со́ли – Genitiv, denn нет verlangt ihn. соль ist weiblich."),
    ("svyokla", "свёкла", "die Rote Bete", "f", "Борщ без свёклы – не борщ.", "Borschtsch ohne Rote Bete ist kein Borschtsch.", "без свёклы – Genitiv, denn без (ohne) verlangt ihn."),
    ("kapusta", "капу́ста", "der Kohl", "f", "Кок ре́жет капу́сту.", "Der Koch schneidet Kohl.", "капу́сту – Akkusativ, denn was? Endung -а → -у."),
    ("morkov", "морко́вь", "die Möhren", "f", "Возьми́те морко́вь!", "Nehmt die Möhren!", "морко́вь – weiblich auf -ь: Akkusativ = Nominativ."),
    ("kartofel", "карто́фель", "die Kartoffeln", "m", "В я́щике карто́фель.", "In der Kiste sind Kartoffeln.", "карто́фель ist männlich und steht nur in der Einzahl."),
    ("tarelka", "таре́лка", "der Teller", "f", "Борщ в таре́лке.", "Der Borschtsch ist im Teller.", "в таре́лке – Präpositiv, denn wo?"),
    ("kruzhka", "кру́жка", "der Becher", "f", "Дай мне кру́жку ча́я.", "Gib mir einen Becher Tee.", "кру́жку – Akkusativ (was?); ча́я – Genitiv, denn ein Becher wovon?"),
    ("khleb", "хлеб", "das Brot", "m", "Мы еди́м борщ с хле́бом.", "Wir essen Borschtsch mit Brot.", "с хле́бом – Instrumental, denn с (mit) verlangt ihn."),
    ("lozhka", "ло́жка", "der Löffel", "f", "Я ем борщ ло́жкой.", "Ich esse den Borschtsch mit dem Löffel.", "ло́жкой – Instrumental, denn womit? Endung -а → -ой."),
    ("stol", "стол", "der Tisch", "m", "Матро́сы сидя́т за столо́м.", "Die Matrosen sitzen am Tisch.", "за столо́м – Instrumental, denn за bei „wo?“."),
    ("skameika", "скаме́йка", "die Bank", "f", "Кок сиди́т на скаме́йке.", "Der Koch sitzt auf der Bank.", "на скаме́йке – Präpositiv, denn wo?"),
    ("kalendar", "календа́рь", "der Kalender", "m", "На календаре́ дека́брь.", "Der Kalender zeigt Dezember.", "на календаре́ – Präpositiv, denn wo? Die Betonung wandert ans Ende."),
    ("plakat", "плака́т", "das Plakat", "m", "На плака́те напи́сано «Тишина́!».", "Auf dem Plakat steht „Ruhe!“.", "на плака́те – Präpositiv, denn wo?"),
    ("tsirkul", "ци́ркуль", "der Zirkel", "m", "Команди́р берёт ци́ркуль.", "Der Kommandant nimmt den Zirkel.", "ци́ркуль ist männlich, Akkusativ = Nominativ."),
    ("binokl", "бино́кль", "das Fernglas", "m", "Бино́кль лежи́т на столе́.", "Das Fernglas liegt auf dem Tisch.", "на столе́ – Präpositiv, denn wo?"),
    ("mikrofon", "перегово́рная труба́", "das Sprachrohr", "f", "Команди́р говори́т в перегово́рную трубу́.", "Der Kommandant spricht ins Sprachrohr.", "в перегово́рную трубу́ – Akkusativ, denn wohin spricht er? Endungen -ую und -у."),
    ("telefon", "телефо́н", "das Telefon", "m", "Телефо́н виси́т на стене́.", "Das Telefon hängt an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("lampochka", "авари́йная ла́мпа", "die Alarmlampe", "f", "Авари́йная ла́мпа гори́т кра́сным све́том.", "Die Alarmlampe leuchtet rot.", "кра́сным све́том – Instrumental, denn mit welchem Licht?"),
    ("odeyalo", "одея́ло", "die Decke", "n", "Одея́ло лежи́т на ко́йке.", "Die Decke liegt in der Koje.", "на ко́йке – Präpositiv, denn wo?"),
    ("podushka", "поду́шка", "das Kissen", "f", "Под поду́шкой лежи́т письмо́.", "Unter dem Kissen liegt ein Brief.", "под поду́шкой – Instrumental, denn под bei „wo?“."),
    ("foto", "фотогра́фия", "das Foto", "f", "На фотогра́фии ста́рая ло́дка.", "Auf dem Foto ist ein altes Boot.", "на фотогра́фии – Präpositiv, denn wo? Endung -ия → -ии."),
    ("kniga", "кни́га", "das Buch", "f", "Матро́с чита́ет кни́гу.", "Der Matrose liest ein Buch.", "кни́гу – Akkusativ, denn was? Endung -а → -у."),
    ("furazhka", "фура́жка", "die Schirmmütze", "f", "Команди́р надева́ет фура́жку.", "Der Kommandant setzt die Mütze auf.", "фура́жку – Akkusativ, denn was? Endung -а → -у."),
    ("kitel", "ки́тель", "die Uniformjacke", "m", "Ки́тель виси́т у ко́йки.", "Die Uniformjacke hängt an der Koje.", "у ко́йки – Genitiv, denn у verlangt ihn."),
    ("sunduk", "рунду́к", "die Seekiste", "m", "В рундуке́ мои́ ве́щи.", "In der Seekiste sind meine Sachen.", "в рундуке́ – Präpositiv, denn wo? Die Betonung wandert ans Ende."),
    ("botinki", "боти́нки", "die Schuhe", "pl", "Боти́нки стоя́т под ко́йкой.", "Die Schuhe stehen unter der Koje.", "под ко́йкой – Instrumental, denn под bei „wo?“."),
    ("stellazh", "стелла́ж", "das Gestell", "m", "Торпе́ды лежа́т на стеллаже́.", "Die Torpedos liegen im Gestell.", "на стеллаже́ – Präpositiv, denn wo?"),
    ("yashchik", "я́щик", "die Kiste", "m", "На я́щике лежи́т бума́га.", "Auf der Kiste liegt ein Blatt.", "на я́щике – Präpositiv, denn wo?"),
    ("retsept", "реце́пт", "das Rezept", "m", "Кок и́щет реце́пт борща́.", "Der Koch sucht das Borschtsch-Rezept.", "реце́пт борща́ – Genitiv, denn das Rezept wovon?"),
    ("fonarik", "фона́рик", "die Taschenlampe", "m", "Возьми́ фона́рик: здесь темно́.", "Nimm die Taschenlampe: Hier ist es dunkel.", "фона́рик – Akkusativ, unbelebt: unverändert."),
    ("yakor", "я́корь", "der Anker", "m", "Я́корь виси́т на перебо́рке.", "Der Anker hängt am Schott.", "я́корь ist männlich, obwohl er auf -ь endet."),
    ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа гори́т под потолко́м.", "Die Lampe brennt unter der Decke.", "под потолко́м – Instrumental, denn под bei „wo?“: потоло́к → потолко́м."),
    ("stena", "борт", "die Bordwand", "m", "Борт холо́дный и мо́крый.", "Die Bordwand ist kalt und feucht.", "борт ist männlich: холо́дный."),
    ("potolok", "подволо́к", "die Decke im Schiff", "m", "Подволо́к в ло́дке ни́зкий.", "Die Decke im Boot ist niedrig.", "Seemannswort: auf Schiffen heißt die Decke подволо́к."),
    ("pol", "па́луба", "der Boden (das Deck)", "f", "Па́луба из желе́за.", "Das Deck ist aus Eisen.", "из желе́за – Genitiv, denn из (aus) verlangt ihn."),
    ("dver", "дверь", "die Tür", "f", "Дверь ведёт на прича́л.", "Die Tür führt auf den Kai.", "на прича́л – Akkusativ, denn wohin?"),
]

RAUM = dict(
    helligkeit=1.5,     # Umgebungslicht für die Menschen im endgültig gebackenen Raum
    start=dict(x=1.8, z=-6.4, dreh=0.0, neig=-0.1),
    orte=[dict(ru="Центра́льный пост", de="Zentrale", x=1.8, z=-6.4, dreh=0.0, neig=-0.1),
          dict(ru="Маши́нное отделе́ние", de="Maschinenraum", x=1.8, z=-2.7, dreh=pi, neig=-0.2),
          dict(ru="Ка́мбуз", de="Kombüse", x=1.8, z=-3.35, dreh=0.0, neig=-0.3),
          dict(ru="Ку́брик", de="Mannschaftsraum", x=1.8, z=-9.9, dreh=0.0, neig=-0.2),
          dict(ru="Торпе́дный отсе́к", de="Torpedoraum", x=1.8, z=-12.1, dreh=0.0, neig=-0.2)],
    figuren=dict(
        komandir=dict(name="Команди́р Орло́в", stimme="maennlich", haar="#9a958d", oben="#2b3d5a", hose="#22304a", x=1.2, z=-9.0, ry=0.35, wort="komandir"),
        kok=dict(name="Дя́дя Ми́ша", stimme="maennlich", haar="#6a4a30", oben="#e8e4da", hose="#3a3f4a", x=2.35, z=-5.6, ry=-1.0, wort="kok"),
        matros=dict(name="Матро́с Ди́ма", stimme="maennlich", haar="#3a2a20", oben="#e8e8ee", hose="#2a3550", x=1.25, z=-12.95, ry=0.35, gross=0.96, wort="matros")),
    boden="pol",
    ansicht=dict(lozhka=dict(x=2.3, z=-4.5, auf=dict(x=3.0, y=0.77, z=-4.5)), tsirkul=dict(x=1.18, z=-6.75, auf=dict(x=0.45, y=0.93, z=-6.62))),      # Löffel: von der Tischkante aus
)

U += [
    ("komandir", "команди́р", "der Kommandant", "m", "Команди́р Орло́в ждёт вас.", "Kommandant Orlow erwartet Sie.", "вас – Akkusativ, denn wen erwartet er?"),
    ("kok", "кок", "der Schiffskoch", "m", "Кок ва́рит борщ.", "Der Schiffskoch kocht Borschtsch.", "борщ – Akkusativ, denn was? Unbelebt: unverändert."),
    ("matros", "матро́с", "der Matrose", "m", "Матро́с чи́стит торпе́дный аппара́т.", "Der Matrose putzt das Torpedorohr.", "Akkusativ, denn was? Unbelebt: unverändert."),
]


def _s(ru, de, **kw):
    return dict(ru=ru, de=de, **kw)


def _o(x, z, ax, ay, az):
    return dict(x=x, z=z, auf=dict(x=ax, y=ay, z=az))


ZENTRALE = _o(1.18, -6.75, 1.25, 1.25, -9.0)      # links am Periskop vorbei auf den Kommandanten
OKULAR = _o(1.8, -7.0, 1.8, 1.45, -7.85)      # dicht vor dem Okular
PERISKOP = _o(1.8, -6.5, 1.8, 1.45, -7.85)
KAMBUZ = _o(1.4, -3.5, 2.35, 1.2, -5.6)
TORPEDOS = _o(1.95, -12.0, 1.25, 1.2, -12.95)
KUBRIK = _o(1.8, -9.9, 0.4, 1.2, -10.7)

GESCHICHTEN = [
    dict(id="zadanie", ru="Секре́тное зада́ние", de="Der Geheimauftrag", zeichen="🕵️", thema="Befehlsform und „wo liegt es?“",
         szenen=[
             _s("Вы – секре́тный аге́нт.", "Sie sind ein Geheimagent.", ort=ZENTRALE),
             _s("Команди́р Орло́в ждёт вас в ло́дке.", "Kommandant Orlow erwartet Sie im Boot.", ort=ZENTRALE),
             _s("Това́рищ аге́нт, у нас беда́!", "Genosse Agent, wir haben ein Problem!", wer="komandir"),
             _s("Наш кок потеря́л реце́пт борща́.", "Unser Koch hat das Borschtsch-Rezept verloren.", wer="komandir"),
             _s("Дя́дя Ми́ша о́чень гру́стный.", "Onkel Mischa ist sehr traurig.", ort=KAMBUZ),
             _s("Без реце́пта я не могу́ гото́вить!", "Ohne Rezept kann ich nicht kochen!", wer="kok", ort=KAMBUZ),
             _s("Найди́те реце́пт, пожа́луйста!", "Finden Sie das Rezept, bitte!", wer="kok"),
             _s("Вы идёте в торпе́дный отсе́к.", "Sie gehen in den Torpedoraum.", ort=TORPEDOS),
             _s("Матро́с Ди́ма пока́зывает на я́щик.", "Matrose Dima zeigt auf die Kiste.", ort=TORPEDOS),
             _s("Смотри́те, там бума́га!", "Sehen Sie, da liegt ein Blatt!", wer="matros", ort=TORPEDOS),
             _s("На я́щике лежи́т реце́пт борща́.", "Auf der Kiste liegt das Borschtsch-Rezept.", blick="retsept"),
             _s("Внизу́ напи́сано: «И мно́го любви́».", "Unten steht: „Und viel Liebe.“", blick="retsept"),
         ],
         fragen=[
             ("Что потеря́л кок?", "Was hat der Koch verloren?", ("Он потеря́л реце́пт борща́.", "Er hat das Borschtsch-Rezept verloren."),
              [("Он потеря́л свою́ фура́жку.", "Er hat seine Mütze verloren.", "Die Mütze hängt am Schott und spielt keine Rolle. Denk an den vierten Satz."), ("Он потеря́л ключ от ло́дки.", "Er hat den Bootsschlüssel verloren.", "Von einem Schlüssel ist nicht die Rede.")]),
             ("Како́й сего́дня кок?", "Wie ist der Koch heute?", ("Он о́чень гру́стный.", "Er ist sehr traurig."),
              [("Он о́чень весёлый.", "Er ist sehr fröhlich.", "Ohne Rezept kann er nicht kochen. Fröhlich ist er nicht."), ("Он о́чень за́нят.", "Er ist sehr beschäftigt.", "Lies den fünften Satz.")]),
             ("Куда́ идёт аге́нт?", "Wohin geht der Agent?", ("Он идёт в торпе́дный отсе́к.", "Er geht in den Torpedoraum."),
              [("Он идёт на ка́мбуз.", "Er geht in die Kombüse.", "In der Kombüse sucht man nichts. Dort steht der Koch."), ("Он идёт на прича́л.", "Er geht auf den Kai.", "Die Suche bleibt im Boot.")]),
             ("Где лежи́т реце́пт?", "Wo liegt das Rezept?", ("Он лежи́т на я́щике.", "Es liegt auf der Kiste."),
              [("Он лежи́т под поду́шкой.", "Es liegt unter dem Kissen.", "Unter dem Kissen sucht niemand. Matrose Dima zeigt woandershin."), ("Он лежи́т на плите́.", "Es liegt auf dem Herd.", "Auf dem Herd steht der Topf.")]),
         ], ordnen=[3, 4, 7, 8, 11]),
    dict(id="komandy", ru="Уче́бная трево́га", de="Übungsalarm", zeichen="🚨", thema="Befehle an Bord: Imperativ, links und rechts",
         szenen=[
             _s("Вдруг гори́т кра́сная ла́мпа.", "Plötzlich leuchtet die rote Lampe.", blick="lampochka"),
             _s("Трево́га! Все по места́м!", "Alarm! Alle auf die Plätze!", wer="komandir", ort=ZENTRALE),
             _s("Ди́зель, стоп!", "Diesel, stopp!", wer="komandir", ort=ZENTRALE),
             _s("Матро́с, закро́й люк!", "Matrose, schließ die Luke!", wer="komandir", ort=ZENTRALE),
             _s("Откро́йте ве́нтиль!", "Öffnet das Ventil!", wer="komandir", ort=ZENTRALE),
             _s("Ле́во руля́, три́дцать гра́дусов!", "Ruder links, dreißig Grad!", wer="komandir", ort=ZENTRALE),
             _s("«Есть ле́во руля́!» – отвеча́ет матро́с.", "„Ruder links, verstanden!“, antwortet der Matrose.", blick="shturval"),
             _s("Ко́мпас пока́зывает на за́пад.", "Der Kompass zeigt nach Westen.", blick="kompas"),
             _s("Погруже́ние!", "Tauchen!", wer="komandir", ort=ZENTRALE),
             _s("Из ка́мбуза кричи́т кок.", "Aus der Kombüse ruft der Koch.", ort=KAMBUZ),
             _s("Това́рищ команди́р, борщ гото́в!", "Genosse Kommandant, der Borschtsch ist fertig!", wer="kok", ort=KAMBUZ),
             _s("Отбо́й трево́ги! Все на ка́мбуз!", "Entwarnung! Alle in die Kombüse!", wer="komandir"),
         ],
         fragen=[
             ("Что гори́т?", "Was leuchtet?", ("Гори́т кра́сная ла́мпа.", "Die rote Lampe leuchtet."),
              [("Гори́т плита́.", "Der Herd brennt.", "Am Herd brennt nichts Schlimmes. Denk an den ersten Satz."), ("Гори́т ма́сло.", "Das Öl brennt.", "Von Öl ist nicht die Rede.")]),
             ("Ско́лько гра́дусов?", "Wie viel Grad?", ("Три́дцать гра́дусов.", "Dreißig Grad."),
              [("Трина́дцать гра́дусов.", "Dreizehn Grad.", "трина́дцать klingt ähnlich wie три́дцать, ist aber kleiner."), ("Три гра́дуса.", "Drei Grad.", "Das wäre fast gar keine Drehung. Lies den Befehl noch einmal.")]),
             ("Куда́ пока́зывает ко́мпас?", "Wohin zeigt der Kompass?", ("Он пока́зывает на за́пад.", "Er zeigt nach Westen."),
              [("Он пока́зывает на се́вер.", "Er zeigt nach Norden.", "Nach der Drehung zeigt er woandershin. Lies den achten Satz."), ("Он пока́зывает на юг.", "Er zeigt nach Süden.", "Südwärts fährt hier niemand.")]),
             ("Почему́ отбо́й?", "Warum gibt es Entwarnung?", ("Потому́ что борщ гото́в.", "Weil der Borschtsch fertig ist."),
              [("Потому́ что все уста́ли.", "Weil alle müde sind.", "Müde ist niemand. Was ruft der Koch?"), ("Потому́ что слома́лся люк.", "Weil die Luke kaputt ist.", "Die Luke ist in Ordnung.")]),
         ], ordnen=[2, 4, 6, 9, 11]),
    dict(id="periskop", ru="Что ви́дно в периско́п?", de="Was sieht man im Periskop?", zeichen="🔭", thema="Sagen, was man sieht: я ви́жу … сле́ва, спра́ва, на се́вере",
         szenen=[
             _s("Команди́р смо́трит в периско́п.", "Der Kommandant schaut durch das Periskop.", ort=PERISKOP),
             _s("Я ви́жу мо́ре и не́бо.", "Ich sehe Meer und Himmel.", wer="komandir", ort=PERISKOP),
             _s("Спра́ва я ви́жу мая́к.", "Rechts sehe ich einen Leuchtturm.", wer="komandir"),
             _s("Сле́ва плывёт рыба́чья ло́дка.", "Links schwimmt ein Fischerboot.", wer="komandir"),
             _s("На се́вере лежи́т снег.", "Im Norden liegt Schnee.", wer="komandir"),
             _s("Тепе́рь смотри́те вы, аге́нт.", "Jetzt schauen Sie, Agent.", wer="komandir"),
             _s("Ого́! Там что́-то огро́мное!", "Oho! Da ist etwas Riesiges!", wer="matros", ort=PERISKOP),
             _s("Оно́ се́рое и пуши́стое.", "Es ist grau und flauschig.", wer="matros"),
             _s("Э́то кит? И́ли сне́жная гора́?", "Ist das ein Wal? Oder ein Schneeberg?", wer="matros"),
             _s("Команди́р смо́трит ещё раз.", "Der Kommandant schaut noch einmal.", ort=PERISKOP),
             _s("Э́то ча́йка сиди́т на периско́пе!", "Das ist eine Möwe, die auf dem Periskop sitzt!", wer="komandir", ort=PERISKOP),
         ],
         fragen=[
             ("Что ви́дно спра́ва?", "Was ist rechts zu sehen?", ("Спра́ва ви́ден мая́к.", "Rechts ist ein Leuchtturm zu sehen."),
              [("Спра́ва видна́ ло́дка.", "Rechts ist ein Boot zu sehen.", "Das Boot ist auf der anderen Seite. Lies den dritten Satz."), ("Спра́ва видна́ ча́йка.", "Rechts ist eine Möwe zu sehen.", "Die Möwe kommt erst am Ende.")]),
             ("Где лежи́т снег?", "Wo liegt Schnee?", ("Он лежи́т на се́вере.", "Er liegt im Norden."),
              [("Он лежи́т на ю́ге.", "Er liegt im Süden.", "Süden kommt nicht vor. на се́вере ist der Ort."), ("Он лежи́т на периско́пе.", "Er liegt auf dem Periskop.", "Auf dem Periskop sitzt am Ende jemand, kein Schnee.")]),
             ("Како́е э́то бы́ло «что́-то»?", "Wie war dieses „Etwas“?", ("Оно́ бы́ло се́рое и пуши́стое.", "Es war grau und flauschig."),
              [("Оно́ бы́ло кра́сное и гро́мкое.", "Es war rot und laut.", "Die Farbe steht im achten Satz."), ("Оно́ бы́ло чёрное и мо́крое.", "Es war schwarz und nass.", "Das ist eine gute Beschreibung für einen Wal, aber so steht es nicht da.")]),
             ("Кто сиди́т на периско́пе?", "Wer sitzt auf dem Periskop?", ("Там сиди́т ча́йка.", "Dort sitzt eine Möwe."),
              [("Там сиди́т кит.", "Dort sitzt ein Wal.", "Ein Wal kann nicht auf einem Periskop sitzen. Der Matrose irrt sich."), ("Там сиди́т кот.", "Dort sitzt ein Kater.", "Der Kater bleibt in der Koje.")]),
         ], ordnen=[1, 3, 6, 7, 11]),
    dict(id="noch", ru="Поля́рная ночь", de="Die Polarnacht", zeichen="🌌", thema="Jahreszeiten, „с … по …“, всю зи́му",
         hinweis="In Murmansk geht die Sonne ungefähr von Anfang Dezember bis Mitte Januar nicht auf. Je nach Berechnung schwanken die Daten um ein bis zwei Tage.",
         quellen=[["Полярная ночь в Мурманске", "https://travelto.ru/blog/kakoj-budet-dekabr-2026-murmansk/"]],
         szenen=[
             _s("За поля́рным кру́гом зимо́й темно́.", "Nördlich des Polarkreises ist es im Winter dunkel.", blick="chasy"),
             _s("В Му́рманске со́лнце не восхо́дит.", "In Murmansk geht die Sonne nicht auf.", ort=KUBRIK),
             _s("Э́то поля́рная ночь.", "Das ist die Polarnacht.", ort=ZENTRALE),
             _s("Она́ дли́тся бо́льше ме́сяца.", "Sie dauert länger als einen Monat.", blick="kalendar"),
             _s("Приме́рно со второ́го декабря́ по оди́ннадцатое января́.", "Etwa vom zweiten Dezember bis zum elften Januar.", blick="kalendar"),
             _s("Но днём всё равно́ быва́ет све́т.", "Aber mittags gibt es trotzdem Licht.", ort=ZENTRALE),
             _s("Не́бо стано́вится си́ним на не́сколько часо́в.", "Der Himmel wird für ein paar Stunden blau.", ort=ZENTRALE),
             _s("Иногда́ по не́бу идёт поля́рное сия́ние.", "Manchmal zieht Polarlicht über den Himmel.", ort=ZENTRALE),
             _s("В ло́дке всегда́ гори́т свет.", "Im Boot brennt immer Licht.", blick="lampa"),
             _s("Моряки́ смо́трят на часы́.", "Die Seeleute schauen auf die Uhr.", blick="chasy"),
             _s("Без часо́в нельзя́ поня́ть, день и́ли ночь.", "Ohne Uhr kann man nicht wissen, ob Tag oder Nacht ist.", blick="chasy"),
         ],
         fragen=[
             ("Что тако́е поля́рная ночь?", "Was ist die Polarnacht?", ("Со́лнце до́лго не восхо́дит.", "Die Sonne geht lange nicht auf."),
              [("Со́лнце не захо́дит всё ле́то.", "Die Sonne geht den ganzen Sommer nicht unter.", "Das ist das Gegenteil: der Polartag im Sommer."), ("Всю ночь идёт снег.", "Die ganze Nacht schneit es.", "Vom Schnee ist nicht die Rede.")]),
             ("Когда́ она́ быва́ет?", "Wann ist sie?", ("Приме́рно в декабре́ и в нача́ле января́.", "Ungefähr im Dezember und Anfang Januar."),
              [("Приме́рно в ию́не.", "Ungefähr im Juni.", "Im Juni ist es im Norden fast immer hell."), ("Приме́рно в сентябре́.", "Ungefähr im September.", "Der September liegt zwischen Polartag und Polarnacht.")]),
             ("Что мо́жно уви́деть на не́бе?", "Was kann man am Himmel sehen?", ("Иногда́ ви́дно поля́рное сия́ние.", "Manchmal sieht man Polarlicht."),
              [("Всегда́ видна́ ра́дуга.", "Man sieht immer einen Regenbogen.", "Ein Regenbogen braucht Sonne. Lies den achten Satz."), ("Всегда́ ви́дно со́лнце.", "Man sieht immer die Sonne.", "Gerade die Sonne fehlt.")]),
             ("Заче́м моряка́м часы́?", "Wozu brauchen die Seeleute die Uhr?", ("Что́бы поня́ть, день и́ли ночь.", "Um zu wissen, ob Tag oder Nacht ist."),
              [("Что́бы вари́ть борщ.", "Um Borschtsch zu kochen.", "Der Borschtsch braucht Zeit, aber danach fragt der Text nicht."), ("Что́бы измеря́ть хо́лод.", "Um die Kälte zu messen.", "Dafür braucht man ein Thermometer.")]),
         ], ordnen=[1, 3, 5, 6, 9]),
    dict(id="k21", ru="Ло́дка К-21", de="Das Boot K-21", zeichen="⚓", thema="Jahreszahlen und Vergangenheit",
         hinweis="Der Raum ist dem Museumsboot K-21 in Seweromorsk nur nachempfunden. Ob der Angriff auf die „Tirpitz“ 1942 Treffer brachte, ist umstritten; deutsche Unterlagen verzeichnen keinen.",
         quellen=[["Angriff der K-21 auf die Tirpitz", "https://en.wikipedia.org/wiki/Attack_on_the_battleship_Tirpitz_by_submarine_K-21"],
                  ["K-21 als Museum", "https://en.wikipedia.org/wiki/Soviet_submarine_K-21"],
                  ["Führung in Seweromorsk", "https://www.sputnik8.com/ru/murmansk/activities/37875-severomorsk-i-severnyy-flot"]],
         szenen=[
             _s("В Северомо́рске стои́т ло́дка К-21.", "In Seweromorsk liegt das Boot K-21.", ort=ZENTRALE),
             _s("Тепе́рь э́то музе́й.", "Heute ist es ein Museum.", ort=ZENTRALE),
             _s("Она́ служи́ла на Се́верном фло́те.", "Sie diente in der Nordflotte.", blick="karta"),
             _s("Э́то бы́ло во вре́мя войны́.", "Das war während des Krieges.", blick="foto"),
             _s("Команди́ром был Никола́й Лу́нин.", "Kommandant war Nikolai Lunin.", ort=ZENTRALE),
             _s("В ию́ле со́рок второ́го го́да ло́дка атакова́ла лине́йный кора́бль «Ти́рпиц».", "Im Juli 1942 griff das Boot das Schlachtschiff „Tirpitz“ an.", ort=OKULAR),
             _s("Попа́ла ли торпе́да, спо́рят до сих пор.", "Ob ein Torpedo traf, ist bis heute umstritten.", blick="torpeda"),
             _s("По неме́цким докуме́нтам, попада́ний не́ было.", "Nach deutschen Unterlagen gab es keine Treffer.", blick="karta"),
             _s("В войну́ ло́дка сде́лала двена́дцать похо́дов.", "Im Krieg unternahm das Boot zwölf Fahrten.", blick="shturval"),
             _s("Сего́дня сюда́ прихо́дят тури́сты.", "Heute kommen Touristen hierher.", blick="trap"),
             _s("Де́ти смо́трят в периско́п.", "Die Kinder schauen durch das Periskop.", ort=OKULAR),
         ],
         fragen=[
             ("Что тако́е К-21 сего́дня?", "Was ist K-21 heute?", ("Сего́дня э́то музе́й.", "Heute ist es ein Museum."),
              [("Сего́дня э́то вое́нный кора́бль.", "Heute ist es ein Kriegsschiff.", "Es fährt nicht mehr. Lies den zweiten Satz."), ("Сего́дня э́то рыба́чья ло́дка.", "Heute ist es ein Fischerboot.", "Fischen geht es nicht.")]),
             ("Кто был команди́ром?", "Wer war Kommandant?", ("Команди́ром был Никола́й Лу́нин.", "Kommandant war Nikolai Lunin."),
              [("Команди́ром был Орло́в.", "Kommandant war Orlow.", "Orlow ist der erfundene Museumsführer in unserem Spiel."), ("Команди́ром был кок Ми́ша.", "Kommandant war der Koch Mischa.", "Mischa kocht nur.")]),
             ("Что мы зна́ем об ата́ке на «Ти́рпиц»?", "Was wissen wir über den Angriff auf die „Tirpitz“?", ("Неме́цкие докуме́нты не говоря́т о попада́ниях.", "Die deutschen Unterlagen erwähnen keine Treffer."),
              [("«Ти́рпиц» сра́зу утону́л.", "Die „Tirpitz“ sank sofort.", "Das Schiff sank damals nicht. Lies die Sätze 7 und 8."), ("Ата́ки не́ было.", "Es gab keinen Angriff.", "Angegriffen wurde sehr wohl; umstritten ist nur die Wirkung.")]),
             ("Ско́лько боевы́х похо́дов сде́лала ло́дка?", "Wie viele Fahrten machte das Boot?", ("Двена́дцать.", "Zwölf."),
              [("Два́дцать.", "Zwanzig.", "двена́дцать ist zwölf, два́дцать zwanzig. Hör genau hin."), ("Две.", "Zwei.", "Lies den neunten Satz.")]),
         ], ordnen=[2, 3, 6, 7, 10]),
    dict(id="kursk", ru="В па́мять о моряка́х", de="Im Gedenken an die Seeleute", zeichen="🕯️", thema="Still erinnern: „в па́мять о …“",
         hinweis="Das U-Boot „Kursk“ sank am 12. August 2000 in der Barentssee; alle 118 Menschen an Bord starben. Über die Ursachen wurde lange gestritten.",
         quellen=[["Kursk submarine disaster", "https://en.wikipedia.org/wiki/Kursk_submarine_disaster"]],
         szenen=[
             _s("В ку́брике ти́хо.", "Im Mannschaftsraum ist es still.", ort=KUBRIK),
             _s("Команди́р стои́т у ко́локола.", "Der Kommandant steht an der Glocke.", ort=ZENTRALE),
             _s("Сего́дня двена́дцатое а́вгуста.", "Heute ist der zwölfte August.", blick="chasy"),
             _s("В двухты́сячном году́ поги́бла ло́дка «Курск».", "Im Jahr 2000 ging das Boot „Kursk“ unter.", blick="foto"),
             _s("Э́то случи́лось в Ба́ренцевом мо́ре.", "Es geschah in der Barentssee.", blick="karta"),
             _s("На борту́ бы́ло сто восемна́дцать челове́к.", "An Bord waren 118 Menschen.", ort=TORPEDOS),
             _s("Никто́ из них не верну́лся домо́й.", "Keiner von ihnen kam nach Hause zurück.", ort=KUBRIK),
             _s("Мы их по́мним.", "Wir erinnern uns an sie.", wer="komandir"),
             _s("Команди́р звони́т в ко́локол.", "Der Kommandant läutet die Glocke.", blick="kolokol"),
             _s("Все мо́лча стоя́т.", "Alle stehen schweigend da.", ort=ZENTRALE),
             _s("Пото́м матро́с ти́хо говори́т: «Мо́ре по́мнит».", "Dann sagt der Matrose leise: „Das Meer erinnert sich.“", ort=TORPEDOS),
         ],
         fragen=[
             ("Когда́ поги́бла ло́дка «Курск»?", "Wann ging die „Kursk“ unter?", ("В а́вгусте двухты́сячного го́да.", "Im August 2000."),
              [("В ию́ле со́рок второ́го го́да.", "Im Juli 1942.", "Das war der Angriff der K-21 im Krieg."), ("В декабре́ двухты́сячного го́да.", "Im Dezember 2000.", "Der Monat ist ein anderer. Lies den dritten Satz.")]),
             ("Где э́то случи́лось?", "Wo geschah es?", ("В Ба́ренцевом мо́ре.", "In der Barentssee."),
              [("В Чёрном мо́ре.", "Im Schwarzen Meer.", "Das Schwarze Meer liegt weit im Süden."), ("В Балти́йском мо́ре.", "In der Ostsee.", "Lies den fünften Satz.")]),
             ("Ско́лько люде́й бы́ло на борту́?", "Wie viele Menschen waren an Bord?", ("Сто восемна́дцать.", "Hundertachtzehn."),
              [("Сто во́семь.", "Hundertacht.", "восемна́дцать ist achtzehn, во́семь acht."), ("Восемна́дцать.", "Achtzehn.", "Es waren viel mehr.")]),
             ("Что де́лает команди́р?", "Was macht der Kommandant?", ("Он звони́т в ко́локол.", "Er läutet die Glocke."),
              [("Он включа́ет трево́гу.", "Er löst den Alarm aus.", "Alarm gibt es heute nicht. Es wird gedacht."), ("Он уплыва́ет на ло́дке.", "Er fährt mit dem Boot weg.", "Das Museumsboot fährt nicht.")]),
         ], ordnen=[3, 4, 6, 8, 9]),
]

AUFTRAG = dict(stufe="Aufgaben an Bord", titel="Помоги́ на борту́", text="Der Kommandant und der Koch brauchen Hilfe. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Найди́те реце́пт!", de="Finden Sie das Rezept!", ziel="retsept", hinweis="реце́пт – Akkusativ, denn was? Er liegt im Torpedoraum.", danach=("Ура́! Бу́дет борщ!", "Hurra! Es gibt Borschtsch!"), falsch=dict(kalendar="Das ist der Kalender. реце́пт ist ein Blatt zum Kochen.")),
    dict(ru="Посмотри́те в периско́п!", de="Schauen Sie durch das Periskop!", ziel="periskop", hinweis="в периско́п – Akkusativ, denn wohin?", danach=("Что вы ви́дите?", "Was sehen Sie?"), falsch=dict(binokl="Das ist das Fernglas. Gesucht ist das Periskop.")),
    dict(ru="Поверни́те штурва́л!", de="Drehen Sie das Steuerrad!", ziel="shturval", hinweis="Das große Holzrad an der Seite.", danach=("Ле́во руля́! Хорошо́.", "Ruder links! Gut."), falsch=dict(ventil="Das ist ein Ventil. Das Steuerrad ist viel größer und aus Holz.")),
    dict(ru="Откро́йте ве́нтиль!", de="Öffnen Sie das Ventil!", ziel="ventil", hinweis="Ein kleines rotes Rad.", danach=("Пш-ш! Во́здух идёт.", "Pschsch! Die Luft strömt."), falsch=dict(shturval="Das ist das Steuerrad. ве́нтиль ist klein und rot.")),
    dict(ru="Прове́рьте мано́метр!", de="Prüfen Sie das Manometer!", ziel="manometr", hinweis="Rund, mit Zeiger.", danach=("Давле́ние в но́рме.", "Der Druck ist in Ordnung."), falsch=dict(chasy="Das ist die Uhr. Das Manometer misst den Druck.")),
    dict(ru="Посмотри́те на ко́мпас.", de="Schauen Sie auf den Kompass.", ziel="kompas", hinweis="на ко́мпас – Akkusativ, denn wohin schauen?", danach=("Се́вер там!", "Norden ist dort!"), falsch=dict(chasy="Die Uhr zeigt die Zeit, der Kompass die Richtung.")),
    dict(ru="Позвони́те в ко́локол!", de="Läuten Sie die Glocke!", ziel="kolokol", hinweis="Aus Messing, mit Klöppel.", danach=("Дзинь-дзинь!", "Kling-kling!"), falsch=dict(telefon="Das ist das Telefon. ко́локол ist die Glocke.")),
    dict(ru="Закро́йте люк!", de="Schließen Sie die Luke!", ziel="lyuk", hinweis="Der runde Rahmen im Schott oder die Luke oben.", danach=("Есть! Закры́то.", "Verstanden! Zu."), falsch=dict(dver="Das ist die Tür nach draußen. люк ist die Luke.")),
    dict(ru="Дай мне свёклу!", de="Gib mir die Rote Bete!", ziel="svyokla", hinweis="свёклу – Akkusativ, denn was? Rote Knollen auf dem Brett.", danach=("Спаси́бо, борщ бу́дет кра́сный.", "Danke, der Borschtsch wird rot."), falsch=dict(morkov="Das sind Möhren. Gesucht ist die Rote Bete.")),
    dict(ru="Возьми́ капу́сту.", de="Nimm den Kohl.", ziel="kapusta", hinweis="Grüne runde Köpfe.", danach=("Отли́чно!", "Ausgezeichnet!"), falsch=dict(kartofel="Das sind Kartoffeln. капу́ста ist der Kohl.")),
    dict(ru="Где соль?", de="Wo ist das Salz?", ziel="sol", hinweis="Eine weiße Dose auf dem Brett.", danach=("Вот она́, бери́!", "Hier ist es, nimm!"), falsch=dict(tarelka="Das sind Teller. соль ist in der Dose.")),
    dict(ru="Возьми́ кастрю́лю.", de="Nimm den Kochtopf.", ziel="kastryulya", hinweis="Auf dem Herd.", danach=("Тепе́рь мо́жно вари́ть.", "Jetzt kann man kochen."), falsch=dict(chainik="Das ist der Wasserkessel. кастрю́ля ist der Topf.")),
    dict(ru="Наде́ньте фура́жку.", de="Setzen Sie die Mütze auf.", ziel="furazhka", hinweis="Hängt am Schott im Mannschaftsraum.", danach=("Вы настоя́щий моря́к!", "Sie sind ein echter Seemann!"), falsch=dict(kitel="Das ist die Uniformjacke. фура́жка ist die Mütze.")),
    dict(ru="Накорми́те кота́!", de="Füttern Sie den Kater!", ziel="kot", hinweis="кота́ – Akkusativ, denn wen? Belebt: wie im Genitiv.", danach=("Мя́у! Спаси́бо.", "Miau! Danke."), falsch=dict(koika="Das ist die Koje. Der Kater liegt darauf.")),
    dict(ru="Возьми́те фона́рик!", de="Nehmen Sie die Taschenlampe!", ziel="fonarik", hinweis="Eine rote Lampe zum Halten.", danach=("Тепе́рь светло́.", "Jetzt ist es hell."), falsch=dict(lampa="Das ist die Deckenlampe. фона́рик hält man in der Hand.")),
])

REGEL_BEFEHL = ("<p><b>Befehlsform:</b> Zu <b>einer Person</b> (du): <b>Откро́й! Закро́й! Посмотри́!</b><br>Höflich oder zu <b>mehreren</b> (вы): Endung <b>-те</b>: <b>Откро́йте! Посмотри́те!</b></p>"
                "<table><tr><th>ты</th><th>вы</th><th>Bedeutung</th></tr><tr><td><b>откро́й</b></td><td><b>откро́йте</b></td><td>öffne / öffnet</td></tr>"
                "<tr><td><b>закро́й</b></td><td><b>закро́йте</b></td><td>schließe / schließt</td></tr><tr><td><b>возьми́</b></td><td><b>возьми́те</b></td><td>nimm / nehmt</td></tr></table>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="befehle", titel="Befehle an Bord", zeichen="🚨", art="luecke", regel=REGEL_BEFEHL, runde=8, aufgaben=[
        _l("Матро́сы, … люк!", "Matrosen, schließt die Luke!", "закро́йте", "Zu mehreren: Endung -те.", ("закро́й", "schließe (du)", "Die Endung -те fehlt: Es sind mehrere."), ("закры́ть", "schließen (Grundform)", "Im Befehl steht nicht die Grundform."), blick="lyuk"),
        _l("Ди́ма, … ве́нтиль!", "Dima, öffne das Ventil!", "откро́й", "Zu einer Person (du): ohne -те.", ("откро́йте", "öffnet (ihr)", "Dima ist nur einer und wird geduzt."), ("открыва́ет", "er öffnet", "Das ist eine Aussage, kein Befehl."), blick="ventil"),
        _l("Аге́нт, … в периско́п!", "Agent, schauen Sie durch das Periskop!", "посмотри́те", "Höfliches Sie: Endung -те.", ("посмотри́", "schau (du)", "Mit „Sie“ braucht man -те."), ("смотрю́", "ich schaue", "Das ist „ich“, kein Befehl."), blick="periskop"),
        _l("Ди́зель …!", "Diesel stopp!", "стоп", "стоп ist ein kurzes Kommando und bleibt immer gleich.", ("сто́йте", "bleibt stehen", "Menschen bittet man so, eine Maschine nicht."), ("стои́т", "er steht", "Das ist eine Aussage."), blick="dizel"),
        _l("Ле́во …!", "Ruder links!", "руля́", "Fester Seemannsausdruck: ле́во руля́ (Genitiv).", ("руль", "das Ruder (Nominativ)", "Im Befehl steht der Genitiv руля́."), ("рулём", "mit dem Ruder", "Das wäre der Instrumental."), blick="shturval"),
        _l("Все по …!", "Alle auf die Plätze!", "места́м", "по + Dativ Mehrzahl: ме́сто → места́м.", ("места́", "die Plätze (Nominativ)", "по verlangt hier den Dativ."), ("ме́сте", "am Platz", "Das ist Präpositiv Einzahl.")),
        _l("Ми́ша, … борщ!", "Mischa, koch Borschtsch!", "свари́", "Zu einer Person: свари́.", ("свари́те", "kocht (ihr)", "Onkel Mischa ist einer, und man duzt ihn hier."), ("ва́рит", "er kocht", "Das ist eine Aussage."), blick="plita"),
        _l("Това́рищ аге́нт, … за мной!", "Genosse Agent, folgen Sie mir!", "иди́те", "Höflich: идти́ → иди́те.", ("иди́", "geh (du)", "Mit „Sie“ steht -те."), ("идёте", "Sie gehen", "Das ist eine Aussage, der Befehl endet auf -и́те.")),
        _l("… тишину́!", "Halten Sie Ruhe!", "Соблюда́йте", "Zu allen: соблюда́ть → соблюда́йте.", ("Соблюда́й", "halte (du)", "Das Schild meint alle, also -те."), ("Соблюда́ть", "halten (Grundform)", "Im Befehl steht nicht die Grundform."), blick="plakat"),
    ]),
    dict(id="videt", titel="Ich sehe …", zeichen="🔭", art="bauen", runde=7,
         regel="<p><b>Я ви́жу</b> + Akkusativ. Wo? <b>сле́ва</b> (links), <b>спра́ва</b> (rechts), <b>впереди́</b> (vorn), <b>на се́вере</b> (im Norden).</p>", aufgaben=[
        dict(ru="Я ви́жу большо́е мо́ре.", de="Ich sehe ein großes Meer.", dazu=["большо́й"], auch=["Большо́е мо́ре я ви́жу."], erkl="мо́ре – Akkusativ, sächlich: wie Nominativ."),
        dict(ru="Спра́ва стои́т мая́к.", de="Rechts steht ein Leuchtturm.", dazu=["мая́ка"], auch=["Мая́к стои́т спра́ва."], erkl="мая́к – Nominativ, denn wer steht?"),
        dict(ru="Сле́ва плывёт ло́дка.", de="Links schwimmt ein Boot.", dazu=["ло́дку"], auch=["Ло́дка плывёт сле́ва."], erkl="ло́дка – Nominativ, denn wer schwimmt?"),
        dict(ru="Впереди́ я ви́жу скалу́.", de="Vorn sehe ich einen Felsen.", dazu=["скала́"], auch=["Я ви́жу скалу́ впереди́."], erkl="скалу́ – Akkusativ, denn was? Endung -а → -у."),
        dict(ru="На се́вере лежи́т снег.", de="Im Norden liegt Schnee.", dazu=["се́вер"], auch=["Снег лежи́т на се́вере."], erkl="на се́вере – Präpositiv, denn wo?"),
        dict(ru="Ча́йка сиди́т на периско́пе.", de="Eine Möwe sitzt auf dem Periskop.", dazu=["периско́п"], auch=["На периско́пе сиди́т ча́йка."], erkl="на периско́пе – Präpositiv, denn wo?"),
        dict(ru="Я не ви́жу корабля́.", de="Ich sehe kein Schiff.", dazu=["кора́бль"], auch=["Корабля́ я не ви́жу."], erkl="корабля́ – Genitiv, denn nach der Verneinung."),
        dict(ru="Ко́мпас пока́зывает на юг.", de="Der Kompass zeigt nach Süden.", dazu=["ю́ге"], auch=["На юг пока́зывает ко́мпас."], erkl="на юг – Akkusativ, denn wohin?"),
    ]),
    dict(id="alfavit", titel="Buchstabieralphabet", zeichen="🔤", art="luecke", runde=7,
         regel="<p>Am Funk buchstabiert man mit Namen und Wörtern: <b>А</b> А́нна, <b>Б</b> Бори́с, <b>В</b> Васи́лий, <b>Г</b> Григо́рий, <b>Д</b> Дми́трий, <b>Е</b> Еле́на, <b>К</b> Константи́н, "
               "<b>М</b> Михаи́л, <b>Н</b> Никола́й, <b>О</b> О́льга, <b>П</b> Па́вел, <b>Р</b> Рома́н, <b>С</b> Семён, <b>Т</b> Татья́на, <b>Щ</b> Щу́ка. Im Alltag sind mehrere Varianten üblich.</p>", aufgaben=[
        _l("Бори́с – О́льга – Рома́н – Щу́ка: …", "Entschlüssle: Б-О-Р-Щ.", "борщ", "Die Anfangsbuchstaben zählen: Бори́с = Б, О́льга = О, Рома́н = Р, Щу́ка = Щ. Das ergibt борщ.", ("порт", "der Hafen", "Das wäre П-О-Р-Т. Hier beginnt alles mit Бори́с."), ("бо́чка", "das Fass", "Ein Щу́ка steht am Ende, also endet das Wort auf Щ.")),
        _l("Константи́н – О́льга – Татья́на: …", "Entschlüssle: К-О-Т.", "кот", "Die Anfangsbuchstaben: К, О, Т. Das ergibt кот.", ("код", "der Code", "Татья́на ist Т, nicht Д."), ("кок", "der Koch", "Der letzte Buchstabe ist Т (Татья́на).")),
        _l("Михаи́л – О́льга – Рома́н – Еле́на: …", "Entschlüssle: М-О-Р-Е.", "мо́ре", "Die Anfangsbuchstaben: М, О, Р, Е. Das ergibt мо́ре (das Meer).", ("мост", "die Brücke", "мост wäre М-О-С-Т; hier folgt nach О ein Р."), ("мир", "die Welt", "Nach М folgt О, nicht И.")),
        _l("Семён – Никола́й – Еле́на – Григо́рий: …", "Entschlüssle: С-Н-Е-Г.", "снег", "С, Н, Е, Г: снег (der Schnee).", ("сок", "der Saft", "Sehr kurz: hier sind es vier Buchstaben."), ("сне́жный", "schneeig", "Das Wort hat mehr als vier Buchstaben.")),
        _l("Михаи́л – О́льга – Рома́н – Семён: …", "Entschlüssle: М-О-Р-С.", "морс", "М, О, Р, С: морс (ein Beerensaft).", ("мо́ре", "das Meer", "Der letzte Buchstabe ist С (Семён)."), ("мо́рда", "die Schnauze", "Das Wort ist länger.")),
        _l("Татья́на – Рома́н – А́нна – Па́вел: …", "Entschlüssle: Т-Р-А-П.", "трап", "Т, Р, А, П: трап (die Schiffsleiter).", ("тара́н", "der Rammstoß", "Па́вел ist П, nicht Н."), ("танк", "der Panzer", "Die zweite Stelle ist Р.")),
        _l("Дми́трий – Еле́на – Никола́й – Мя́гкий знак: …", "Entschlüssle: Д-Е-Н-Ь.", "день", "Мя́гкий знак ist das Weichheitszeichen ь.", ("дом", "das Haus", "Die zweite Stelle ist Е."), ("де́ти", "die Kinder", "Am Ende steht ein Weichheitszeichen, kein И.")),
        _l("Григо́рий – Рома́н – О́льга – Михаи́л: …", "Entschlüssle: Г-Р-О-М.", "гром", "Г, Р, О, М: гром (der Donner).", ("грот", "die Grotte", "Михаи́л ist М, nicht Т."), ("гора́", "der Berg", "Das zweite Wort ist Рома́н.")),
    ]),
    dict(id="paare", titel="Befehle und Wörter", zeichen="⚓", art="paare", runde=3,
         regel="<p>Tippe links das russische und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="An Bord", paare=[["ка́мбуз", "die Kombüse"], ["ку́брик", "der Mannschaftsraum"], ["ко́йка", "die Koje"], ["трап", "die Leiter"], ["люк", "die Luke"], ["отсе́к", "die Abteilung"]]),
        dict(titel="Befehle", paare=[["Погруже́ние!", "Tauchen!"], ["Всплы́тие!", "Auftauchen!"], ["Трево́га!", "Alarm!"], ["Отбо́й!", "Entwarnung!"], ["Есть!", "Verstanden!"]]),
        dict(titel="Richtungen", paare=[["сле́ва", "links"], ["спра́ва", "rechts"], ["впереди́", "vorn"], ["сза́ди", "hinten"], ["на се́вере", "im Norden"]]),
        dict(titel="Kombüse", paare=[["борщ", "der Borschtsch"], ["свёкла", "die Rote Bete"], ["капу́ста", "der Kohl"], ["соль", "das Salz"], ["кок", "der Schiffskoch"]]),
    ]),
]
