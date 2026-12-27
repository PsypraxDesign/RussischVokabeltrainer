"""Frühstückssaal des Hotels: Zimmernummer nennen, Büfett, Herr Petrow im Bademantel.
Raum: werkzeuge/haus_blender/restoran_gost.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py restoran_gost · Personen und Preise erfunden"""
from math import pi

ZIMMER = dict(titel=("Зал за́втраков", "Frühstückssaal"), praep="в", hin=("Я иду́ на за́втрак.", "Ich gehe zum Frühstück."),
              laden="Die Blini werden gebacken …", farbe="#b06a1f", nebenan=["gostinitsa", "nomer"],
              hinweis="Schau dich im Frühstückssaal um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("bufet", "шве́дский стол", "das Büfett", "m", "Шве́дский стол нахо́дится у стены́.", "Das Büfett steht an der Wand.", "Wörtlich „schwedischer Tisch“: so heißt das Büfett auf Russisch."),
    ("kasha", "ка́ша", "der Brei", "f", "Я ем ка́шу с мёдом.", "Ich esse Brei mit Honig.", "ка́шу – Akkusativ, denn was? с мёдом – Instrumental."),
    ("bliny", "блины́", "die Blini (dünne Pfannkuchen)", "pl", "Блины́ ещё горя́чие.", "Die Blini sind noch heiß.", "Einzahl: блин. горя́чие – Mehrzahl."),
    ("syrniki", "сы́рники", "die Quarkpuffer", "pl", "Сы́рники со смета́ной о́чень вку́сные.", "Quarkpuffer mit saurer Sahne sind sehr lecker.", "со смета́ной – со statt с vor Konsonantenfolge."),
    ("smetana", "смета́на", "die saure Sahne", "f", "Возьми́те смета́ну!", "Nehmen Sie saure Sahne!", "смета́ну – Akkusativ, denn was? Endung -а → -у."),
    ("varenye", "варе́нье", "die Marmelade", "n", "Варе́нье из ви́шни.", "Kirschmarmelade.", "из ви́шни – из + Genitiv: aus Kirschen."),
    ("yaytso", "я́йца", "die Eier", "pl", "Два яйца́ вкруту́ю.", "Zwei hartgekochte Eier.", "яйцо́ (Einzahl), я́йца (Mehrzahl); два яйца́ – Genitiv Einzahl."),
    ("kolbasa", "колбаса́", "die Wurst", "f", "Ло́мтик колбасы́, пожа́луйста.", "Eine Scheibe Wurst, bitte.", "ло́мтик колбасы́ – Genitiv: eine Scheibe „von“ Wurst."),
    ("syr", "сыр", "der Käse", "m", "Бутербро́д с сы́ром.", "Ein Brot mit Käse.", "с сы́ром – Instrumental, denn womit?"),
    ("khleb", "хлеб", "das Brot", "m", "Мо́жно хлеб?", "Kann ich Brot haben?", "хлеб – Akkusativ wie Nominativ."),
    ("sok", "сок", "der Saft", "m", "Апельси́новый сок, пожа́луйста.", "Orangensaft, bitte.", "апельси́новый – vom Wort апельси́н."),
    ("kofemashina", "кофемаши́на", "der Kaffeeautomat", "f", "Кофемаши́на стои́т спра́ва.", "Der Kaffeeautomat steht rechts.", "спра́ва – rechts (wo?)."),
    ("tarelka", "таре́лка", "der Teller", "f", "Возьми́те чи́стую таре́лку.", "Nehmen Sie einen sauberen Teller.", "чи́стую таре́лку – Adjektiv und Nomen im Akkusativ weiblich."),
    ("vilka", "ви́лка", "die Gabel", "f", "У меня́ нет ви́лки.", "Ich habe keine Gabel.", "нет ви́лки – Genitiv nach нет."),
    ("lozhka", "ло́жка", "der Löffel", "f", "Ка́шу едя́т ло́жкой.", "Brei isst man mit dem Löffel.", "ло́жкой – Instrumental, denn womit?"),
    ("ofitsiant", "официа́нт", "der Kellner", "m", "Официа́нт несёт ко́фе.", "Der Kellner bringt Kaffee.", "ко́фе ist männlich und wird nicht gebeugt."),
    ("povar", "по́вар", "der Koch", "m", "По́вар печёт блины́.", "Der Koch backt Blini.", "печь – backen: я пеку́, он печёт."),
]

U = [
    ("stolik", "ту́мба для напи́тков", "der Getränketisch", "f", "Кофемаши́на стои́т на ту́мбе.", "Der Kaffeeautomat steht auf dem Schränkchen.", "для напи́тков – für die Getränke: для + Genitiv."),
    ("pol", "пол", "der Boden", "m", "Пол блести́т.", "Der Boden glänzt.", "блести́т – von блесте́ть."),
    ("potolok", "потоло́к", "die Decke", "m", "Потоло́к высо́кий.", "Die Decke ist hoch.", "высо́кий – hoch."),
    ("stena", "стена́", "die Wand", "f", "Карти́на виси́т на стене́.", "Das Bild hängt an der Wand.", "на стене́ – Präpositiv."),
    ("okno", "окно́", "das Fenster", "n", "За окно́м идёт снег.", "Draußen schneit es.", "за окно́м – Instrumental bei „wo?“."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "На подоко́ннике пу́сто.", "Auf der Fensterbank ist nichts.", "пу́сто – leer."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус из де́рева.", "Die Leiste ist aus Holz.", "из де́рева – из + Genitiv."),
    ("dver", "дверь", "die Tür", "f", "Вход че́рез э́ту дверь.", "Der Eingang ist durch diese Tür.", "че́рез + Akkusativ."),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Што́ры си́ние.", "Die Vorhänge sind blau.", "си́ние – Mehrzahl von си́ний."),
    ("stol", "стол", "der Tisch", "m", "На столе́ лежи́т ска́терть.", "Auf dem Tisch liegt eine Tischdecke.", "на столе́ – Präpositiv."),
    ("stul", "стул", "der Stuhl", "m", "Э́тот стул за́нят?", "Ist dieser Stuhl besetzt?", "за́нят – Kurzform von за́нятый."),
    ("skatert", "ска́терть", "die Tischdecke", "f", "Ска́терть бе́лая.", "Die Tischdecke ist weiß.", "ска́терть ist weiblich (-ь)."),
    ("salfetka", "салфе́тка", "die Serviette", "f", "Положи́те салфе́тку на коле́ни.", "Legen Sie die Serviette auf den Schoß.", "на коле́ни – Akkusativ, denn wohin?"),
    ("nozh", "нож", "das Messer", "m", "Ре́жьте хлеб ножо́м.", "Schneiden Sie das Brot mit dem Messer.", "ножо́м – Instrumental; Betonung am Ende."),
    ("moloko", "молоко́", "die Milch", "n", "Ко́фе с молоко́м.", "Kaffee mit Milch.", "с молоко́м – Instrumental."),
    ("frukty", "фру́кты", "das Obst", "pl", "Фру́кты лежа́т в ва́зе.", "Das Obst liegt in der Schale.", "в ва́зе – Präpositiv."),
    ("med", "мёд", "der Honig", "m", "Блины́ с мёдом.", "Blini mit Honig.", "мёд → мёдом: ё bleibt."),
    ("sakharnitsa", "са́харница", "die Zuckerdose", "f", "Переда́йте, пожа́луйста, са́харницу.", "Reichen Sie mir bitte die Zuckerdose.", "са́харницу – Akkusativ, denn was?"),
    ("samovar", "самова́р", "der Samowar", "m", "Самова́р уже́ горя́чий.", "Der Samowar ist schon heiß.", "горя́чий passt zu männlich."),
    ("tablichka", "табли́чка", "das Schildchen", "f", "Табли́чки пока́зывают, что где.", "Die Schildchen zeigen, was wo ist.", "что где – was wo."),
    ("stakan", "стака́н", "das Glas", "m", "Нале́йте сок в стака́н.", "Gießen Sie Saft ins Glas.", "в стака́н – wohin?"),
    ("chashka", "ча́шка", "die Tasse", "f", "Ча́шка ко́фе.", "Eine Tasse Kaffee.", "ча́шка ко́фе – Genitiv, ко́фе ändert sich nicht."),
    ("solonka", "соло́нка и пе́речница", "die Salz- und Pfefferstreuer", "f", "Соль — в соло́нке.", "Das Salz ist im Streuer.", "в соло́нке – Präpositiv."),
    ("vaza", "ва́за", "die Vase", "f", "Цветы́ стоя́т в ва́зе.", "Die Blumen stehen in der Vase.", "в ва́зе – Präpositiv."),
    ("tsvety", "цветы́", "die Blumen", "pl", "Цветы́ на ка́ждом столе́.", "Blumen auf jedem Tisch.", "на ка́ждом столе́ – Präpositiv."),
    ("palma", "па́льма", "die Palme", "f", "Па́льма стои́т в углу́.", "Die Palme steht in der Ecke.", "в углу́ – Lokativ."),
    ("rastenie", "расте́ние", "die Pflanze", "n", "Расте́ние у две́ри.", "Die Pflanze an der Tür.", "у две́ри – Genitiv."),
    ("lyustra", "лю́стра", "die Hängelampe", "f", "Над столо́м виси́т лю́стра.", "Über dem Tisch hängt eine Lampe.", "над столо́м – Instrumental."),
    ("svetilnik", "свети́льник", "die Deckenlampe", "m", "Свети́льник над буфе́том.", "Die Lampe über dem Büfett.", "над буфе́том – Instrumental."),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают во́семь.", "Die Uhr zeigt acht.", "часы́ gibt es nur in der Mehrzahl."),
    ("kartina", "карти́на", "das Bild", "f", "На карти́не самова́р.", "Auf dem Bild ist ein Samowar.", "на карти́не – Präpositiv."),
    ("vyveska", "вы́веска «За́втрак»", "das Frühstücksschild", "f", "За́втрак с семи́ до полови́ны оди́ннадцатого.", "Frühstück von sieben bis halb elf.", "с … до + Genitiv: семи́, полови́ны."),
    ("menyu", "меню́ на доске́", "die Tafel mit dem Menü", "n", "Сего́дня в меню́ сы́рники.", "Heute gibt es Quarkpuffer.", "меню́ ist sächlich und wird nicht gebeugt."),
    ("stoyka", "сто́йка у вхо́да", "der Empfangstisch", "f", "У вхо́да стои́т сто́йка.", "Am Eingang steht ein Empfangstisch.", "у вхо́да – Genitiv."),
    ("spisok", "спи́сок номеро́в", "die Zimmerliste", "m", "Ваш но́мер есть в спи́ске.", "Ihre Zimmernummer steht auf der Liste.", "в спи́ске – спи́сок verliert das о: спи́ске. номеро́в – Genitiv Mehrzahl."),
    ("zvonok", "звоно́к", "die Klingel", "m", "Позвони́те в звоно́к.", "Klingeln Sie.", "в звоно́к – Akkusativ."),
    ("nadpis", "на́дпись над две́рью", "das Schild über der Tür", "f", "Над две́рью на́дпись: «Назови́те но́мер ко́мнаты».", "Über der Tür steht: „Nennen Sie die Zimmernummer“.", "над две́рью – Instrumental."),
    ("urna", "у́рна", "der Abfalleimer", "f", "Бро́сьте салфе́тку в у́рну.", "Werfen Sie die Serviette in den Eimer.", "в у́рну – wohin?"),
    ("ognetushitel", "огнетуши́тель", "der Feuerlöscher", "m", "Огнетуши́тель у стены́.", "Der Feuerlöscher an der Wand.", "у стены́ – Genitiv."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Где выключа́тель?", "Wo ist der Schalter?", "Fragen mit где stehen mit Nominativ."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка у окна́.", "Die Steckdose ist am Fenster.", "у окна́ – Genitiv."),
    ("batareya", "батаре́я", "die Heizung", "f", "Батаре́я тёплая.", "Die Heizung ist warm.", "тёплая – warm."),
    ("karniz", "карни́з", "die Gardinenstange", "m", "Карни́з блести́т.", "Die Stange glänzt.", "блести́т – von блесте́ть."),
    ("anna", "го́стья", "der Gast (eine Frau)", "f", "Го́стья пьёт ко́фе.", "Die Gästin trinkt Kaffee.", "пить: я пью, она́ пьёт."),
]

RAUM = dict(
    helligkeit=1.3, start=dict(x=4.7, z=-0.9, dreh=0, neig=-0.1), boden="pol",
    orte=[dict(ru="Весь зал", de="ganzer Saal"), dict(ru="Шве́дский стол", de="Büfett links", x=3.0, z=-5.0, dreh=0, neig=-0.3),
          dict(ru="Напи́тки", de="Getränke am Büfett", x=6.8, z=-5.0, dreh=0, neig=-0.3), dict(ru="Кофемаши́на", de="Kaffeeautomat", x=8.3, z=-5.0, dreh=-pi / 2, neig=-0.2),
          dict(ru="Сто́лики", de="Tische", x=4.0, z=-2.2, dreh=0.2, neig=-0.3), dict(ru="Вход", de="Eingang", x=5.3, z=-2.3, dreh=pi - 0.45, neig=-0.15)],
    spiegel=[5.0, 1.5, -4.0],
    figuren=dict(
        ofitsiant=dict(name="И́горь", stimme="maennlich", haar="#3a2a20", oben="#1c1e22", hose="#1c1e22", x=6.6, z=-2.4, ry=-pi / 2),
        povar=dict(name="Да́рья", stimme="weiblich", frau=True, haar="#5a3a24", oben="#f4f2ec", hose="#33363c", x=2.9, z=-7.6, ry=0),
        anna=dict(name="А́нна", stimme="weiblich", frau=True, haar="#c9a35a", oben="#2f6a62", hose="#4f6f8f", x=1.75, z=-4.3, ry=pi / 2, sitzt=True, beine=True),
        petrov=dict(name="Господи́н Петро́в", stimme="maennlich", haar="#4a3424", oben="#f6f5f0", hose="#d5a488", latz="#f6f5f0", kragen="#cfcabd", x=4.7, z=-1.2, ry=pi, weg=True)),
)

AT_A = dict(x=1.75, z=-4.3, ry=pi / 2, sitzt=True, beine=True, weg=False)
AT_AB = dict(x=2.3, z=-5.6, ry=pi, sitzt=False, weg=False)
AT_P = dict(x=5.1, z=-5.6, ry=pi, weg=False)

GESCHICHTEN = [
    dict(id="nomer_ist", ru="Из како́го вы но́мера?", de="Welche Zimmernummer haben Sie?", zeichen="🔢", thema="Die Zimmernummer am Eingang nennen",
         szenen=[
             dict(ru="Шесто́го декабря́ А́нна идёт на за́втрак.", de="Am sechsten Dezember geht Anna zum Frühstück.", ort=0, licht="morgen", figuren=dict(anna=dict(x=4.7, z=-3.2, ry=pi, sitzt=False, weg=False), petrov=dict(weg=True))),
             dict(ru="У вхо́да стои́т официа́нт.", de="Am Eingang steht der Kellner.", blick="ofitsiant", figuren=dict(ofitsiant=dict(x=5.9, z=-1.3, ry=pi))),
             dict(ru="До́брое у́тро! Из како́го вы но́мера?", de="Guten Morgen! Aus welchem Zimmer sind Sie?", wer="ofitsiant"),
             dict(ru="Из три́ста пя́того.", de="Aus dem 305.", wer="anna", figuren=dict(anna=dict(x=5.0, z=-1.3, ry=pi / 2, sitzt=False, weg=False))),
             dict(ru="Официа́нт и́щет но́мер в спи́ске.", de="Der Kellner sucht die Nummer in der Liste.", blick="spisok"),
             dict(ru="Да, за́втрак включён.", de="Ja, das Frühstück ist inbegriffen.", wer="ofitsiant", blick="spisok"),
             dict(ru="Сади́тесь, где хоти́те.", de="Setzen Sie sich, wo Sie möchten.", wer="ofitsiant"),
             dict(ru="А́нна выбира́ет стол у окна́.", de="Anna wählt einen Tisch am Fenster.", blick="stol", figuren=dict(anna=dict(AT_A), ofitsiant=dict(x=6.6, z=-2.4, ry=-pi / 2))),
             dict(ru="Ко́фе и́ли чай?", de="Kaffee oder Tee?", wer="ofitsiant", figuren=dict(ofitsiant=dict(x=3.5, z=-4.3, ry=-pi / 2))),
             dict(ru="Ко́фе с молоко́м, пожа́луйста.", de="Kaffee mit Milch, bitte.", wer="anna"),
             dict(ru="Молоко́ на столе́, ко́фе сейча́с принесу́.", de="Die Milch steht bereit, den Kaffee bringe ich gleich.", wer="ofitsiant", blick="moloko"),
         ],
         fragen=[
             ("Из како́го но́мера А́нна?", "Aus welchem Zimmer ist Anna?", ("Из три́ста пя́того.", "Aus dem 305."),
              [("Из три́ста пятна́дцатого.", "Aus dem 315.", "пя́того ist „fünften“, пятна́дцатого „fünfzehnten“."), ("Из пятьсо́т тре́тьего.", "Aus dem 503.", "503 ist das Zimmer von Herrn Petrow.")]),
             ("Что вхо́дит в це́ну но́мера?", "Was ist im Zimmerpreis enthalten?", ("За́втрак.", "Das Frühstück."),
              [("Обе́д.", "Das Mittagessen.", "Gefragt ist das Frühstück."), ("Ми́ни-ба́р.", "Die Minibar.", "Die Minibar kostet extra.")]),
             ("Что зака́зывает А́нна?", "Was bestellt Anna?", ("Ко́фе с молоко́м.", "Kaffee mit Milch."),
              [("Чай с лимо́ном.", "Tee mit Zitrone.", "Anna wählt Kaffee."), ("Сок.", "Saft.", "Den Saft holt sie vom Büfett.")]),
         ], ordnen=[1, 3, 5, 8, 10]),
    dict(id="bufet_ist", ru="Шве́дский стол", de="Am Büfett", zeichen="🥞", thema="Essen nehmen: Akkusativ und Genitiv",
         szenen=[
             dict(ru="А́нна подхо́дит к шве́дскому столу́.", de="Anna geht zum Büfett.", ort=1, figuren=dict(anna=dict(AT_AB), petrov=dict(weg=True), povar=dict(x=2.9, z=-7.6, ry=0))),
             dict(ru="Она́ берёт чи́стую таре́лку.", de="Sie nimmt einen sauberen Teller.", blick="tarelka"),
             dict(ru="Здесь ка́ша, блины́ и сы́рники.", de="Hier gibt es Brei, Blini und Quarkpuffer.", blick="bliny"),
             dict(ru="Возьми́те блины́! Они́ то́лько что из сковоро́дки.", de="Nehmen Sie Blini! Sie kommen gerade aus der Pfanne.", wer="povar", blick="bliny"),
             dict(ru="Спаси́бо! А с чем их едя́т?", de="Danke! Und womit isst man sie?", wer="anna"),
             dict(ru="Со смета́ной, с мёдом и́ли с варе́ньем.", de="Mit saurer Sahne, Honig oder Marmelade.", wer="povar", blick="smetana"),
             dict(ru="А́нна кладёт себе́ два блина́ и ло́жку мёда.", de="Anna legt sich zwei Blini und einen Löffel Honig auf.", blick="med"),
             dict(ru="Пото́м она́ налива́ет стака́н со́ка.", de="Dann gießt sie sich ein Glas Saft ein.", ort=2, figuren=dict(anna=dict(x=7.1, z=-5.6, ry=pi, sitzt=False, weg=False))),
             dict(ru="Мо́жно ещё яйцо́?", de="Darf ich noch ein Ei nehmen?", wer="anna", blick="yaytso"),
             dict(ru="Коне́чно, бери́те ско́лько хоти́те!", de="Natürlich, nehmen Sie so viel Sie wollen!", wer="povar"),
         ],
         fragen=[
             ("Кто сове́тует блины́?", "Wer empfiehlt die Blini?", ("По́вар.", "Die Köchin."),
              [("Официа́нт.", "Der Kellner.", "Die Köchin backt sie."), ("Администра́тор.", "Die Empfangsdame.", "Die ist in der Halle.")]),
             ("Что кладёт себе́ А́нна?", "Was legt sich Anna auf?", ("Два блина́ и ло́жку мёда.", "Zwei Blini und einen Löffel Honig."),
              [("Три сы́рника и колбасу́.", "Drei Quarkpuffer und Wurst.", "Lies den siebten Satz."), ("Ка́шу и хлеб.", "Brei und Brot.", "Sie nimmt Blini.")]),
             ("Что налива́ет А́нна?", "Was schenkt Anna ein?", ("Стака́н со́ка.", "Ein Glas Saft."),
              [("Ча́шку ча́я.", "Eine Tasse Tee.", "Lies den achten Satz."), ("Стака́н воды́.", "Ein Glas Wasser.", "Es ist Saft.")]),
         ], ordnen=[1, 3, 5, 7, 8]),
    dict(id="halat_ist", ru="В хала́те на за́втрак", de="Im Bademantel zum Frühstück", zeichen="🧖", thema="Ein komischer Fall: Kleidung und в + Präpositiv",
         szenen=[
             dict(ru="Вдруг вхо́дит господи́н Петро́в.", de="Plötzlich kommt Herr Petrow herein.", ort=5, licht="morgen", figuren=dict(petrov=dict(x=4.7, z=-1.2, ry=pi, weg=False), anna=dict(AT_A))),
             dict(ru="Он в бе́лом хала́те и та́почках!", de="Er trägt einen weißen Bademantel und Hausschuhe!", ort=5),
             dict(ru="Го́сти смо́трят на него́ и улыба́ются.", de="Die Gäste schauen ihn an und lächeln.", blick="ofitsiant"),
             dict(ru="Господи́н Петро́в, вы из како́го но́мера?", de="Herr Petrow, aus welchem Zimmer sind Sie?", wer="ofitsiant", figuren=dict(ofitsiant=dict(x=6.0, z=-1.4, ry=-pi / 2))),
             dict(ru="Из пятьсо́т тре́тьего, там сейча́с мо́ют пол.", de="Aus dem 503, dort wird gerade der Boden gewischt.", wer="petrov"),
             dict(ru="А оде́жда оста́лась в но́мере!", de="Und meine Sachen sind im Zimmer geblieben!", wer="petrov"),
             dict(ru="Ничего́, сы́рники вку́сные в любо́м костю́ме.", de="Macht nichts, Quarkpuffer schmecken in jedem Aufzug.", wer="ofitsiant", blick="syrniki"),
             dict(ru="Петро́в берёт сра́зу пять сы́рников.", de="Petrow nimmt gleich fünf Quarkpuffer.", figuren=dict(petrov=dict(AT_P)), blick="syrniki"),
             dict(ru="По́вар смеётся: пять? Прия́тного аппети́та!", de="Die Köchin lacht: Fünf? Guten Appetit!", blick="povar"),
             dict(ru="Зато́ мне о́чень удо́бно!", de="Dafür ist es sehr bequem!", wer="petrov", blick="syrniki"),
         ],
         fragen=[
             ("В чём господи́н Петро́в?", "Was hat Herr Petrow an?", ("В хала́те и та́почках.", "Bademantel und Hausschuhe."),
              [("В костю́ме.", "Einen Anzug.", "Die Sachen sind im Zimmer."), ("В пальто́.", "Einen Mantel.", "Lies den zweiten Satz.")]),
             ("Почему́ он в хала́те?", "Warum ist er im Bademantel?", ("Его́ оде́жда оста́лась в но́мере.", "Seine Kleidung ist im Zimmer."),
              [("Он идёт в бассе́йн.", "Er geht ins Schwimmbad.", "Lies den fünften und sechsten Satz."), ("Ему́ жа́рко.", "Ihm ist heiß.", "Davon ist nicht die Rede.")]),
             ("Ско́лько сы́рников он берёт?", "Wie viele Quarkpuffer nimmt er?", ("Пять.", "Fünf."),
              [("Два.", "Zwei.", "Lies den achten Satz."), ("Пятна́дцать.", "Fünfzehn.", "пять ist 5, пятна́дцать 15.")]),
         ], ordnen=[1, 3, 5, 8, 10]),
]

AUFTRAG = dict(stufe="Am Büfett", titel="У шве́дского стола́", text="Das Frühstück beginnt. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Возьми́те чи́стую таре́лку.", de="Nehmen Sie einen sauberen Teller.", ziel="tarelka", hinweis="Der Stapel rechts auf dem Büfett oder auf dem Tisch.", danach=("Тепе́рь накла́дывайте!", "Jetzt können Sie auflegen!"), falsch=dict(skatert="Das ist die Tischdecke.")),
    dict(ru="Нале́йте себе́ сок.", de="Gießen Sie sich Saft ein.", ziel="sok", hinweis="Die orange und die rote Kanne.", danach=("Апельси́новый и́ли тома́тный?", "Orange oder Tomate?"), falsch=dict(moloko="Das ist die Milch.", stakan="Das ist das Glas. Gesucht ist der Saft.")),
    dict(ru="Положи́те себе́ ка́шу.", de="Nehmen Sie sich Brei.", ziel="kasha", hinweis="Im großen Topf links.", danach=("Горя́чая!", "Heiß!"), falsch=dict(syrniki="Das sind die Quarkpuffer.")),
    dict(ru="Нама́жьте блины́ мёдом.", de="Bestreichen Sie die Blini mit Honig.", ziel="med", hinweis="мёдом – womit? Das Glas mit Deckel.", danach=("Сла́дко!", "Süß!"), falsch=dict(varenye="Das ist die Marmelade.", smetana="Das ist die saure Sahne.")),
    dict(ru="Возьми́те ло́жку для ка́ши.", de="Nehmen Sie den Löffel für den Brei.", ziel="lozhka", hinweis="Er steckt im Breitopf.", danach=("Накла́дывайте ка́шу!", "Legen Sie Brei auf!"), falsch=dict(vilka="Das sind die Gabeln.")),
    dict(ru="Переда́йте мне хлеб.", de="Reichen Sie mir das Brot.", ziel="khleb", hinweis="Im Korb.", danach=("Спаси́бо!", "Danke!"), falsch=dict(syr="Das ist der Käse.")),
    dict(ru="Сде́лайте себе́ ко́фе.", de="Machen Sie sich Kaffee.", ziel="kofemashina", hinweis="Die schwarze Maschine rechts.", danach=("Капучи́но гото́в.", "Der Cappuccino ist fertig."), falsch=dict(samovar="Das ist der Samowar: für Tee.")),
    dict(ru="Нале́йте воды́ из самова́ра.", de="Gießen Sie Wasser aus dem Samowar ein.", ziel="samovar", hinweis="Der goldene Kessel neben dem Kaffeeautomaten.", danach=("Кипя́ток!", "Kochendes Wasser!"), falsch=dict(kofemashina="Das ist der Kaffeeautomat.")),
    dict(ru="Посмотри́те в меню́, что сего́дня.", de="Sehen Sie im Menü nach, was es heute gibt.", ziel="menyu", hinweis="Die dunkle Tafel rechts an der Wand.", danach=("Сего́дня сы́рники!", "Heute Quarkpuffer!"), falsch=dict(vyveska="Das ist das Schild ЗАВТРАК.")),
    dict(ru="Назови́те но́мер у вхо́да.", de="Nennen Sie am Eingang Ihre Zimmernummer.", ziel="spisok", hinweis="Die Liste auf dem Tisch am Eingang.", danach=("Три́ста пять. Проходи́те!", "305. Bitte treten Sie ein!"), falsch=dict(zvonok="Das ist die Klingel. Gesucht ist die Zimmerliste.")),
    dict(ru="Ся́дьте за стол у окна́.", de="Setzen Sie sich an den Tisch am Fenster.", ziel="stol", hinweis="за стол – wohin? Die runden Tische.", danach=("Прия́тного аппети́та!", "Guten Appetit!"), falsch=dict(stul="Das ist der Stuhl. Gesucht ist der Tisch.")),
    dict(ru="Положи́те салфе́тку на коле́ни.", de="Legen Sie die Serviette auf den Schoß.", ziel="salfetka", hinweis="Das blaue Tuch neben dem Teller.", danach=("Культу́рно!", "Sehr gesittet!"), falsch=dict(skatert="Das ist die Tischdecke.")),
    dict(ru="Возьми́те нож и ре́жьте сыр.", de="Nehmen Sie das Messer und schneiden Sie den Käse.", ziel="nozh", hinweis="Rechts neben dem Teller.", danach=("Осторо́жно!", "Vorsicht!"), falsch=dict(vilka="Das ist die Gabel.", syr="Das ist der Käse, nicht das Messer.")),
    dict(ru="Вы́бросьте салфе́тку в у́рну.", de="Werfen Sie die Serviette in den Eimer.", ziel="urna", hinweis="Am Eingang.", danach=("Спаси́бо!", "Danke!"), falsch=dict(tarelka="Das ist der Teller.")),
])

REGEL_AKK = ("<p><b>Was nehme ich?</b> Akkusativ: <b>берём</b> <b>ка́шу</b>, блины́, <b>смета́ну</b>. Weiblich -а → <b>-у</b>; männlich und sächlich unbelebt wie Nominativ.</p>")
REGEL_GEN = ("<p><b>Menge + Genitiv:</b> ло́жка <b>мёда</b>, стака́н <b>со́ка</b>, ча́шка <b>ча́я</b>, ло́мтик <b>колбасы́</b>. Nach <b>2, 3, 4</b> Genitiv Einzahl, ab <b>5</b> Genitiv Mehrzahl: два блина́, пять <b>сы́рников</b>.</p>")
REGEL_V = ("<p><b>Womit / worin?</b> с + Instrumental: ко́фе с молоко́м, блины́ с <b>мёдом</b>. Kleidung: в <b>хала́те</b> (Präpositiv).</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="menge", titel="Wie viel davon?", zeichen="🥄", art="luecke", runde=8, regel=REGEL_GEN, aufgaben=[
        _l("Ло́жку …, пожа́луйста.", "Einen Löffel Honig, bitte.", "мёда", "Menge + Genitiv: мёда.", ("мёд", "der Honig", "Nach ло́жку (eine Menge) steht der Genitiv."), ("мёдом", "mit Honig", "Das ist der Instrumental."), blick="med"),
        _l("Стака́н … — и бо́льше ничего́.", "Ein Glas Saft und sonst nichts.", "со́ка", "стака́н + Genitiv: со́ка.", ("сок", "der Saft", "Genitiv nach стака́н."), ("со́ком", "mit Saft", "Instrumental passt nicht."), blick="sok"),
        _l("Мне два …, пожа́луйста.", "Zwei Blini für mich, bitte.", "блина́", "Nach два: Genitiv Einzahl.", ("блины́", "die Blini", "Nach 2 steht der Genitiv Einzahl."), ("блино́в", "Blini (ab 5)", "блино́в steht ab 5."), blick="bliny"),
        _l("Пять …, пожа́луйста!", "Fünf Quarkpuffer, bitte!", "сы́рников", "Ab 5: Genitiv Mehrzahl.", ("сы́рника", "Quarkpuffer (2–4)", "Nach 5 die Mehrzahlform."), ("сы́рники", "die Quarkpuffer", "Nach Zahlen ab 5: Genitiv Mehrzahl."), blick="syrniki"),
        _l("Мне ча́шку ….", "Mir bitte eine Tasse Tee.", "ча́я", "ча́шка + Genitiv: ча́я.", ("чай", "der Tee", "Nach ча́шка steht der Genitiv."), ("ча́ем", "mit Tee", "Das ist der Instrumental."), blick="chashka"),
        _l("Ло́мтик …, пожа́луйста.", "Eine Scheibe Wurst, bitte.", "колбасы́", "Menge + Genitiv: колбасы́.", ("колбаса́", "die Wurst", "Nach ло́мтик steht der Genitiv."), ("колбасу́", "die Wurst (Akk.)", "Genitiv, nicht Akkusativ."), blick="kolbasa"),
        _l("Ско́лько … у вас есть?", "Wie viele Eier haben Sie?", "яи́ц", "ско́лько + Genitiv Mehrzahl: яи́ц.", ("я́йца", "die Eier", "Nach ско́лько steht der Genitiv."), ("яйцо́", "das Ei", "Genitiv Mehrzahl: яи́ц."), blick="yaytso"),
        _l("Нале́йте чуть-чу́ть ….", "Gießen Sie ein bisschen Milch ein.", "молока́", "Menge + Genitiv: молока́.", ("молоко́", "die Milch", "Nach einer Menge: Genitiv."), ("молоко́м", "mit Milch", "Das ist der Instrumental."), blick="moloko"),
    ]),
    dict(id="nehmen", titel="Ich nehme …", zeichen="🍽️", art="luecke", runde=8, regel=REGEL_AKK, aufgaben=[
        _l("Я беру́ ….", "Ich nehme Brei.", "ка́шу", "Akkusativ: -а → -у.", ("ка́ша", "der Brei", "Was nehme ich? Akkusativ."), ("ка́шей", "mit Brei", "Das ist der Instrumental."), blick="kasha"),
        _l("Возьми́те …!", "Nehmen Sie saure Sahne!", "смета́ну", "Akkusativ -у.", ("смета́на", "die saure Sahne", "Akkusativ nach возьми́те."), ("смета́ной", "mit saurer Sahne", "Das ist der Instrumental. Gefragt ist: was nehmen? Akkusativ."), blick="smetana"),
        _l("Сы́рники … смета́ной.", "Quarkpuffer mit saurer Sahne.", "со", "Vor смета́ной steht со statt с, weil das Wort mit zwei Konsonanten beginnt.", ("с", "mit", "Vor «смета́ной» steht со."), ("без", "ohne", "без verlangt den Genitiv."), blick="smetana"),
        _l("Ко́фе … молоко́м.", "Kaffee mit Milch.", "с", "с + Instrumental.", ("без", "ohne", "без verlangt den Genitiv: без молока́."), ("из", "aus", "из verlangt den Genitiv."), blick="moloko"),
        _l("Ко́фе без ….", "Kaffee ohne Zucker.", "са́хара", "без + Genitiv: са́хара.", ("са́хар", "der Zucker", "без verlangt den Genitiv."), ("са́харом", "mit Zucker", "Das ist der Instrumental."), blick="sakharnitsa"),
        _l("Петро́в в ….", "Petrow ist im Bademantel.", "хала́те", "в + Präpositiv.", ("хала́т", "der Bademantel", "в + Präpositiv."), ("хала́ту", "dem Bademantel (Dativ)", "в verlangt hier den Präpositiv."), blick="dver"),
        _l("Переда́йте, пожа́луйста, ….", "Reichen Sie bitte das Salz.", "соль", "соль: Akkusativ wie Nominativ (weiblich auf -ь).", ("солёный", "salzig", "Das ist ein Eigenschaftswort. Gesucht ist das Salz: соль."), ("со́лью", "mit Salz", "Instrumental."), blick="solonka"),
        _l("Мне ещё оди́н ….", "Für mich noch ein belegtes Brot.", "бутербро́д", "Akkusativ männlich unbelebt = Nominativ.", ("бутербро́да", "eines Brotes", "Das Brot ist unbelebt: Der Akkusativ ist wie der Nominativ."), ("бутербро́дом", "mit dem belegten Brot", "Das ist der Instrumental."), blick="khleb"),
    ]),
    dict(id="fragen", titel="Beim Frühstück fragen", zeichen="🗣️", art="bauen", runde=7, regel=REGEL_V, aufgaben=[
        dict(ru="Из како́го вы но́мера?", de="Aus welchem Zimmer sind Sie?", dazu=["како́й"], erkl="из + Genitiv: како́го но́мера."),
        dict(ru="Э́то ме́сто за́нято?", de="Ist dieser Platz besetzt?", dazu=["за́нят"], erkl="ме́сто ist sächlich: за́нято."),
        dict(ru="Мо́жно ещё ко́фе, пожа́луйста?", de="Noch einen Kaffee, bitte?", dazu=["чёрная"], erkl="ко́фе ist männlich und unveränderlich."),
        dict(ru="Переда́йте, пожа́луйста, са́харницу.", de="Reichen Sie mir bitte die Zuckerdose.", dazu=["са́харница"], erkl="Akkusativ: са́харницу."),
        dict(ru="До како́го ча́са за́втрак?", de="Bis wie viel Uhr gibt es Frühstück?", dazu=["како́й"], erkl="до + Genitiv: како́го ча́са."),
        dict(ru="Где мо́жно взять я́йца?", de="Wo kann ich Eier bekommen?", dazu=["куда́"], erkl="где – wo?"),
        dict(ru="Всё о́чень вку́сно, спаси́бо!", de="Alles ist sehr lecker, danke!", dazu=["вку́сный"], erkl="вку́сно – unpersönlich, sächlich."),
    ]),
    dict(id="paare", titel="Wörter am Büfett", zeichen="🍳", art="paare", runde=3, regel="<p>Die Wörter rund ums Frühstück. Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Speisen", paare=[["ка́ша", "der Brei"], ["блины́", "die Blini"], ["сы́рники", "die Quarkpuffer"], ["колбаса́", "die Wurst"], ["сыр", "der Käse"]]),
        dict(titel="Dazu", paare=[["смета́на", "die saure Sahne"], ["мёд", "der Honig"], ["варе́нье", "die Marmelade"], ["са́хар", "der Zucker"], ["соль", "das Salz"]]),
        dict(titel="Besteck und Geschirr", paare=[["таре́лка", "der Teller"], ["ви́лка", "die Gabel"], ["ло́жка", "der Löffel"], ["нож", "das Messer"], ["стака́н", "das Glas"]]),
    ]),
]
