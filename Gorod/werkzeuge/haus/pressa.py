"""Pressesaal (пресс-центр): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Grammatik: indirekte Rede (что, ли, когда́, где).
Raum: werkzeuge/haus_blender/pressa.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py pressa · alle Figuren erfunden"""
from math import pi

ZIMMER = dict(titel=("Пресс-це́нтр", "Pressesaal"), praep="в", hin=("Я иду́ в пресс-це́нтр.", "Ich gehe ins Pressezentrum."),
              laden="Die Mikrofone werden geprüft …", farbe="#1d4f96", nebenan=["kreml", "dvorets"],
              hinweis="Schau dich im Pressesaal um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("mikrofon", "микрофо́н", "das Mikrofon", "m", "Па́вел говори́т в микрофо́н.", "Pawel spricht ins Mikrofon.", "в микрофо́н – Akkusativ, denn wohin (spricht man)? Männlich und unbelebt: wie im Nominativ."),
    ("kamera", "ка́мера", "die Kamera", "f", "Ка́мера стои́т на штати́ве.", "Die Kamera steht auf dem Stativ.", "на штати́ве – Präpositiv, denn wo? Endung -е."),
    ("ekran", "экра́н", "die Leinwand", "m", "На экра́не напи́сано: «Ито́ги го́да».", "Auf der Leinwand steht: „Bilanz des Jahres“.", "на экра́не – Präpositiv, denn wo? го́да – Genitiv, denn wessen Bilanz?"),
    ("stsena", "сце́на", "die Bühne", "f", "Стол стои́т на сце́не.", "Der Tisch steht auf der Bühne.", "на сце́не – Präpositiv, denn wo? Endung -а → -е."),
    ("stul", "стул", "der Stuhl", "m", "Журнали́сты сидя́т на сту́льях.", "Die Journalisten sitzen auf Stühlen.", "на сту́льях – Präpositiv Mehrzahl, denn wo? стул → сту́лья."),
    ("stol", "стол", "der Tisch", "m", "На столе́ стоя́т буты́лки с водо́й.", "Auf dem Tisch stehen Wasserflaschen.", "на столе́ – Präpositiv, denn wo? с водо́й – Instrumental, denn womit?"),
    ("noutbuk", "ноутбу́к", "der Laptop", "m", "Она́ пи́шет статью́ на ноутбу́ке.", "Sie schreibt den Artikel am Laptop.", "на ноутбу́ке – Präpositiv, denn worauf/womit (am Gerät). статью́ – Akkusativ, denn was?"),
    ("bloknot", "блокно́т", "der Notizblock", "m", "Он запи́сывает отве́т в блокно́т.", "Er schreibt die Antwort in den Block.", "в блокно́т – Akkusativ, denn wohin? отве́т – Akkusativ, denn was?"),
    ("diktofon", "диктофо́н", "das Diktiergerät", "m", "Диктофо́н лежи́т ря́дом с блокно́том.", "Das Diktiergerät liegt neben dem Block.", "ря́дом с блокно́том – Instrumental, denn с (mit, neben) verlangt ihn."),
    ("naushniki", "нау́шники", "die Kopfhörer", "pl", "Перево́дчик надева́ет нау́шники.", "Der Dolmetscher setzt die Kopfhörer auf.", "нау́шники – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ."),
    ("prozhektor", "проже́ктор", "der Scheinwerfer", "m", "Проже́ктор све́тит на сце́ну.", "Der Scheinwerfer leuchtet auf die Bühne.", "на сце́ну – Akkusativ, denn wohin? Endung -а → -у."),
    ("tribuna", "трибу́на", "das Rednerpult", "f", "Веду́щая стои́т за трибу́ной.", "Die Moderatorin steht hinter dem Pult.", "за трибу́ной – Instrumental, denn за (hinter) bei „wo?“."),
    ("vopros", "вопро́с", "die Frage", "m", "У меня́ есть вопро́с.", "Ich habe eine Frage.", "у меня́ есть – „ich habe“: меня́ ist Genitiv nach у."),
    ("flag", "флаг", "die Flagge", "m", "Флаг стои́т у стены́.", "Die Flagge steht an der Wand.", "у стены́ – Genitiv, denn у (bei, an) verlangt ihn: стена́ → стены́."),
    ("zhurnalist", "журнали́ст", "der Journalist", "m", "Журнали́ст задаёт вопро́с.", "Der Journalist stellt eine Frage.", "вопро́с – Akkusativ, denn was stellt er?"),
    ("operator", "опера́тор", "der Kameramann", "m", "Опера́тор снима́ет пресс-конфере́нцию.", "Der Kameramann filmt die Pressekonferenz.", "пресс-конфере́нцию – Akkusativ, denn was? Endung -ия → -ию."),
    ("vedushchaya", "веду́щая", "die Moderatorin", "f", "Веду́щая даёт сло́во Па́влу.", "Die Moderatorin erteilt Pawel das Wort.", "сло́во – Akkusativ, denn was? Па́влу – Dativ, denn wem? веду́щая ist wie ein Adjektiv gebeugt."),
]

U = [
    ("zhurnalistka", "журнали́стка", "die Journalistin", "f", "Журнали́стка слу́шает отве́т.", "Die Journalistin hört die Antwort.", "отве́т – Akkusativ, denn was?"),
    ("kabina", "каби́на перево́дчика", "die Dolmetscherkabine", "f", "Перево́дчик сиди́т в каби́не.", "Der Dolmetscher sitzt in der Kabine.", "в каби́не – Präpositiv, denn wo? перево́дчика – Genitiv, denn wessen Kabine?"),
    ("shtativ", "штати́в", "das Stativ", "m", "Ка́мера стои́т на штати́ве.", "Die Kamera steht auf dem Stativ.", "на штати́ве – Präpositiv, denn wo?"),
    ("pult", "пульт", "das Mischpult", "m", "Те́хник сиди́т за пу́льтом.", "Der Techniker sitzt am Mischpult.", "за пу́льтом – Instrumental, denn за (hinter, an) bei „wo?“."),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают три часа́.", "Die Uhr zeigt drei Uhr.", "часы́ gibt es nur in der Mehrzahl. три часа́ – nach три steht der Genitiv Einzahl."),
    ("butylka", "буты́лка", "die Flasche", "f", "Буты́лка воды́ стои́т на столе́.", "Eine Flasche Wasser steht auf dem Tisch.", "воды́ – Genitiv, denn Flasche wovon? Endung -а → -ы."),
    ("stakan", "стака́н", "das Trinkglas", "m", "Она́ налива́ет во́ду в стака́н.", "Sie gießt Wasser ins Glas.", "во́ду – Akkusativ, denn was? в стака́н – Akkusativ, denn wohin?"),
    ("beydzh", "бе́йдж", "das Namensschild (Ausweis)", "m", "У ка́ждого журнали́ста есть бе́йдж.", "Jeder Journalist hat einen Ausweis.", "у ка́ждого журнали́ста – Genitiv nach у: „jeder Journalist hat“."),
    ("ruchka", "ру́чка", "der Kugelschreiber", "f", "Ру́чка лежи́т на блокно́те.", "Der Stift liegt auf dem Block.", "на блокно́те – Präpositiv, denn wo?"),
    ("kabel", "ка́бель", "das Kabel", "m", "Ка́бель лежи́т на полу́.", "Das Kabel liegt auf dem Boden.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("nadpis", "на́дпись", "die Aufschrift", "f", "На стене́ кру́пная на́дпись «Пресс-це́нтр».", "An der Wand ist eine große Aufschrift „Pressezentrum“.", "на стене́ – Präpositiv, denn wo? на́дпись ist weiblich, deshalb кру́пная."),
    ("stend", "пресс-волл", "die Pressewand", "m", "Стол стои́т пе́ред пресс-во́ллом.", "Der Tisch steht vor der Pressewand.", "пе́ред пресс-во́ллом – Instrumental, denn пе́ред (vor) verlangt ihn."),
    ("kolonka", "коло́нка", "der Lautsprecher", "f", "Из коло́нки слы́шен го́лос.", "Aus dem Lautsprecher hört man eine Stimme.", "из коло́нки – Genitiv, denn из (aus) verlangt ihn. слы́шен – Kurzform: ist zu hören."),
    ("balka", "фе́рма для све́та", "der Lichtträger", "f", "Проже́кторы вися́т на фе́рме.", "Die Scheinwerfer hängen am Träger.", "на фе́рме – Präpositiv, denn wo? для све́та – Genitiv nach для."),
    ("bumagi", "бума́ги", "die Papiere", "pl", "На столе́ лежа́т бума́ги веду́щей.", "Auf dem Tisch liegen die Papiere der Moderatorin.", "веду́щей – Genitiv, denn wessen Papiere?"),
    ("tablichka", "табли́чка", "das Namensschild (Tisch)", "f", "На табли́чке напи́сано «Веду́щая».", "Auf dem Schild steht „Moderatorin“.", "на табли́чке – Präpositiv, denn wo?"),
    ("kreslo", "кре́сло", "der Sessel", "n", "Веду́щая сиди́т в кре́сле.", "Die Moderatorin sitzt im Sessel.", "в кре́сле – Präpositiv, denn wo? Endung -о → -е."),
    ("sumka", "су́мка", "die Tasche", "f", "Су́мка опера́тора стои́т на полу́.", "Die Tasche des Kameramanns steht auf dem Boden.", "опера́тора – Genitiv, denn wessen Tasche?"),
    ("gazeta", "газе́та", "die Zeitung", "f", "Он чита́ет газе́ту.", "Er liest die Zeitung.", "газе́ту – Akkusativ, denn was? Endung -а → -у."),
    ("stolik", "сто́лик", "das Tischchen", "m", "Ноутбу́к стои́т на сто́лике.", "Der Laptop steht auf dem Tischchen.", "на сто́лике – Präpositiv, denn wo?"),
    ("ventilyatsiya", "вентиля́ция", "die Lüftung", "f", "Вентиля́ция рабо́тает ти́хо.", "Die Lüftung läuft leise.", "вентиля́ция steht im Nominativ: wer arbeitet?"),
    ("ognetushitel", "огнетуши́тель", "der Feuerlöscher", "m", "Огнетуши́тель виси́т на стене́.", "Der Feuerlöscher hängt an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("urna", "у́рна", "der Abfalleimer", "f", "Бума́гу бро́сь в у́рну.", "Wirf das Papier in den Eimer.", "в у́рну – Akkusativ, denn wohin? бума́гу – Akkusativ, denn was?"),
    ("plakat", "объявле́ние", "der Aushang", "n", "На объявле́нии пра́вила для журнали́стов.", "Auf dem Aushang stehen Regeln für Journalisten.", "на объявле́нии – Präpositiv; Wörter auf -ие bekommen -ии. для журнали́стов – Genitiv Mehrzahl."),
    ("svetilnik", "свети́льник", "die Deckenlampe", "m", "Свети́льник гори́т на потолке́.", "Die Deckenlampe leuchtet an der Decke.", "на потолке́ – Präpositiv, denn wo?"),
    ("kovrolin", "ковроли́н", "der Teppichboden", "m", "Ковроли́н се́рый.", "Der Teppichboden ist grau.", "männlich: се́рый ковроли́н."),
    ("stena", "стена́", "die Wand", "f", "На стене́ виси́т объявле́ние.", "An der Wand hängt ein Aushang.", "на стене́ – Präpositiv, denn wo? Endung -а → -е."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Ла́мпы вися́т на потолке́.", "Die Lampen hängen an der Decke.", "на потолке́ – Präpositiv, denn wo? Das о fällt aus: потоло́к → потолке́."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус чёрный.", "Die Fußleiste ist schwarz.", "männlich: чёрный пли́нтус."),
    ("dver", "дверь", "die Tür", "f", "Закро́йте, пожа́луйста, дверь.", "Machen Sie bitte die Tür zu.", "дверь – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у verlangt ihn."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Ноутбу́к включён в розе́тку.", "Der Laptop steckt in der Steckdose.", "в розе́тку – Akkusativ, denn wohin (eingesteckt)? включён – Kurzform."),
]

RAUM = dict(
    start=dict(x=5.5, z=-0.9, dreh=0, neig=-0.06), boden="kovrolin",
    orte=[dict(ru="Весь зал", de="ganzer Saal"), dict(ru="Сце́на", de="Bühne", x=4.6, z=-5.6, dreh=0, neig=-0.08),
          dict(ru="Ка́меры", de="Kameras", x=3.6, z=-1.6, dreh=pi / 2, neig=-0.1), dict(ru="Пульт и стол", de="Mischpult und Pressetisch", x=7.0, z=-2.0, dreh=-pi / 2 - 0.5, neig=-0.4),
          dict(ru="Каби́на", de="Dolmetscherkabine", x=2.4, z=-4.55, dreh=pi / 2, neig=-0.15)],
    helligkeit=2.2, spiegel=[5.5, 1.5, -4.5],
    figuren=dict(
        vedushchaya=dict(name="Ири́на", stimme="weiblich", frau=True, haar="#5a3a24", oben="#8f2f3a", hose="#23262d", x=6.55, z=-7.95, ry=0, podest=0.3),
        zhurnalist=dict(name="Па́вел", stimme="maennlich", haar="#3a2a20", oben="#4a6078", hose="#2f333a", x=5.2, z=-4.3, ry=pi),
        zhurnalistka=dict(name="А́нна", stimme="weiblich", frau=True, haar="#2c2420", oben="#b0674a", hose="#3a4a5f", x=3.15, z=-3.7, ry=pi, sitzt=True, beine=True, podest=0.01),
        operator=dict(name="И́горь", stimme="maennlich", haar="#4a3424", oben="#4a5a46", hose="#2c3038", x=0.85, z=-1.5, ry=2.41)),
)

GESCHICHTEN = [
    dict(id="mikrofon", ru="Микрофо́н не рабо́тает", de="Das Mikrofon geht nicht", zeichen="🎙️", thema="Weitersagen: что, ли, где",
         szenen=[
             dict(ru="В пресс-це́нтре начина́ется пресс-конфере́нция.", de="Im Pressezentrum beginnt die Pressekonferenz.", blick="stsena", ort=0, figuren=dict(zhurnalist=dict(x=5.2, z=-4.3, ry=pi), vedushchaya=dict(x=6.55, z=-7.95, ry=0, podest=0.3))),
             dict(ru="Веду́щая даёт сло́во Па́влу.", de="Die Moderatorin erteilt Pawel das Wort.", blick="vedushchaya"),
             dict(ru="Па́вел берёт микрофо́н и встаёт.", de="Pawel nimmt das Mikrofon und steht auf.", blick="zhurnalist"),
             dict(ru="Он говори́т, но его́ никто́ не слы́шит.", de="Er spricht, aber niemand hört ihn.", blick="zhurnalist"),
             dict(ru="Повтори́те, пожа́луйста! Вас не слы́шно.", de="Wiederholen Sie bitte! Man hört Sie nicht.", wer="vedushchaya"),
             dict(ru="Па́вел говори́т, что микрофо́н не рабо́тает.", de="Pawel sagt, dass das Mikrofon nicht geht.", blick="zhurnalist"),
             dict(ru="А́нна спра́шивает, включён ли он.", de="Anna fragt, ob es eingeschaltet ist.", blick="zhurnalistka"),
             dict(ru="Ой! Нет, я его́ не включи́л.", de="Oh! Nein, ich habe es nicht eingeschaltet.", wer="zhurnalist"),
             dict(ru="Опера́тор смеётся за ка́мерой.", de="Der Kameramann lacht hinter der Kamera.", blick="operator", figuren=dict(operator=dict(x=0.85, z=-1.5, ry=2.41))),
             dict(ru="Па́вел нажима́ет кно́пку и говори́т гро́мко.", de="Pawel drückt den Knopf und spricht laut.", blick="zhurnalist"),
             dict(ru="Скажи́те, пожа́луйста, где здесь столо́вая?", de="Sagen Sie bitte, wo ist hier die Kantine?", wer="zhurnalist"),
             dict(ru="Весь зал смеётся: э́то пе́рвый вопро́с дня!", de="Der ganze Saal lacht: Das ist die erste Frage des Tages!", blick="stsena", ort=dict(x=4.6, z=-5.8, dreh=pi, neig=-0.08)),
         ],
         fragen=[
             ("Что случи́лось с микрофо́ном?", "Was war mit dem Mikrofon los?", ("Он был не включён.", "Es war nicht eingeschaltet."),
              [("Он слома́лся.", "Es ist kaputtgegangen.", "Pawel gibt selbst zu, was er vergessen hat."), ("Его́ не́ было в за́ле.", "Es war nicht im Saal.", "Pawel nimmt das Mikrofon doch in die Hand.")]),
             ("Что спра́шивает А́нна?", "Was fragt Anna?", ("Включён ли микрофо́н.", "Ob das Mikrofon eingeschaltet ist."),
              [("Где микрофо́н.", "Wo das Mikrofon ist.", "Wo es ist, weiß jeder: Pawel hält es."), ("Ско́лько вре́мени.", "Wie spät es ist.", "Die Uhr kommt nicht vor.")]),
             ("Кто смеётся за ка́мерой?", "Wer lacht hinter der Kamera?", ("Опера́тор.", "Der Kameramann."),
              [("Веду́щая.", "Die Moderatorin.", "Die Moderatorin steht am Pult, nicht an der Kamera."), ("Перево́дчик.", "Der Dolmetscher.", "Vom Dolmetscher ist nicht die Rede.")]),
             ("Како́й вопро́с задаёт Па́вел?", "Welche Frage stellt Pawel?", ("Где здесь столо́вая?", "Wo ist hier die Kantine?"),
              [("Когда́ нача́ло?", "Wann ist Beginn?", "Begonnen hat es doch schon. Er hat wohl Hunger."), ("Где вы́ход?", "Wo ist der Ausgang?", "Er will noch bleiben, aber etwas essen.")]),
         ], ordnen=[2, 4, 7, 10, 11]),
]

AUFTRAG = dict(stufe="Vor der Konferenz", titel="Подгото́вка в пресс-це́нтре", text="Irina bereitet die Pressekonferenz vor. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Прове́рьте микрофо́н на столе́.", de="Prüfen Sie das Mikrofon auf dem Tisch.", ziel="mikrofon", hinweis="Ein schwarzer Kopf an einem gebogenen Stiel.", danach=("Раз, два, три. Слы́шно!", "Eins, zwei, drei. Man hört!"), falsch=dict(kolonka="Das ist der Lautsprecher. Ins Mikrofon spricht man.")),
    dict(ru="Покажи́те, где стои́т ка́мера.", de="Zeigen Sie, wo die Kamera steht.", ziel="kamera", hinweis="Sie steht hinten auf einem Stativ.", danach=("Ка́мера гото́ва.", "Die Kamera ist bereit."), falsch=dict(prozhektor="Das ist der Scheinwerfer. Die Kamera filmt.", shtativ="Das ist das Stativ. Gesucht ist die Kamera darauf.")),
    dict(ru="Посмотри́те на экра́н.", de="Sehen Sie auf die Leinwand.", ziel="ekran", hinweis="Die große helle Fläche hinten rechts.", danach=("Там напи́сано «Ито́ги го́да».", "Dort steht „Bilanz des Jahres“."), falsch=dict(stend="Das ist die blaue Pressewand. Die Leinwand ist hell.")),
    dict(ru="Возьми́те нау́шники для перево́да.", de="Nehmen Sie die Kopfhörer für die Übersetzung.", ziel="naushniki", hinweis="Sie liegen in der Kabine und am Mischpult.", danach=("Тепе́рь слы́шно перево́д.", "Jetzt hört man die Übersetzung."), falsch=dict(kolonka="Das ist der Lautsprecher. Die Kopfhörer setzt man auf den Kopf.")),
    dict(ru="Запиши́те э́то в блокно́т.", de="Schreiben Sie das in den Block.", ziel="bloknot", hinweis="Er liegt auf dem Tischchen neben der Tür.", danach=("Всё запи́сано.", "Alles ist notiert."), falsch=dict(noutbuk="Das ist der Laptop. Gesucht ist der Block aus Papier.", gazeta="Das ist die Zeitung.")),
    dict(ru="Включи́те диктофо́н.", de="Schalten Sie das Diktiergerät ein.", ziel="diktofon", hinweis="Ein kleines schwarzes Gerät neben dem Block.", danach=("За́пись пошла́.", "Die Aufnahme läuft."), falsch=dict(beydzh="Das sind die Ausweise. Das Diktiergerät ist schwarz mit rotem Knopf.")),
    dict(ru="Наде́ньте бе́йдж.", de="Legen Sie den Ausweis an.", ziel="beydzh", hinweis="Weiße Karten mit der Aufschrift ПРЕССА.", danach=("Вы тепе́рь пре́сса!", "Sie sind jetzt Presse!"), falsch=dict(tablichka="Das ist das Schild auf dem Tisch.")),
    dict(ru="Подойди́те к трибу́не.", de="Gehen Sie zum Rednerpult.", ziel="tribuna", hinweis="Ein hölzernes Pult auf der Bühne.", danach=("Отсю́да говори́т веду́щая.", "Von hier spricht die Moderatorin."), falsch=dict(stol="Das ist der Tisch. Das Pult ist schmal und hoch.")),
    dict(ru="Ся́дьте на стул и жди́те.", de="Setzen Sie sich auf einen Stuhl und warten Sie.", ziel="stul", hinweis="Die blauen Stühle in Reihen.", danach=("Спаси́бо, начина́ем.", "Danke, wir fangen an."), falsch=dict(kreslo="Das sind die Sessel auf der Bühne. Für das Publikum sind die Stühle davor.")),
    dict(ru="Подними́те табли́чку с вопро́сом.", de="Heben Sie das Schild mit der Frage.", ziel="vopros", hinweis="Auf ihr steht ВОПРОС.", danach=("Пожа́луйста, ваш вопро́с!", "Bitte, Ihre Frage!"), falsch=dict(tablichka="Das Namensschild zeigt, wer spricht. Gesucht ist die Karte mit ВОПРОС.")),
    dict(ru="Посмотри́те, ско́лько вре́мени.", de="Sehen Sie nach, wie spät es ist.", ziel="chasy", hinweis="Die Uhr hängt an der rechten Wand.", danach=("Ро́вно три часа́.", "Genau drei Uhr."), falsch=dict(svetilnik="Das ist die Lampe.")),
    dict(ru="Нале́йте воды́ в стака́н.", de="Gießen Sie Wasser ins Glas.", ziel="stakan", hinweis="в стака́н – wohin? Ein kleines weißes Glas auf dem Tisch.", danach=("Спаси́бо за во́ду!", "Danke für das Wasser!"), falsch=dict(butylka="Das ist die Flasche. Eingießen kann man in das Glas.")),
    dict(ru="Вы́киньте бума́гу в у́рну.", de="Werfen Sie das Papier in den Abfalleimer.", ziel="urna", hinweis="Ein runder Eimer neben der Tür.", danach=("Чи́сто!", "Sauber!"), falsch=dict(sumka="In die Tasche wirft man keinen Abfall.")),
], auch_ziele=["kamera", "mikrofon"])

REGEL_INDIREKT = ("<p><b>Weitersagen, was jemand gesagt hat:</b> Die Zeit bleibt wie im direkten Satz – nur die Person ändert sich.</p>"
                  "<table><tr><th>gesagt</th><td>Он сказа́л, <b>что</b> микрофо́н не рабо́тает.</td></tr>"
                  "<tr><th>Ja/Nein-Frage</th><td>Она́ спроси́ла, рабо́тает <b>ли</b> микрофо́н.</td></tr>"
                  "<tr><th>W-Frage</th><td>Она́ спроси́ла, <b>когда́</b> начнётся конфере́нция.</td></tr></table>"
                  "<p><b>ли</b> steht direkt nach dem Wort, nach dem gefragt wird.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="chto", titel="Weitersagen: что, ли, когда́", zeichen="💬", art="luecke", regel=REGEL_INDIREKT, runde=8, aufgaben=[
        _l("Па́вел сказа́л, … микрофо́н не рабо́тает.", "Pawel hat gesagt, dass das Mikrofon nicht geht.", "что", "Er stellt etwas fest: что (dass).", ("ли", "ob", "ли steht in Ja/Nein-Fragen und nie direkt nach dem Komma."), ("когда́", "wann", "Nach dem Zeitpunkt wird hier nicht gefragt."), blick="mikrofon"),
        _l("А́нна спроси́ла, … начнётся конфере́нция.", "Anna fragte, wann die Konferenz beginnt.", "когда́", "Frage nach der Zeit: когда́.", ("что", "was / dass", "Nach „was“ passt der Sinn nicht: Sie fragt nach der Zeit."), ("где", "wo", "где fragt nach dem Ort.")),
        _l("Ири́на спроси́ла, гото́в … опера́тор.", "Irina fragte, ob der Kameramann bereit ist.", "ли", "Ja/Nein-Frage: Wort + ли.", ("что", "dass / was", "Hier wird gefragt, nicht festgestellt."), ("е́сли", "falls", "е́сли heißt „wenn/falls“ als Bedingung, nicht „ob“."), blick="operator"),
        _l("Па́вел спроси́л, … стои́т ка́мера.", "Pawel fragte, wo die Kamera steht.", "где", "Frage nach dem Ort: где.", ("куда́", "wohin", "куда́ fragt nach der Richtung. Die Kamera steht schon."), ("когда́", "wann", "Die Zeit ist nicht gemeint."), blick="kamera"),
        _l("Журнали́ст пи́шет, … зал по́лон.", "Der Journalist schreibt, dass der Saal voll ist.", "что", "Er berichtet etwas: что.", ("ли", "ob", "ли braucht eine Frage."), ("где", "wo", "Ein Ort wird hier nicht erfragt.")),
        _l("Веду́щая спроси́ла, есть … вопро́сы.", "Die Moderatorin fragte, ob es Fragen gibt.", "ли", "Ja/Nein-Frage: есть ли – gibt es?", ("что", "dass / was", "что passt nicht vor вопро́сы."), ("е́сли", "falls", "е́сли drückt eine Bedingung aus, keine Frage.")),
        _l("Опера́тор отве́тил, … он уже́ гото́в.", "Der Kameramann antwortete, dass er schon bereit ist.", "что", "Antwort weitergeben: что.", ("ли", "ob", "Er fragt nicht, er antwortet."), ("когда́", "wann", "Es geht nicht um den Zeitpunkt.")),
        _l("Мы не зна́ем, придёт … перево́дчик.", "Wir wissen nicht, ob der Dolmetscher kommt.", "ли", "„Ob“ ist ли nach dem gefragten Wort.", ("что", "dass", "что leitet eine Aussage ein und steht vor dem Satz, nicht nach dem Verb. Hier weiß man es nicht: ли."), ("е́сли", "falls", "Nach не зна́ем heißt „ob“: ли.")),
        _l("А́нна спроси́ла, … стои́т гла́вный стол.", "Anna fragte, wo der Haupttisch steht.", "где", "Frage nach dem Ort: где.", ("ли", "ob", "ли braucht ein Wort davor, nach dem gefragt wird."), ("что", "was / dass", "что passt hier nicht: gefragt ist der Ort."), blick="stol"),
    ]),
    dict(id="peresk", titel="Er sagte, dass …", zeichen="🧩", art="bauen", runde=7, regel=REGEL_INDIREKT, aufgaben=[
        dict(ru="Он сказа́л, что микрофо́н не рабо́тает.", de="Er sagte, dass das Mikrofon nicht geht.", dazu=["ли"], erkl="сказа́л, что … – Komma vor что."),
        dict(ru="Она́ спроси́ла, когда́ начнётся конфере́нция.", de="Sie fragte, wann die Konferenz beginnt.", dazu=["что"], erkl="когда́ bleibt wie in der direkten Frage."),
        dict(ru="Па́вел спроси́л, включён ли микрофо́н.", de="Pawel fragte, ob das Mikrofon eingeschaltet ist.", dazu=["что"], namen=["Па́вел"], erkl="включён ли – ли steht nach dem gefragten Wort."),
        dict(ru="А́нна сказа́ла, что вопро́с интере́сный.", de="Anna sagte, dass die Frage interessant ist.", dazu=["ли"], namen=["А́нна"], erkl="Die Zeit bleibt Präsens: вопро́с интере́сный."),
        dict(ru="Ири́на спроси́ла, где сиди́т опера́тор.", de="Irina fragte, wo der Kameramann sitzt.", dazu=["куда́"], namen=["Ири́на"], erkl="где – wo? куда́ wäre wohin?"),
        dict(ru="Он отве́тил, что пе́рвый вопро́с уже́ за́дан.", de="Er antwortete, dass die erste Frage schon gestellt ist.", dazu=["за́дана"], erkl="вопро́с ist männlich: за́дан."),
        dict(ru="Мы не зна́ем, придёт ли она́.", de="Wir wissen nicht, ob sie kommt.", dazu=["что"], erkl="придёт ли – ob sie kommt."),
    ]),
    dict(id="paare", titel="Wörter der Konferenz", zeichen="🎤", art="paare", runde=3, regel="<p>Die Wörter rund um die Pressekonferenz. Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Reden", paare=[["сказа́ть", "sagen"], ["спроси́ть", "fragen"], ["отве́тить", "antworten"], ["повтори́ть", "wiederholen"], ["объясни́ть", "erklären"]]),
        dict(titel="Die Technik", paare=[["микрофо́н", "das Mikrofon"], ["ка́мера", "die Kamera"], ["проже́ктор", "der Scheinwerfer"], ["нау́шники", "die Kopfhörer"], ["коло́нка", "der Lautsprecher"]]),
        dict(titel="Menschen", paare=[["веду́щий", "der Moderator"], ["журнали́ст", "der Journalist"], ["опера́тор", "der Kameramann"], ["перево́дчик", "der Dolmetscher"], ["го́сти", "die Gäste"]]),
    ]),
]
