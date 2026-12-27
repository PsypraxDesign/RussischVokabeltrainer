"""Sauna (са́уна): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Grammatik: Dativ der Person (мне жа́рко, нам нельзя́) und Grad-Angaben.
Raum: werkzeuge/haus_blender/sauna.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py sauna"""
from math import pi

ZIMMER = dict(titel=("Са́уна", "Sauna"), praep="в", hin=("Я иду́ в са́уну.", "Ich gehe in die Sauna."),
              laden="Die Steine werden heiß …", farbe="#b3702f", nebenan=["podval", "prikhozhaya", "garazh"],
              hinweis="Schau dich in der Sauna um – im Holzraum und im Vorraum. Tippe alles an: Jedes Ding hat einen Namen.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("pech", "печь", "der Ofen", "f", "В са́уне гори́т печь.", "In der Sauna brennt der Ofen.", "в са́уне – Präpositiv, denn wo? Endung -а → -е. печь ist weiblich."),
    ("kamni", "ка́мни", "die Steine", "pl", "Ка́мни о́чень горя́чие.", "Die Steine sind sehr heiß.", "горя́чие – Mehrzahl, denn ка́мни sind viele. Einer: ка́мень (männlich)."),
    ("vedro", "ведро́", "der Eimer", "n", "В ведре́ вода́.", "Im Eimer ist Wasser.", "в ведре́ – Präpositiv, denn wo? Die Betonung wandert ans Ende."),
    ("kovsh", "ковш", "die Schöpfkelle", "m", "Де́душка берёт ковш.", "Opa nimmt die Kelle.", "ковш – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("venik", "ве́ник", "der Birkenquast", "m", "В ба́не па́рятся ве́ником.", "In der Banja quästet man sich mit dem Birkenbesen.", "ве́ником – Instrumental, denn womit? Endung -ом."),
    ("polok", "поло́к", "die Schwitzbank (oben)", "m", "На полке́ о́чень жа́рко.", "Auf der oberen Bank ist es sehr heiß.", "на полке́ – Präpositiv, denn wo? Das о fällt aus: поло́к → полке́."),
    ("skameyka", "скаме́йка", "die Bank", "f", "Мы сиди́м на скаме́йке.", "Wir sitzen auf der Bank.", "на скаме́йке – Präpositiv, denn wo? Endung -а → -е."),
    ("shapka", "ша́пка", "der (Filz-)Hut", "f", "Мне нужна́ ша́пка.", "Ich brauche den Hut.", "мне – Dativ, denn wem? (nötig ist mir). нужна́ richtet sich nach ша́пка."),
    ("termometr", "термо́метр", "das Thermometer", "m", "На термо́метре девяно́сто гра́дусов.", "Das Thermometer zeigt neunzig Grad.", "на термо́метре – Präpositiv, denn wo? гра́дусов – Genitiv Mehrzahl nach девяно́сто."),
    ("pesochnye_chasy", "песо́чные часы́", "die Sanduhr", "pl", "Переверни́ песо́чные часы́.", "Dreh die Sanduhr um.", "часы́ – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ. Die Uhr gibt es nur in der Mehrzahl."),
    ("polotentse", "полоте́нце", "das Handtuch", "n", "Я сижу́ на полоте́нце.", "Ich sitze auf dem Handtuch.", "на полоте́нце – Präpositiv, denn wo? Endung -е bleibt."),
    ("khalat", "хала́т", "der Bademantel", "m", "По́сле са́уны я надева́ю хала́т.", "Nach der Sauna ziehe ich den Bademantel an.", "по́сле са́уны – Genitiv, denn по́сле (nach) verlangt ihn."),
    ("samovar", "самова́р", "der Samowar", "m", "Чай из самова́ра вку́сный.", "Tee aus dem Samowar schmeckt gut.", "из самова́ра – Genitiv, denn из (aus) verlangt ihn."),
    ("chashka", "ча́шка", "die Tasse", "f", "Мне ча́шку ча́я, пожа́луйста.", "Mir bitte eine Tasse Tee.", "мне – Dativ, denn wem? ча́шку – Akkusativ, denn was? ча́я – Genitiv."),
    ("kupel", "купе́ль", "der Tauchbottich", "f", "По́сле па́ра пры́гни в купе́ль!", "Nach dem Schwitzen spring in den Bottich!", "в купе́ль – Akkusativ, denn wohin? Weiblich auf -ь: unverändert."),
    ("dush", "душ", "die Dusche", "m", "Снача́ла прими́ душ.", "Dusch dich zuerst.", "душ – Akkusativ, denn was? принима́ть душ = duschen."),
    ("tapochki", "та́почки", "die Hausschuhe", "pl", "Где мои́ та́почки?", "Wo sind meine Hausschuhe?", "мои́ та́почки – Mehrzahl. Ein Schuh: та́почка."),
]

U = [
    ("ugli", "у́гли", "die Glut", "pl", "В пе́чи горя́т у́гли.", "Im Ofen glüht die Kohle.", "в пе́чи – Präpositiv, denn wo? Weiblich auf -ь: печь → пе́чи."),
    ("ograda", "огра́да", "das Schutzgitter", "f", "Вокру́г пе́чи огра́да.", "Um den Ofen ist ein Gitter.", "вокру́г пе́чи – Genitiv, denn вокру́г (um … herum) verlangt ihn."),
    ("voda", "вода́", "das Wasser", "f", "Вода́ в купе́ли холо́дная.", "Das Wasser im Bottich ist kalt.", "в купе́ли – Präpositiv, denn wo? Endung -и."),
    ("peregorodka", "перегоро́дка", "die Trennwand", "f", "За перегоро́дкой пари́лка.", "Hinter der Trennwand ist der Schwitzraum.", "за перегоро́дкой – Instrumental, denn за bei „wo?“: -а → -ой."),
    ("nadpis", "на́дпись", "die Inschrift", "f", "Прочита́й на́дпись!", "Lies die Inschrift!", "на́дпись – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("pravila", "пра́вила", "die Regeln", "pl", "Де́душка написа́л пра́вила.", "Opa hat die Regeln geschrieben.", "пра́вила – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ."),
    ("zerkalo", "зе́ркало", "der Spiegel", "n", "Зе́ркало запоте́ло.", "Der Spiegel ist beschlagen.", "sächlich: запоте́ло (запоте́ть – beschlagen)."),
    ("kartina", "карти́на", "das Bild", "f", "На карти́не ба́ня в снегу́.", "Auf dem Bild ist eine Banja im Schnee.", "в снегу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("kovrik", "ко́врик", "der Vorleger", "m", "Встань на ко́врик.", "Stell dich auf den Vorleger.", "на ко́врик – Akkusativ, denn wohin?"),
    ("polka", "по́лка", "das Regalbrett", "f", "Полоте́нца лежа́т на по́лке.", "Die Handtücher liegen auf dem Brett.", "на по́лке – Präpositiv, denn wo? Endung -а → -е."),
    ("stol", "стол", "der Tisch", "m", "Ча́шки стоя́т на столе́.", "Die Tassen stehen auf dem Tisch.", "на столе́ – Präpositiv, denn wo? Betonung auf der Endung."),
    ("med", "мёд", "der Honig", "m", "Чай с мёдом поле́зен.", "Tee mit Honig ist gesund.", "с мёдом – Instrumental, denn с (mit) verlangt ihn."),
    ("varenye", "варе́нье", "die Marmelade", "n", "Ко́ля лю́бит чай с варе́ньем.", "Kolja mag Tee mit Marmelade.", "с варе́ньем – Instrumental, denn с (mit)."),
    ("bubliki", "бу́блики", "die Kringel", "pl", "Бу́блики лежа́т на таре́лке.", "Die Kringel liegen auf dem Teller.", "на таре́лке – Präpositiv, denn wo?"),
    ("kvas", "квас", "der Kwas", "m", "Мне нра́вится холо́дный квас.", "Mir schmeckt kalter Kwas.", "мне – Dativ, denn wem gefällt es? квас – Nominativ: er ist das, was gefällt."),
    ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа даёт тёплый свет.", "Die Lampe gibt warmes Licht.", "свет – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("tazik", "та́зик", "die Waschschüssel", "m", "Нале́й в та́зик воды́.", "Gieß Wasser in die Schüssel.", "в та́зик – Akkusativ, denn wohin? воды́ – Genitiv, denn ein Teil davon."),
    ("mochalka", "моча́лка", "der Waschschwamm", "f", "Мне нужна́ моча́лка.", "Ich brauche den Schwamm.", "мне – Dativ, denn wem ist etwas nötig? нужна́ – weiblich."),
    ("mylo", "мы́ло", "die Seife", "n", "Мы́ло па́хнет мёдом.", "Die Seife riecht nach Honig.", "мёдом – Instrumental, denn па́хнуть (riechen nach)."),
    ("taburetka", "табуре́тка", "der Hocker", "f", "Та́зик стои́т на табуре́тке.", "Die Schüssel steht auf dem Hocker.", "на табуре́тке – Präpositiv, denn wo?"),
    ("vesy", "весы́", "die Waage", "pl", "Андре́й бои́тся весо́в.", "Andrej hat Angst vor der Waage.", "весо́в – Genitiv Mehrzahl, denn боя́ться. весы́ gibt es nur in der Mehrzahl."),
    ("lestnitsa", "ле́сенка", "die kleine Leiter", "f", "У купе́ли стои́т ле́сенка.", "Am Bottich steht eine kleine Leiter.", "у купе́ли – Genitiv, denn у (bei, an) verlangt ihn."),
    ("kot", "кот", "der Kater", "m", "Коту́ не нра́вится пар.", "Dem Kater gefällt der Dampf nicht.", "коту́ – Dativ, denn wem gefällt es nicht?"),
    ("stena", "стена́", "die Wand", "f", "Стена́ деревя́нная.", "Die Wand ist aus Holz.", "деревя́нная – weibliches Adjektiv auf -ая."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Потоло́к ни́зкий.", "Die Decke ist niedrig.", "männlich: ни́зкий потоло́к."),
    ("pol", "пол", "der Boden", "m", "Пол тёплый.", "Der Boden ist warm.", "männlich: тёплый пол."),
    ("okno", "окно́", "das Fenster", "n", "За окно́м снег.", "Draußen vor dem Fenster liegt Schnee.", "за окно́м – Instrumental, denn за bei „wo?“: окно́ → окно́м."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Подоко́нник деревя́нный.", "Die Fensterbank ist aus Holz.", "männlich: деревя́нный подоко́нник."),
    ("dver", "дверь", "die Tür", "f", "Закро́й дверь, а то хо́лодно!", "Mach die Tür zu, sonst wird es kalt!", "дверь – Akkusativ, denn was? хо́лодно – es ist kalt, ohne Subjekt."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Schalter ist an der Tür.", "у две́ри – Genitiv, denn у (bei) verlangt ihn."),
    ("dedushka", "де́душка", "der Opa", "m", "Де́душке всегда́ жа́рко.", "Opa ist immer warm.", "де́душке – Dativ, denn wem ist warm? Endung -а → -е."),
]

RAUM = dict(
    start=dict(x=3.85, z=-0.55, dreh=0.55, neig=-0.15),
    orte=[dict(ru="Вся са́уна", de="ganze Sauna"),
          dict(ru="Пари́лка", de="Schwitzkabine", x=2.3, z=-1.4, dreh=0.85, neig=-0.2),
          dict(ru="Печь", de="Ofen", x=1.5, z=-1.8, dreh=-0.45, neig=-0.25),
          dict(ru="Стол", de="Teetisch", x=3.3, z=-1.1, dreh=-0.5, neig=-0.3),
          dict(ru="Душ и купе́ль", de="Dusche und Bottich", x=3.9, z=-1.7, dreh=0.1, neig=-0.25),
          dict(ru="Хала́ты", de="Bademäntel", x=3.9, z=-2.2, dreh=pi, neig=-0.1)],
    figuren=dict(
        dedushka=dict(name="Ива́н Ильи́ч", stimme="maennlich", haar="#d8d5ce", oben="#2f7f7a", hose="#2b4a63", x=4.72, z=-1.38, ry=-pi / 2, sitzt=True, beine=True),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#4f7196", hose="#4f7196", x=3.6, z=-1.6, ry=-pi / 2, weg=True),
        gost=dict(name="Лу́кас", stimme="maennlich", haar="#c9a14a", oben="#c2553a", hose="#3a5a70", x=3.7, z=-0.9, ry=pi, weg=True)),
)

GESCHICHTEN = [
    dict(id="obyasnenie", ru="Де́душка объясня́ет ба́ню", de="Opa erklärt die Banja", zeichen="🧖", thema="Ablauf der Banja: сначала, пото́м",
         szenen=[
             dict(ru="Сего́дня суббо́та, и ба́ня гото́ва.", de="Heute ist Samstag, und die Banja ist fertig.", licht="abend", ort=dict(x=1.5, z=-0.25, auf=dict(x=1.55, y=1.0, z=-1.9)), figuren=dict(dedushka=dict(x=0.9, z=-1.8, ry=pi / 2, sitzt=True, beine=True), papa=dict(x=2.1, z=-1.6, ry=-1.4, weg=False))),
             dict(ru="Андре́й, сади́сь на поло́к.", de="Andrej, setz dich auf die obere Bank.", wer="dedushka", ort=dict(x=1.5, z=-0.25, auf=dict(x=1.55, y=1.0, z=-1.9))),
             dict(ru="Снача́ла возьми́ ша́пку.", de="Nimm zuerst den Hut.", wer="dedushka", ort=dict(x=1.5, z=-0.25, auf=dict(x=1.55, y=1.0, z=-1.9))),
             dict(ru="Заче́м ша́пка? Жа́рко же!", de="Wozu der Hut? Es ist doch heiß!", wer="papa", figuren=dict(papa=dict(x=2.1, z=-1.6, ry=-1.4, weg=False))),
             dict(ru="Что́бы голова́ не перегре́лась.", de="Damit der Kopf nicht zu heiß wird.", wer="dedushka", blick="shapka"),
             dict(ru="Де́душка льёт во́ду на ка́мни.", de="Opa gießt Wasser auf die Steine.", ort=dict(x=2.25, z=-0.9, auf=dict(x=1.7, y=1.05, z=-2.8)), figuren=dict(dedushka=dict(x=1.45, z=-2.4, ry=2.2, sitzt=False, beine=False), papa=dict(x=0.9, z=-1.0, ry=pi / 2, sitzt=True, beine=True))),
             dict(ru="Пш-ш-ш! Вот э́то пар!", de="Pschschsch! Was für ein Dampf!", wer="dedushka", ort=dict(x=2.25, z=-0.9, auf=dict(x=1.7, y=1.05, z=-2.8))),
             dict(ru="Пото́м мы берём ве́ник.", de="Dann nehmen wir den Birkenquast.", wer="dedushka", ort=dict(x=2.3, z=-0.25, auf=dict(x=1.2, y=1.2, z=-1.5)), figuren=dict(dedushka=dict(x=1.5, z=-1.6, ry=0.45, sitzt=False, beine=False))),
             dict(ru="Ой, а мне уже́ о́чень жа́рко!", de="Au, mir ist schon sehr heiß!", wer="papa"),
             dict(ru="Тогда́ бы́стро в купе́ль!", de="Dann schnell in den Bottich!", wer="dedushka", ort=dict(x=3.1, z=-0.5, auf=dict(x=4.0, y=1.0, z=-2.6)), figuren=dict(dedushka=dict(x=4.15, z=-1.6, ry=-0.9, sitzt=False, beine=False), papa=dict(x=3.6, z=-2.7, ry=1.4, sitzt=False, beine=False))),
             dict(ru="Андре́й пры́гает и кричи́т: «Ай!»", de="Andrej springt hinein und schreit: „Au!“", ort=dict(x=3.35, z=-2.4, auf=dict(x=4.42, y=1.1, z=-3.45)), figuren=dict(papa=dict(x=4.42, z=-3.45, ry=-0.9))),
             dict(ru="Де́душка улыба́ется: «С лёгким па́ром!»", de="Opa lächelt: „Wohl bekomm's!“", ort=dict(x=3.6, z=-0.25, auf=dict(x=3.6, y=1.25, z=-1.7)), figuren=dict(dedushka=dict(x=3.15, z=-1.55, ry=0.33, sitzt=False, beine=False), papa=dict(x=4.1, z=-1.75, ry=-0.32))),
         ],
         fragen=[
             ("Что сего́дня за день?", "Was für ein Tag ist heute?", ("Сего́дня суббо́та.", "Heute ist Samstag."),
              [("Сего́дня воскресе́нье.", "Heute ist Sonntag.", "Lies den ersten Satz noch einmal."), ("Сего́дня понеде́льник.", "Heute ist Montag.", "Der erste Satz nennt einen anderen Tag.")]),
             ("Заче́м нужна́ ша́пка?", "Wozu braucht man den Hut?", ("Что́бы голова́ не перегре́лась.", "Damit der Kopf nicht zu heiß wird."),
              [("Что́бы не бы́ло хо́лодно.", "Damit es nicht kalt ist.", "In der Sauna friert niemand. Lies Opas Antwort."), ("Что́бы во́лосы бы́ли краси́вые.", "Damit die Haare schön sind.", "Um Schönheit geht es nicht. Es geht um die Hitze.")]),
             ("Что де́душка льёт на ка́мни?", "Was gießt Opa auf die Steine?", ("Он льёт во́ду.", "Er gießt Wasser."),
              [("Он льёт чай.", "Er gießt Tee.", "Tee trinkt man nach der Sauna am Tisch."), ("Он льёт квас.", "Er gießt Kwas.", "Kwas gibt es, aber hier nimmt Opa etwas anderes.")]),
             ("Куда́ пры́гает Андре́й?", "Wohin springt Andrej?", ("Он пры́гает в купе́ль.", "Er springt in den Bottich."),
              [("Он пры́гает на поло́к.", "Er springt auf die obere Bank.", "Oben ist es heiß. Er will sich abkühlen."), ("Он пры́гает под душ.", "Er springt unter die Dusche.", "Opa nennt das Gefäß mit kaltem Wasser.")]),
         ], ordnen=[2, 4, 6, 9, 11]),
    dict(id="kto", ru="Кто до́льше?", de="Wer hält länger durch?", zeichen="⏳", thema="Wettstreit: жа́рко, нельзя́, мо́жно",
         szenen=[
             dict(ru="Андре́й и де́душка сидя́т в пари́лке.", de="Andrej und Opa sitzen im Schwitzraum.", ort=dict(x=2.35, z=-1.5, auf=dict(x=0.9, y=1.0, z=-1.5)), figuren=dict(dedushka=dict(x=0.9, z=-1.8, ry=pi / 2, sitzt=True, beine=True), papa=dict(x=0.9, z=-1.2, ry=pi / 2, sitzt=True, beine=True, weg=False))),
             dict(ru="Дава́й, кто до́льше!", de="Los, wer hält länger durch!", wer="papa"),
             dict(ru="Хорошо́. Переверни́ часы́.", de="Gut. Dreh die Sanduhr um.", wer="dedushka", blick="pesochnye_chasy"),
             dict(ru="На термо́метре девяно́сто гра́дусов.", de="Das Thermometer zeigt neunzig Grad.", blick="termometr"),
             dict(ru="Че́рез три мину́ты Андре́ю жа́рко.", de="Nach drei Minuten ist Andrej heiß.", blick="skameyka"),
             dict(ru="Мне совсе́м не жа́рко!", de="Mir ist überhaupt nicht heiß!", wer="papa"),
             dict(ru="Ну да, ты кра́сный как помидо́р.", de="Na klar, du bist rot wie eine Tomate.", wer="dedushka"),
             dict(ru="Че́рез пять мину́т Андре́й бежи́т в душ.", de="Nach fünf Minuten läuft Andrej zur Dusche.", ort=dict(x=3.05, z=-1.15, auf=dict(x=3.25, y=1.1, z=-3.0)), figuren=dict(papa=dict(x=3.2, z=-2.8, ry=pi, sitzt=False, beine=False))),
             dict(ru="Де́душка сиди́т споко́йно.", de="Opa sitzt ruhig da.", blick="dedushka"),
             dict(ru="Че́рез мину́ту он то́же бежи́т.", de="Eine Minute später läuft auch er.", figuren=dict(dedushka=dict(x=3.4, z=-2.3, ry=0.4, sitzt=False, beine=False))),
             dict(ru="Нам обо́им бы́ло жа́рко, да?", de="Uns beiden war heiß, oder?", wer="papa"),
             dict(ru="Мне? Нет. Я про́сто захоте́л пить!", de="Mir? Nein. Ich habe bloß Durst bekommen!", wer="dedushka", blick="samovar"),
         ],
         fragen=[
             ("Ско́лько гра́дусов на термо́метре?", "Wie viel Grad zeigt das Thermometer?", ("Там девяно́сто гра́дусов.", "Dort sind neunzig Grad."),
              [("Там девятна́дцать гра́дусов.", "Dort sind neunzehn Grad.", "Das wäre kalt. девяно́сто klingt ähnlich, ist aber mehr."), ("Там сто гра́дусов.", "Dort sind hundert Grad.", "Hundert Grad nennt die Geschichte nicht.")]),
             ("Кому́ жа́рко че́рез три мину́ты?", "Wem ist nach drei Minuten heiß?", ("Андре́ю жа́рко.", "Andrej ist heiß."),
              [("Де́душке жа́рко.", "Opa ist heiß.", "Der Opa sitzt ruhig. Lies den fünften Satz."), ("Коту́ жа́рко.", "Dem Kater ist heiß.", "Der Kater sitzt im Vorraum und kommt nicht vor.")]),
             ("Куда́ бежи́т Андре́й?", "Wohin läuft Andrej?", ("Он бежи́т в душ.", "Er läuft zur Dusche."),
              [("Он бежи́т к самова́ру.", "Er läuft zum Samowar.", "Der Samowar kommt am Ende, und das ist Opas Grund."), ("Он бежи́т на у́лицу.", "Er läuft auf die Straße.", "Nach draußen läuft niemand. Er will kaltes Wasser.")]),
             ("Почему́ бежи́т де́душка?", "Warum läuft Opa?", ("Он говори́т, что хо́чет пить.", "Er sagt, er hat Durst."),
              [("Он говори́т, что ему́ жа́рко.", "Er sagt, ihm sei heiß.", "Das würde er nie zugeben. Lies seine letzte Antwort."), ("Он говори́т, что хо́чет спать.", "Er sagt, er will schlafen.", "Vom Schlafen ist nicht die Rede.")]),
         ], ordnen=[2, 3, 5, 8, 10]),
    dict(id="gost", ru="Гость и пра́вила", de="Der Gast und die Regeln", zeichen="🎓", thema="Was man darf, nicht darf und muss",
         szenen=[
             dict(ru="Лу́кас из Герма́нии впервы́е в ру́сской ба́не.", de="Lukas aus Deutschland ist zum ersten Mal in einer russischen Banja.", licht="abend", ort=dict(x=3.6, z=-2.75, auf=dict(x=3.6, y=1.2, z=-1.1)), figuren=dict(gost=dict(x=4.15, z=-1.1, ry=-2.82, weg=False), dedushka=dict(x=3.05, z=-1.1, ry=2.82, sitzt=False, beine=False))),
             dict(ru="Мо́жно мне в пари́лку с часа́ми?", de="Darf ich mit der Armbanduhr in den Schwitzraum?", wer="gost", ort=dict(x=3.6, z=-2.75, auf=dict(x=3.6, y=1.2, z=-1.1))),
             dict(ru="Нет, в пари́лку с часа́ми нельзя́.", de="Nein, mit Uhr darf man nicht in den Schwitzraum.", wer="dedushka", blick="pravila"),
             dict(ru="Лу́кас чита́ет пра́вила на стене́.", de="Lukas liest die Regeln an der Wand.", blick="pravila", figuren=dict(gost=dict(x=3.55, z=-0.7, ry=-pi / 2))),
             dict(ru="Что тако́е «ша́пка»? Мне ну́жен шарф?", de="Was ist „ша́пка“? Brauche ich einen Schal?", wer="gost"),
             dict(ru="Нет, то́лько ша́пка. И полоте́нце.", de="Nein, nur ein Hut. Und ein Handtuch.", wer="dedushka", blick="polotentse"),
             dict(ru="Лу́кас берёт ша́пку и идёт в пари́лку.", de="Lukas nimmt den Hut und geht in den Schwitzraum.", blick="shapka", figuren=dict(gost=dict(x=1.6, z=-1.7, ry=-pi / 2))),
             dict(ru="Ой, мне тепло́… О́чень тепло́!", de="Oh, mir ist warm… Sehr warm!", wer="gost"),
             dict(ru="Ему́ жа́рко. Пора́ в холо́дную во́ду.", de="Ihm ist heiß. Zeit für das kalte Wasser.", wer="dedushka", ort=dict(x=3.45, z=-0.3, auf=dict(x=3.65, y=1.4, z=-2.5)), figuren=dict(gost=dict(x=3.95, z=-2.6, ry=1.4), dedushka=dict(x=3.15, z=-1.8, ry=0.21, sitzt=False, beine=False))),
             dict(ru="По́сле купе́ли они́ пьют чай с мёдом.", de="Nach dem Bottich trinken sie Tee mit Honig.", ort=dict(x=3.55, z=-0.25, auf=dict(x=3.55, y=1.15, z=-1.9)), figuren=dict(gost=dict(x=2.95, z=-1.85, ry=0.5), dedushka=dict(x=4.1, z=-1.75, ry=-0.4, sitzt=False, beine=False))),
             dict(ru="Де́душка говори́т: «С лёгким па́ром!»", de="Opa sagt: „Wohl bekomm's!“", wer="dedushka", ort=dict(x=3.5, z=-0.15, auf=dict(x=3.5, y=1.3, z=-1.5)), figuren=dict(dedushka=dict(x=3.9, z=-1.35, ry=-0.3, sitzt=False, beine=False), gost=dict(x=3.1, z=-1.4, ry=0.3))),
             dict(ru="Лу́кас отвеча́ет: «Спаси́бо, и вам!»", de="Lukas antwortet: „Danke, Ihnen auch!“", wer="gost"),
         ],
         fragen=[
             ("Отку́да Лу́кас?", "Woher kommt Lukas?", ("Он из Герма́нии.", "Er ist aus Deutschland."),
              [("Он из Москвы́.", "Er ist aus Moskau.", "Er kennt die Banja nicht. Der erste Satz sagt, woher er kommt."), ("Он из А́нглии.", "Er ist aus England.", "Lies den ersten Satz.")]),
             ("С чем нельзя́ в пари́лку?", "Womit darf man nicht in den Schwitzraum?", ("С часа́ми нельзя́.", "Mit Uhr darf man nicht."),
              [("С полоте́нцем нельзя́.", "Mit Handtuch darf man nicht.", "Das Handtuch soll man sogar mitnehmen."), ("С ша́пкой нельзя́.", "Mit Hut darf man nicht.", "Den Hut braucht man gerade.")]),
             ("Что ну́жно взять в пари́лку?", "Was muss man in den Schwitzraum mitnehmen?", ("Ша́пку и полоте́нце.", "Einen Hut und ein Handtuch."),
              [("Шарф и ша́пку.", "Einen Schal und einen Hut.", "Der Schal ist Lukas' Missverständnis."), ("То́лько ве́ник.", "Nur den Birkenquast.", "Vom Quast spricht der Opa hier nicht.")]),
             ("Что пьют они́ по́сле купе́ли?", "Was trinken sie nach dem Bottich?", ("Они́ пьют чай с мёдом.", "Sie trinken Tee mit Honig."),
              [("Они́ пьют квас.", "Sie trinken Kwas.", "Kwas steht auch da, aber nicht in diesem Satz."), ("Они́ пьют ко́фе.", "Sie trinken Kaffee.", "Von Kaffee ist nirgends die Rede.")]),
         ], ordnen=[2, 4, 7, 9, 10]),
]

AUFTRAG = dict(stufe="Banja vorbereiten", titel="Помоги́ в ба́не", text="Opa macht die Banja. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Подле́й воды́ на ка́мни!", de="Gieß Wasser auf die Steine!", ziel="kamni", hinweis="на ка́мни – Akkusativ, denn wohin? Sie liegen auf dem Ofen.", danach=("Пш-ш! Хоро́ший пар!", "Pschsch! Guter Dampf!"), falsch=dict(pech="Fast! Die Steine liegen oben auf dem Ofen.")),
    dict(ru="Дай мне ковш!", de="Gib mir die Kelle!", ziel="kovsh", hinweis="Sie liegt am Boden beim Eimer.", danach=("Спаси́бо, сейча́с налью́.", "Danke, gleich gieße ich."), falsch=dict(vedro="Das ist der Eimer. Die Kelle hat einen Stiel.")),
    dict(ru="Где ведро́ с водо́й?", de="Wo ist der Eimer mit Wasser?", ziel="vedro", hinweis="Aus Holz, vor dem Ofen.", danach=("Вот он, по́лный воды́.", "Da ist er, voll Wasser."), falsch=dict(kupel="Das ist der große Bottich. Der Eimer ist klein.")),
    dict(ru="Возьми́ ве́ник!", de="Nimm den Birkenquast!", ziel="venik", hinweis="Ein Bündel Birkenzweige mit Blättern.", danach=("Сейча́с попа́римся!", "Jetzt quästen wir uns!"), falsch=dict(mochalka="Das ist der Schwamm.")),
    dict(ru="Наде́нь ша́пку!", de="Setz den Hut auf!", ziel="shapka", hinweis="Er liegt oben auf der Bank.", danach=("Голова́ не перегре́ется.", "So wird der Kopf nicht zu heiß."), falsch=dict(polotentse="Das Handtuch ist kein Hut.")),
    dict(ru="Посмотри́ на термо́метр.", de="Schau auf das Thermometer.", ziel="termometr", hinweis="Rund, mit Zahlen.", danach=("Уже́ девяно́сто гра́дусов!", "Schon neunzig Grad!"), falsch=dict(pesochnye_chasy="Das ist die Sanduhr. Sie misst die Zeit, nicht die Wärme.")),
    dict(ru="Переверни́ песо́чные часы́.", de="Dreh die Sanduhr um.", ziel="pesochnye_chasy", hinweis="Sie steht auf einem kleinen Brett an der Trennwand.", danach=("Тепе́рь у нас пять мину́т.", "Jetzt haben wir fünf Minuten."), falsch=dict(termometr="Das zeigt die Temperatur, nicht die Zeit.")),
    dict(ru="Возьми́ чи́стое полоте́нце.", de="Nimm ein sauberes Handtuch.", ziel="polotentse", hinweis="Gerollt auf dem Brett im Vorraum oder auf der Bank in der Kabine.", danach=("Спаси́бо, положу́ на поло́к.", "Danke, ich lege es auf die Bank."), falsch=dict(khalat="Der Bademantel hängt am Haken. Gesucht ist das Handtuch.")),
    dict(ru="Прими́ душ!", de="Dusch dich!", ziel="dush", hinweis="Oben ein Duschkopf an der Wand.", danach=("Тепе́рь ты чи́стый.", "Jetzt bist du sauber."), falsch=dict(kupel="Das ist der Bottich zum Eintauchen.")),
    dict(ru="Пры́гай в купе́ль!", de="Spring in den Bottich!", ziel="kupel", hinweis="в купе́ль – Akkusativ, denn wohin? Das große runde Gefäß mit Wasser.", danach=("Бр-р! Вот э́то да!", "Brr! Was für ein Ding!"), falsch=dict(dush="Gesucht ist der Bottich, nicht die Dusche.", vedro="In den Eimer passt man nicht.")),
    dict(ru="Наде́нь хала́т.", de="Zieh den Bademantel an.", ziel="khalat", hinweis="Er hängt am Haken an der Südwand.", danach=("Как прия́тно и тепло́!", "Wie angenehm und warm!"), falsch=dict(polotentse="Das Handtuch ist kein Mantel.")),
    dict(ru="Нале́й чай из самова́ра.", de="Gieß Tee aus dem Samowar ein.", ziel="samovar", hinweis="Glänzend, auf dem Tisch.", danach=("Како́й арома́т!", "Was für ein Duft!"), falsch=dict(kvas="Das ist der Krug mit Kwas. Tee kommt aus dem Samowar.")),
    dict(ru="Пода́й мне ча́шку!", de="Reich mir eine Tasse!", ziel="chashka", hinweis="Klein, weiß, mit Henkel.", danach=("Благодарю́!", "Vielen Dank!"), falsch=dict(tazik="Das ist die Waschschüssel.")),
    dict(ru="Где мои́ та́почки?", de="Wo sind meine Hausschuhe?", ziel="tapochki", hinweis="Unter der Bank im Vorraum.", danach=("Нашёл! Спаси́бо.", "Gefunden! Danke."), falsch=dict(kovrik="Das ist der Vorleger. Die Hausschuhe zieht man an.")),
])

REGEL_DAT = ("<p><b>Empfindungen mit dem Dativ:</b> Im Russischen sagt man nicht „ich bin heiß“, sondern <b>мне жа́рко</b> – „mir ist heiß“. Ebenso: <b>мне на́до</b> (ich muss), <b>мне нельзя́</b> (ich darf nicht), <b>мне мо́жно</b> (ich darf).</p>"
             "<table><tr><th>wer?</th><th>mir ist …</th></tr><tr><td>я</td><td><b>мне</b></td></tr><tr><td>ты</td><td><b>тебе́</b></td></tr><tr><td>он</td><td><b>ему́</b></td></tr>"
             "<tr><td>она́</td><td><b>ей</b></td></tr><tr><td>мы</td><td><b>нам</b></td></tr><tr><td>вы</td><td><b>вам</b></td></tr><tr><td>они́</td><td><b>им</b></td></tr></table>"
             "<p>Grad: <b>1 гра́дус, 2 гра́дуса, 5 гра́дусов</b>.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="dativ", titel="Mir ist heiß", zeichen="🥵", art="luecke", regel=REGEL_DAT, runde=8, aufgaben=[
        _l("… жа́рко.", "Mir ist heiß.", "Мне", "Wem ist heiß? Dativ: я → мне.", ("Я", "ich", "жа́рко sagt man nicht mit я. Die Person steht im Dativ."), ("Меня́", "mich", "Das ist Genitiv/Akkusativ. Hier: Dativ.")),
        _l("Де́душка, … не хо́лодно?", "Opa, ist dir nicht kalt?", "тебе́", "Wem ist kalt? Dativ: ты → тебе́.", ("ты", "du", "Bei хо́лодно steht die Person nicht im Nominativ."), ("тебя́", "dich", "Das ist Genitiv/Akkusativ. Hier: Dativ."), blick="dedushka"),
        _l("Лу́кас из Герма́нии. … на́до снять часы́.", "Lukas ist aus Deutschland. Er muss die Uhr abnehmen.", "Ему́", "Wer muss? Dativ: он → ему́ (bei на́до).", ("Он", "er", "Mit на́до steht die Person im Dativ."), ("Его́", "ihn", "Das ist Akkusativ. на́до verlangt den Dativ."), blick="pesochnye_chasy"),
        _l("Ма́ме жа́рко, и … на́до в душ.", "Mama ist heiß, und sie muss duschen gehen.", "ей", "она́ → ей (Dativ).", ("она́", "sie (Nominativ)", "Mit на́до steht der Dativ."), ("её", "sie / ihr (Besitz)", "её ist Akkusativ oder „ihr“ als Besitz. Dativ: ей."), blick="dush"),
        _l("… нельзя́ сиде́ть в пари́лке два часа́.", "Wir dürfen nicht zwei Stunden im Schwitzraum sitzen.", "Нам", "нельзя́ + Dativ: мы → нам.", ("Мы", "wir", "Bei нельзя́ steht der Dativ."), ("Нас", "uns (Akkusativ)", "Das ist Akkusativ/Genitiv. Hier: Dativ."), blick="polok"),
        _l("Де́ти в купе́ли, и … ве́село.", "Die Kinder sind im Bottich, und ihnen ist es lustig.", "им", "они́ → им (Dativ).", ("они́", "sie (Nominativ)", "ве́село mit Dativ: wem ist es lustig?"), ("их", "sie / ihr (Besitz)", "их ist Akkusativ/Genitiv. Hier: Dativ."), blick="kupel"),
        _l("… мо́жно ещё ча́шку?", "Darf ich noch eine Tasse bekommen?", "Мне", "мо́жно + Dativ: wem ist erlaubt?", ("Я", "ich", "Die Person steht bei мо́жно im Dativ."), ("Мой", "mein", "мой heißt „mein“. Gefragt ist: wem?"), blick="chashka"),
        _l("Андре́ю хо́лодно, ему́ ну́жен …", "Andrej ist kalt, er braucht den Bademantel.", "хала́т", "ну́жен + Nominativ: das, was man braucht, ist Subjekt.", ("хала́та", "des Bademantels", "Das Gebrauchte steht im Nominativ, nicht im Genitiv."), ("хала́ту", "dem Bademantel", "Der Dativ steht bei der Person, nicht beim Ding."), blick="khalat"),
        _l("В пари́лке сто два …", "Im Schwitzraum sind hundertzwei Grad.", "гра́дуса", "Endet die Zahl auf два: Genitiv Einzahl гра́дуса.", ("гра́дус", "Grad (Einzahl)", "гра́дус steht nach 1, 21, 101."), ("гра́дусов", "Grad (Genitiv Mehrzahl)", "гра́дусов steht nach 5 bis 20, 25 …"), blick="termometr"),
        _l("За окно́м ми́нус пять …", "Draußen sind minus fünf Grad.", "гра́дусов", "Nach пять steht der Genitiv Mehrzahl.", ("гра́дуса", "Grad (Genitiv Einzahl)", "гра́дуса steht nach 2, 3, 4."), ("гра́дус", "Grad (Einzahl)", "гра́дус steht nach 1."), blick="okno"),
    ]),
    dict(id="banya", titel="Sätze in der Banja", zeichen="🧩", art="bauen", runde=7,
         regel="<p>Die Person steht oft vorn im <b>Dativ</b>: <b>Мне жа́рко. Ему́ на́до в душ.</b> Ein Subjekt gibt es nicht.</p>", aufgaben=[
        dict(ru="Мне о́чень жа́рко.", de="Mir ist sehr heiß.", dazu=["я"], auch=["О́чень жа́рко мне.", "Мне жа́рко о́чень."], erkl="мне – Dativ, denn wem ist heiß?"),
        dict(ru="Де́душке всегда́ тепло́.", de="Opa ist immer warm.", dazu=["де́душка"], auch=["Всегда́ де́душке тепло́."], erkl="де́душке – Dativ. Endung -а → -е."),
        dict(ru="Нам на́до в душ.", de="Wir müssen duschen.", dazu=["мы"], auch=["В душ нам на́до."], erkl="нам – Dativ, denn на́до verlangt ihn. в душ – wohin?"),
        dict(ru="Тебе́ нельзя́ пры́гать в купе́ль.", de="Du darfst nicht in den Bottich springen.", dazu=["ты"], auch=["В купе́ль тебе́ нельзя́ пры́гать."], erkl="тебе́ – Dativ. нельзя́ + Infinitiv = man darf nicht."),
        dict(ru="Ему́ мо́жно ча́шку ча́я.", de="Er darf eine Tasse Tee haben.", dazu=["он"], auch=["Ча́шку ча́я ему́ мо́жно."], erkl="ему́ – Dativ. ча́шку – Akkusativ, denn was?"),
        dict(ru="На термо́метре девяно́сто гра́дусов.", de="Das Thermometer zeigt neunzig Grad.", dazu=["гра́дуса"], auch=["Девяно́сто гра́дусов на термо́метре."], erkl="Nach девяно́сто steht гра́дусов (Genitiv Mehrzahl)."),
        dict(ru="Вода́ в купе́ли о́чень холо́дная.", de="Das Wasser im Bottich ist sehr kalt.", dazu=["холо́дный"], auch=["В купе́ли вода́ о́чень холо́дная."], erkl="холо́дная – weiblich, denn вода́."),
        dict(ru="Ей на́до снять часы́.", de="Sie muss die Uhr abnehmen.", dazu=["она́"], auch=["Ей на́до часы́ снять."], erkl="ей – Dativ. часы́ – Akkusativ, denn was?"),
    ]),
    dict(id="paare", titel="Heiß und kalt", zeichen="🌡️", art="paare", runde=3,
         regel="<p>Tippe links das russische und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Wie fühlt man sich?", paare=[["мне жа́рко", "mir ist heiß"], ["мне тепло́", "mir ist warm"], ["мне хо́лодно", "mir ist kalt"], ["мне ве́село", "mir ist lustig zumute"], ["мне ску́чно", "mir ist langweilig"]]),
        dict(titel="Erlaubt oder nicht?", paare=[["мо́жно", "man darf"], ["нельзя́", "man darf nicht"], ["на́до", "man muss"], ["пора́", "es ist Zeit"]]),
        dict(titel="In der Banja", paare=[["пар", "der Dampf"], ["пари́лка", "der Schwitzraum"], ["па́риться", "schwitzen (in der Banja)"], ["ве́ник", "der Birkenquast"], ["купе́ль", "der Tauchbottich"], ["квас", "der Kwas"]]),
        dict(titel="Glückwünsche", paare=[["С лёгким па́ром!", "Wohl bekomm's (nach dem Bad)!"], ["На здоро́вье!", "Bitte sehr! (beim Essen)"], ["Прия́тного аппети́та!", "Guten Appetit!"], ["Будь здоро́в!", "Gesundheit!"]]),
    ]),
]
