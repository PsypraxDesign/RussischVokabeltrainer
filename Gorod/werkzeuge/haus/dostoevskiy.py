"""Dostojewskis Viertel am Abend: Wörter, Raum, sechs Lektionen, Aufträge, Übungen.
Raum: werkzeuge/haus_blender/dostoevskiy.py · Fakten: werkzeuge/petersburg/quellen.md · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py dostoevskiy
Romanhandlung in eigenen, einfachen Worten; die Zuordnung der Häuser ist nur Lesertradition und wird so genannt."""
from math import pi

ZIMMER = dict(id="dostoevskiy", titel=("Кварта́л Достое́вского", "Dostojewskis Viertel"), praep="в", nebenan=["nevskiy"],
              laden="Am Kanal wird es Abend …", farbe="#8a5a2a",
              hin=("Мы идём в кварта́л Достое́вского.", "Wir gehen in Dostojewskis Viertel."),
              hinweis="Ein Abend in Petersburg, wo Dostojewski lebte und wo sein Roman „Schuld und Sühne“ spielt: Heumarkt, Kanal, Hinterhof, Treppe und Dachkammer. "
                    "Die Gegend ist stark verdichtet; welche Häuser zu den Romanfiguren gehören, ist nur eine Überlieferung der Leser. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("ploshchad", "пло́щадь", "der Platz (Heumarkt)", "f", "Сенна́я пло́щадь больша́я.", "Der Heumarkt ist groß.", "пло́щадь ist weiblich: на пло́щади."),
    ("kanal", "кана́л", "der Kanal", "m", "Дом стои́т у кана́ла.", "Das Haus steht am Kanal.", "у + Genitiv."),
    ("most", "мост", "die Brücke", "m", "Мы идём по мосту́.", "Wir gehen über die Brücke.", "по мосту́ – Betonung auf der Endung."),
    ("dvor", "двор", "der Hof", "m", "Во дворе́ ти́хо.", "Im Hof ist es still.", "во дворе́ – vor дв steht во."),
    ("arka", "а́рка", "der Torbogen", "f", "Мы прохо́дим че́рез а́рку.", "Wir gehen durch den Torbogen.", "че́рез а́рку – Akkusativ."),
    ("drova", "дрова́", "das Brennholz", "pl", "Во дворе́ лежа́т дрова́.", "Im Hof liegt Brennholz.", "дрова́ gibt es nur in der Mehrzahl."),
    ("kolonka", "коло́нка", "die Wasserpumpe", "f", "Во́ду беру́т из коло́нки.", "Man holt Wasser aus der Pumpe.", "из + Genitiv."),
    ("lestnitsa", "ле́стница", "die Treppe", "f", "Ле́стница у́зкая и тёмная.", "Die Treppe ist schmal und dunkel.", "на ле́стнице – auf der Treppe."),
    ("kamorka", "камо́рка", "die Kammer", "f", "Он живёт в те́сной камо́рке.", "Er lebt in einer engen Kammer.", "в камо́рке – Präpositiv."),
    ("divan", "дива́н", "das Sofa", "m", "Он лежи́т на дива́не.", "Er liegt auf dem Sofa.", "на дива́не – wo?"),
    ("stol", "стол", "der Tisch", "m", "Свеча́ стои́т на столе́.", "Die Kerze steht auf dem Tisch.", "на столе́ – Betonung auf der Endung."),
    ("svecha", "свеча́", "die Kerze", "f", "Свеча́ гори́т.", "Die Kerze brennt.", "Mehrzahl: све́чи."),
    ("kniga", "кни́га", "das Buch", "f", "На столе́ лежи́т кни́га.", "Auf dem Tisch liegt ein Buch.", "на столе́ – wo?"),
    ("shlyapa", "шля́па", "der Hut", "f", "Ста́рая шля́па лежи́т на по́лке.", "Ein alter Hut liegt auf dem Brett.", "на по́лке – Präpositiv."),
    ("loshad", "ло́шадь", "das Pferd", "f", "Ло́шадь везёт теле́гу.", "Das Pferd zieht den Wagen.", "ло́шадь ist weiblich; теле́гу – Akkusativ."),
    ("telega", "теле́га", "der Pferdewagen", "f", "На теле́ге лежи́т се́но.", "Auf dem Wagen liegt Heu.", "на теле́ге – wo?"),
    ("seno", "се́но", "das Heu", "n", "Се́но па́хнет ле́том.", "Das Heu riecht nach Sommer.", "па́хнуть + Instrumental: ле́том."),
    ("prilavok", "прила́вок", "der Marktstand", "m", "На прила́вке хлеб.", "Auf dem Stand liegt Brot.", "на прила́вке – Präpositiv."),
    ("fonar", "фона́рь", "die Laterne", "m", "Фона́рь гори́т ве́чером.", "Die Laterne brennt am Abend.", "фона́рь ist männlich."),
    ("dom", "дом", "das Haus", "m", "Э́тот дом жёлтый.", "Dieses Haus ist gelb.", "Mehrzahl: дома́."),
    ("stend", "стенд", "die Schautafel", "m", "На сте́нде портре́т писа́теля.", "Auf der Tafel ist ein Porträt des Schriftstellers.", "писа́теля – Genitiv: wessen?"),
    ("perila", "пери́ла", "das Geländer", "pl", "Не сади́тесь на пери́ла!", "Setzen Sie sich nicht auf das Geländer!", "пери́ла gibt es nur in der Mehrzahl."),
]

U = [
    ("krysha", "кры́ша", "das Dach", "f", "Кры́ша се́рая.", "Das Dach ist grau.", "на кры́ше – auf dem Dach."),
    ("truba", "труба́", "der Schornstein", "f", "Из трубы́ идёт дым.", "Aus dem Schornstein kommt Rauch.", "из + Genitiv."),
    ("okno", "окно́", "das Fenster", "n", "В окне́ гори́т свет.", "Im Fenster brennt Licht.", "в окне́ – Präpositiv."),
    ("dver", "дверь", "die Tür", "f", "Дверь откры́та.", "Die Tür ist offen.", "дверь ist weiblich."),
    ("vyveska", "вы́веска", "das Schild", "f", "Я чита́ю вы́веску.", "Ich lese das Schild.", "вы́веску – Akkusativ."),
    ("tablichka", "табли́чка", "das Hinweisschild", "f", "На табли́чке напи́сано: «Коку́шкин мост».", "Auf dem Schild steht „Kokuschkin-Brücke“.", "на табли́чке – Präpositiv."),
    ("naberezhnaya", "на́бережная", "der Kai, die Uferstraße", "f", "Мы гуля́ем по на́бережной.", "Wir spazieren am Kai entlang.", "по + Dativ."),
    ("pol", "пол", "der Fußboden", "m", "Пол скрипи́т.", "Der Boden knarrt.", "на полу́ – Betonung auf der Endung."),
    ("stolb", "столб", "der Pfosten", "m", "Вы́веска виси́т на столбе́.", "Das Schild hängt an einem Pfosten.", "на столбе́ – Präpositiv."),
    ("koshka", "ко́шка", "die Katze", "f", "Ко́шка сиди́т на дрова́х.", "Die Katze sitzt auf dem Holz.", "на дрова́х – Präpositiv Mehrzahl."),
    ("vedro", "ведро́", "der Eimer", "n", "Ведро́ стои́т у коло́нки.", "Der Eimer steht bei der Pumpe.", "у + Genitiv."),
    ("verevka", "верёвка", "die Leine", "f", "Бельё виси́т на верёвке.", "Die Wäsche hängt an der Leine.", "на верёвке – Präpositiv."),
    ("belyo", "бельё", "die Wäsche", "n", "Бельё ещё мо́крое.", "Die Wäsche ist noch nass.", "бельё hat keine Mehrzahl."),
    ("stena", "стена́", "die Wand", "f", "Стена́ ста́рая.", "Die Wand ist alt.", "на стене́ – an der Wand."),
    ("potolok", "потоло́к", "die Decke", "m", "Потоло́к о́чень ни́зкий.", "Die Decke ist sehr niedrig.", "на потолке́ – an der Decke."),
    ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа гори́т сла́бо.", "Die Lampe brennt schwach.", "гори́т – brennt."),
    ("oboi", "обо́и", "die Tapete", "pl", "Обо́и жёлтые и ста́рые.", "Die Tapeten sind gelb und alt.", "обо́и gibt es nur in der Mehrzahl."),
    ("podushka", "поду́шка", "das Kissen", "f", "Поду́шка лежи́т на дива́не.", "Das Kissen liegt auf dem Sofa.", "на дива́не – wo?"),
    ("stul", "стул", "der Stuhl", "m", "Сади́тесь на стул.", "Setzen Sie sich auf den Stuhl.", "на стул – Akkusativ, denn wohin?"),
    ("bumaga", "бума́га", "das Papier", "f", "На бума́ге мно́го слов.", "Auf dem Papier stehen viele Wörter.", "на бума́ге – Präpositiv."),
    ("polka", "по́лка", "das Wandbrett", "f", "Шля́па лежи́т на по́лке.", "Der Hut liegt auf dem Brett.", "на по́лке – wo?"),
    ("sunduk", "сунду́к", "die Truhe", "m", "В сундуке́ ста́рые ве́щи.", "In der Truhe liegen alte Sachen.", "в сундуке́ – Betonung auf der Endung."),
    ("koleso", "колесо́", "das Rad", "n", "У теле́ги четы́ре колеса́.", "Der Wagen hat vier Räder.", "четы́ре колеса́ – nach 2–4 Genitiv Singular."),
    ("naves", "наве́с", "das Vordach", "m", "Мы стои́м под наве́сом.", "Wir stehen unter dem Vordach.", "под + Instrumental: wo?"),
    ("khleb", "хлеб", "das Brot", "m", "Све́жий хлеб, пожа́луйста!", "Frisches Brot, bitte!", "пожа́луйста – bitte."),
    ("ryba", "ры́ба", "der Fisch", "f", "Здесь продаю́т ры́бу.", "Hier verkauft man Fisch.", "ры́бу – Akkusativ."),
    ("kapusta", "капу́ста", "der Kohl", "f", "Из капу́сты ва́рят щи.", "Aus Kohl kocht man Schtschi.", "из + Genitiv."),
    ("vesy", "весы́", "die Waage", "pl", "Ры́бу кладу́т на весы́.", "Man legt den Fisch auf die Waage.", "на весы́ – wohin?"),
    ("samovar", "самова́р", "der Samowar", "m", "Самова́р горя́чий.", "Der Samowar ist heiß.", "горя́чий – heiß."),
    ("bochka", "бо́чка", "das Fass", "f", "В бо́чке огурцы́.", "Im Fass sind Gurken.", "в бо́чке – Präpositiv."),
    ("korzina", "корзи́на", "der Korb", "f", "Корзи́на пуста́я.", "Der Korb ist leer.", "пуста́я – leer."),
    ("skameyka", "скаме́йка", "die Bank", "f", "Дава́йте посиди́м на скаме́йке.", "Setzen wir uns ein wenig auf die Bank.", "на скаме́йке – wo?"),
    ("golub", "го́лубь", "die Taube", "m", "Го́лубь клюёт хлеб.", "Die Taube pickt Brot.", "го́лубь ist männlich."),
    ("nebo", "не́бо", "der Himmel", "n", "Не́бо ещё све́тлое.", "Der Himmel ist noch hell.", "ещё – noch."),
    ("gid", "экскурсово́д", "die Stadtführerin", "m", "Экскурсово́д говори́т о Достое́вском.", "Die Stadtführerin spricht über Dostojewski.", "о + Präpositiv: worüber?"),
    ("student", "студе́нт", "der Student", "m", "Студе́нт чита́ет кни́гу.", "Der Student liest ein Buch.", "кни́гу – Akkusativ."),
    ("torgovka", "торго́вка", "die Marktfrau", "f", "Торго́вка продаёт хлеб.", "Die Marktfrau verkauft Brot.", "продаёт – sie verkauft."),
]

RAUM = dict(
    start=dict(x=32.0, z=-5.5, dreh=pi / 2, neig=0.05), boden="naberezhnaya", himmel=True, himmelArt='weisse_nacht', helligkeit=1.6, raster=3.6,
    # Durchgänge (Hoftor, Haustür, Kammertür, Brücke) sind schmal: feste Wegpunkte auf beiden Seiten
    wegpunkte=[[16.0, -8.2], [22.0, -8.2], [15.5, -7.75], [13.0, -7.75], [7.7, -11.2], [7.7, -13.2], [9.3, -15.4], [10.9, -15.4], [12.0, -15.6], [11.4, -13.2]],
    boeden=[["pol", 6.0, -18.0, 14.7, -12.3], ["dvor", 6.0, -12.3, 15.0, -1.8], ["naberezhnaya", 15.0, -28, 23.0, 1]],
    grenzen=[6.3, -17.7, 38.7, -0.8],
    orte=[dict(ru="Кварта́л", de="ganzes Viertel"),
          dict(ru="Сенна́я пло́щадь", de="Heumarkt", x=33.0, z=-3.0, dreh=0.75, neig=0.05),
          dict(ru="Мост", de="Kokuschkin-Brücke", x=23.0, z=-7.9, dreh=pi / 2, neig=-0.08),
          dict(ru="Двор", de="Hinterhof", x=13.2, z=-7.6, dreh=pi / 2, neig=0.08),
          dict(ru="Ле́стница", de="Treppenhaus", x=8.2, z=-13.0, dreh=0.35, neig=0.0),
          dict(ru="Камо́рка", de="Dachkammer", x=11.0, z=-13.2, dreh=-0.65, neig=-0.2),
          dict(ru="Портре́т", de="Schautafel", x=23.9, z=-6.5, dreh=0.0, neig=-0.09)],
    figuren=dict(
        gid=dict(name="Со́фья Алексе́евна", stimme="weiblich", frau=True, haar="#7a4a2a", oben="#2f5f8f", hose="#3a3a46", x=28.0, z=-9.6, ry=pi / 2),
        student=dict(name="Ми́ша", stimme="maennlich", haar="#4a3320", oben="#3f5f4a", hose="#2f333c", x=12.3, z=-9.0, ry=pi / 2),
        torgovka=dict(name="Матрёна", stimme="weiblich", frau=True, haar="#c9c4bc", oben="#8e3230", hose="#4a4238", x=26.0, z=-14.2, ry=0.0)),
)


def _ort(x, z, ax, ay, az):
    return dict(x=x, z=z, auf=dict(x=ax, y=ay, z=az))


Q_DOS = ["ru.wikipedia.org: Достоевский", "https://ru.wikipedia.org/wiki/Достоевский,_Фёдор_Михайлович"]
Q_MUS = ["culture.ru: Узники Петропавловской крепости", "https://www.culture.ru/materials/253850/izvestnye-uzniki-petropavlovskoi-kreposti"]
Q_NOCH = ["ru.wikipedia.org: Белые ночи (повесть)", "https://ru.wikipedia.org/wiki/Белые_ночи_(повесть)"]
Q_TEXT = ["ru.wikisource.org: Белые ночи", "https://ru.wikisource.org/wiki/Белые_ночи_(Достоевский)"]
Q_PIN = ["ru.wikipedia.org: Преступление и наказание", "https://ru.wikipedia.org/wiki/Преступление_и_наказание"]
Q_SPUR = ["culture.ru: По следам «Преступления и наказания»", "https://www.culture.ru/materials/253229/po-sledam-prestupleniya-i-nakazaniya"]

AM_STEND = _ort(23.9, -12.4, 23.9, 1.4, -9.0)
MARKT = _ort(32.0, -5.0, 25.0, 1.3, -11.0)
AM_MOST = _ort(23.0, -7.9, 15.0, 1.4, -8.4)
IM_HOF = _ort(14.0, -7.6, 7.0, 1.6, -8.6)
IN_KAMMER = _ort(11.0, -13.0, 13.2, 0.8, -16.6)
GID_STEND = dict(gid=dict(x=22.6, z=-10.2, ry=2.6))
GID_MOST = dict(gid=dict(x=20.6, z=-9.0, ry=pi / 2))
GID_MARKT = dict(gid=dict(x=28.0, z=-9.6, ry=pi / 2))


def _f(ru, de, richtig, *falsch):
    return (ru, de, richtig, list(falsch))


GESCHICHTEN = [
    dict(id="zhizn", ru="Писа́тель и го́род", de="Der Dichter und die Stadt", zeichen="🖋️", thema="Dostojewskis Leben", quellen=[Q_DOS],
         szenen=[
             dict(ru="Э́то портре́т Фёдора Достое́вского.", de="Das ist ein Porträt von Fjodor Dostojewski.", wer="gid", figuren=GID_STEND, ort=AM_STEND),
             dict(ru="Он роди́лся в Москве́.", de="Er wurde in Moskau geboren.", wer="gid", ort=AM_STEND),
             dict(ru="Пото́м он учи́лся в Петербу́рге.", de="Dann studierte er in Petersburg.", wer="gid", figuren=GID_MARKT, ort=MARKT),
             dict(ru="Он учи́лся на инжене́ра.", de="Er ließ sich zum Ingenieur ausbilden.", wer="gid", ort=MARKT),
             dict(ru="Но он хоте́л писа́ть кни́ги.", de="Aber er wollte Bücher schreiben.", ort=IN_KAMMER),
             dict(ru="«Игро́к» он написа́л за два́дцать шесть дней.", de="Den „Spieler“ schrieb er in 26 Tagen.", ort=IN_KAMMER),
             dict(ru="Ему́ помога́ла стенографи́стка А́нна.", de="Ihm half die Stenografin Anna.", ort=IN_KAMMER),
             dict(ru="Пото́м А́нна ста́ла его́ жено́й.", de="Später wurde Anna seine Frau.", wer="gid", figuren=GID_STEND, ort=AM_STEND),
             dict(ru="Его́ после́дняя кварти́ра тепе́рь музе́й.", de="Seine letzte Wohnung ist heute ein Museum.", ort=AM_STEND),
         ],
         fragen=[
             _f("Где роди́лся Достое́вский?", "Wo wurde Dostojewski geboren?", ("В Москве́.", "In Moskau."),
                ("В Петербу́рге.", "In Petersburg.", "Dorthin kam er erst später."), ("В Сиби́ри.", "In Sibirien.", "Sibirien kommt in seinem Leben viel später.")),
             _f("Кем он учи́лся быть?", "Wozu ließ er sich ausbilden?", ("Инжене́ром.", "Zum Ingenieur."),
                ("Врачо́м.", "Zum Arzt.", "Hör noch einmal auf den Beruf."), ("Учи́телем.", "Zum Lehrer.", "Hör noch einmal auf den Beruf.")),
             _f("За ско́лько дней он написа́л «Игрока́»?", "In wie vielen Tagen schrieb er den „Spieler“?", ("За два́дцать шесть.", "In 26."),
                ("За три́дцать шесть.", "In 36.", "Die erste Zahl ist kleiner."), ("За два́дцать.", "In 20.", "Die Zahl hat noch eine zweite Stelle.")),
             _f("Кто помога́л ему́?", "Wer half ihm?", ("Стенографи́стка А́нна.", "Die Stenografin Anna."),
                ("Студе́нт Ми́ша.", "Der Student Mischa.", "Das ist eine Figur unserer Führung."), ("Торго́вка.", "Die Marktfrau.", "Es half ihm jemand beim Schreiben.")),
         ], ordnen=[2, 3, 6, 8]),
    dict(id="eshafot", ru="Эшафо́т и ка́торга", de="Schafott und Zwangsarbeit", zeichen="⛓️", thema="Verhaftung, Scheinhinrichtung, Straflager", quellen=[Q_DOS, Q_MUS],
         szenen=[
             dict(ru="В апре́ле Достое́вского арестова́ли.", de="Im April wurde Dostojewski verhaftet.", wer="gid", figuren=GID_STEND, ort=AM_STEND),
             dict(ru="Э́то был ты́сяча восемьсо́т со́рок девя́тый год.", de="Das war das Jahr 1849.", wer="gid", ort=AM_STEND),
             dict(ru="Он сиде́л в Петропа́вловской кре́пости.", de="Er saß in der Peter-und-Paul-Festung.", wer="gid", ort=AM_STEND),
             dict(ru="Суд приговори́л его́ к сме́рти.", de="Das Gericht verurteilte ihn zum Tode.", wer="gid", ort=AM_STEND),
             dict(ru="Царь измени́л пригово́р, но об э́том не сказа́ли.", de="Der Zar änderte das Urteil, aber man sagte es nicht.", wer="gid", ort=AM_STEND),
             dict(ru="Зимо́й его́ и други́х вы́вели на пло́щадь.", de="Im Winter führte man ihn und andere auf den Platz.", figuren=GID_MARKT, ort=MARKT),
             dict(ru="Они́ ду́мали: э́то коне́ц.", de="Sie dachten: Das ist das Ende.", ort=MARKT),
             dict(ru="Но в после́днюю мину́ту казнь отмени́ли.", de="Doch in der letzten Minute wurde die Hinrichtung abgesagt.", wer="gid", ort=MARKT),
             dict(ru="Четы́ре го́да он был на ка́торге в О́мске.", de="Vier Jahre war er in Omsk in der Zwangsarbeit.", wer="gid", figuren=GID_STEND, ort=AM_STEND),
             dict(ru="Пото́м он написа́л «Запи́ски из Мёртвого до́ма».", de="Danach schrieb er die „Aufzeichnungen aus einem Totenhaus“.", ort=IN_KAMMER),
         ],
         fragen=[
             _f("Где сиде́л Достое́вский?", "Wo saß Dostojewski?", ("В кре́пости.", "In der Festung."),
                ("В музе́е.", "Im Museum.", "Er war ein Gefangener."), ("В камо́рке.", "In der Kammer.", "Er war nicht zu Hause.")),
             _f("Что сде́лал царь?", "Was tat der Zar?", ("Измени́л пригово́р.", "Er änderte das Urteil."),
                ("Подари́л ему́ дом.", "Er schenkte ihm ein Haus.", "Es geht um das Urteil."), ("Прочита́л его́ кни́гу.", "Er las sein Buch.", "Davon ist nicht die Rede.")),
             _f("Ско́лько лет он был на ка́торге?", "Wie viele Jahre war er in der Zwangsarbeit?", ("Четы́ре го́да.", "Vier Jahre."),
                ("Во́семь лет.", "Acht Jahre.", "Acht Jahre bekommt eine Romanfigur."), ("Оди́н год.", "Ein Jahr.", "Es war länger.")),
             _f("Где была́ ка́торга?", "Wo war die Zwangsarbeit?", ("В О́мске.", "In Omsk."),
                ("В Москве́.", "In Moskau.", "Das Lager lag weit im Osten."), ("В Петербу́рге.", "In Petersburg.", "Die Strafe war weit weg.")),
         ], ordnen=[1, 3, 4, 9, 10]),
    dict(id="nochi", ru="Бе́лые но́чи", de="Weiße Nächte", zeichen="🌙", thema="Eine kurze Liebesgeschichte am Kanal", quellen=[Q_NOCH, Q_TEXT],
         szenen=[
             dict(ru="Э́то по́весть о мечта́теле.", de="Dies ist eine Erzählung über einen Träumer.", wer="gid", figuren=GID_MOST, ort=AM_MOST),
             dict(ru="Мечта́тель живёт оди́н, он о́чень ро́бкий.", de="Der Träumer lebt allein; er ist sehr schüchtern.", wer="gid", ort=AM_MOST),
             dict(ru="Но́чью у кана́ла он ви́дит де́вушку.", de="Nachts sieht er am Kanal ein Mädchen.", ort=AM_MOST),
             dict(ru="Её зову́т На́стенька, и они́ до́лго говоря́т.", de="Sie heißt Nastenka, und sie reden lange.", ort=AM_MOST),
             dict(ru="Ему́ ка́жется, что э́то сча́стье.", de="Ihm scheint, das sei das Glück.", wer="gid", ort=AM_MOST),
             dict(ru="Но На́стенька ждёт друго́го.", de="Aber Nastenka wartet auf einen anderen.", wer="gid", ort=AM_MOST),
             dict(ru="Тот челове́к возвраща́ется.", de="Jener Mann kommt zurück.", ort=AM_MOST),
             dict(ru="Мечта́тель сно́ва оди́н.", de="Der Träumer ist wieder allein.", wer="gid", ort=AM_MOST),
             dict(ru="Достое́вский написа́л э́ту по́весть мо́лодым.", de="Dostojewski schrieb diese Erzählung als junger Mann.", wer="gid", ort=AM_MOST),
             dict(ru="В по́вести четы́ре но́чи и одно́ у́тро.", de="Die Erzählung hat vier Nächte und einen Morgen.", wer="gid", ort=AM_MOST),
         ],
         fragen=[
             _f("Кто гла́вный геро́й?", "Wer ist die Hauptfigur?", ("Мечта́тель.", "Ein Träumer."),
                ("Инжене́р.", "Ein Ingenieur.", "Das war der Beruf des Autors."), ("Торго́вка.", "Eine Marktfrau.", "Sie steht nur auf dem Markt.")),
             _f("Како́й он?", "Wie ist er?", ("Ро́бкий.", "Schüchtern."),
                ("Весёлый и гро́мкий.", "Fröhlich und laut.", "Er ist das Gegenteil davon."), ("Злой.", "Böse.", "Davon ist nicht die Rede.")),
             _f("Кого́ ждёт На́стенька?", "Auf wen wartet Nastenka?", ("Друго́го.", "Auf einen anderen."),
                ("Мечта́теля.", "Auf den Träumer.", "Dann wäre das Ende glücklich."), ("Отца́.", "Auf den Vater.", "Er wird nicht erwähnt.")),
             _f("Что в конце́ по́вести?", "Was steht am Ende der Erzählung?", ("Мечта́тель оди́н.", "Der Träumer ist allein."),
                ("Сва́дьба мечта́теля.", "Die Hochzeit des Träumers.", "Sie wartet auf jemand anderen."), ("Путеше́ствие.", "Eine Reise.", "Davon ist nicht die Rede.")),
         ], ordnen=[3, 4, 6, 8]),
    dict(id="student", ru="Бе́дный студе́нт", de="Der arme Student", zeichen="🎩", thema="Schuld und Sühne, Teil 1 (Nacherzählung)", quellen=[Q_PIN],
         szenen=[
             dict(ru="Э́то рома́н «Преступле́ние и наказа́ние».", de="Das ist der Roman „Schuld und Sühne“.", wer="gid", figuren=dict(gid=dict(x=11.0, z=-7.0, ry=1.4)), ort=IM_HOF),
             dict(ru="Раско́льников – бе́дный студе́нт.", de="Raskolnikow ist ein armer Student.", wer="gid", ort=IM_HOF),
             dict(ru="У него́ нет де́нег, и он бро́сил учёбу.", de="Er hat kein Geld und hat das Studium aufgegeben.", wer="gid", ort=IM_HOF),
             dict(ru="Он живёт в те́сной камо́рке под кры́шей.", de="Er wohnt in einer engen Kammer unter dem Dach.", ort=IN_KAMMER),
             dict(ru="Он мно́го лежи́т и мно́го ду́мает.", de="Er liegt viel und grübelt viel.", ort=IN_KAMMER),
             dict(ru="У него́ опа́сная иде́я.", de="Er hat eine gefährliche Idee.", ort=IN_KAMMER),
             dict(ru="Он соверша́ет стра́шное преступле́ние.", de="Er begeht ein schreckliches Verbrechen.", ort=IN_KAMMER),
             dict(ru="Пото́м он боле́ет и не мо́жет спать.", de="Danach wird er krank und kann nicht schlafen.", ort=IN_KAMMER),
             dict(ru="Он знако́мится с Со́ней, бе́дной де́вушкой.", de="Er lernt Sonja kennen, ein armes Mädchen.", ort=IN_KAMMER),
         ],
         fragen=[
             _f("Кто тако́й Раско́льников?", "Wer ist Raskolnikow?", ("Бе́дный студе́нт.", "Ein armer Student."),
                ("Бога́тый купе́ц.", "Ein reicher Kaufmann.", "Er hat kein Geld."), ("Писа́тель.", "Ein Schriftsteller.", "Der Schriftsteller heißt Dostojewski.")),
             _f("Почему́ он бро́сил учёбу?", "Warum gab er das Studium auf?", ("Нет де́нег.", "Kein Geld."),
                ("Ску́чно.", "Es ist langweilig.", "Der Grund ist ein anderer."), ("Он уе́хал в Омск.", "Er ist nach Omsk gefahren.", "Sibirien kommt erst am Ende.")),
             _f("Где он живёт?", "Wo wohnt er?", ("В те́сной камо́рке.", "In einer engen Kammer."),
                ("Во дворце́.", "In einem Palast.", "Er ist arm."), ("На вокза́ле.", "Im Bahnhof.", "Er hat ein Zimmer unter dem Dach.")),
             _f("С кем он знако́мится?", "Wen lernt er kennen?", ("С Со́ней.", "Sonja."),
                ("С На́стенькой.", "Nastenka.", "Sie gehört zu einer anderen Erzählung."), ("С А́нной.", "Anna.", "So hieß die Frau des Autors.")),
         ], ordnen=[2, 4, 7, 8]),
    dict(id="priznanie", ru="Призна́ние", de="Das Geständnis", zeichen="🕯️", thema="Schuld und Sühne, Teil 2 (Nacherzählung)", quellen=[Q_PIN, Q_SPUR],
         szenen=[
             dict(ru="Сле́дователь Порфи́рий Петро́вич о́чень у́мный.", de="Der Untersuchungsrichter Porfirij Petrowitsch ist sehr klug.", wer="gid", figuren=GID_MARKT, ort=MARKT),
             dict(ru="Он задаёт мно́го вопро́сов.", de="Er stellt viele Fragen.", wer="gid", ort=MARKT),
             dict(ru="Раско́льников бои́тся.", de="Raskolnikow hat Angst.", ort=MARKT),
             dict(ru="Со́ня говори́т ему́: «Призна́йся!»", de="Sonja sagt ihm: „Gestehe!“", ort=MARKT),
             dict(ru="Он идёт на Сенну́ю пло́щадь.", de="Er geht auf den Heumarkt.", ort=MARKT),
             dict(ru="Он стано́вится на коле́ни и целу́ет зе́млю.", de="Er kniet nieder und küsst die Erde.", ort=MARKT),
             dict(ru="Пото́м он идёт в поли́цию.", de="Dann geht er zur Polizei.", ort=MARKT),
             dict(ru="Суд даёт ему́ во́семь лет ка́торги.", de="Das Gericht gibt ihm acht Jahre Zwangsarbeit.", wer="gid", ort=MARKT),
             dict(ru="Со́ня е́дет за ним в Сиби́рь.", de="Sonja folgt ihm nach Sibirien.", wer="gid", ort=MARKT),
             dict(ru="Там он начина́ет жить по-но́вому.", de="Dort beginnt er, neu zu leben.", ort=MARKT),
         ],
         fragen=[
             _f("Кто тако́й Порфи́рий Петро́вич?", "Wer ist Porfirij Petrowitsch?", ("Сле́дователь.", "Der Untersuchungsrichter."),
                ("Врач.", "Der Arzt.", "Er stellt Fragen zu einem Verbrechen."), ("Студе́нт.", "Der Student.", "Der Student ist Raskolnikow.")),
             _f("Куда́ идёт Раско́льников?", "Wohin geht Raskolnikow?", ("На Сенну́ю пло́щадь.", "Auf den Heumarkt."),
                ("На вокза́л.", "Zum Bahnhof.", "Er will nicht fliehen."), ("В Москву́.", "Nach Moskau.", "Er bleibt in der Stadt.")),
             _f("Ско́лько лет ка́торги он получа́ет?", "Wie viele Jahre Zwangsarbeit bekommt er?", ("Во́семь лет.", "Acht Jahre."),
                ("Четы́ре го́да.", "Vier Jahre.", "Vier Jahre war der Autor selbst dort."), ("Два́дцать лет.", "Zwanzig Jahre.", "Es sind weniger.")),
             _f("Кто е́дет за ним?", "Wer folgt ihm?", ("Со́ня.", "Sonja."),
                ("Порфи́рий.", "Porfirij.", "Er bleibt in Petersburg."), ("Матрёна.", "Matrjona.", "Das ist unsere Marktfrau.")),
         ], ordnen=[2, 4, 6, 8, 9]),
    dict(id="adresa", ru="Где э́то бы́ло?", de="Wo war das?", zeichen="🧭", thema="Spuren des Romans – nur Überlieferung", quellen=[Q_SPUR],
         szenen=[
             dict(ru="В рома́не нет то́чных адресо́в.", de="Im Roman stehen keine genauen Adressen.", wer="gid", figuren=GID_MOST, ort=AM_MOST),
             dict(ru="Назва́ния у́лиц напи́саны не по́лностью.", de="Die Straßennamen sind nicht ausgeschrieben.", wer="gid", ort=AM_MOST),
             dict(ru="Но чита́тели до́лго иска́ли э́ти дома́.", de="Aber die Leser haben diese Häuser lange gesucht.", wer="gid", ort=AM_MOST),
             dict(ru="Говоря́т, что Раско́льников жил здесь.", de="Man sagt, Raskolnikow habe hier gewohnt.", wer="gid", figuren=dict(gid=dict(x=21.6, z=-5.5, ry=pi / 2)), ort=_ort(23.6, -4.6, 15.0, 1.6, -4.6)),
             dict(ru="Говоря́т, что э́то Коку́шкин мост.", de="Man sagt, die Brücke sei die Kokuschkin-Brücke.", wer="gid", figuren=GID_MOST, ort=AM_MOST),
             dict(ru="Геро́й счита́ет шаги́: семьсо́т три́дцать.", de="Der Held zählt die Schritte: siebenhundertdreißig.", wer="gid", ort=AM_MOST),
             dict(ru="Он идёт от до́ма к ста́рой же́нщине.", de="Er geht von seinem Haus zu einer alten Frau.", ort=AM_MOST),
             dict(ru="Сейча́с тури́сты то́же счита́ют шаги́.", de="Heute zählen auch Touristen die Schritte.", wer="gid", ort=AM_MOST),
             dict(ru="Но э́то то́лько преда́ние.", de="Aber das ist nur eine Überlieferung.", wer="gid", ort=AM_MOST),
         ],
         fragen=[
             _f("Ско́лько шаго́в счита́ет геро́й?", "Wie viele Schritte zählt der Held?", ("Семьсо́т три́дцать.", "730."),
                ("Три́ста.", "300.", "Die Zahl ist viel größer."), ("Семьсо́т.", "700.", "Es fehlt noch ein Teil der Zahl.")),
             _f("Есть ли в рома́не то́чные адреса́?", "Stehen im Roman genaue Adressen?", ("Нет.", "Nein."),
                ("Да, все.", "Ja, alle.", "Die Straßennamen sind abgekürzt."), ("Да, оди́н.", "Ja, eine.", "Hör auf den ersten Satz.")),
             _f("Кто иска́л э́ти дома́?", "Wer hat diese Häuser gesucht?", ("Чита́тели.", "Die Leser."),
                ("Поли́ция.", "Die Polizei.", "Es sind Menschen, die das Buch lieben."), ("Царь.", "Der Zar.", "Davon ist keine Rede.")),
             _f("Что тако́е преда́ние?", "Was ist eine Überlieferung?", ("Что лю́ди расска́зывают.", "Was die Leute erzählen."),
                ("То́чный адре́с.", "Eine genaue Adresse.", "Eben nicht genau."), ("Докуме́нт.", "Ein Dokument.", "Sie ist nicht belegt.")),
         ], ordnen=[1, 3, 4, 9]),
]


def _a(ru, de, ziel, hinweis, danach, falsch):
    return dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach, falsch=falsch)


AUFTRAG = dict(stufe="Spaziergang", titel="Прогу́лка с экскурсово́дом", text="Die Stadtführerin schickt dich los. Hör genau zu und tippe das Richtige an.", runde=8, aufgaben=[
    _a("Покажи́те теле́гу.", "Zeigen Sie den Pferdewagen.", "telega", "теле́гу – Akkusativ.", ("Вот она́, с се́ном.", "Da ist er, mit Heu."), dict(loshad="Das ist das Pferd davor.", seno="Das ist das Heu darauf.")),
    _a("Найди́те мост.", "Finden Sie die Brücke.", "most", "Über den Kanal, beim Hof.", ("Э́то Коку́шкин мост.", "Das ist die Kokuschkin-Brücke."), dict(perila="Das ist das Geländer, nicht die Brücke.", kanal="Das ist das Wasser.")),
    _a("Иди́те во двор.", "Gehen Sie in den Hof.", "dvor", "во двор – Akkusativ, denn wohin? Durch den Torbogen.", ("Здесь о́чень ти́хо.", "Hier ist es sehr still."), dict(arka="Das ist der Torbogen; der Hof liegt dahinter.")),
    _a("Посмотри́те на дрова́.", "Schauen Sie auf das Brennholz.", "drova", "Im Hof, rund gestapelt.", ("Зимо́й они́ нужны́.", "Im Winter braucht man es."), dict(koshka="Das ist die Katze auf dem Holz.")),
    _a("Найди́те камо́рку.", "Finden Sie die Kammer.", "kamorka", "Vom Treppenhaus durch die Tür.", ("Здесь о́чень те́сно.", "Hier ist es sehr eng."), dict(dver="Das ist eine andere Tür.")),
    _a("Покажи́те свечу́.", "Zeigen Sie die Kerze.", "svecha", "свечу́ – Akkusativ.", ("Она́ даёт ма́ло све́та.", "Sie gibt wenig Licht."), dict(lampa="Das ist die Lampe im Treppenhaus.")),
    _a("Ся́дьте на дива́н.", "Setzen Sie sich auf das Sofa.", "divan", "на дива́н – Akkusativ, denn wohin?", ("Осторо́жно, он ста́рый.", "Vorsicht, es ist alt."), dict(stul="Das ist der Stuhl.", sunduk="Das ist die Truhe.")),
    _a("Найди́те кни́гу.", "Finden Sie das Buch.", "kniga", "Auf dem Tisch in der Kammer.", ("Э́то рома́н.", "Das ist ein Roman."), dict(bumaga="Das ist das Papier.")),
    _a("Купи́те хлеб.", "Kaufen Sie Brot.", "khleb", "Am Stand der Marktfrau.", ("Прия́тного аппети́та!", "Guten Appetit!"), dict(ryba="Das ist der Fisch.", kapusta="Das ist der Kohl.")),
    _a("Посмотри́те на ло́шадь.", "Schauen Sie das Pferd an.", "loshad", "Vor dem Wagen.", ("Кака́я споко́йная!", "Wie ruhig es ist!"), dict(telega="Das ist der Wagen.")),
    _a("Прочита́йте стенд.", "Lesen Sie die Schautafel.", "stend", "Mit dem Porträt.", ("Э́то Достое́вский.", "Das ist Dostojewski."), dict(tablichka="Das ist ein Hinweisschild.")),
    _a("Найди́те коло́нку.", "Finden Sie die Wasserpumpe.", "kolonka", "Im Hof.", ("Вода́ холо́дная.", "Das Wasser ist kalt."), dict(vedro="Das ist der Eimer daneben.")),
    _a("Поднима́йтесь по ле́стнице.", "Gehen Sie die Treppe hinauf.", "lestnitsa", "по + Dativ: die Treppe entlang.", ("Ступе́ньки скрипя́т.", "Die Stufen knarren."), dict(perila="Das ist das Geländer.")),
    _a("Покажи́те фона́рь.", "Zeigen Sie eine Laterne.", "fonar", "фона́рь – unbelebt: Akkusativ wie Nominativ.", ("Он уже́ гори́т.", "Sie brennt schon."), dict(stolb="Das ist der Pfosten des Schildes.")),
])


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="gde", titel="Wo ist was?", zeichen="📍", art="luecke", runde=7,
         regel="<p><b>на</b>, <b>в</b> + <b>Präpositiv</b> (wo?) · <b>у</b> + <b>Genitiv</b> (bei) · <b>под</b> + <b>Instrumental</b> (unter).</p>", aufgaben=[
        _l("Свеча́ стои́т на …. (стол)", "Die Kerze steht auf dem Tisch.", "столе́", "Wo? на + Präpositiv: -е́.", ("стол", "der Tisch", "Das wäre „wohin?“."), ("стола́", "des Tisches", "Genitiv passt nach на nicht."), blick="stol"),
        _l("Он лежи́т на …. (дива́н)", "Er liegt auf dem Sofa.", "дива́не", "Wo? на + Präpositiv: -е.", ("дива́н", "das Sofa", "Das wäre „wohin?“."), ("дива́ном", "dem Sofa", "Instrumental; на braucht den Präpositiv."), blick="divan"),
        _l("Ведро́ стои́т у …. (коло́нка)", "Der Eimer steht bei der Pumpe.", "коло́нки", "у + Genitiv: -а → -и.", ("коло́нке", "an der Pumpe", "у verlangt den Genitiv."), ("коло́нку", "zur Pumpe", "Akkusativ passt nach у nicht."), blick="kolonka"),
        _l("Во …. ти́хо. (двор)", "Im Hof ist es still.", "дворе́", "во дворе́ – Präpositiv, Betonung auf der Endung.", ("двор", "der Hof", "Das wäre „wohin?“."), ("двора́", "des Hofs", "Genitiv passt nach во nicht."), blick="dvor"),
        _l("Мы стои́м под …. (наве́с)", "Wir stehen unter dem Vordach.", "наве́сом", "под + Instrumental bei „wo?“.", ("наве́с", "das Vordach", "Das wäre „wohin?“."), ("наве́се", "auf dem Vordach", "Nach под steht der Instrumental."), blick="naves"),
        _l("Бельё виси́т на …. (верёвка)", "Die Wäsche hängt an der Leine.", "верёвке", "на + Präpositiv: -а → -е.", ("верёвку", "auf die Leine", "Das wäre „wohin?“."), ("верёвки", "der Leine", "Genitiv passt nach на nicht."), blick="verevka"),
        _l("Ры́ба лежи́т на …. (прила́вок)", "Der Fisch liegt auf dem Marktstand.", "прила́вке", "Wo? на + Präpositiv; das о fällt weg: прила́вок → прила́вке.", ("прила́вок", "der Stand", "Das wäre „wohin?“."), ("прила́вком", "dem Stand", "Instrumental; на braucht den Präpositiv."), blick="prilavok"),
    ]),
    dict(id="aspekt", titel="Fragen des Ermittlers", zeichen="🔎", art="luecke", runde=7,
         regel="<p><b>Unvollendet</b> (де́лал, писа́л): Vorgang, Gewohnheit. <b>Vollendet</b> (сде́лал, написа́л): Ergebnis, einmal fertig.</p>", aufgaben=[
        _l("Что вы … вчера́ ве́чером? (де́лать / сде́лать)", "Was haben Sie gestern Abend getan?", "де́лали", "Gefragt ist der Vorgang: unvollendet.", ("сде́лали", "haben erledigt", "Das fragt nach einem Ergebnis."), ("де́лаете", "tun Sie", "вчера́ verlangt die Vergangenheit.")),
        _l("Вы уже́ … э́ту статью́? (чита́ть / прочита́ть)", "Haben Sie diesen Artikel schon gelesen?", "прочита́ли", "уже́ und ein Ergebnis: vollendet.", ("чита́ли бы", "würden lesen", "бы macht daraus den Konjunktiv."), ("прочита́ете", "werden lesen", "Das wäre Zukunft.")),
        _l("Ка́ждый ве́чер он … по у́лицам. (ходи́ть / пойти́)", "Jeden Abend ging er durch die Straßen.", "ходи́л", "Gewohnheit: ходи́л.", ("пошёл", "er ging los", "ка́ждый ве́чер verlangt das unvollendete Verb."), ("пойдёт", "er wird losgehen", "Das wäre Zukunft.")),
        _l("Он до́лго … у окна́. (стоя́ть / постоя́ть)", "Er stand lange am Fenster.", "стоя́л", "до́лго: Dauer, unvollendet.", ("постоя́л", "er stand eine Weile", "до́лго passt nicht zum kurzen по-."), ("ста́нет", "er wird werden", "Das ist ein anderes Verb.")),
        _l("Достое́вский … «Игрока́» за два́дцать шесть дней. (писа́ть / написа́ть)", "Dostojewski schrieb den „Spieler“ in 26 Tagen.", "написа́л", "за … дней: fertig in dieser Zeit – vollendet.", ("писа́л", "er schrieb (ohne fertig)", "Mit за … дней ist das Ergebnis gemeint."), ("напи́шет", "er wird schreiben", "Das wäre Zukunft.")),
        _l("Пока́ он …, свеча́ горе́ла. (ду́мать / поду́мать)", "Während er nachdachte, brannte die Kerze.", "ду́мал", "Zwei gleichzeitige Vorgänge: unvollendet.", ("поду́мал", "er dachte kurz", "пока́ verlangt hier die Dauer."), ("поду́мает", "er wird denken", "Das wäre Zukunft.")),
        _l("Наконе́ц он всё …. (расска́зывать / рассказа́ть)", "Endlich erzählte er alles.", "рассказа́л", "наконе́ц – einmal und fertig: vollendet.", ("расска́зывал", "er erzählte immer wieder", "наконе́ц meint einen Abschluss."), ("расска́жет", "er wird erzählen", "Gemeint ist die Vergangenheit.")),
    ]),
    dict(id="bauen", titel="Sätze bauen", zeichen="🧩", art="bauen", runde=6,
         regel="<p>Tippe die Wörter in der richtigen Reihenfolge an.</p>", aufgaben=[
        dict(ru="Мы идём по мосту́.", de="Wir gehen über die Brücke.", erkl="по мосту́ – по + Dativ, hier mit der Endung -у́."),
        dict(ru="Свеча́ стои́т на столе́.", de="Die Kerze steht auf dem Tisch.", erkl="на столе́ – Präpositiv, denn wo?"),
        dict(ru="Он живёт в те́сной камо́рке.", de="Er wohnt in einer engen Kammer.", erkl="в те́сной камо́рке – Präpositiv, denn wo? Adjektiv -ой, Nomen -е."),
        dict(ru="Ло́шадь везёт теле́гу.", de="Das Pferd zieht den Wagen.", erkl="теле́гу – Akkusativ, denn was zieht es? Endung -а → -у."),
        dict(ru="Во дворе́ лежа́т дрова́.", de="Im Hof liegt Brennholz.", erkl="во дворе́ – Präpositiv, denn wo?"),
        dict(ru="Он написа́л э́ту по́весть мо́лодым.", de="Er schrieb diese Erzählung als junger Mann.", erkl="э́ту по́весть – Akkusativ; мо́лодым – Instrumental: als junger Mensch."),
        dict(ru="Э́то то́лько преда́ние.", de="Das ist nur eine Überlieferung.", erkl="Der Satz beginnt mit э́то (das ist); то́лько (nur) steht vor dem Wort, das es einschränkt."),
    ]),
    dict(id="paare", titel="Paare: Stadt und Roman", zeichen="🔗", art="paare",
         regel="<p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Im Roman", paare=[["преступле́ние", "das Verbrechen"], ["наказа́ние", "die Strafe"], ["сле́дователь", "der Untersuchungsrichter"], ["призна́ние", "das Geständnis"], ["ка́торга", "die Zwangsarbeit"]]),
        dict(titel="Im Viertel", paare=[["двор", "der Hof"], ["ле́стница", "die Treppe"], ["мост", "die Brücke"], ["кана́л", "der Kanal"], ["пло́щадь", "der Platz"]]),
        dict(titel="Menschen", paare=[["писа́тель", "der Schriftsteller"], ["чита́тель", "der Leser"], ["студе́нт", "der Student"], ["мечта́тель", "der Träumer"], ["торго́вка", "die Marktfrau"]]),
    ]),
]
