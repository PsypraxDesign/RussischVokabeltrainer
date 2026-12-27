"""Garten im Sommer (сад): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen.
Grammatik: Wetter und Jahreszeiten (ле́том, идёт дождь, све́тит со́лнце) und die Zukunft (бу́дем жа́рить, бу́дет дождь).
Raum: werkzeuge/haus_blender/sad.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py sad"""
from math import pi

ZIMMER = dict(titel=("Сад", "Garten"), praep="в", hin=("Я иду́ в сад.", "Ich gehe in den Garten."),
              laden="Die Sonne scheint in den Garten …", farbe="#5f9450", nebenan=["garazh", "prikhozhaya", "kukhnya"],
              hinweis="Schau dich im Garten um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("bassein", "бассе́йн", "das Schwimmbecken", "m", "Ле́том мы пла́ваем в бассе́йне.", "Im Sommer schwimmen wir im Becken.", "в бассе́йне – Präpositiv, denn wo? Endung -е. ле́том – im Sommer: Instrumental der Zeit, ohne Präposition."),
    ("shezlong", "шезло́нг", "der Liegestuhl", "m", "Па́па спит в шезло́нге.", "Papa schläft im Liegestuhl.", "в шезло́нге – Präpositiv, denn wo? Endung -е."),
    ("mangal", "манга́л", "der Grill", "m", "Дед жа́рит мя́со на манга́ле.", "Opa grillt Fleisch auf dem Grill.", "на манга́ле – Präpositiv, denn wo? Endung -е. жа́рить – braten, grillen."),
    ("yablonya", "я́блоня", "der Apfelbaum", "f", "Под я́блоней прохла́дно.", "Unter dem Apfelbaum ist es kühl.", "под я́блоней – Instrumental, denn под bei „wo?“: я́блоня → я́блоней."),
    ("skameyka", "скаме́йка", "die Bank (zum Sitzen)", "f", "Кот спит на скаме́йке.", "Der Kater schläft auf der Bank.", "на скаме́йке – Präpositiv, denn wo? Endung -а → -е."),
    ("kacheli", "каче́ли", "die Schaukel", "pl", "Ко́ля кача́ется на каче́лях.", "Kolja schaukelt.", "каче́ли gibt es nur in der Mehrzahl. на каче́лях – Präpositiv Mehrzahl."),
    ("tsvety", "цветы́", "die Blumen", "pl", "Ле́том цвету́т цветы́.", "Im Sommer blühen die Blumen.", "цветы́ – Mehrzahl von цвето́к. ле́том – Instrumental der Zeit."),
    ("zabor", "забо́р", "der Zaun", "m", "Ко́ля перелеза́ет че́рез забо́р.", "Kolja klettert über den Zaun.", "че́рез забо́р – Akkusativ, denn че́рез (über, durch) verlangt ihn."),
    ("yabloko", "я́блоко", "der Apfel", "n", "Я ем кра́сное я́блоко.", "Ich esse einen roten Apfel.", "кра́сное я́блоко – Akkusativ, denn was? Sächlich: wie im Nominativ."),
    ("zont", "зонт от со́лнца", "der Sonnenschirm", "m", "Мы сиди́м под зонто́м.", "Wir sitzen unter dem Schirm.", "под зонто́м – Instrumental, denn под bei „wo?“: зонт → зонто́м."),
    ("gryadka", "гря́дка", "das Gemüsebeet", "f", "Ба́бушка полива́ет гря́дку.", "Oma gießt das Beet.", "гря́дку – Akkusativ, denn was gießt sie? Endung -а → -у."),
    ("teplitsa", "тепли́ца", "das Gewächshaus", "f", "В тепли́це расту́т помидо́ры.", "Im Gewächshaus wachsen Tomaten.", "в тепли́це – Präpositiv, denn wo? Endung -а → -е."),
    ("leyka", "ле́йка", "die Gießkanne", "f", "Ма́ша несёт ле́йку.", "Mascha trägt die Gießkanne.", "ле́йку – Akkusativ, denn was? Endung -а → -у."),
    ("tachka", "та́чка", "die Schubkarre", "f", "Дед везёт зе́млю в та́чке.", "Opa fährt Erde in der Schubkarre.", "в та́чке – Präpositiv, denn worin? зе́млю – Akkusativ, denn was? (земля́ → зе́млю, die Betonung springt)."),
    ("yozh", "ёж", "der Igel", "m", "Но́чью в саду́ шурши́т ёж.", "Nachts raschelt ein Igel im Garten.", "в саду́ – Präpositiv, Sonderendung -у́. но́чью – nachts: Instrumental der Zeit. Mehrzahl: ежи́."),
    ("skvorechnik", "скворе́чник", "das Vogelhaus", "m", "Весно́й в скворе́чнике живу́т пти́цы.", "Im Frühling wohnen Vögel im Vogelhaus.", "в скворе́чнике – Präpositiv, denn wo? весно́й – im Frühling: Instrumental der Zeit."),
    ("shashlyk", "шашлы́к", "der Schaschlik (Grillspieß)", "m", "Ве́чером мы бу́дем есть шашлы́к.", "Am Abend werden wir Schaschlik essen.", "бу́дем есть – Zukunft: бу́дем + Grundform. шашлы́к – Akkusativ, denn was? Unbelebt: wie im Nominativ."),
    ("shlang", "шланг", "der Gartenschlauch", "m", "Из шла́нга течёт вода́.", "Aus dem Schlauch fließt Wasser.", "из шла́нга – Genitiv, denn из (aus) verlangt ihn: шланг → шла́нга."),
]

U = [
    ("trava", "трава́", "das Gras", "f", "Трава́ в саду́ зелёная.", "Das Gras im Garten ist grün.", "в саду́ – Präpositiv, denn wo? Sonderendung -у́. зелёная – weiblich, denn трава́ ist weiblich."),
    ("dorozhka", "доро́жка", "der Gartenweg", "f", "По доро́жке мы идём к тепли́це.", "Auf dem Weg gehen wir zum Gewächshaus.", "по доро́жке – Dativ nach по (entlang). к тепли́це – Dativ nach к (zu)."),
    ("kalitka", "кали́тка", "die Gartenpforte", "f", "Кали́тка откры́та.", "Die Pforte ist offen.", "откры́та – Kurzform, weiblich wie кали́тка."),
    ("stena", "стена́ до́ма", "die Hauswand", "f", "У стены́ до́ма расту́т цветы́.", "An der Hauswand wachsen Blumen.", "у стены́ до́ма – Genitiv nach у (bei, an): стена́ → стены́, дом → до́ма."),
    ("krysha", "кры́ша", "das Dach", "f", "На кры́ше сиди́т кот.", "Auf dem Dach sitzt der Kater.", "на кры́ше – Präpositiv, denn wo? Endung -а → -е."),
    ("okno", "окно́", "das Fenster", "n", "Ма́ма смо́трит из окна́.", "Mama schaut aus dem Fenster.", "из окна́ – Genitiv, denn из (aus) verlangt ihn: окно́ → окна́."),
    ("stavni", "ста́вни", "die Fensterläden", "pl", "Ста́вни голубы́е.", "Die Fensterläden sind blau.", "ста́вни – Mehrzahl (Einzahl ста́вня), deshalb голубы́е."),
    ("dver", "дверь", "die Tür", "f", "Дверь в дом откры́та.", "Die Tür ins Haus ist offen.", "в дом – Akkusativ, denn wohin? дверь ist weiblich: откры́та."),
    ("fonar", "фона́рь", "die Laterne", "m", "Ве́чером гори́т фона́рь.", "Am Abend brennt die Laterne.", "ве́чером – am Abend: Instrumental der Zeit. фона́рь ist männlich."),
    ("terrasa", "терра́са", "die Terrasse", "f", "Мы за́втракаем на терра́се.", "Wir frühstücken auf der Terrasse.", "на терра́се – Präpositiv, denn wo? Endung -а → -е."),
    ("stol", "стол", "der Tisch", "m", "Самова́р стои́т на столе́.", "Der Samowar steht auf dem Tisch.", "на столе́ – Präpositiv, denn wo? стол → на столе́."),
    ("stul", "стул", "der Stuhl", "m", "Ма́ма сиди́т на сту́ле.", "Mama sitzt auf dem Stuhl.", "на сту́ле – Präpositiv, denn wo? Endung -е."),
    ("samovar", "самова́р", "der Samowar", "m", "В самова́ре горя́чая вода́.", "Im Samowar ist heißes Wasser.", "в самова́ре – Präpositiv, denn wo? Endung -е."),
    ("chashka", "ча́шка", "die Tasse", "f", "Я пью чай из ча́шки.", "Ich trinke Tee aus der Tasse.", "из ча́шки – Genitiv, denn из verlangt ihn: -а → -и nach ш."),
    ("ugli", "у́гли", "die glühenden Kohlen", "pl", "В манга́ле горя́т у́гли.", "Im Grill glühen die Kohlen.", "в манга́ле – Präpositiv, denn wo? Einzahl: у́голь."),
    ("drova", "дрова́", "das Brennholz", "pl", "Мы несём дрова́.", "Wir tragen Holz.", "дрова́ gibt es nur in der Mehrzahl."),
    ("voda", "вода́", "das Wasser", "f", "В воде́ пла́вает у́точка.", "Im Wasser schwimmt eine Ente.", "в воде́ – Präpositiv, denn wo? вода́ → воде́."),
    ("krug", "надувно́й круг", "der Schwimmring", "m", "Ко́ля пла́вает с кру́гом.", "Kolja schwimmt mit dem Ring.", "с кру́гом – Instrumental nach с (mit)."),
    ("utochka", "у́точка", "die Gummiente", "f", "Жёлтая у́точка пла́вает.", "Die gelbe Ente schwimmt.", "у́точка – Verkleinerung von у́тка. жёлтая – weiblich auf -ая."),
    ("lesenka", "ле́сенка", "die kleine Leiter (am Becken)", "f", "Ма́ша поднима́ется по ле́сенке.", "Mascha klettert die Leiter hoch.", "по ле́сенке – Dativ nach по (entlang, über)."),
    ("polotentse", "полоте́нце", "das Handtuch", "n", "Ма́ша вытира́ется полоте́нцем.", "Mascha trocknet sich mit dem Handtuch ab.", "полоте́нцем – Instrumental, denn womit?"),
    ("korzina", "корзи́на", "der Korb", "f", "В корзи́не лежа́т я́блоки.", "Im Korb liegen Äpfel.", "в корзи́не – Präpositiv, denn wo? Endung -а → -е."),
    ("lestnitsa", "ле́стница", "die Leiter", "f", "Дед стои́т на ле́стнице.", "Opa steht auf der Leiter.", "на ле́стнице – Präpositiv, denn wo? Endung -а → -е."),
    ("pomidor", "помидо́р", "die Tomate", "m", "Помидо́ры кра́сные.", "Die Tomaten sind rot.", "помидо́ры – Mehrzahl von помидо́р. кра́сные – Mehrzahl."),
    ("morkov", "морко́вь", "die Möhre(n)", "f", "Мы вытя́гиваем морко́вь из земли́.", "Wir ziehen Möhren aus der Erde.", "из земли́ – Genitiv nach из. морко́вь ist weiblich und meist in der Einzahl für die Sorte."),
    ("kapusta", "капу́ста", "der Kohl", "f", "На гря́дке растёт капу́ста.", "Auf dem Beet wächst Kohl.", "на гря́дке – Präpositiv, denn wo? капу́ста steht meist in der Einzahl."),
    ("ogurets", "огуре́ц", "die Gurke", "m", "Ба́бушка солит огурцы́.".replace("солит", "со́лит"), "Oma legt Gurken ein.", "огурцы́ – Akkusativ Mehrzahl; das е fällt aus: огуре́ц → огурцы́."),
    ("ukrop", "укро́п", "der Dill", "m", "Суп с укро́пом о́чень вку́сный.", "Suppe mit Dill ist sehr lecker.", "с укро́пом – Instrumental nach с (mit)."),
    ("pugalo", "пуга́ло", "die Vogelscheuche", "n", "Пуга́ло пуга́ет воробьёв.", "Die Vogelscheuche verscheucht die Spatzen.", "воробьёв – Akkusativ Mehrzahl, denn wen? Lebewesen: wie im Genitiv."),
    ("podsolnukh", "подсо́лнух", "die Sonnenblume", "m", "Подсо́лнух смо́трит на со́лнце.", "Die Sonnenblume schaut zur Sonne.", "на со́лнце – Akkusativ, denn wohin schaut sie?"),
    ("kust", "куст", "der Busch", "m", "Под кусто́м прохла́дно.", "Unter dem Busch ist es kühl.", "под кусто́м – Instrumental, denn под bei „wo?“."),
    ("lopata", "лопа́та", "der Spaten", "f", "Дед копа́ет зе́млю лопа́той.", "Opa gräbt die Erde mit dem Spaten um.", "лопа́той – Instrumental, denn womit? Endung -а → -ой."),
    ("blyudtse", "блю́дце", "die Untertasse", "n", "Ма́ша ста́вит блю́дце с водо́й.", "Mascha stellt eine Schale mit Wasser hin.", "с водо́й – Instrumental nach с (mit)."),
    ("kot", "кот", "der Kater", "m", "Ба́рсик спит на скаме́йке.", "Barsik schläft auf der Bank.", "на скаме́йке – Präpositiv, denn wo?"),
    ("babochka", "ба́бочка", "der Schmetterling", "f", "Ба́бочка сиди́т на цветке́.", "Ein Schmetterling sitzt auf der Blume.", "на цветке́ – Präpositiv, denn wo? цвето́к → цветке́ (о fällt aus)."),
    ("ptitsa", "пти́ца", "der Vogel", "f", "Пти́ца поёт у́тром.", "Der Vogel singt am Morgen.", "у́тром – Instrumental der Zeit, ohne Präposition."),
    ("beryoza", "берёза", "die Birke", "f", "За забо́ром растёт берёза.", "Hinter dem Zaun wächst eine Birke.", "за забо́ром – Instrumental, denn за bei „wo?“."),
    ("tablichka", "табли́чка", "das Schild", "f", "На табли́чке напи́сано «Осторо́жно, ежи́!».", "Auf dem Schild steht „Vorsicht, Igel!“.", "на табли́чке – Präpositiv, denn wo? Endung -а → -е."),
    ("sosedniy_dom", "сосе́дний дом", "das Nachbarhaus", "m", "Сосе́дний дом о́чень ма́ленький.", "Das Nachbarhaus ist sehr klein.", "сосе́дний – weiches Adjektiv auf -ий: benachbart."),
    ("nebo", "не́бо", "der Himmel", "n", "Не́бо голубо́е, све́тит со́лнце.", "Der Himmel ist blau, die Sonne scheint.", "голубо́е – sächlich auf -ое, denn не́бо ist sächlich. све́тит – scheint."),
    ("mama", "ма́ма", "die Mama", "f", "Ма́ма пьёт чай на терра́се.", "Mama trinkt Tee auf der Terrasse.", "на терра́се – Präpositiv, denn wo? Endung -а → -е."),
    ("dedushka", "де́душка", "der Opa", "m", "Де́душка гото́вит шашлы́к.", "Opa macht Schaschlik.", "де́душка endet auf -а, ist aber männlich: он гото́вит."),
    ("babushka", "ба́бушка", "die Oma", "f", "Ба́бушка рабо́тает в огоро́де.", "Oma arbeitet im Gemüsegarten.", "в огоро́де – Präpositiv, denn wo?"),
    ("masha", "Ма́ша", "Mascha (das Mädchen)", "f", "Ма́ше во́семь лет.", "Mascha ist acht Jahre alt.", "Ма́ше – Dativ, denn beim Alter steht die Person im Dativ."),
    ("kolya", "Ко́ля", "Kolja (der Junge)", "m", "Ко́ле пять лет.", "Kolja ist fünf Jahre alt.", "Ко́ле – Dativ beim Alter."),
]

RAUM = dict(
    start=dict(x=5.3, z=-0.7, dreh=0.0, neig=-0.14),
    orte=[dict(ru="Весь сад", de="ganzer Garten"), dict(ru="Бассе́йн", de="Pool", x=6.6, z=-2.6, dreh=-pi / 2, neig=-0.3),
          dict(ru="Я́блоня", de="Apfelbaum", x=7.4, z=-5.6, dreh=-0.75, neig=-0.05), dict(ru="Манга́л", de="Grill", x=4.6, z=-2.9, dreh=2.45, neig=-0.4),
          dict(ru="Терра́са", de="Terrasse", x=3.5, z=-3.6, dreh=1.2, neig=-0.25), dict(ru="Каче́ли", de="Schaukel und Beete", x=4.2, z=-4.9, dreh=0.6, neig=-0.2),
          dict(ru="Ёж", de="Igel und Vogelhaus", x=5.4, z=-4.3, dreh=-0.3, neig=-0.35)],
    spiegel=[5.5, 1.5, -4.0],
    himmel=True,
    boden="trava",
    boeden=[["dorozhka", 4.5, -8.8, 5.9, -0.1]],
    figuren=dict(
        dedushka=dict(name="Ива́н Ильи́ч", stimme="maennlich", haar="#d8d5ce", oben="#7a6a4a", hose="#4a4238", x=0.55, z=-0.55, ry=-pi / 2),
        babushka=dict(name="Ни́на Петро́вна", stimme="weiblich", frau=True, haar="#c9c4bc", oben="#8a6f9a", hose="#5a4a58", x=4.95, z=-7.9, ry=-pi / 2),
        mama=dict(name="Ве́ра", stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66", x=2.12, z=-4.55, ry=-pi / 2, sitzt=True, beine=True, podest=0.05),
        kolya=dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, x=2.55, z=-6.72, ry=0.0, sitzt=True, beine=True, podest=0.24),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, x=10.45, z=-3.0, ry=-pi / 2),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", x=8.3, z=-4.75, ry=0.0, sitzt=True, beine=True, weg=True)),
)

GESCHICHTEN = [
    dict(id="grill", ru="Шашлы́к и дождь", de="Schaschlik und Regen", zeichen="🌧️", thema="Zukunft: бу́дем, бу́дет – und das Wetter",
         szenen=[
             dict(ru="Воскресе́нье. Ле́том жа́рко.", de="Sonntag. Im Sommer ist es heiß.", licht=None, ort=dict(x=4.8, z=-3.2, auf=(3.9, 1.0, -1.7)), figuren=dict(dedushka=dict(x=4.3, z=-1.75, ry=-pi / 2), mama=dict(x=2.12, z=-4.55, ry=-pi / 2, sitzt=True, beine=True, podest=0.05))),
             dict(ru="Сего́дня мы бу́дем жа́рить шашлы́к.", de="Heute werden wir Schaschlik grillen.", wer="dedushka", blick="shashlyk"),
             dict(ru="А не бу́дет дождя́?", de="Wird es nicht regnen?", wer="mama"),
             dict(ru="Что ты! Не́бо голубо́е, со́лнце све́тит.", de="Ach was! Der Himmel ist blau, die Sonne scheint.", wer="dedushka", blick="nebo"),
             dict(ru="Дед несёт дрова́ и зажига́ет манга́л.", de="Opa bringt Holz und zündet den Grill an.", blick="drova", figuren=dict(dedushka=dict(x=2.45, z=-1.55, ry=1.2))),
             dict(ru="Ка́ждый ждёт вку́сный обе́д.", de="Jeder wartet auf das leckere Essen.", blick="stol", figuren=dict(dedushka=dict(x=4.3, z=-1.75, ry=-pi / 2))),
             dict(ru="Вдруг на не́бе чёрные ту́чи.", de="Plötzlich sind schwarze Wolken am Himmel.", licht="abend", blick="nebo"),
             dict(ru="Начина́ется си́льный дождь!", de="Es fängt stark zu regnen an!", blick="mangal"),
             dict(ru="Скоре́е! Бежи́м на терра́су!", de="Schnell! Laufen wir auf die Terrasse!", wer="mama", figuren=dict(mama=dict(x=2.2, z=-3.0, ry=pi / 2, sitzt=False, podest=0.07), dedushka=dict(x=2.2, z=-2.2, ry=0.0, podest=0.07))),
             dict(ru="Дед де́ржит зо́нтик над манга́лом.", de="Opa hält einen Schirm über den Grill.", ort=dict(x=4.8, z=-3.2, auf=(3.9, 1.0, -1.7)), figuren=dict(dedushka=dict(x=4.2, z=-1.75, ry=-pi / 2, podest=0))),
             dict(ru="Ничего́, шашлы́к бу́дет всё равно́!", de="Macht nichts, Schaschlik wird es trotzdem geben!", wer="dedushka", blick="dedushka"),
             dict(ru="Че́рез час все едя́т и смею́тся под кры́шей.", de="Nach einer Stunde essen alle und lachen unter dem Dach.", licht="abend", ort=dict(x=3.3, z=-2.7, auf=(1.5, 0.9, -4.3)), figuren=dict(mama=dict(x=2.12, z=-4.55, ry=-pi / 2, sitzt=True, beine=True, podest=0.05), dedushka=dict(x=1.3, z=-3.75, ry=1.4, podest=0.07))),
         ],
         fragen=[
             ("Что бу́дут де́лать сего́дня?", "Was werden sie heute machen?", ("Они́ бу́дут жа́рить шашлы́к.", "Sie werden Schaschlik grillen."),
              [("Они́ бу́дут пла́вать в бассе́йне.", "Sie werden im Becken schwimmen.", "Vom Baden ist nicht die Rede. Was sagt Opa?"), ("Они́ бу́дут полива́ть цветы́.", "Sie werden die Blumen gießen.", "Das Gießen erledigt an diesem Tag der Regen.")]),
             ("Како́е не́бо у́тром?", "Wie ist der Himmel am Anfang?", ("Оно́ голубо́е.", "Er ist blau."),
              [("Оно́ чёрное.", "Er ist schwarz.", "Schwarz werden erst die Wolken, später."), ("Оно́ се́рое.", "Er ist grau.", "Opa beschreibt einen sonnigen Himmel.")]),
             ("Куда́ все бегу́т?", "Wohin laufen alle?", ("Они́ бегу́т на терра́су.", "Sie laufen auf die Terrasse."),
              [("Они́ бегу́т в тепли́цу.", "Sie laufen ins Gewächshaus.", "Im Gewächshaus wäre es auch trocken, aber Mama nennt einen anderen Ort."), ("Они́ бегу́т в бассе́йн.", "Sie laufen ins Becken.", "Im Becken wird man erst recht nass.")]),
             ("Что де́лает дед под дождём?", "Was macht Opa im Regen?", ("Он де́ржит зо́нтик над манга́лом.", "Er hält einen Schirm über den Grill."),
              [("Он спит под я́блоней.", "Er schläft unter dem Apfelbaum.", "Opa bleibt beim Essen. Was will er retten?"), ("Он идёт домо́й.", "Er geht ins Haus.", "Er gibt nicht auf: Der Schaschlik soll fertig werden.")]),
         ], ordnen=[2, 5, 7, 8, 12]),
    dict(id="yabloki", ru="Урожа́й я́блок", de="Die Apfelernte", zeichen="🍎", thema="Jahreszeiten: ле́том, о́сенью, зимо́й",
         szenen=[
             dict(ru="В а́вгусте я́блоки уже́ кра́сные.", de="Im August sind die Äpfel schon rot.", licht="morgen", blick="yablonya", figuren=dict(dedushka=dict(x=8.5, z=-5.7, ry=2.9), kolya=dict(x=7.3, z=-5.7, ry=2.4, sitzt=False, podest=0), mama=dict(weg=True))),
             dict(ru="Ко́ля, сего́дня мы собира́ем я́блоки.", de="Kolja, heute ernten wir Äpfel.", wer="dedushka"),
             dict(ru="Дед ста́вит ле́стницу к я́блоне.", de="Opa stellt die Leiter an den Apfelbaum.", blick="lestnitsa", figuren=dict(dedushka=dict(x=9.7, z=-5.9, ry=2.9))),
             dict(ru="А кто бу́дет держа́ть корзи́ну?", de="Und wer wird den Korb halten?", wer="kolya", blick="korzina"),
             dict(ru="Ты! А я бу́ду рвать я́блоки.", de="Du! Und ich werde die Äpfel pflücken.", wer="dedushka"),
             dict(ru="Я́блоки па́дают в корзи́ну.", de="Die Äpfel fallen in den Korb.", blick="korzina"),
             dict(ru="Ко́ля ест одно́ я́блоко, пото́м второ́е.", de="Kolja isst einen Apfel, dann einen zweiten.", blick="kolya"),
             dict(ru="Ой, де́душка, ско́лько я́блок оста́лось?", de="Oh, Opa, wie viele Äpfel sind übrig?", wer="kolya"),
             dict(ru="Три. Остальны́е ты съел!", de="Drei. Die anderen hast du gegessen!", wer="dedushka", blick="korzina"),
             dict(ru="Не беда́: о́сенью бу́дет ещё мно́го.", de="Macht nichts: Im Herbst gibt es noch viele.", wer="dedushka", figuren=dict(dedushka=dict(x=7.8, z=-5.6, ry=-1.4))),
             dict(ru="А зимо́й ба́бушка испечёт пиро́г с я́блоками.", de="Und im Winter backt Oma einen Apfelkuchen.", wer="kolya", blick="yabloko"),
         ],
         fragen=[
             ("Когда́ собира́ют я́блоки в э́той исто́рии?", "Wann werden in dieser Geschichte Äpfel geerntet?", ("В а́вгусте.", "Im August."),
              [("В декабре́.", "Im Dezember.", "Im Winter wird nur noch gebacken. Lies den ersten Satz."), ("В ма́е.", "Im Mai.", "Im Mai blüht der Baum erst.")]),
             ("Что бу́дет де́лать Ко́ля?", "Was wird Kolja tun?", ("Он бу́дет держа́ть корзи́ну.", "Er wird den Korb halten."),
              [("Он бу́дет стоя́ть на ле́стнице.", "Er wird auf der Leiter stehen.", "Auf die Leiter steigt der Opa. Was sagt er zu Kolja?"), ("Он бу́дет рвать я́блоки.", "Er wird Äpfel pflücken.", "Das übernimmt Opa selbst: а я бу́ду рвать.")]),
             ("Почему́ в корзи́не ма́ло я́блок?", "Warum sind wenige Äpfel im Korb?", ("Ко́ля мно́го съел.", "Kolja hat viele gegessen."),
              [("Пти́цы съе́ли я́блоки.", "Die Vögel haben die Äpfel gefressen.", "Von Vögeln ist nicht die Rede. Opa nennt den Täter."), ("Я́блоки зелёные.", "Die Äpfel sind grün.", "Sie sind rot. Es geht darum, wer sie gegessen hat.")]),
             ("Когда́ ба́бушка испечёт пиро́г?", "Wann backt Oma den Kuchen?", ("Зимо́й.", "Im Winter."),
              [("Ле́том.", "Im Sommer.", "Jetzt ist Sommer, aber der Kuchen kommt später."), ("Сего́дня.", "Heute.", "Heute wird nur geerntet.")]),
         ], ordnen=[1, 3, 6, 9, 11]),
    dict(id="ezhik", ru="Ночно́й гость", de="Der nächtliche Gast", zeichen="🦔", thema="Nachts im Garten: боя́ться, кто там?",
         szenen=[
             dict(ru="Ночь. В саду́ темно́ и ти́хо.", de="Nacht. Im Garten ist es dunkel und still.", licht="nacht", blick="fonar", figuren=dict(masha=dict(x=3.0, z=-2.6, ry=pi / 2 + 0.4), dedushka=dict(weg=True), babushka=dict(weg=True), mama=dict(weg=True), kolya=dict(weg=True))),
             dict(ru="Ма́ша стои́т на терра́се.", de="Mascha steht auf der Terrasse.", ort=dict(x=4.0, z=-2.5, auf=(2.0, 1.1, -3.0)), figuren=dict(masha=dict(x=2.0, z=-3.0, ry=pi / 2, podest=0.07))),
             dict(ru="Кто́-то шурши́т под куста́ми.", de="Etwas raschelt unter den Büschen.", blick="kust"),
             dict(ru="Ой, кто там? Мне стра́шно.", de="Oh, wer ist da? Ich habe Angst.", wer="masha"),
             dict(ru="Из до́ма выхо́дит ба́бушка с фонарём.", de="Aus dem Haus kommt Oma mit einer Laterne.", blick="dver", figuren=dict(babushka=dict(x=1.0, z=-2.9, ry=pi / 2))),
             dict(ru="Не бо́йся. Дава́й посмо́трим.", de="Hab keine Angst. Lass uns nachsehen.", wer="babushka", figuren=dict(babushka=dict(x=3.6, z=-4.0, ry=2.5), masha=dict(x=4.3, z=-4.2, ry=2.4, podest=0))),
             dict(ru="Они́ ти́хо иду́т по доро́жке.", de="Sie gehen leise den Weg entlang.", blick="dorozhka"),
             dict(ru="Смотри́: э́то ёжик!", de="Schau: Das ist ein Igel!", wer="babushka", blick="yozh", figuren=dict(babushka=dict(x=5.4, z=-4.5, ry=0.5), masha=dict(x=6.5, z=-4.6, ry=-0.4, podest=0))),
             dict(ru="Ёжик фы́ркает и свора́чивается клубо́чком.", de="Der Igel schnauft und rollt sich zu einer Kugel.", blick="yozh"),
             dict(ru="Ма́ша ста́вит для него́ блю́дце с водо́й.", de="Mascha stellt eine Untertasse mit Wasser für ihn hin.", ort=dict(x=6.0, z=-2.2, auf=(6.0, 0.7, -4.6))),
             dict(ru="Пей, колю́чий гость!", de="Trink, stacheliger Gast!", wer="masha"),
             dict(ru="Че́рез мину́ту ёжик уже́ пьёт.", de="Nach einer Minute trinkt der Igel schon.", blick="yozh"),
         ],
         fragen=[
             ("Кто шурши́т под куста́ми?", "Wer raschelt unter den Büschen?", ("Э́то ёжик.", "Es ist ein Igel."),
              [("Э́то кот.", "Es ist der Kater.", "Der Kater schläft auf der Bank. Sieh, was die Oma ruft."), ("Э́то соба́ка.", "Es ist ein Hund.", "Ein Hund kommt nicht vor.")]),
             ("Кто выхо́дит из до́ма?", "Wer kommt aus dem Haus?", ("Ба́бушка с фонарём.", "Oma mit einer Laterne."),
              [("Па́па с ле́йкой.", "Papa mit der Gießkanne.", "Papa ist nachts nicht unterwegs."), ("Дед с лопа́той.", "Opa mit dem Spaten.", "Es kommt jemand mit Licht, nicht mit Werkzeug.")]),
             ("Где стои́т Ма́ша снача́ла?", "Wo steht Mascha zuerst?", ("Она́ стои́т на терра́се.", "Sie steht auf der Terrasse."),
              [("Она́ стои́т в тепли́це.", "Sie steht im Gewächshaus.", "Im Gewächshaus ist sie nicht. Lies den zweiten Satz."), ("Она́ сиди́т на скаме́йке.", "Sie sitzt auf der Bank.", "Sie steht, und zwar nah am Haus.")]),
             ("Что ста́вит Ма́ша для ежа́?", "Was stellt Mascha für den Igel hin?", ("Она́ ста́вит блю́дце с водо́й.", "Sie stellt eine Untertasse mit Wasser hin."),
              [("Она́ ста́вит корзи́ну с я́блоками.", "Sie stellt einen Korb mit Äpfeln hin.", "Der Igel bekommt etwas zu trinken."), ("Она́ ста́вит ча́шку с ча́ем.", "Sie stellt eine Tasse Tee hin.", "Tee trinken die Menschen am Tisch, nicht der Igel.")]),
         ], ordnen=[2, 3, 6, 8, 12]),
]

AUFTRAG = dict(stufe="Im Garten helfen", titel="По́мощь в саду́", text="Oma und Opa brauchen dich im Garten. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Поле́й гря́дки. Возьми́ ле́йку!", de="Gieß die Beete. Nimm die Gießkanne!", ziel="leyka", hinweis="ле́йку – Akkusativ, denn was? Sie ist grün und steht am Weg.", danach=("Спаси́бо! Тепе́рь бу́дет расти́.", "Danke! Jetzt wird es wachsen."), falsch=dict(shlang="Das ist der Schlauch. Gesucht ist die Kanne mit Griff.")),
    dict(ru="Откро́й зонт, о́чень жа́рко!", de="Spann den Schirm auf, es ist sehr heiß!", ziel="zont", hinweis="Er steht beim Liegestuhl.", danach=("Как прохла́дно!", "Wie schön kühl!"), falsch=dict(shezlong="Das ist der Liegestuhl. Der Schirm steht daneben.")),
    dict(ru="Сорви́ мне я́блоко.", de="Pflück mir einen Apfel.", ziel="yabloko", hinweis="Die roten Früchte hängen im Baum.", danach=("Како́е сла́дкое!", "Wie süß!"), falsch=dict(pomidor="Tomaten sind rot, aber Äpfel hängen am Baum.")),
    dict(ru="Принеси́ дрова́ к манга́лу.", de="Bring das Holz zum Grill.", ziel="drova", hinweis="Ein kleiner Stapel liegt vor dem Grill.", danach=("Сейча́с бу́дет ого́нь.", "Gleich gibt es Feuer."), falsch=dict(ugli="Das sind die glühenden Kohlen. Gesucht ist das Holz.")),
    dict(ru="Переверни́ шашлы́к!", de="Wende den Schaschlik!", ziel="shashlyk", hinweis="Er liegt auf dem Grill.", danach=("Ещё пять мину́т!", "Noch fünf Minuten!"), falsch=dict(mangal="Das ist der Grill. Gesucht sind die Spieße darauf.")),
    dict(ru="Нале́й ча́ю из самова́ра.", de="Schenk Tee aus dem Samowar ein.", ziel="samovar", hinweis="Er steht auf dem Tisch.", danach=("Горя́чий чай!", "Heißer Tee!"), falsch=dict(chashka="Das ist die Tasse. Der Samowar ist das große Gefäß aus Messing.")),
    dict(ru="Поста́вь ёжику блю́дце.", de="Stell dem Igel die Untertasse hin.", ziel="blyudtse", hinweis="Sie liegt neben dem Igel.", danach=("Ёжик дово́лен.", "Der Igel ist zufrieden."), falsch=dict(chashka="Die Tasse steht auf dem Tisch. Für den Igel nimmst du die flache Untertasse.")),
    dict(ru="Покача́й Ко́лю на каче́лях.", de="Schaukle Kolja an.", ziel="kacheli", hinweis="Die rote Schaukel.", danach=("Ура́, вы́ше!", "Hurra, höher!"), falsch=dict(skameyka="Die Bank steht still. Gesucht ist, was schwingt.")),
    dict(ru="Положи́ полоте́нце у бассе́йна.", de="Leg das Handtuch neben das Becken.", ziel="polotentse", hinweis="Gestreiftes Tuch auf dem Gras.", danach=("Тепе́рь мо́жно пла́вать.", "Jetzt kann man schwimmen."), falsch=dict(bassein="Das ist das Becken. Gesucht ist das Tuch zum Abtrocknen.")),
    dict(ru="Возьми́ шланг и включи́ во́ду.", de="Nimm den Schlauch und dreh das Wasser auf.", ziel="shlang", hinweis="Er liegt grün am Haus und im Gras.", danach=("Пшш! Вода́ течёт.", "Pssch! Das Wasser läuft."), falsch=dict(leyka="Die Gießkanne ist kein Schlauch.")),
    dict(ru="Увези́ зе́млю. Где та́чка?", de="Fahr die Erde weg. Wo ist die Schubkarre?", ziel="tachka", hinweis="Blau, mit einem Rad.", danach=("Тепе́рь в саду́ чи́сто.", "Jetzt ist es im Garten sauber."), falsch=dict(lopata="Mit dem Spaten gräbt man, gefahren wird in der Schubkarre.")),
    dict(ru="Закро́й кали́тку.", de="Mach die Pforte zu.", ziel="kalitka", hinweis="Die kleine Holztür im Zaun.", danach=("Тепе́рь соба́ка не убежи́т.", "Jetzt läuft der Hund nicht weg."), falsch=dict(dver="дверь ist die Haustür, кали́тка die Pforte im Zaun.", zabor="Der Zaun bewegt sich nicht: Gesucht ist die Pforte darin.")),
    dict(ru="Покажи́, где пуга́ло.", de="Zeig, wo die Vogelscheuche ist.", ziel="pugalo", hinweis="Sie steht im Gemüsebeet.", danach=("Оно́ пуга́ет пти́ц.", "Sie verscheucht Vögel."), falsch=dict(gryadka="Das ist das Beet. Darin steht die Scheuche.")),
    dict(ru="Нарви́ укро́пу к обе́ду.", de="Pflück etwas Dill zum Mittagessen.", ziel="ukrop", hinweis="Feine grüne Büschel im vorderen Beet.", danach=("Како́й арома́т!", "Was für ein Duft!"), falsch=dict(morkov="Das sind Möhren: Sie haben dickes grünes Kraut. Dill ist fein.", ogurets="Das sind Gurken.")),
])

REGEL = ("<p><b>Zukunft:</b> <b>бу́ду / бу́дешь / бу́дет / бу́дем / бу́дете / бу́дут</b> + Grundform: мы <b>бу́дем жа́рить</b>. Für das Wetter: <b>бу́дет дождь</b>, <b>бу́дет тепло́</b>.</p>"
         "<p><b>Wetter:</b> идёт дождь / снег, све́тит со́лнце, ду́ет ве́тер.</p>"
         "<p><b>Jahreszeiten</b> (Instrumental, ohne Präposition): весно́й, ле́том, о́сенью, зимо́й.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="pogoda", titel="Wetter und Zukunft", zeichen="🌦️", art="luecke", regel=REGEL, runde=8, aufgaben=[
        _l("За́втра мы … жа́рить шашлы́к.", "Morgen werden wir Schaschlik grillen.", "бу́дем", "мы → бу́дем. Danach die Grundform жа́рить.", ("бу́дет", "wird (er, sie, es)", "Das ist die Form für он, она́. Bei мы heißt es бу́дем."), ("бу́дут", "werden (sie)", "Das ist die Form für они́."), blick="mangal"),
        _l("Ско́ро … дождь.", "Bald wird es regnen.", "пойдёт", "Der Regen „geht“: идёт дождь. Zukunft: пойдёт дождь.", ("идёт", "regnet gerade (kommt)", "ско́ро meint die Zukunft: пойдёт."), ("шёл", "ging, kam", "Das ist Vergangenheit."), blick="nebo"),
        _l("… мы пла́ваем в бассе́йне.", "Im Sommer schwimmen wir im Becken.", "Ле́том", "ле́том – Instrumental: im Sommer, ohne в.", ("Ле́то", "der Sommer", "Das ist der Nominativ. „Im Sommer“ heißt ле́том."), ("Зимо́й", "im Winter", "Im Winter schwimmt man nicht draußen."), blick="bassein"),
        _l("Зимо́й в саду́ … снег.", "Im Winter liegt Schnee im Garten.", "лежи́т", "снег лежи́т – der Schnee liegt. Er fällt: идёт снег.", ("све́тит", "scheint", "све́тит sagt man von der Sonne."), ("поёт", "singt", "Schnee kann nicht singen.")),
        _l("Сего́дня со́лнце … я́рко.", "Heute scheint die Sonne hell.", "све́тит", "со́лнце све́тит – die Sonne scheint (Gegenwart, он/она́/оно́ → -ит).", ("све́тят", "scheinen", "Das ist Mehrzahl. со́лнце ist Einzahl."), ("бу́дет", "wird", "Mit бу́дет bräuchte man eine Grundform: бу́дет свети́ть."), blick="nebo"),
        _l("За́втра … тепло́.", "Morgen wird es warm sein.", "бу́дет", "Bei тепло́ (warm) steht in der Zukunft бу́дет.", ("бу́ду", "werde (ich)", "„Es wird“ ist бу́дет: kein Ich."), ("бу́дут", "werden (sie)", "Es geht nicht um mehrere Personen.")),
        _l("Ба́бушка … полива́ть гря́дки ве́чером.", "Oma wird am Abend die Beete gießen.", "бу́дет", "она́ → бу́дет, danach die Grundform полива́ть. ве́чером – am Abend.", ("бу́дешь", "wirst (du)", "Das ist die Form für ты."), ("бу́дут", "werden (sie)", "Ба́бушка ist eine Person."), blick="gryadka"),
        _l("… лист па́дает с дере́вьев.", "Im Herbst fällt das Laub von den Bäumen.", "О́сенью", "о́сенью – Instrumental der Zeit: im Herbst.", ("Осе́нний", "herbstlich", "Das ist ein Adjektiv. „Im Herbst“ heißt о́сенью."), ("Весно́й", "im Frühling", "Im Frühling wachsen die Blätter erst.")),
        _l("Весно́й в скворе́чнике … пти́цы.", "Im Frühling wohnen Vögel im Vogelhaus.", "живу́т", "пти́цы (Mehrzahl) → живу́т.", ("живёт", "wohnt (er, sie)", "Das ist Einzahl: пти́ца живёт."), ("живём", "wohnen (wir)", "Das ist die Form für мы."), blick="skvorechnik"),
        _l("Ты … кача́ться на каче́лях?", "Wirst du schaukeln?", "бу́дешь", "ты → бу́дешь + Grundform.", ("бу́дет", "wird (er, sie)", "Das ist die Form für он, она́."), ("бу́дете", "werdet, werden Sie", "Das ist die Form für вы. Gefragt ist ты."), blick="kacheli"),
    ]),
    dict(id="bau", titel="Sätze aus dem Garten", zeichen="🧩", art="bauen", runde=7,
         regel="<p>Die Zeit steht oft vorn: <b>Ле́том</b>, <b>Зимо́й</b>, <b>За́втра</b>. In der Zukunft folgt nach der Person <b>бу́ду, бу́дем …</b> + Grundform.</p>", aufgaben=[
        dict(ru="Ле́том мы отдыха́ем в саду́.", de="Im Sommer ruhen wir uns im Garten aus.", dazu=["сад"], auch=["Мы отдыха́ем в саду́ ле́том.", "Ле́том мы в саду́ отдыха́ем."], erkl="в саду́ – Präpositiv, denn wo? Sonderendung -у́."),
        dict(ru="За́втра бу́дет дождь.", de="Morgen wird es regnen.", dazu=["бу́дем"], auch=["Дождь бу́дет за́втра."], erkl="бу́дет дождь – der Regen ist Einzahl: бу́дет."),
        dict(ru="Дед бу́дет жа́рить мя́со.", de="Opa wird Fleisch grillen.", dazu=["жа́рит"], auch=["Мя́со бу́дет жа́рить дед."], erkl="бу́дет + Grundform жа́рить. мя́со – Akkusativ, denn was?"),
        dict(ru="Ежи́к пьёт во́ду.".replace("Ежи́к", "Ёжик"), de="Der Igel trinkt Wasser.", dazu=["вода́"], auch=["Во́ду пьёт ёжик."], erkl="во́ду – Akkusativ, denn was? вода́ → во́ду."),
        dict(ru="Ко́ля сиди́т на каче́лях.", de="Kolja sitzt auf der Schaukel.", dazu=["каче́ли"], namen=["Ко́ля"], auch=["На каче́лях сиди́т Ко́ля."], erkl="на каче́лях – Präpositiv Mehrzahl, denn wo?"),
        dict(ru="Ба́бушка бу́дет полива́ть цветы́.", de="Oma wird die Blumen gießen.", dazu=["цвето́к"], auch=["Цветы́ бу́дет полива́ть ба́бушка."], erkl="цветы́ – Akkusativ Mehrzahl, denn was?"),
        dict(ru="Под я́блоней прохла́дно.", de="Unter dem Apfelbaum ist es kühl.", dazu=["я́блоня"], auch=["Прохла́дно под я́блоней."], erkl="под я́блоней – Instrumental, denn под bei „wo?“."),
    ]),
    dict(id="paare", titel="Wetter, Zeit und Garten", zeichen="🌻", art="paare", runde=3,
         regel="<p>Die Jahreszeiten als Zeitangabe: <b>весно́й</b> (im Frühling), <b>ле́том</b> (im Sommer), <b>о́сенью</b> (im Herbst), <b>зимо́й</b> (im Winter).</p>", aufgaben=[
        dict(titel="Wann?", paare=[["весно́й", "im Frühling"], ["ле́том", "im Sommer"], ["о́сенью", "im Herbst"], ["зимо́й", "im Winter"], ["за́втра", "morgen"]]),
        dict(titel="Das Wetter", paare=[["идёт дождь", "es regnet"], ["идёт снег", "es schneit"], ["све́тит со́лнце", "die Sonne scheint"], ["ду́ет ве́тер", "der Wind weht"], ["жа́рко", "es ist heiß"]]),
        dict(titel="Gartengeräte", paare=[["ле́йка", "die Gießkanne"], ["лопа́та", "der Spaten"], ["та́чка", "die Schubkarre"], ["шланг", "der Schlauch"], ["ле́стница", "die Leiter"]]),
    ]),
]
