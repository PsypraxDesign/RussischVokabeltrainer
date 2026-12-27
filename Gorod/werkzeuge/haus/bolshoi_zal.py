"""Bolschoi-Theater, Zuschauerraum mit Bühne: Platz, Orchestergraben, Logen, Kronleuchter. Stufe „Aufführung“ (spektakl).
Raum: werkzeuge/haus_blender/bolshoi_zal.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py bolshoi_zal
Fakten: werkzeuge/bolschoi/quellen.md · Personen erfunden"""
import os, sys
from math import pi

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bolschoi"))
from stuecke import kino

ZIMMER = dict(titel=("Зри́тельный зал", "Zuschauerraum"), praep="в", hin=("Я иду́ в зри́тельный зал.", "Ich gehe in den Zuschauerraum."),
              laden="Der Kronleuchter wird angezündet …", farbe="#6e0a16", nebenan=["bolshoi"], stufen_dazu=["spektakl"],
              hinweis="Schau dich im Saal um. Tippe alles an: Jedes Ding hat einen Namen. Die Stücke laufen in der Stufe „Aufführung“.")
DAZU = dict(kino=kino())

W = [
    ("stsena", "сце́на", "die Bühne", "f", "Бале́т идёт на сце́не.", "Das Ballett läuft auf der Bühne.", "на сце́не – Präpositiv, denn wo? Endung -а → -е."),
    ("zanaves", "за́навес", "der Vorhang", "m", "За́навес поднима́ется.", "Der Vorhang geht hoch.", "за́навес ist männlich. поднима́ется – mit -ся: Er hebt sich."),
    ("kreslo", "кре́сло", "der Theatersessel", "n", "Я сажу́сь в кре́сло.", "Ich setze mich in den Sessel.", "в кре́сло – Akkusativ, denn wohin?"),
    ("ryad", "ряд", "die Reihe", "m", "Мы сиди́м в пя́том ряду́.", "Wir sitzen in der fünften Reihe.", "в пя́том ряду́ – wo? ряд hat den Lokativ auf -у́: в ряду́."),
    ("mesto", "ме́сто", "der Platz", "n", "Э́то ва́ше ме́сто?", "Ist das Ihr Platz?", "ме́сто ist sächlich: ва́ше ме́сто. Die goldene Nummer zeigt die Reihe."),
    ("lozha", "ло́жа", "die Loge", "f", "У них биле́ты в ло́жу.", "Sie haben Karten für die Loge.", "в ло́жу – Akkusativ: Karten „in“ die Loge. Wo man sitzt: в ло́же."),
    ("yarus", "я́рус", "der Rang", "m", "Наш балко́н на второ́м я́русе.", "Unser Balkon ist im zweiten Rang.", "на я́русе – Präpositiv, denn wo? второ́й → второ́м."),
    ("lyustra", "лю́стра", "der Kronleuchter", "f", "Огро́мная лю́стра га́снет.", "Der riesige Kronleuchter erlischt.", "огро́мная passt zu weiblich лю́стра. Wenn das Licht ausgeht, beginnt es."),
    ("orkestr", "орке́стр", "der Orchestergraben mit dem Orchester", "m", "Орке́стр игра́ет увертю́ру.", "Das Orchester spielt die Ouvertüre.", "увертю́ру – Akkusativ, denn was spielt es? Endung -а → -у. Der Graben heißt орке́стровая я́ма."),
    ("dirizher", "дирижёр", "der Dirigent", "m", "Дирижёр поднима́ет па́лочку.", "Der Dirigent hebt den Taktstock.", "па́лочку – Akkusativ, denn was hebt er?"),
    ("skripka", "скри́пка", "die Geige", "f", "Он игра́ет на скри́пке.", "Er spielt Geige.", "игра́ть на + Präpositiv für ein Instrument: на скри́пке."),
    ("violonchel", "виолонче́ль", "das Cello", "f", "Виолонче́ль звучи́т ни́зко.", "Das Cello klingt tief.", "виолонче́ль ist weiblich, obwohl sie auf -ь endet."),
    ("arfa", "а́рфа", "die Harfe", "f", "А́рфа стои́т сле́ва.", "Die Harfe steht links.", "сле́ва = links. Auf der Harfe spielen: игра́ть на а́рфе."),
    ("baraban", "бараба́н", "die Trommel", "m", "Бараба́н гро́мко бьёт.", "Die Trommel schlägt laut.", "гро́мко – Adverb, denn wie schlägt sie?"),
    ("truba", "труба́", "die Trompete", "f", "Труба́ игра́ет гро́мче всех.", "Die Trompete spielt am lautesten.", "гро́мче всех – „lauter als alle“: Steigerung mit dem Genitiv."),
    ("binokl", "бино́кль", "das Opernglas", "m", "Возьми́те бино́кль.", "Nehmen Sie das Opernglas.", "бино́кль ist männlich; Akkusativ wie Nominativ, denn unbelebt."),
    ("programmka", "програ́ммка", "das Programmheft", "f", "В програ́ммке напи́сано, кто танцу́ет.", "Im Programmheft steht, wer tanzt.", "в програ́ммке – Präpositiv, denn wo steht es? Zwei м."),
    ("buket", "буке́т", "der Blumenstrauß", "m", "Зри́тели да́рят балери́не буке́т.", "Die Zuschauer schenken der Ballerina einen Strauß.", "балери́не – Dativ, denn wem? буке́т – Akkusativ, denn was?"),
]

U = [
    ("parket", "парке́т", "das Parkett (der Boden)", "m", "Парке́т блести́т.", "Das Parkett glänzt.", "Das Wort für die Sitzplätze unten ist парте́р; парке́т ist der Holzboden."),
    ("stena", "стена́", "die Wand", "f", "На стене́ гори́т ла́мпа.", "An der Wand brennt eine Lampe.", "на стене́ – Präpositiv, denn wo?"),
    ("potolok", "потоло́к", "die Decke", "m", "Потоло́к о́чень высо́кий.", "Die Decke ist sehr hoch.", "Betonung am Ende: потоло́к, потолка́."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус идёт вдоль стены́.", "Die Fußleiste läuft entlang der Wand.", "вдоль verlangt den Genitiv: стены́."),
    ("dver", "дверь", "die Tür", "f", "Закро́йте дверь, спекта́кль начина́ется.", "Schließen Sie die Tür, die Vorstellung beginnt.", "дверь ist weiblich."),
    ("kovyor", "ковро́вая доро́жка", "der Läufer im Gang", "f", "Иди́те по доро́жке.", "Gehen Sie auf dem Läufer entlang.", "по + Dativ: entlang, über eine Fläche."),
    ("tsarskaya_lozha", "ца́рская ло́жа", "die Zarenloge", "f", "Ца́рская ло́жа нахо́дится напро́тив сце́ны.", "Die Zarenloge liegt der Bühne gegenüber.", "напро́тив verlangt den Genitiv: сце́ны."),
    ("balkon", "балко́н", "der Balkon (hintere Ränge)", "m", "С балко́на ви́дно всю сце́ну.", "Vom Balkon sieht man die ganze Bühne.", "с балко́на – Genitiv, denn von wo? ви́дно всю сце́ну: Akkusativ, denn was sieht man?"),
    ("plafon", "плафо́н", "das Deckengemälde", "m", "На плафо́не нарисо́ваны му́зы.", "Auf dem Deckengemälde sind Musen gemalt.", "на плафо́не – Präpositiv, denn wo?"),
    ("kolonna", "коло́нна", "die Säule", "f", "У сце́ны стоя́т две коло́нны.", "An der Bühne stehen zwei Säulen.", "у сце́ны – Genitiv. Nach две steht der Genitiv Einzahl: коло́нны."),
    ("portal", "порта́л", "der Bühnenrahmen", "m", "Порта́л сце́ны покры́т зо́лотом.", "Der Bühnenrahmen ist mit Gold überzogen.", "зо́лотом – Instrumental, denn womit überzogen?"),
    ("gerb", "эмбле́ма", "das Zeichen mit der Lyra", "f", "На эмбле́ме нарисо́вана ли́ра.", "Auf dem Zeichen ist eine Lyra gemalt.", "на эмбле́ме – Präpositiv. нарисо́вана passt zu ли́ра."),
    ("vyveska", "на́дпись", "die Aufschrift", "f", "Там на́дпись: «Большо́й теа́тр».", "Dort ist eine Aufschrift: „Bolschoi-Theater“.", "на́дпись ist weiblich, wie viele Wörter auf -ь."),
    ("lambreken", "ламбреке́н", "der obere Vorhangschmuck", "m", "Ламбреке́н виси́т над за́навесом.", "Der Schmuckbehang hängt über dem Vorhang.", "над + Instrumental: за́навесом."),
    ("kist", "кисть", "die Quaste", "f", "Кисть золота́я.", "Die Quaste ist golden.", "кисть ist weiblich; dasselbe Wort heißt auch „Pinsel“ und „Hand“."),
    ("rampa", "ра́мпа", "das Rampenlicht", "f", "Ра́мпа освеща́ет арти́стов сни́зу.", "Die Rampe beleuchtet die Künstler von unten.", "арти́стов – Akkusativ = Genitiv, denn belebt."),
    ("barier", "барье́р", "die Brüstung am Orchestergraben", "m", "Не клади́те су́мку на барье́р!", "Legen Sie die Tasche nicht auf die Brüstung!", "на барье́р – Akkusativ, denn wohin?"),
    ("pult", "дирижёрский пульт", "das Dirigentenpult", "m", "Но́ты лежа́т на дирижёрском пу́льте.", "Die Noten liegen auf dem Dirigentenpult.", "на пу́льте – Präpositiv, denn wo?"),
    ("pyupitr", "пюпи́тр", "der Notenständer", "m", "Пе́ред музыка́нтом стои́т пюпи́тр.", "Vor dem Musiker steht ein Notenständer.", "пе́ред + Instrumental: музыка́нтом."),
    ("noty", "но́ты", "die Noten", "pl", "Музыка́нты чита́ют но́ты.", "Die Musiker lesen Noten.", "но́ты ist Mehrzahl; eine Note: но́та."),
    ("palochka", "па́лочка", "der Taktstock", "f", "Па́лочка лежи́т на пу́льте.", "Der Taktstock liegt auf dem Pult.", "Verkleinerung von па́лка (Stock)."),
    ("lampa", "ла́мпа", "die Pultlampe", "f", "Ла́мпа освеща́ет но́ты.", "Die Lampe beleuchtet die Noten.", "но́ты – Akkusativ, denn was beleuchtet sie?"),
    ("bra", "бра", "die Wandleuchte", "n", "Бра горя́т в ка́ждой ло́же.", "Wandleuchten brennen in jeder Loge.", "бра ist unveränderlich (Fremdwort). в ка́ждой ло́же – Präpositiv."),
    ("smychok", "смычо́к", "der Geigenbogen", "m", "Скрипа́ч берёт смычо́к.", "Der Geiger nimmt den Bogen.", "Das о fällt weg: смычо́к → смычка́."),
    ("kontrabas", "контраба́с", "der Kontrabass", "m", "Контраба́с бо́льше виолонче́ли.", "Der Kontrabass ist größer als das Cello.", "бо́льше + Genitiv: größer als."),
    ("vykhod", "табли́чка «Вы́ход»", "das Ausgangsschild", "f", "Табли́чка «Вы́ход» гори́т и в темноте́.", "Das Ausgangsschild leuchtet auch im Dunkeln.", "в темноте́ – Präpositiv."),
    ("ognetushitel", "огнетуши́тель", "der Feuerlöscher", "m", "В теа́тре есть огнетуши́тель.", "Im Theater gibt es einen Feuerlöscher.", "огнетуши́тель ist männlich (-ь). Das Theater hat 1853 gebrannt."),
    ("stul", "стул", "der Stuhl", "m", "Музыка́нт сиди́т на сту́ле.", "Der Musiker sitzt auf dem Stuhl.", "на сту́ле – Präpositiv, denn wo?"),
    ("lepnina", "лепни́на", "der Stuck", "f", "Потоло́к украша́ет лепни́на.", "Stuck schmückt die Decke.", "Hier ist лепни́на das Subjekt, потоло́к steht im Akkusativ."),
    ("korona", "коро́на", "die Krone", "f", "Над ло́жей виси́т коро́на.", "Über der Loge hängt eine Krone.", "над ло́жей – над + Instrumental."),
    ("podlokotnik", "подлоко́тник", "die Armlehne", "m", "Ру́ка лежи́т на подлоко́тнике.", "Die Hand liegt auf der Armlehne.", "Von ло́коть (Ellbogen): „unter dem Ellbogen“."),
    ("kapeldiner", "капельди́нер", "der Platzanweiser", "m", "Капельди́нер пока́зывает ме́сто.", "Der Platzanweiser zeigt den Platz.", "ме́сто – Akkusativ, denn was zeigt er? Sächlich: wie Nominativ."),
    ("zritel", "зри́тель", "der Zuschauer", "m", "Зри́тель ждёт нача́ла.", "Der Zuschauer wartet auf den Beginn.", "ждать + Genitiv bei etwas Unbestimmtem: нача́ла."),
]

RAUM = dict(
    ansicht=dict(vykhod=dict(x=3.4, z=-1.4, auf=dict(x=0.045, y=2.45, z=-1.4)),
                 stsena=dict(x=7.5, z=-1.4, auf=dict(x=7.5, y=2.6, z=-13.0)), zanaves=dict(x=7.5, z=-0.9, auf=dict(x=7.5, y=3.4, z=-13.0)),
                 lozha=dict(x=7.5, z=-3.0, auf=dict(x=0.5, y=3.0, z=-7.5))),     # Leuchtschild über der Seitentür
    helligkeit=1.4, start=dict(x=7.5, z=-1.4, dreh=0, neig=0.05), boden="parket",
    grenzen=[0.4, -10.6, 14.6, -0.4], hindernisse=[[2.0, -10.2, 6.45, -2.95], [8.55, -10.2, 13.0, -2.95]],
    orte=[dict(ru="Весь зал", de="ganzer Saal"),
          dict(ru="Сце́на", de="Bühne", x=7.5, z=-6.0, dreh=0, neig=0.24),
          dict(ru="Орке́стр", de="Orchestergraben", x=7.5, z=-10.55, dreh=0, neig=-0.5),
          dict(ru="Ряды́", de="die Reihen", x=7.5, z=-2.3, dreh=0, neig=-0.3),
          dict(ru="Ца́рская ло́жа", de="Zarenloge", x=7.5, z=-7.5, dreh=pi, neig=0.2),
          dict(ru="Ло́жи", de="die Logen", x=10.6, z=-10.55, dreh=pi / 2, neig=0.3)],
    figuren=dict(
        dirizher=dict(name="Маэ́стро", stimme="maennlich", haar="#9a958e", oben="#17171c", hose="#17171c", x=7.5, z=-11.55, ry=pi, arme="vor", gross=0.9),
        kapeldiner=dict(name="Ни́на Петро́вна", stimme="weiblich", frau=True, haar="#8a8580", oben="#6e0a16", hose="#23232a", x=6.75, z=-4.6, ry=0.3),
        zritel=dict(name="Па́вел", stimme="maennlich", haar="#4a3424", oben="#2c3e55", hose="#23262d", x=9.93, z=-6.1, ry=pi, sitzt=True),
        anna=dict(name="А́нна", stimme="weiblich", frau=True, haar="#c9a35a", oben="#2f6a62", hose="#2a2a30", x=7.3, z=-1.5, ry=pi, weg=True),
        lena=dict(name="Ле́на", stimme="weiblich", frau=True, haar="#3a2418", oben="#b86a7a", hose="#23232a", x=7.9, z=-1.6, ry=pi, weg=True)),
)

# Standplätze für die Geschichten
EINTRITT = dict(x=7.5, z=-1.4, dreh=0, neig=-0.1)         # Anna und Lena kommen den Gang herein
FALSCH = dict(x=7.55, z=-4.1, dreh=-0.8, neig=-0.22)         # der Mann in der fünften Reihe
PAAR = dict(x=7.5, z=-6.2, dreh=0, neig=-0.08)
PROBE = dict(x=7.5, z=-7.7, dreh=0, neig=0.16)             # Lena auf der Bühne

GESCHICHTEN = [
    dict(id="mesto", ru="Где на́ше ме́сто?", de="Wo ist unser Platz?", zeichen="🎟️", thema="Reihe, Platz, Ordnungszahlen: в пя́том ряду́",
         szenen=[
             dict(ru="А́нна и Ле́на вхо́дят в зри́тельный зал.", de="Anna und Lena betreten den Zuschauerraum.", ort=EINTRITT, figuren=dict(anna=dict(x=7.15, z=-3.5, ry=0, weg=False), lena=dict(x=7.95, z=-3.6, ry=0, weg=False))),
             dict(ru="Капельди́нер смо́трит на биле́ты.", de="Die Platzanweiserin schaut auf die Karten.", blick="kapeldiner"),
             dict(ru="Ваш ряд пя́тый, ме́ста тре́тье и четвёртое.", de="Ihre Reihe ist die fünfte, die Plätze drei und vier.", wer="kapeldiner", blick="ryad"),
             dict(ru="Иди́те пря́мо по прохо́ду.", de="Gehen Sie geradeaus durch den Gang.", wer="kapeldiner", blick="kovyor"),
             dict(ru="Ме́сто тре́тье — вот оно́!", de="Platz drei – da ist er!", wer="anna", blick="mesto", figuren=dict(anna=dict(x=7.5, z=-5.5, ry=1.9, weg=False), lena=dict(x=8.35, z=-6.0, ry=pi / 2, weg=False))),
             dict(ru="Извини́те, вы сиди́те на моём ме́сте.", de="Entschuldigung, Sie sitzen auf meinem Platz.", wer="lena", ort=FALSCH),
             dict(ru="Ой, прости́те! Я перепу́тал ряд.", de="Oh, Verzeihung! Ich habe die Reihe verwechselt.", wer="zritel", ort=FALSCH),
             dict(ru="Ничего́ стра́шного.", de="Nicht schlimm.", wer="lena", ort=FALSCH),
             dict(ru="Отсю́да хорошо́ ви́дно сце́ну?", de="Sieht man von hier die Bühne gut?", wer="anna", blick="stsena"),
             dict(ru="Да, а бино́кль всё равно́ пригоди́тся.", de="Ja, aber das Opernglas wird trotzdem nützlich sein.", wer="lena", blick="binokl"),
             dict(ru="Лю́стра га́снет, и зал замолка́ет.", de="Der Kronleuchter erlischt, und der Saal verstummt.", blick="lyustra"),
         ],
         fragen=[
             ("В како́м ряду́ сидя́т А́нна и Ле́на?", "In welcher Reihe sitzen Anna und Lena?", ("В пя́том.", "In der fünften."),
              [("В тре́тьем.", "In der dritten.", "Drei ist die Nummer eines Platzes, nicht der Reihe."), ("В пе́рвом.", "In der ersten.", "Lies den dritten Satz.")]),
             ("Кто сиди́т на ме́сте Ле́ны?", "Wer sitzt auf Lenas Platz?", ("Зри́тель.", "Ein Zuschauer."),
              [("Капельди́нер.", "Die Platzanweiserin.", "Sie steht am Eingang und zeigt den Weg."), ("Дирижёр.", "Der Dirigent.", "Der Dirigent steht vorne im Graben.")]),
             ("Что пригоди́тся в за́ле?", "Was wird im Saal nützlich sein?", ("Бино́кль.", "Das Opernglas."),
              [("Зонт.", "Der Schirm.", "Im Saal regnet es nicht."), ("Фона́рик.", "Die Taschenlampe.", "Davon ist nicht die Rede.")]),
         ], ordnen=[1, 3, 6, 9, 11]),
    dict(id="provalilos", ru="«Лебеди́ное о́зеро» провали́лось", de="„Schwanensee“ fiel durch", zeichen="🦢", thema="Warum ein berühmtes Ballett zuerst kein Erfolg war",
         szenen=[
             dict(ru="Ле́на у́чится танцева́ть.", de="Lena lernt tanzen.", ort=PAAR, figuren=dict(lena=dict(x=7.1, z=-8.6, ry=0, weg=False), anna=dict(x=7.95, z=-8.4, ry=0, weg=False))),
             dict(ru="Ты зна́ешь, где впервы́е пока́зывали «Лебеди́ное о́зеро»?", de="Weißt du, wo man „Schwanensee“ zum ersten Mal gezeigt hat?", wer="anna"),
             dict(ru="Здесь, в Большо́м теа́тре, в ты́сяча восемьсо́т се́мьдесят седьмо́м году́.", de="Hier, im Bolschoi-Theater, im Jahr 1877.", wer="lena", blick="stsena"),
             dict(ru="Му́зыку написа́л Чайко́вский.", de="Die Musik hat Tschaikowski geschrieben.", wer="lena", blick="orkestr"),
             dict(ru="Наве́рное, все бы́ли в восто́рге?", de="Wahrscheinlich waren alle begeistert?", wer="anna"),
             dict(ru="Нет! Премье́ра провали́лась.", de="Nein! Die Premiere fiel durch.", wer="lena"),
             dict(ru="Пу́блике спекта́кль не понра́вился.", de="Dem Publikum gefiel die Vorstellung nicht.", wer="lena", blick="kreslo"),
             dict(ru="Успе́х пришёл по́зже, в Петербу́рге, в ты́сяча восемьсо́т девяно́сто пя́том году́.", de="Der Erfolg kam später, in Petersburg, im Jahr 1895.", wer="lena"),
             dict(ru="А Чайко́вский?", de="Und Tschaikowski?", wer="anna"),
             dict(ru="Он не дожи́л: он у́мер в девяно́сто тре́тьем.", de="Er hat es nicht erlebt: Er starb 1893.", wer="lena"),
             dict(ru="Жаль. Сего́дня э́то са́мый изве́стный бале́т.", de="Schade. Heute ist es das bekannteste Ballett.", wer="anna", blick="zanaves"),
         ],
         fragen=[
             ("Где была́ премье́ра «Лебеди́ного о́зера»?", "Wo war die Premiere von „Schwanensee“?", ("В Большо́м теа́тре.", "Im Bolschoi-Theater."),
              [("В Петербу́рге.", "In Petersburg.", "Dort kam erst später der Erfolg."), ("В Пари́же.", "In Paris.", "Paris kommt in diesem Gespräch nicht vor.")]),
             ("Как прошла́ премье́ра?", "Wie verlief die Premiere?", ("Она́ провали́лась.", "Sie fiel durch."),
              [("Все бы́ли в восто́рге.", "Alle waren begeistert.", "Das vermutet Anna nur, Lena widerspricht."), ("Её отмени́ли.", "Man sagte sie ab.", "Sie hat stattgefunden.")]),
             ("Когда́ пришёл успе́х?", "Wann kam der Erfolg?", ("В ты́сяча восемьсо́т девяно́сто пя́том году́.", "Im Jahr 1895."),
              [("В ты́сяча восемьсо́т се́мьдесят седьмо́м году́.", "Im Jahr 1877.", "Das ist das Jahr der Premiere."), ("При жи́зни Чайко́вского.", "Zu Tschaikowskis Lebzeiten.", "Er starb 1893, vorher.")]),
         ], ordnen=[2, 3, 6, 8, 10]),
    dict(id="proba", ru="Пе́рвая репети́ция Ле́ны", de="Lenas erste Probe", zeichen="🩰", thema="Auf der Bühne: Befehle und Körper – ле́вая нога́, пра́вая рука́",
         szenen=[
             dict(ru="Сего́дня у Ле́ны пе́рвая репети́ция на большо́й сце́не.", de="Heute hat Lena die erste Probe auf der großen Bühne.", ort=PROBE, figuren=dict(lena=dict(x=7.5, z=-12.45, ry=0, podest=1.3, weg=False), anna=dict(weg=True))),
             dict(ru="Она́ о́чень волну́ется.", de="Sie ist sehr aufgeregt.", ort=PROBE),
             dict(ru="Дирижёр смо́трит на неё из орке́стра.", de="Der Dirigent schaut aus dem Orchester zu ihr.", blick="dirizher", ort=2),
             dict(ru="Не бо́йся! Начнём с са́мого нача́ла.", de="Hab keine Angst! Wir fangen ganz von vorne an.", wer="dirizher"),
             dict(ru="Подними́ пра́вую ру́ку и встань на носки́.", de="Heb den rechten Arm und stell dich auf die Zehenspitzen.", wer="dirizher", ort=PROBE),
             dict(ru="Я стара́юсь, но нога́ дрожи́т.", de="Ich gebe mir Mühe, aber das Bein zittert.", wer="lena", ort=PROBE),
             dict(ru="Э́то норма́льно. Слу́шай му́зыку.", de="Das ist normal. Hör auf die Musik.", wer="dirizher", blick="orkestr"),
             dict(ru="Звучи́т а́рфа, и Ле́на начина́ет танцева́ть.", de="Die Harfe erklingt, und Lena beginnt zu tanzen.", blick="arfa", ort=2),
             dict(ru="Она́ кру́жится всё быстре́е.", de="Sie dreht sich immer schneller.", ort=PROBE),
             dict(ru="Молоде́ц! Для пе́рвого ра́за о́чень хорошо́.", de="Gut gemacht! Für das erste Mal sehr gut.", wer="dirizher", ort=2),
             dict(ru="По́сле репети́ции Ле́не несу́т буке́т.", de="Nach der Probe bringt man Lena einen Strauß.", blick="buket", ort=PROBE),
         ],
         fragen=[
             ("Почему́ Ле́на волну́ется?", "Warum ist Lena aufgeregt?", ("У неё пе́рвая репети́ция на большо́й сце́не.", "Sie hat ihre erste Probe auf der großen Bühne."),
              [("Она́ опозда́ла.", "Sie ist zu spät gekommen.", "Davon steht nichts da."), ("Она́ забы́ла но́ты.", "Sie hat die Noten vergessen.", "Lena tanzt, sie spielt nicht.")]),
             ("Что дрожи́т у Ле́ны?", "Was zittert bei Lena?", ("Нога́.", "Das Bein."),
              [("Рука́.", "Der Arm.", "Den Arm soll sie heben; zittern tut etwas anderes."), ("Го́лос.", "Die Stimme.", "Lena sagt, was zittert: нога́.")]),
             ("Что она́ получа́ет по́сле репети́ции?", "Was bekommt sie nach der Probe?", ("Буке́т.", "Einen Strauß."),
              [("Бино́кль.", "Ein Opernglas.", "Das gehört ins Publikum."), ("Биле́т.", "Eine Karte.", "Lies den letzten Satz.")]),
         ], ordnen=[1, 3, 5, 8, 11]),
]


def _a(ru, de, ziel, hinweis, danach, **falsch):
    return dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach, falsch=falsch)


AUFTRAG = dict(stufe="Vor der Vorstellung", titel="Пе́ред спекта́клем", text="Die Platzanweiserin Nina Petrowna braucht Hilfe. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    _a("Покажи́те мне ва́ше ме́сто.", "Zeigen Sie mir Ihren Platz.", "mesto", "Das goldene Schildchen an der Rückenlehne.", ("Пя́тый ряд. Пра́вильно!", "Fünfte Reihe. Richtig!"), ryad="Das ist die Tafel mit der Reihennummer."),
    _a("Найди́те но́мер ря́да.", "Finden Sie die Nummer der Reihe.", "ryad", "Die Tafeln am Gang, an den Reihenenden.", ("Э́то ваш ряд.", "Das ist Ihre Reihe."), mesto="Das ist das Schildchen am Sitz."),
    _a("Сади́тесь в кре́сло.", "Setzen Sie sich in den Sessel.", "kreslo", "Die roten Sitze im Parterre.", ("Удо́бно? Прекра́сно.", "Bequem? Wunderbar."), stul="Das ist ein Stuhl, kein Sessel."),
    _a("Посмотри́те на за́навес.", "Schauen Sie auf den Vorhang.", "zanaves", "Der große rote Stoff vor der Bühne.", ("Он ско́ро подни́мется.", "Er geht gleich hoch."), lambreken="Das ist nur der Schmuck oben."),
    _a("Где дирижёр? Покажи́те его́!", "Wo ist der Dirigent? Zeigen Sie ihn!", "dirizher", "Ganz vorne im Graben, mit dem Rücken zu Ihnen.", ("Ти́ше, он начина́ет.", "Leise, er beginnt."), pult="Das ist sein Pult."),
    _a("Возьми́те бино́кль.", "Nehmen Sie das Opernglas.", "binokl", "Es liegt auf einem Sitz im rechten Block.", ("Тепе́рь всё ви́дно!", "Jetzt sieht man alles!"), programmka="Das ist das Programmheft."),
    _a("Прочита́йте програ́ммку.", "Lesen Sie das Programmheft.", "programmka", "Es liegt auf einem Sitz im linken Block.", ("Сего́дня «Лебеди́ное о́зеро».", "Heute ist „Schwanensee“."), noty="Das sind Noten für die Musiker."),
    _a("Где скри́пка?", "Wo ist die Geige?", "skripka", "Unten im Orchestergraben.", ("Скри́пки уже́ настра́ивают.", "Die Geigen werden schon gestimmt."), violonchel="Das ist das Cello, es ist größer.", kontrabas="Das ist der Kontrabass."),
    _a("Найди́те а́рфу.", "Finden Sie die Harfe.", "arfa", "Ganz links im Graben, golden.", ("Како́й краси́вый звук!", "Was für ein schöner Klang!"), skripka="Das ist die Geige."),
    _a("Посмотри́те наве́рх: где лю́стра?", "Schauen Sie nach oben: Wo ist der Kronleuchter?", "lyustra", "Mitten unter der Decke.", ("Она́ сейча́с пога́снет.", "Er erlischt gleich."), bra="Das sind Wandleuchten.", plafon="Das ist das Deckengemälde."),
    _a("Покажи́те ца́рскую ло́жу.", "Zeigen Sie die Zarenloge.", "tsarskaya_lozha", "Hinten in der Mitte, der Bühne gegenüber.", ("Там сидя́т почётные го́сти.", "Dort sitzen Ehrengäste."), lozha="Das ist eine gewöhnliche Loge an der Seite."),
    _a("Положи́те цветы́ к сце́не.", "Legen Sie die Blumen an die Bühne.", "buket", "Der Strauß auf der Vorbühne.", ("Арти́сты бу́дут ра́ды.", "Die Künstler werden sich freuen.")),
    _a("Где вы́ход?", "Wo ist der Ausgang?", "vykhod", "Die grünen Schilder über den Türen.", ("В антра́кте туда́ иду́т все.", "In der Pause gehen alle dorthin."), dver="Das ist die Tür selbst; gefragt ist das Schild."),
])

REGEL_RYAD = ("<p><b>Wo sitzt man?</b> <b>в</b> + Präpositiv: в пе́рвом, тре́тьем, пя́том <b>ряду́</b> (bei ряд betont auf -у́); <b>на</b> пя́том <b>ме́сте</b>; <b>в ло́же</b>, <b>на балко́не</b>.</p>"
              "<p><b>Wohin?</b> Akkusativ: в пя́тый ряд, на тре́тье ме́сто, в ло́жу.</p>")
REGEL_MNENIE = ("<p><b>Gefallen:</b> Wem gefällt es? <b>Dativ</b> + <b>понра́вился / понра́вилась / понра́вилось</b>. Die Form richtet sich nach dem, was gefällt: спекта́кль понра́вил<b>ся</b>, му́зыка понра́вила<b>сь</b>.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="ryad", titel="Reihe und Platz", zeichen="🎟️", art="luecke", runde=8, regel=REGEL_RYAD, aufgaben=[
        _l("Мы сиди́м в … ряду́.", "Wir sitzen in der fünften Reihe.", "пя́том", "Präpositiv (wo?): пя́тый → в пя́том.", ("пя́тый", "der fünfte", "Das ist der Nominativ. Nach в (wo?) steht der Präpositiv."), ("пя́тую", "die fünfte", "ряд ist männlich, und gefragt ist „wo?“."), blick="ryad"),
        _l("Ва́ше ме́сто в … ряду́.", "Ihr Platz ist in der ersten Reihe.", "пе́рвом", "Präpositiv: пе́рвый → в пе́рвом.", ("пе́рвое", "das erste", "пе́рвое gehört zu einem sächlichen Wort; ряд ist männlich."), ("одно́м", "in einem", "одно́м heißt „in einem“; gesucht ist die Ordnungszahl.")),
        _l("Я сажу́сь на … ме́сто.", "Ich setze mich auf den dritten Platz.", "тре́тье", "Wohin? Akkusativ sächlich: тре́тье ме́сто.", ("тре́тьем", "auf dem dritten", "Präpositiv wäre „wo?“; hier: wohin?"), ("тре́тий", "der dritte", "ме́сто ist sächlich, nicht männlich."), blick="mesto"),
        _l("Она́ сиди́т на … ме́сте.", "Sie sitzt auf dem vierten Platz.", "четвёртом", "Wo? Präpositiv: четвёртое → на четвёртом.", ("четвёртое", "den vierten", "Das wäre „wohin?“; sie sitzt schon."), ("четы́ре", "vier", "четы́ре ist die Zahl; gesucht ist „der vierte“.")),
        _l("У них биле́ты в ….", "Sie haben Karten für die Loge.", "ло́жу", "в + Akkusativ: Karten „in“ die Loge. ло́жа → ло́жу.", ("ло́же", "in der Loge", "в ло́же sagt man, wo jemand sitzt."), ("ло́жа", "die Loge", "Nach в braucht man einen Fall: Akkusativ."), blick="lozha"),
        _l("Ле́на стои́т на ….", "Lena steht auf der Bühne.", "сце́не", "Wo? на + Präpositiv: на сце́не.", ("сце́ну", "auf die Bühne (wohin)", "Akkusativ wäre „wohin?“; sie steht schon dort."), ("сце́ны", "der Bühne", "Das ist der Genitiv."), blick="stsena"),
        _l("Орке́стр сиди́т пе́ред ….", "Das Orchester sitzt vor der Bühne.", "сце́ной", "пе́ред + Instrumental: сце́ной.", ("сце́ну", "die Bühne (Akk.)", "пе́ред verlangt den Instrumental."), ("сце́не", "auf der Bühne", "на сце́не wäre „auf“; пе́ред heißt „vor“."), blick="orkestr"),
        _l("В … ряду́ пло́хо ви́дно.", "In der letzten Reihe sieht man schlecht.", "после́днем", "Präpositiv: после́дний → в после́днем (weiche Endung -ем).", ("после́дним", "mit dem letzten", "Das ist der Instrumental."), ("после́дний", "der letzte", "Nominativ passt nach в (wo?) nicht.")),
    ]),
    dict(id="mnenie", titel="Wie hat es dir gefallen?", zeichen="💬", art="bauen", runde=6, regel=REGEL_MNENIE, aufgaben=[
        dict(ru="Мне о́чень понра́вился спекта́кль.", de="Die Vorstellung hat mir sehr gefallen.", dazu=["понра́вилась"], auch=["Спекта́кль мне о́чень понра́вился."], erkl="спекта́кль ist männlich: понра́вился. Wem? мне (Dativ)."),
        dict(ru="Ле́не понра́вилась му́зыка.", de="Lena hat die Musik gefallen.", dazu=["Ле́на"], auch=["Му́зыка понра́вилась Ле́не."], erkl="му́зыка ist weiblich: понра́вилась. Wem? Ле́не (Dativ)."),
        dict(ru="Нам не понра́вился коне́ц.", de="Uns hat das Ende nicht gefallen.", dazu=["Мы"], erkl="нам – Dativ von мы; коне́ц ist männlich."),
        dict(ru="По-мо́ему, дирижёр великоле́пный.", de="Meiner Meinung nach ist der Dirigent großartig.", dazu=["великоле́пно"], erkl="по-мо́ему = meiner Meinung nach; das Adjektiv passt zu дирижёр."),
        dict(ru="Како́е краси́вое пла́тье у балери́ны!", de="Was für ein schönes Kleid die Ballerina hat!", dazu=["краси́вая"], erkl="пла́тье ist sächlich: како́е краси́вое."),
        dict(ru="Я хочу́ посмотре́ть э́тот бале́т ещё раз.", de="Ich will dieses Ballett noch einmal sehen.", dazu=["э́та"], erkl="бале́т – Akkusativ, unbelebt wie Nominativ: э́тот."),
    ]),
    dict(id="paare", titel="Wörter im Saal", zeichen="🎻", art="paare", runde=3, regel="<p>Die Wörter rund um den Saal. Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Im Saal", paare=[["ряд", "die Reihe"], ["ме́сто", "der Platz"], ["ло́жа", "die Loge"], ["я́рус", "der Rang"], ["парте́р", "das Parterre"]]),
        dict(titel="Orchester", paare=[["скри́пка", "die Geige"], ["а́рфа", "die Harfe"], ["бараба́н", "die Trommel"], ["труба́", "die Trompete"], ["дирижёр", "der Dirigent"]]),
        dict(titel="Auf der Bühne", paare=[["за́навес", "der Vorhang"], ["бале́т", "das Ballett"], ["декора́ция", "das Bühnenbild"], ["антра́кт", "die Pause"], ["репети́ция", "die Probe"]]),
    ]),
]
