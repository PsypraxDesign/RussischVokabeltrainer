"""Newski-Prospekt in St. Petersburg (weiße Nacht): Wörter, Raum, sechs Lektionen, Aufträge, Übungen.
Raum: werkzeuge/haus_blender/nevskiy.py · Fakten: werkzeuge/petersburg/quellen.md · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py nevskiy"""
from math import pi

ZIMMER = dict(titel=("Не́вский проспе́кт", "Der Newski-Prospekt"), praep="на", hin=("Я иду́ на Не́вский проспе́кт.", "Ich gehe auf den Newski-Prospekt."),
              laden="Die weiße Nacht beginnt …", farbe="#2f5f8f", nebenan=["poezd", "ermitazh", "russkiy_muzey", "krepost", "dostoevskiy", "yusupov", "kronshtadt", "kinoatelye"],
              hinweis="Eine weiße Nacht in St. Petersburg: Vom Moskauer Bahnhof führt der Newski-Prospekt nach Westen bis zur Admiralität. Tippe alles an: Jedes Ding hat einen Namen. Die Straße ist stark verdichtet – in Wirklichkeit ist sie viereinhalb Kilometer lang.")

W = [
    ("prospekt", "проспе́кт", "der Prospekt, die Prachtstraße", "m", "Э́то Не́вский проспе́кт.", "Das ist der Newski-Prospekt.", "на проспе́кте – Präpositiv, denn wo? Man sagt на, nicht в."),
    ("vokzal", "вокза́л", "der Bahnhof", "m", "По́езд прихо́дит на Моско́вский вокза́л.", "Der Zug kommt am Moskauer Bahnhof an.", "на вокза́л – Akkusativ, denn wohin? Bei вокза́л steht на. Der Bahnhof in Petersburg heißt Moskauer Bahnhof, weil die Züge nach Moskau fahren."),
    ("most", "мост", "die Brücke", "m", "Мы стои́м на мосту́.", "Wir stehen auf der Brücke.", "на мосту́ – Präpositiv mit der Endung -у́, denn wo? Ebenso: в саду́, на берегу́."),
    ("kon", "конь", "das Pferd, das Ross", "m", "На мосту́ четы́ре коня́.", "Auf der Brücke sind vier Pferde.", "четы́ре коня́ – nach 2, 3, 4 steht der Genitiv Einzahl. Конь ist das edle Pferd; im Alltag sagt man ло́шадь."),
    ("kanal", "кана́л", "der Kanal", "m", "Кана́л Грибое́дова у́зкий.", "Der Gribojedow-Kanal ist schmal.", "кана́л Грибое́дова – Genitiv, denn wessen Kanal? Er ist nach dem Dichter Gribojedow benannt."),
    ("reka", "река́", "der Fluss", "f", "Фонта́нка – река́.", "Die Fontanka ist ein Fluss.", "Mehrzahl: ре́ки – die Betonung wandert."),
    ("sobor", "собо́р", "die Kathedrale", "m", "Пе́ред собо́ром стои́т па́мятник.", "Vor der Kathedrale steht ein Denkmal.", "пе́ред собо́ром – Instrumental, denn пе́ред (vor, wo?) verlangt ihn. Es ist die Kasaner Kathedrale: Каза́нский собо́р."),
    ("kolonna", "коло́нна", "die Säule", "f", "У собо́ра мно́го коло́нн.", "Die Kathedrale hat viele Säulen.", "мно́го коло́нн – Genitiv Mehrzahl nach мно́го; die Endung fällt weg."),
    ("kupol", "ку́пол", "die Kuppel", "m", "Ку́пол собо́ра высо́кий.", "Die Kuppel der Kathedrale ist hoch.", "собо́ра – Genitiv, denn wessen Kuppel?"),
    ("pamyatnik", "па́мятник", "das Denkmal", "m", "Э́то па́мятник Куту́зову.", "Das ist das Denkmal für Kutusow.", "Куту́зову – Dativ, denn für wen? Ein Denkmal „für jemanden“ steht im Russischen im Dativ."),
    ("dom_knigi", "Дом кни́ги", "das Haus des Buches (Singer-Haus)", "m", "Э́то знамени́тый Дом кни́ги.", "Das ist das berühmte Haus des Buches.", "кни́ги – Genitiv, denn wessen Haus? Die Petersburger nennen es auch дом Зи́нгера."),
    ("shar", "шар", "die Kugel", "m", "На кры́ше стекля́нный шар.", "Auf dem Dach ist eine Glaskugel.", "на кры́ше – Präpositiv, denn wo? Endung -а → -е."),
    ("dvor", "Гости́ный двор", "das Gostiny Dwor (Kaufhaus)", "m", "Мы идём в Гости́ный двор.", "Wir gehen ins Gostiny Dwor.", "в Гости́ный двор – Akkusativ, denn wohin? Wörtlich: Hof der Kaufleute (гость hieß einst Fernhändler)."),
    ("kafe", "кафе́", "das Café", "n", "Мы сиди́м в кафе́.", "Wir sitzen im Café.", "кафе́ ist sächlich und wird nie verändert: в кафе́, из кафе́."),
    ("admiralteystvo", "Адмиралте́йство", "die Admiralität", "n", "Проспе́кт идёт до Адмиралте́йства.", "Der Prospekt führt bis zur Admiralität.", "до Адмиралте́йства – Genitiv, denn до (bis) verlangt ihn. Endung -о → -а."),
    ("shpil", "шпиль", "die Turmspitze", "m", "Золото́й шпиль ви́дно издалека́.", "Die goldene Spitze sieht man von Weitem.", "шпиль ist männlich, obwohl es auf -ь endet. ви́дно = man sieht."),
    ("korablik", "кора́блик", "das Schiffchen", "m", "На шпи́ле кора́блик.", "Auf der Spitze ist ein Schiffchen.", "кора́блик ist die Verkleinerung von кора́бль (Schiff). Es ist ein Wahrzeichen der Stadt."),
    ("fonar", "фона́рь", "die Laterne", "m", "Фона́рь гори́т.", "Die Laterne brennt.", "фона́рь ist männlich: два фонаря́. In den weißen Nächten braucht man sie kaum."),
    ("trolleybus", "тролле́йбус", "der Obus", "m", "Мы е́дем на тролле́йбусе.", "Wir fahren mit dem Obus.", "на тролле́йбусе – на + Präpositiv, denn womit fahren? Man sagt auch тролле́йбусом (Instrumental)."),
    ("perekhod", "перехо́д", "der Zebrastreifen, Übergang", "m", "Перехо́д там.", "Der Übergang ist dort.", "перейти́ у́лицу по перехо́ду – по + Dativ: über den Übergang gehen."),
    ("metro", "метро́", "die Metro", "n", "Где вход в метро́?", "Wo ist der Eingang zur Metro?", "метро́ ist sächlich und unveränderlich: на метро́ – mit der Metro."),
    ("kater", "ка́тер", "das Ausflugsboot", "m", "Ка́тер плывёт по Фонта́нке.", "Das Boot fährt auf der Fontanka.", "по Фонта́нке – по + Dativ, denn die Fontanka entlang. плыть – schwimmen, mit dem Schiff fahren."),
]

U = [
    ("dom", "дом", "das Haus", "m", "Дом ста́рый и краси́вый.", "Das Haus ist alt und schön.", "Mehrzahl: дома́ – mit betontem -а́."),
    ("okno", "окно́", "das Fenster", "n", "В окне́ гори́т свет.", "Im Fenster brennt Licht.", "в окне́ – Präpositiv, denn wo?"),
    ("dver", "дверь", "die Tür", "f", "Дверь откры́та.", "Die Tür ist offen.", "дверь ist weiblich: откры́та."),
    ("krysha", "кры́ша", "das Dach", "f", "Кры́ша се́рая.", "Das Dach ist grau.", "на кры́ше – auf dem Dach."),
    ("bashnya", "ба́шня", "der Turm", "f", "На ба́шне часы́.", "Am Turm ist eine Uhr.", "на ба́шне – Präpositiv, Endung -я → -е."),
    ("vitrina", "витри́на", "das Schaufenster", "f", "В витри́не кни́ги.", "Im Schaufenster sind Bücher.", "в витри́не – Präpositiv, denn wo?"),
    ("vyveska", "вы́веска", "das Ladenschild", "f", "Я чита́ю вы́веску.", "Ich lese das Schild.", "вы́веску – Akkusativ, denn was? Endung -а → -у."),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ на вокза́ле спеша́т.", "Die Uhr am Bahnhof geht vor.", "часы́ gibt es nur in der Mehrzahl: спеша́т."),
    ("krest", "крест", "das Kreuz", "m", "На ку́поле крест.", "Auf der Kuppel ist ein Kreuz.", "на ку́поле – Präpositiv, denn wo?"),
    ("postament", "постаме́нт", "der Sockel", "m", "Конь стои́т на постаме́нте.", "Das Pferd steht auf dem Sockel.", "на постаме́нте – Präpositiv."),
    ("yunosha", "ю́ноша", "der junge Mann (Figur)", "m", "Ю́ноша де́ржит коня́.", "Der junge Mann hält das Pferd.", "ю́ноша ist männlich, obwohl es auf -а endet. коня́ – Akkusativ wie Genitiv, denn ein Lebewesen."),
    ("stolik", "сто́лик", "das Tischchen", "m", "Сто́лик свобо́ден.", "Das Tischchen ist frei.", "Verkleinerung von стол; im Café sagt man сто́лик."),
    ("stul", "стул", "der Stuhl", "m", "Мо́жно взять э́тот стул?", "Darf ich diesen Stuhl nehmen?", "Mehrzahl: сту́лья."),
    ("chashka", "ча́шка", "die Tasse", "f", "Ча́шка ча́я, пожа́луйста.", "Eine Tasse Tee, bitte.", "ча́я – Genitiv, denn eine Tasse wovon?"),
    ("perila", "пери́ла", "das Geländer", "pl", "Не сади́тесь на пери́ла!", "Setzt euch nicht auf das Geländer!", "пери́ла gibt es nur in der Mehrzahl."),
    ("naberezhnaya", "на́бережная", "die Uferstraße, der Kai", "f", "Мы гуля́ем по на́бережной.", "Wir spazieren am Ufer entlang.", "по на́бережной – по + Dativ. на́бережная wird wie ein Adjektiv gebeugt."),
    ("trotuar", "тротуа́р", "der Gehweg", "m", "Иди́ по тротуа́ру!", "Geh auf dem Gehweg!", "по тротуа́ру – по + Dativ, denn entlang."),
    ("doroga", "доро́га", "die Fahrbahn, der Weg", "f", "Осторо́жно на доро́ге!", "Vorsicht auf der Straße!", "на доро́ге – Präpositiv."),
    ("mashina", "маши́на", "das Auto", "f", "Маши́на кра́сная.", "Das Auto ist rot.", "на маши́не – mit dem Auto."),
    ("koleso", "колесо́", "das Rad", "n", "У тролле́йбуса шесть колёс.", "Der Obus hat sechs Räder.", "шесть колёс – nach 5 und mehr Genitiv Mehrzahl."),
    ("svetofor", "светофо́р", "die Ampel", "m", "Светофо́р зелёный.", "Die Ampel ist grün.", "на зелёный свет – bei Grün."),
    ("velosiped", "велосипе́д", "das Fahrrad", "m", "Велосипе́д стои́т у стены́.", "Das Fahrrad steht an der Wand.", "у стены́ – Genitiv, denn у verlangt ihn."),
    ("skameyka", "скаме́йка", "die Bank", "f", "Дава́йте посиди́м на скаме́йке.", "Setzen wir uns ein bisschen auf die Bank.", "на скаме́йке – Präpositiv."),
    ("urna", "у́рна", "der Abfalleimer", "f", "Брось биле́т в у́рну.", "Wirf die Karte in den Abfalleimer.", "в у́рну – Akkusativ, denn wohin?"),
    ("kiosk", "кио́ск", "der Kiosk", "m", "В кио́ске продаю́т моро́женое.", "Am Kiosk verkauft man Eis.", "в кио́ске – Präpositiv."),
    ("morozhenoe", "моро́женое", "das Speiseeis", "n", "Два моро́женых, пожа́луйста.", "Zwei Eis, bitte.", "моро́женое wird wie ein Adjektiv gebeugt. Russen essen Eis auch im Winter."),
    ("ostanovka", "остано́вка", "die Haltestelle", "f", "Мы ждём на остано́вке.", "Wir warten an der Haltestelle.", "на остано́вке – Präpositiv."),
    ("tablichka", "табли́чка", "das Hinweisschild", "f", "На табли́чке: Ани́чков мост.", "Auf dem Schild steht: Anitschkow-Brücke.", "на табли́чке – Präpositiv."),
    ("karta", "ка́рта", "der Stadtplan", "f", "Посмотри́ на ка́рту.", "Schau auf den Plan.", "на ка́рту – Akkusativ, denn wohin schaut man?"),
    ("ukazatel", "указа́тель", "der Wegweiser", "m", "Указа́тель пока́зывает, куда́ идти́.", "Der Wegweiser zeigt, wohin man gehen muss.", "указа́тель ist männlich; куда́ – wohin."),
    ("kassa", "ка́сса", "die Kasse", "f", "Биле́ты на ка́тер – в ка́ссе.", "Karten für das Boot gibt es an der Kasse.", "в ка́ссе – Präpositiv."),
    ("chemodan", "чемода́н", "der Koffer", "m", "Мой чемода́н тяжёлый.", "Mein Koffer ist schwer.", "Mehrzahl: чемода́ны."),
    ("yashchik", "почто́вый я́щик", "der Briefkasten", "m", "Брось откры́тку в почто́вый я́щик.", "Wirf die Postkarte in den Briefkasten.", "в я́щик – Akkusativ, denn wohin?"),
    ("tsvety", "цветы́", "die Blumen", "pl", "Ско́лько стоя́т цветы́?", "Was kosten die Blumen?", "Einzahl: цвето́к."),
    ("derevo", "де́рево", "der Baum", "n", "Де́рево в ка́дке.", "Ein Baum im Kübel.", "Mehrzahl: дере́вья."),
    ("golub", "го́лубь", "die Taube", "m", "Го́лубь ест хлеб.", "Die Taube frisst Brot.", "го́лубь ist männlich."),
    ("flag", "флаг", "die Fahne", "m", "На ба́шне флаг.", "Am Turm ist eine Fahne.", "на ба́шне – Präpositiv."),
    ("balkon", "балко́н", "der Balkon", "m", "На балко́не никого́ нет.", "Auf dem Balkon ist niemand.", "никого́ нет – Genitiv bei Verneinung."),
    ("nebo", "не́бо", "der Himmel", "n", "Но́чью не́бо све́тлое.", "In der Nacht ist der Himmel hell.", "но́чью – in der Nacht (Instrumental)."),
    ("gid", "экскурсово́д", "die Stadtführerin", "m", "Экскурсово́д расска́зывает о го́роде.", "Die Stadtführerin erzählt von der Stadt.", "о го́роде – о + Präpositiv, denn worüber? экскурсово́д ist auch für Frauen männlich."),
    ("prohozhiy", "прохо́жий", "der Passant", "m", "Спроси́ прохо́жего.", "Frag einen Passanten.", "прохо́жего – Akkusativ wie Genitiv, denn ein Mensch."),
    ("prodavets", "продавщи́ца", "die Verkäuferin", "f", "Продавщи́ца даёт моро́женое.", "Die Verkäuferin reicht das Eis.", "Männlich: продаве́ц."),
]

GID = dict(name="Со́фья Алексе́евна", stimme="weiblich", frau=True, haar="#7a4a2a", oben="#2f5f8f", hose="#3a3a46", wort="gid")
PAPA = dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a")
MAMA = dict(name="Ве́ра", stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66")
MASHA = dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78)

RAUM = dict(
    start=dict(x=65.5, z=-15.0, dreh=pi / 2, neig=0.06), boden="doroga", himmel='weit', himmelArt='weisse_nacht', helligkeit=1.5, raster=3.6,
    boeden=[["trotuar", -2, -32, 78, -23], ["trotuar", -2, -9, 78, 1]], grenzen=[5.6, -26.5, 71.5, -5.5],
    orte=[dict(ru="Не́вский проспе́кт", de="ganze Straße"),
          dict(ru="Вокза́л", de="Moskauer Bahnhof", x=60.0, z=-16.0, dreh=-pi / 2, neig=0.14),
          dict(ru="Ани́чков мост", de="Brücke mit den Pferden", x=64.0, z=-16.0, dreh=1.25, neig=0.05),
          dict(ru="Гости́ный двор", de="Arkaden, Metro", x=40.0, z=-17.0, dreh=pi, neig=0.12),
          dict(ru="Дом кни́ги", de="Singer-Haus", x=21.0, z=-13.0, dreh=0.0, neig=0.3),
          dict(ru="Каза́нский собо́р", de="Säulen und Kuppel", x=16.5, z=-17.0, dreh=pi, neig=0.22),
          dict(ru="Кафе́", de="Literaturcafé", x=9.5, z=-20.5, dreh=0.0, neig=0.04),
          dict(ru="Адмиралте́йство", de="goldene Spitze", x=20.0, z=-16.0, dreh=pi / 2, neig=0.3),
          dict(ru="Указа́тель", de="Wohin weiter?", x=57.0, z=-11.6, dreh=pi, neig=0.04)],
    spiegel=[38.0, 2.0, -16.0],
    # feste Standplätze fürs Hinführen: Wasser und Ufermauer sieht man nur vom Geländer aus
    ansicht=dict(kanal=dict(x=27.5, z=-26.4, auf=dict(x=27.5, y=-0.7, z=-29.0)), reka=dict(x=53.7, z=-26.4, auf=dict(x=54.0, y=-0.7, z=-28.8)),
                 kater=dict(x=59.3, z=-26.4, auf=dict(x=56.8, y=0.2, z=-29.3)), naberezhnaya=dict(x=26.2, z=-26.4, auf=dict(x=25.0, y=0.1, z=-28.0)),
                 prospekt=dict(x=67.5, z=-13.6, auf=dict(x=67.5, y=1.6, z=-9.3)), vokzal=dict(x=61.0, z=-16.0, auf=dict(x=73.0, y=3.5, z=-16.0)),
                 admiralteystvo=dict(x=19.0, z=-16.0, auf=dict(x=3.0, y=5.0, z=-16.0)), trolleybus=dict(x=36.0, z=-11.0, auf=dict(x=35.7, y=2.4, z=-20.4)),
                 kolonna=dict(x=16.5, z=-18.0, auf=dict(x=16.5, y=2.8, z=-4.5))),
    figuren=dict(
        gid=dict(GID, x=62.0, z=-11.5, ry=pi / 2),
        prohozhiy=dict(name="Пётр Ива́нович", stimme="maennlich", haar="#c9c4bc", oben="#6a6a52", hose="#3f3a34", x=24.0, z=-7.6, ry=pi),
        prodavets=dict(name="Ни́на", stimme="weiblich", frau=True, haar="#b88a4a", oben="#e8b7c2", hose="#4a5f68", x=34.3, z=-26.15, ry=0.0),
        andrey=dict(PAPA, x=60.0, z=-14.0, ry=pi / 2, weg=True),
        mama=dict(MAMA, x=60.0, z=-16.0, ry=pi / 2, weg=True),
        masha=dict(MASHA, x=60.0, z=-15.0, ry=pi / 2, weg=True)),
)


def _ort(x, z, ax, ay, az):
    return dict(x=x, z=z, auf=dict(x=ax, y=ay, z=az))


Q_NEV = ["ru.wikipedia.org: Невский проспект", "https://ru.wikipedia.org/wiki/Невский_проспект"]
Q_SPB = ["ru.wikipedia.org: Петропавловская крепость", "https://ru.wikipedia.org/wiki/Петропавловская_крепость"]
Q_STADT = ["ru.wikipedia.org: Санкт-Петербург", "https://ru.wikipedia.org/wiki/Санкт-Петербург"]
Q_BUS = ["ru.wikipedia.org: Санкт-петербургский автобус", "https://ru.wikipedia.org/wiki/Санкт-петербургский_автобус"]
Q_NOCH = ["ru.wikipedia.org: Белые ночи", "https://ru.wikipedia.org/wiki/Белые_ночи"]
Q_ANI = ["ru.wikipedia.org: Аничков мост", "https://ru.wikipedia.org/wiki/Аничков_мост"]
Q_DOM = ["ru.wikipedia.org: Дом компании «Зингер»", "https://ru.wikipedia.org/wiki/Дом_компании_«Зингер»"]
Q_KAZ = ["ru.wikipedia.org: Казанский собор", "https://ru.wikipedia.org/wiki/Казанский_собор_(Санкт-Петербург)"]
Q_GOG = ["ru.wikipedia.org: Невский проспект (повесть)", "https://ru.wikipedia.org/wiki/Невский_проспект_(повесть)"]

# Standplätze der Szenen
AM_VOKZAL = _ort(55.0, -14.0, 62.0, 1.3, -13.6)          # Blick nach Osten: Familie, dahinter der Bahnhof
VOKZAL = _ort(60.0, -16.0, 72.0, 5.0, -16.0)
FAMILIE = dict(andrey=dict(x=59.6, z=-12.6, ry=-pi / 2, weg=False), mama=dict(x=59.6, z=-14.0, ry=-pi / 2, weg=False),
               masha=dict(x=59.6, z=-15.2, ry=-pi / 2, weg=False), gid=dict(x=58.8, z=-11.2, ry=-2.0))

GESCHICHTEN = [
    dict(id="priyezd", ru="Прие́хали!", de="Angekommen!", zeichen="🚆", thema="Ankunft und nach dem Weg fragen", quellen=[Q_NEV],
         szenen=[
             dict(ru="У́тром по́езд из Москвы́ пришёл в Петербу́рг.", de="Am Morgen ist der Zug aus Moskau in Petersburg angekommen.", ort=VOKZAL),
             dict(ru="Андре́й, Ве́ра и Ма́ша выхо́дят из вокза́ла.", de="Andrej, Vera und Mascha kommen aus dem Bahnhof.", figuren=FAMILIE, ort=AM_VOKZAL),
             dict(ru="Извини́те, где Не́вский проспе́кт?", de="Entschuldigen Sie, wo ist der Newski-Prospekt?", wer="andrey", ort=AM_VOKZAL),
             dict(ru="Вы уже́ на нём! Э́то и есть Не́вский.", de="Sie sind schon drauf! Das ist der Newski.", wer="gid", ort=AM_VOKZAL),
             dict(ru="Как пройти́ к Эрмита́жу?", de="Wie kommt man zur Eremitage?", wer="mama", ort=AM_VOKZAL),
             dict(ru="Иди́те пря́мо, до Адмиралте́йства.", de="Gehen Sie geradeaus bis zur Admiralität.", wer="gid", ort=_ort(48.0, -16.0, 2.0, 7.0, -16.0)),
             dict(ru="Пото́м поверни́те напра́во.", de="Dann biegen Sie rechts ab.", wer="gid", ort=_ort(18.0, -16.0, 2.0, 7.0, -16.0)),
             dict(ru="Э́то далеко́?", de="Ist das weit?", wer="masha", ort=AM_VOKZAL),
             dict(ru="Четы́ре киломе́тра. Мо́жно на тролле́йбусе.", de="Vier Kilometer. Man kann mit dem Obus fahren.", wer="gid", ort=_ort(43.0, -14.0, 36.0, 1.6, -20.4)),
             dict(ru="Нет, мы пойдём пешко́м!", de="Nein, wir gehen zu Fuß!", wer="masha", ort=AM_VOKZAL),
         ],
         fragen=[
             ("Отку́да прие́хал по́езд?", "Woher ist der Zug gekommen?", ("Из Москвы́.", "Aus Moskau."),
              [("Из Казани́.", "Aus Kasan.", "Der erste Satz nennt die Stadt."), ("Из Петербу́рга.", "Aus Petersburg.", "Dorthin ist der Zug gefahren.")]),
             ("Куда́ хо́чет ма́ма?", "Wohin möchte Mama?", ("В Эрмита́ж.", "In die Eremitage."),
              [("В метро́.", "In die Metro.", "Sie fragt nach einem Museum."), ("В кафе́.", "Ins Café.", "Davon ist keine Rede.")]),
             ("Где поверну́ть напра́во?", "Wo biegt man rechts ab?", ("У Адмиралте́йства.", "Bei der Admiralität."),
              [("У вокза́ла.", "Beim Bahnhof.", "Dort beginnt der Weg erst."), ("На мосту́.", "Auf der Brücke.", "Die Stadtführerin nennt ein anderes Ziel.")]),
             ("Как пойду́т го́сти?", "Wie machen sich die Gäste auf den Weg?", ("Пешко́м.", "Zu Fuß."),
              [("На тролле́йбусе.", "Mit dem Obus.", "Das schlägt die Stadtführerin nur vor."), ("На ка́тере.", "Mit dem Boot.", "Von einem Boot spricht niemand.")]),
         ], ordnen=[1, 3, 4, 6, 10]),
    dict(id="pyotr", ru="Го́род Петра́", de="Die Stadt Peters", zeichen="⚓", thema="Peter gründet die Stadt", quellen=[Q_SPB, Q_STADT, Q_NEV],
         szenen=[
             dict(ru="Четы́реста лет наза́д э́того го́рода не́ было.", de="Vor vierhundert Jahren gab es diese Stadt noch nicht.", wer="gid", figuren=dict(gid=dict(x=20.0, z=-13.0, ry=pi / 2), masha=dict(x=20.0, z=-15.0, ry=pi / 2, weg=False)), ort=_ort(25.0, -14.0, 20.0, 1.3, -14.0)),
             dict(ru="Царь Пётр Пе́рвый хоте́л го́род у мо́ря.", de="Zar Peter der Erste wollte eine Stadt am Meer.", wer="gid", ort=_ort(25.0, -14.0, 20.0, 1.3, -14.0)),
             dict(ru="В ты́сяча семьсо́т тре́тьем году́ он основа́л кре́пость.", de="Im Jahr 1703 gründete er eine Festung.", wer="gid", ort=_ort(25.0, -14.0, 20.0, 1.3, -14.0)),
             dict(ru="Так начался́ Санкт-Петербу́рг.", de="So begann Sankt Petersburg.", wer="gid", ort=_ort(24.0, -16.0, 2.0, 8.0, -16.0)),
             dict(ru="Пётр люби́л корабли́.", de="Peter liebte Schiffe.", ort=_ort(14.0, -16.0, 2.0, 27.0, -16.0)),
             dict(ru="А на шпи́ле Адмиралте́йства – кора́блик.", de="Und auf der Spitze der Admiralität ist ein Schiffchen.", ort=_ort(14.0, -16.0, 2.0, 27.0, -16.0)),
             dict(ru="Пото́м го́род стал столи́цей Росси́и.", de="Dann wurde die Stadt die Hauptstadt Russlands.", wer="gid", ort=_ort(25.0, -14.0, 20.0, 1.3, -14.0)),
             dict(ru="А кто тако́й Алекса́ндр Не́вский?", de="Und wer ist Alexander Newski?", wer="masha", ort=_ort(25.0, -14.0, 20.0, 1.2, -14.5)),
             dict(ru="Князь. Проспе́кт ведёт к его́ монастырю́.", de="Ein Fürst. Der Prospekt führt zu seinem Kloster.", wer="gid", ort=_ort(25.0, -14.0, 20.0, 1.3, -14.0)),
         ],
         fragen=[
             ("Что основа́л Пётр снача́ла?", "Was gründete Peter zuerst?", ("Кре́пость.", "Eine Festung."),
              [("Вокза́л.", "Einen Bahnhof.", "Züge gab es damals noch nicht."), ("Кафе́.", "Ein Café.", "Er brauchte Schutz am Meer.")]),
             ("Когда́ Пётр основа́л кре́пость?", "Wann gründete Peter die Festung?", ("В ты́сяча семьсо́т тре́тьем году́.", "1703."),
              [("В ты́сяча восемьсо́т тре́тьем году́.", "1803.", "Hör auf das Jahrhundert."), ("В ты́сяча семьсо́т тридца́том году́.", "1730.", "Die letzte Zahl ist eine andere.")]),
             ("Что на шпи́ле?", "Was ist auf der Spitze?", ("Кора́блик.", "Ein Schiffchen."),
              [("Звезда́.", "Ein Stern.", "Sterne sind in Moskau."), ("Пету́х.", "Ein Hahn.", "Peter liebte etwas anderes.")]),
             ("Куда́ ведёт проспе́кт?", "Wohin führt der Prospekt?", ("К монастырю́.", "Zum Kloster."),
              [("К вокза́лу в Москве́.", "Zum Bahnhof in Moskau.", "So weit reicht keine Straße der Stadt."), ("К цирку́.", "Zum Zirkus.", "Es geht um Alexander Newski.")]),
         ], ordnen=[1, 3, 4, 7]),
    dict(id="nochi", ru="Бе́лые но́чи", de="Weiße Nächte", zeichen="🌅", thema="Helle Nächte und hochgeklappte Brücken", quellen=[Q_NOCH, Q_BUS],
         szenen=[
             dict(ru="Уже́ по́лночь, а на у́лице светло́.", de="Es ist schon Mitternacht, und draußen ist es hell.", wer="mama", figuren=dict(andrey=dict(x=45.0, z=-24.4, ry=0, weg=False), mama=dict(x=46.6, z=-24.4, ry=0, weg=False), masha=dict(x=45.8, z=-23.9, ry=0, weg=False), gid=dict(x=43.6, z=-24.0, ry=0.4)), ort=_ort(45.5, -18.5, 45.3, 1.4, -24.4)),
             dict(ru="Почему́ со́лнце не спит?", de="Warum schläft die Sonne nicht?", wer="masha", ort=_ort(45.5, -18.5, 45.3, 1.4, -24.4)),
             dict(ru="Петербу́рг стои́т далеко́ на се́вере.", de="Petersburg liegt weit im Norden.", wer="gid", ort=_ort(45.5, -18.5, 45.3, 1.4, -24.4)),
             dict(ru="Ле́том со́лнце захо́дит ненадо́лго.", de="Im Sommer geht die Sonne nur kurz unter.", wer="gid", ort=_ort(40.0, -14.0, 10.0, 14.0, -20.0)),
             dict(ru="Э́то бе́лые но́чи.", de="Das sind die weißen Nächte.", wer="gid", ort=_ort(40.0, -14.0, 10.0, 14.0, -20.0)),
             dict(ru="Но́чью на Неве́ разво́дят мосты́.", de="Nachts werden auf der Newa die Brücken geöffnet.", wer="gid", ort=_ort(45.5, -18.5, 45.3, 1.4, -24.4)),
             dict(ru="Тогда́ по реке́ плыву́т больши́е корабли́.", de="Dann fahren große Schiffe auf dem Fluss.", ort=_ort(59.4, -26.3, 56.6, 0.0, -30.0)),
             dict(ru="А е́сли мы на друго́м берегу́?", de="Und wenn wir am anderen Ufer sind?", wer="andrey", ort=_ort(45.5, -18.5, 45.3, 1.4, -24.4)),
             dict(ru="Тогда́ на́до подожда́ть.", de="Dann muss man warten.", wer="gid", ort=_ort(45.5, -18.5, 45.3, 1.4, -24.4)),
         ],
         fragen=[
             ("Когда́ быва́ют бе́лые но́чи?", "Wann gibt es weiße Nächte?", ("Ле́том.", "Im Sommer."),
              [("Зимо́й.", "Im Winter.", "Die Stadtführerin nennt die helle Jahreszeit."), ("Весь год.", "Das ganze Jahr.", "Sie nennt nur eine Jahreszeit.")]),
             ("Где стои́т Петербу́рг?", "Wo liegt Petersburg?", ("На се́вере.", "Im Norden."),
              [("На ю́ге.", "Im Süden.", "Im Süden sind die Nächte dunkel."), ("В Сиби́ри.", "In Sibirien.", "Die Stadt liegt am Meer im Westen Russlands.")]),
             ("Что де́лают с моста́ми но́чью?", "Was macht man nachts mit den Brücken?", ("Их разво́дят.", "Man öffnet sie."),
              [("Их кра́сят.", "Man streicht sie.", "Es geht darum, Schiffe durchzulassen."), ("Их мо́ют.", "Man wäscht sie.", "Die Schiffe müssen hindurch.")]),
             ("Что на́до де́лать на друго́м берегу́?", "Was muss man am anderen Ufer tun?", ("Подожда́ть.", "Ein wenig warten."),
              [("Пры́гнуть.", "Springen.", "Die Stadtführerin rät zur Geduld."), ("Поплы́ть.", "Losschwimmen.", "Niemand soll ins Wasser.")]),
         ], ordnen=[1, 3, 5, 6, 9]),
    dict(id="koni", ru="Ко́ни Кло́дта", de="Die Pferde von Klodt", zeichen="🐎", thema="Die Anitschkow-Brücke", quellen=[Q_ANI],
         szenen=[
             dict(ru="Ани́чков мост идёт че́рез Фонта́нку.", de="Die Anitschkow-Brücke führt über die Fontanka.", figuren=dict(masha=dict(x=56.6, z=-22.8, ry=0, weg=False), gid=dict(x=58.4, z=-22.8, ry=-0.3), andrey=dict(weg=True), mama=dict(weg=True)), ort=_ort(56.5, -13.0, 56.5, 1.8, -26.0)),
             dict(ru="Здесь четы́ре бро́нзовых коня́.", de="Hier sind vier bronzene Pferde.", wer="gid", ort=_ort(66.0, -16.0, 54.0, 2.5, -16.0)),
             dict(ru="Их сде́лал ску́льптор Пётр Клодт.", de="Der Bildhauer Pjotr Klodt hat sie geschaffen.", wer="gid", ort=_ort(56.6, -18.0, 52.8, 3.2, -25.6)),
             dict(ru="Ка́ждый конь не тако́й, как други́е.", de="Jedes Pferd ist anders als die anderen.", wer="gid", ort=_ort(56.6, -18.0, 60.2, 3.2, -25.6)),
             dict(ru="Челове́к де́ржит коня́ и усмиря́ет его́.", de="Ein Mensch hält das Pferd und bändigt es.", ort=_ort(56.6, -18.0, 52.8, 3.2, -25.6)),
             dict(ru="Во вре́мя войны́ коне́й спря́тали в саду́.", de="Während des Krieges versteckte man die Pferde in einem Garten.", wer="gid", ort=_ort(56.6, -18.0, 58.0, 1.5, -24.0)),
             dict(ru="Их закопа́ли в зе́млю.", de="Man vergrub sie in der Erde.", wer="gid", ort=_ort(56.6, -18.0, 58.0, 1.5, -24.0)),
             dict(ru="По́сле войны́ ко́ни верну́лись на мост.", de="Nach dem Krieg kehrten die Pferde auf die Brücke zurück.", wer="gid", ort=_ort(66.0, -16.0, 54.0, 2.5, -16.0)),
             dict(ru="Они́ спа́ли под землёй, как медве́ди!", de="Sie haben unter der Erde geschlafen, wie Bären!", wer="masha", ort=_ort(56.6, -18.0, 56.6, 1.2, -22.8)),
         ],
         fragen=[
             ("Ско́лько коне́й на мосту́?", "Wie viele Pferde sind auf der Brücke?", ("Четы́ре.", "Vier."),
              [("Два.", "Zwei.", "An jeder Ecke steht eines."), ("Шесть.", "Sechs.", "Eine Brücke hat so viele Ecken nicht.")]),
             ("Кто сде́лал коне́й?", "Wer hat die Pferde geschaffen?", ("Клодт.", "Klodt."),
              [("Пу́шкин.", "Puschkin.", "Er war Dichter."), ("Пётр Пе́рвый.", "Peter der Erste.", "Der Bildhauer heißt auch Pjotr, hat aber einen anderen Nachnamen.")]),
             ("Где бы́ли ко́ни во вре́мя войны́?", "Wo waren die Pferde im Krieg?", ("В земле́, в саду́.", "In der Erde, in einem Garten."),
              [("В музе́е.", "Im Museum.", "Sie waren nicht zu sehen."), ("В Москве́.", "In Moskau.", "Sie blieben in der Stadt.")]),
             ("С кем Ма́ша сра́внивает коне́й?", "Womit vergleicht Mascha die Pferde?", ("С медве́дями.", "Mit Bären."),
              [("С ко́шками.", "Mit Katzen.", "Es sind Tiere, die den Winter verschlafen."), ("С голубя́ми.", "Mit Tauben.", "Tauben schlafen nicht unter der Erde.")]),
         ], ordnen=[2, 3, 6, 8]),
    dict(id="knigi", ru="Дом с ша́ром", de="Das Haus mit der Kugel", zeichen="📚", thema="Singer-Haus und Kasaner Kathedrale", quellen=[Q_DOM, Q_KAZ],
         szenen=[
             dict(ru="Па́па, смотри́, на кры́ше большо́й шар!", de="Papa, schau, auf dem Dach ist eine große Kugel!", wer="masha", figuren=dict(masha=dict(x=19.6, z=-22.2, ry=0, weg=False), andrey=dict(x=21.4, z=-22.2, ry=-0.4, weg=False), mama=dict(weg=True), gid=dict(x=17.8, z=-22.0, ry=0.4)), ort=_ort(20.0, -10.5, 22.6, 12.0, -28.0)),
             dict(ru="Ра́ньше э́тот дом принадлежа́л фи́рме «Зи́нгер».", de="Früher gehörte dieses Haus der Firma Singer.", wer="gid", ort=_ort(20.0, -16.0, 19.6, 1.6, -22.2)),
             dict(ru="Э́та фи́рма продава́ла шве́йные маши́ны.", de="Diese Firma verkaufte Nähmaschinen.", wer="gid", ort=_ort(20.0, -16.0, 19.6, 1.6, -22.2)),
             dict(ru="Петербу́ржцы зову́т его́ «Дом кни́ги».", de="Die Petersburger nennen es „Haus des Buches“.", wer="gid", ort=_ort(21.0, -13.0, 21.0, 4.0, -27.0)),
             dict(ru="Ско́лько тут книг!", de="So viele Bücher hier!", wer="andrey", ort=_ort(20.0, -18.0, 21.0, 2.0, -27.0)),
             dict(ru="Напро́тив стои́т Каза́нский собо́р.", de="Gegenüber steht die Kasaner Kathedrale.", wer="gid", ort=_ort(16.5, -20.0, 16.5, 6.0, -4.0)),
             dict(ru="У него́ мно́го коло́нн.", de="Sie hat viele Säulen.", wer="masha", figuren=dict(masha=dict(x=14.0, z=-10.0, ry=pi, weg=False), gid=dict(x=19.0, z=-10.0, ry=pi), andrey=dict(x=12.6, z=-10.0, ry=pi, weg=False)), ort=_ort(16.0, -20.0, 16.0, 4.0, -4.5)),
             dict(ru="В собо́ре похоро́нен Куту́зов.", de="In der Kathedrale ist Kutusow begraben.", wer="gid", ort=_ort(14.0, -12.0, 10.0, 2.6, -6.4)),
             dict(ru="А снару́жи стои́т его́ па́мятник.", de="Und draußen steht sein Denkmal.", wer="gid", ort=_ort(14.0, -12.0, 10.0, 2.6, -6.4)),
         ],
         fragen=[
             ("Что на кры́ше?", "Was ist auf dem Dach?", ("Шар.", "Eine Kugel."),
              [("Конь.", "Ein Pferd.", "Mascha sieht etwas Rundes."), ("Кора́блик.", "Ein Schiffchen.", "Das ist auf der Admiralität.")]),
             ("Что продава́ла фи́рма «Зи́нгер»?", "Was verkaufte die Firma Singer?", ("Шве́йные маши́ны.", "Nähmaschinen."),
              [("Кни́ги.", "Bücher.", "Bücher gibt es dort erst heute."), ("Тролле́йбусы.", "Obusse.", "Es geht ums Nähen.")]),
             ("Где стои́т собо́р?", "Wo steht die Kathedrale?", ("Напро́тив До́ма кни́ги.", "Gegenüber dem Haus des Buches."),
              [("За вокза́лом.", "Hinter dem Bahnhof.", "Sie ist von der Buchhandlung aus zu sehen."), ("На мосту́.", "Auf der Brücke.", "Eine Kathedrale steht nicht auf einer Brücke.")]),
             ("Чей па́мятник стои́т у собо́ра?", "Wessen Denkmal steht an der Kathedrale?", ("Куту́зова.", "Das von Kutusow."),
              [("Петра́ Пе́рвого.", "Das von Peter dem Ersten.", "Die Stadtführerin nennt den Feldherrn, der darin begraben ist."), ("Кло́дта.", "Das von Klodt.", "Klodt schuf die Pferde.")]),
         ], ordnen=[1, 2, 4, 6, 8]),
    dict(id="gogol", ru="Го́голь: «Не́вский проспе́кт»", de="Gogol: „Der Newski-Prospekt“", zeichen="🕯️", thema="Einfache Nacherzählung der Erzählung von 1835", quellen=[Q_GOG],
         szenen=[
             dict(ru="Го́голь писа́л о Не́вском проспе́кте.", de="Gogol schrieb über den Newski-Prospekt.", wer="prohozhiy", figuren=dict(prohozhiy=dict(x=24.0, z=-7.6, ry=pi), andrey=dict(weg=True), mama=dict(weg=True), masha=dict(weg=True)), ort=_ort(22.0, -12.0, 24.0, 1.4, -7.6)),
             dict(ru="Ве́чером здесь гуля́ют два дру́га.", de="Am Abend spazieren hier zwei Freunde.", wer="prohozhiy", ort=_ort(22.0, -12.0, 24.0, 1.4, -7.6)),
             dict(ru="Пискарёв – бе́дный и скро́мный худо́жник.", de="Piskarjow ist ein armer, bescheidener Maler.", wer="prohozhiy", ort=_ort(22.0, -12.0, 24.0, 1.4, -7.6)),
             dict(ru="Пирого́в – весёлый пору́чик.", de="Pirogow ist ein fröhlicher Leutnant.", wer="prohozhiy", ort=_ort(22.0, -12.0, 24.0, 1.4, -7.6)),
             dict(ru="Ка́ждый идёт за краса́вицей.", de="Jeder geht einer schönen Frau nach.", ort=_ort(18.0, -16.0, 2.0, 6.0, -16.0)),
             dict(ru="Худо́жник мечта́ет, но мечта́ разбива́ется.", de="Der Maler träumt, doch der Traum zerbricht.", ort=_ort(14.0, -18.0, 10.0, 3.0, -27.0)),
             dict(ru="Пору́чик получа́ет уро́к и всё забыва́ет.", de="Der Leutnant bekommt eine Lektion und vergisst alles.", ort=_ort(34.0, -18.0, 36.0, 3.0, -5.0)),
             dict(ru="Фонари́ горя́т, и всё ка́жется други́м.", de="Die Laternen brennen, und alles scheint anders zu sein.", ort=_ort(45.0, -16.0, 24.0, 3.5, -16.0)),
             dict(ru="Го́голь сове́тует: не ве́рьте Не́вскому проспе́кту!", de="Gogol rät: Trauen Sie dem Newski-Prospekt nicht!", wer="prohozhiy", ort=_ort(22.0, -12.0, 24.0, 1.4, -7.6)),
         ],
         fragen=[
             ("Кто тако́й Пискарёв?", "Wer ist Piskarjow?", ("Худо́жник.", "Ein Maler."),
              [("Пору́чик.", "Ein Leutnant.", "Das ist sein Freund."), ("Купе́ц.", "Ein Kaufmann.", "Er ist arm und malt.")]),
             ("За кем иду́т друзья́?", "Wem folgen die Freunde?", ("За краса́вицами.", "Schönen Frauen."),
              [("За конём.", "Einem Pferd.", "Die Pferde stehen still auf der Brücke."), ("За экскурсово́дом.", "Der Stadtführerin.", "Sie kommt in der Erzählung nicht vor.")]),
             ("Что происхо́дит с мечто́й худо́жника?", "Was geschieht mit dem Traum des Malers?", ("Она́ разбива́ется.", "Er zerbricht."),
              [("Она́ сбыва́ется.", "Er erfüllt sich.", "Nach но kommt das Gegenteil."), ("Он её продаёт.", "Er verkauft ihn.", "Verkauft wird nichts.")]),
             ("Чему́ не на́до ве́рить?", "Wem soll man nicht trauen?", ("Не́вскому проспе́кту.", "Dem Newski-Prospekt."),
              [("Го́голю.", "Gogol.", "Er ist es, der den Rat gibt."), ("Фонаря́м в Москве́.", "Den Laternen in Moskau.", "Die Erzählung spielt in Petersburg.")]),
         ], ordnen=[2, 3, 5, 9]),
]

AUFTRAG = dict(stufe="Stadtführung", titel="Прогу́лка по Не́вскому", text="Die Stadtführerin schickt dich los. Hör genau zu und tippe das Richtige an.", runde=8, aufgaben=[
    dict(ru="Найди́те вокза́л!", de="Finden Sie den Bahnhof!", ziel="vokzal", hinweis="Am östlichen Ende der Straße.", danach=("Отсю́да по́езд идёт в Москву́.", "Von hier fährt der Zug nach Moskau."), falsch=dict(admiralteystvo="Das ist die Admiralität am anderen Ende.")),
    dict(ru="Покажи́те коня́ на мосту́.", de="Zeigen Sie ein Pferd auf der Brücke.", ziel="kon", hinweis="коня́ – Akkusativ wie Genitiv, denn ein Lebewesen.", danach=("Како́й краси́вый конь!", "Was für ein schönes Pferd!"), falsch=dict(yunosha="Das ist der junge Mann, der das Pferd hält.")),
    dict(ru="Купи́те моро́женое.", de="Kaufen Sie ein Eis.", ziel="morozhenoe", hinweis="Am Kiosk mit dem roten Dach.", danach=("Прия́тного аппети́та!", "Guten Appetit!"), falsch=dict(tsvety="Das sind Blumen.")),
    dict(ru="Посмотри́те на кора́блик!", de="Schauen Sie auf das Schiffchen!", ziel="korablik", hinweis="Ganz oben auf der goldenen Spitze.", danach=("Э́то си́мвол го́рода.", "Das ist ein Wahrzeichen der Stadt."), falsch=dict(shpil="Das ist die Spitze. Das Schiffchen sitzt obenauf.", kater="Das ist das Boot auf dem Fluss.")),
    dict(ru="Иди́те в метро́.", de="Gehen Sie in die Metro.", ziel="metro", hinweis="Beim Gostiny Dwor, das blaue М.", danach=("Ста́нция «Не́вский проспе́кт».", "Station „Newski-Prospekt“."), falsch=dict(ostanovka="Das ist die Haltestelle des Obusses.")),
    dict(ru="Жди́те тролле́йбус на остано́вке.", de="Warten Sie an der Haltestelle auf den Obus.", ziel="ostanovka", hinweis="на остано́вке – an der Haltestelle.", danach=("Вот он идёт!", "Da kommt er!"), falsch=dict(svetofor="Das ist die Ampel.", trolleybus="Das ist der Obus selbst. Warten sollst du an der Haltestelle.")),
    dict(ru="Перейди́те у́лицу по перехо́ду.", de="Überqueren Sie die Straße auf dem Zebrastreifen.", ziel="perekhod", hinweis="Weiße Streifen auf der Fahrbahn.", danach=("Молоде́ц!", "Gut gemacht!"), falsch=dict(doroga="Das ist die Fahrbahn ohne Übergang.", most="Das ist die Brücke.")),
    dict(ru="Бро́сьте откры́тку в почто́вый я́щик.", de="Werfen Sie die Postkarte in den Briefkasten.", ziel="yashchik", hinweis="Ein blauer Kasten beim Café.", danach=("Она́ полети́т в Москву́.", "Sie fliegt nach Moskau."), falsch=dict(urna="Das ist der Abfalleimer! Die Karte soll ankommen.")),
    dict(ru="Ся́дьте на скаме́йку.", de="Setzen Sie sich auf die Bank.", ziel="skameyka", hinweis="на скаме́йку – Akkusativ, denn wohin?", danach=("Отдохни́те немно́го.", "Ruhen Sie sich ein wenig aus."), falsch=dict(stul="Das ist ein Stuhl vor dem Café.")),
    dict(ru="Найди́те Дом кни́ги.", de="Finden Sie das Haus des Buches.", ziel="dom_knigi", hinweis="Graugrün, mit der Glaskugel.", danach=("Здесь мно́го книг.", "Hier gibt es viele Bücher."), falsch=dict(dvor="Das ist das Kaufhaus Gostiny Dwor.", dom="Das ist ein gewöhnliches Haus.")),
    dict(ru="Посмотри́те на часы́: кото́рый час?", de="Schauen Sie auf die Uhr: Wie spät ist es?", ziel="chasy", hinweis="Am Turm des Bahnhofs.", danach=("По́чти по́лночь, а светло́!", "Fast Mitternacht, und es ist hell!"), falsch=dict(bashnya="Das ist der Turm. Die Uhr hängt daran.")),
    dict(ru="Купи́те биле́ты на ка́тер.", de="Kaufen Sie Karten für das Boot.", ziel="kassa", hinweis="Karten gibt es an der Kasse bei der Fontanka.", danach=("Два биле́та, пожа́луйста.", "Zwei Karten, bitte."), falsch=dict(kater="Das ist das Boot. Die Karten gibt es an der Kasse.", kiosk="Am Kiosk gibt es nur Eis.")),
    dict(ru="Спроси́те доро́гу у прохо́жего.", de="Fragen Sie den Passanten nach dem Weg.", ziel="prohozhiy", hinweis="Ein älterer Herr am Gehweg.", danach=("Иди́те пря́мо!", "Gehen Sie geradeaus!"), falsch=dict(gid="Das ist die Stadtführerin selbst.", pamyatnik="Ein Denkmal antwortet nicht.")),
    dict(ru="Посмотри́те на ка́рту.", de="Schauen Sie auf den Stadtplan.", ziel="karta", hinweis="Eine Tafel in der Nähe des Bahnhofs.", danach=("Вы здесь.", "Sie sind hier."), falsch=dict(tablichka="Das ist das Schild an der Brücke.")),
], auch_ziele=["admiralteystvo", "yunosha", "tsvety", "shpil", "kater", "trolleybus", "svetofor", "doroga", "most", "urna", "stul", "dvor", "dom", "bashnya", "kiosk", "gid", "pamyatnik", "tablichka"])


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="doroga", titel="Wie komme ich …?", zeichen="🧭", art="luecke", runde=7,
         regel="<p><b>Как пройти́ …?</b> So fragt man nach dem Weg.</p><p><b>к</b> + <b>Dativ</b> (zu), <b>до</b> + <b>Genitiv</b> (bis), <b>в / на</b> + <b>Akkusativ</b> (wohin?), <b>по</b> + <b>Dativ</b> (entlang).</p>", aufgaben=[
        _l("Как пройти́ к …? (вокза́л)", "Wie kommt man zum Bahnhof?", "вокза́лу", "к verlangt den Dativ: вокза́л → вокза́лу.", ("вокза́ла", "des Bahnhofs", "Nach к steht der Dativ, nicht der Genitiv."), ("вокза́ле", "im Bahnhof", "Das ist der Präpositiv."), blick="vokzal"),
        _l("Иди́те до …. (мост)", "Gehen Sie bis zur Brücke.", "моста́", "до verlangt den Genitiv: мост → моста́, die Betonung wandert.", ("мо́сту", "zur Brücke", "Dativ; до braucht den Genitiv."), ("мост", "die Brücke", "Nach до steht nicht die Grundform."), blick="most"),
        _l("Иди́те по …. (проспе́кт)", "Gehen Sie den Prospekt entlang.", "проспе́кту", "по + Dativ: entlang.", ("проспе́кте", "auf dem Prospekt", "Nach по steht hier der Dativ, nicht der Präpositiv."), ("проспе́кта", "des Prospekts", "Das ist der Genitiv."), blick="prospekt"),
        _l("Мы идём в …. (метро́)", "Wir gehen in die Metro.", "метро́", "метро́ wird nie verändert.", ("ме́тру", "dem Meter", "Das ist der Dativ von метр (Meter). метро́ wird nie verändert."), ("ме́тра", "des Meters", "Auch das gehört zu метр."), blick="metro"),
        _l("Как пройти́ к …? (Адмиралте́йство)", "Wie kommt man zur Admiralität?", "Адмиралте́йству", "к + Dativ: -о → -у.", ("Адмиралте́йства", "der Admiralität", "Genitiv; к braucht den Dativ."), ("Адмиралте́йстве", "in der Admiralität", "Präpositiv passt nicht nach к."), blick="admiralteystvo"),
        _l("Поверни́те напра́во у …. (кафе́)", "Biegen Sie beim Café rechts ab.", "кафе́", "кафе́ bleibt unverändert, auch nach у.", ("кафа́", "(diese Form gibt es nicht)", "кафе́ wird nie gebeugt."), ("кафу́", "(diese Form gibt es nicht)", "кафе́ wird nie gebeugt."), blick="kafe"),
        _l("Иди́те на …. (остано́вка)", "Gehen Sie zur Haltestelle.", "остано́вку", "на + Akkusativ, denn wohin? -а → -у.", ("остано́вке", "an der Haltestelle", "Das ist „wo?“, gefragt ist „wohin?“."), ("остано́вка", "die Haltestelle", "Nach на steht der Akkusativ."), blick="ostanovka"),
    ]),
    dict(id="dvizhenie", titel="Gehen und fahren", zeichen="🚶", art="luecke", runde=7,
         regel="<p><b>идти́</b> (zu Fuß, jetzt, in eine Richtung) · <b>ходи́ть</b> (oft, hin und her) · <b>е́хать</b> / <b>е́здить</b> (fahren) · <b>плыть</b> (mit dem Boot) · <b>перейти́</b> (überqueren).</p>", aufgaben=[
        _l("Сейча́с мы … в Эрмита́ж пешко́м.", "Jetzt gehen wir zu Fuß in die Eremitage.", "идём", "Jetzt, in eine Richtung, zu Fuß: идти́.", ("е́дем", "wir fahren", "пешко́м heißt zu Fuß."), ("хо́дим", "wir gehen (öfter)", "„Jetzt, dorthin“ verlangt идти́."), blick="trotuar"),
        _l("Ка́ждый день он … по Не́вскому.", "Jeden Tag geht er über den Newski.", "хо́дит", "Jeden Tag – Gewohnheit: ходи́ть.", ("идёт", "er geht (gerade)", "ка́ждый день verlangt ходи́ть."), ("пойдёт", "er wird losgehen", "Das wäre einmal in der Zukunft."), blick="prohozhiy"),
        _l("Мы … на тролле́йбусе.", "Wir fahren mit dem Obus.", "е́дем", "Mit einem Fahrzeug: е́хать.", ("идём", "wir gehen", "идти́ ist zu Fuß."), ("плывём", "wir fahren (per Boot)", "Ein Obus schwimmt nicht."), blick="trolleybus"),
        _l("Ка́тер … по кана́лу.", "Das Boot fährt auf dem Kanal.", "плывёт", "Auf dem Wasser: плыть.", ("идёт пешко́м", "geht zu Fuß", "Ein Boot geht nicht zu Fuß."), ("е́здит пешко́м", "fährt zu Fuß", "Das passt nicht zusammen."), blick="kater"),
        _l("Осторо́жно … у́лицу!", "Geh vorsichtig über die Straße!", "перейди́", "пере- heißt hinüber: перейти́ у́лицу (Akkusativ).", ("приди́", "komm an", "при- heißt ankommen."), ("уйди́", "geh weg", "у- heißt weggehen."), blick="perekhod"),
        _l("Ве́чером по́езд … из Петербу́рга.", "Am Abend fährt der Zug aus Petersburg ab.", "ухо́дит", "у- heißt weg: ухо́дить – abfahren.", ("прихо́дит", "kommt an", "из … heißt: Er fährt weg."), ("перехо́дит", "geht hinüber", "пере- heißt hinüber."), blick="vokzal"),
        _l("Ле́том мы ча́сто … в Петербу́рг.", "Im Sommer fahren wir oft nach Petersburg.", "е́здим", "Oft, mit dem Zug: е́здить.", ("е́дем", "wir fahren (gerade)", "ча́сто verlangt е́здить."), ("пое́дем", "wir werden fahren", "Das ist einmal in der Zukunft."), blick="chemodan"),
    ]),
    dict(id="gde", titel="Wo ist was?", zeichen="📍", art="luecke", runde=7,
         regel="<p><b>пе́ред</b>, <b>за</b>, <b>над</b>, <b>ря́дом с</b> + <b>Instrumental</b> · <b>напро́тив</b>, <b>у</b> + <b>Genitiv</b> · <b>на</b>, <b>в</b> + <b>Präpositiv</b> (wo?).</p>", aufgaben=[
        _l("Па́мятник стои́т пе́ред …. (собо́р)", "Das Denkmal steht vor der Kathedrale.", "собо́ром", "пе́ред + Instrumental: -ом.", ("собо́ра", "der Kathedrale", "Genitiv; пе́ред braucht den Instrumental."), ("собо́ре", "in der Kathedrale", "Präpositiv passt nach пе́ред nicht."), blick="pamyatnik"),
        _l("Дом кни́ги напро́тив …. (собо́р)", "Das Haus des Buches ist gegenüber der Kathedrale.", "собо́ра", "напро́тив + Genitiv.", ("собо́ром", "mit der Kathedrale", "напро́тив verlangt den Genitiv."), ("собо́ру", "der Kathedrale (Dativ)", "Dativ passt hier nicht."), blick="dom_knigi"),
        _l("Кора́блик на …. (шпиль)", "Das Schiffchen ist auf der Spitze.", "шпи́ле", "Wo? на + Präpositiv: -е.", ("шпиль", "die Spitze", "Das wäre „wohin?“."), ("шпи́ля", "der Spitze", "Genitiv passt nach на nicht."), blick="korablik"),
        _l("Ка́сса ря́дом с …. (мост)", "Die Kasse ist neben der Brücke.", "мосто́м", "ря́дом с + Instrumental: мосто́м.", ("моста́", "der Brücke", "Nach ря́дом с steht der Instrumental."), ("мосту́", "auf der Brücke", "Das ist der Präpositiv."), blick="kassa"),
        _l("Скаме́йка у …. (ка́сса)", "Die Bank ist bei der Kasse.", "ка́ссы", "у + Genitiv: -а → -ы.", ("ка́ссе", "in der Kasse", "у braucht den Genitiv."), ("ка́ссу", "in die Kasse", "Akkusativ passt nach у nicht."), blick="skameyka"),
        _l("Ку́пол высоко́ над …. (коло́нны)", "Die Kuppel ist hoch über den Säulen.", "коло́ннами", "над + Instrumental, Mehrzahl -ами.", ("коло́нн", "der Säulen", "Genitiv; над braucht den Instrumental."), ("коло́ннах", "auf den Säulen", "Das ist der Präpositiv."), blick="kupol"),
        _l("Ка́тер стои́т на …. (река́)", "Das Boot liegt auf dem Fluss.", "реке́", "Wo? на + Präpositiv: -а́ → -е́.", ("ре́ку", "auf den Fluss", "Das wäre „wohin?“."), ("реки́", "des Flusses", "Genitiv passt nach на nicht."), blick="reka"),
    ]),
    dict(id="paare", titel="Paare: in der Stadt", zeichen="🔗", art="paare",
         regel="<p>Wege, Wahrzeichen, Richtungen: Tippe links ein russisches und rechts das passende deutsche Wort oder den passenden Satz an.</p>", aufgaben=[
        dict(titel="Nach dem Weg fragen", paare=[["Как пройти́ к вокза́лу?", "Wie kommt man zum Bahnhof?"], ["Иди́те пря́мо.", "Gehen Sie geradeaus."], ["Поверни́те нале́во.", "Biegen Sie links ab."], ["Э́то недалеко́.", "Das ist nicht weit."], ["Перейди́те че́рез мост.", "Gehen Sie über die Brücke."]]),
        dict(titel="Petersburg", paare=[["бе́лые но́чи", "weiße Nächte"], ["разводны́е мосты́", "Klappbrücken"], ["золото́й шпиль", "goldene Spitze"], ["бро́нзовый конь", "bronzenes Pferd"], ["стекля́нный шар", "Glaskugel"]]),
        dict(titel="Richtungen", paare=[["нале́во", "nach links"], ["напра́во", "nach rechts"], ["пря́мо", "geradeaus"], ["наза́д", "zurück"], ["ря́дом", "nebenan"], ["далеко́", "weit"]]),
    ]),
]
