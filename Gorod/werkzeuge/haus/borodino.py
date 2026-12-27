"""Schlachtfeld von Borodino: Wörter, Drumherum, Raum, fünf Lektionen, Aufträge, Übungen. Grammatik: Datum und Jahr, Vergangenheit, wo? (Präpositiv / слева от).
Raum: werkzeuge/haus_blender/borodino.py · Fakten und Quellen: werkzeuge/borodino/plan.md · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py borodino"""
from math import pi

ZIMMER = dict(titel=("Бороди́нское по́ле", "Das Schlachtfeld von Borodino"), praep="на", hin=("Я е́ду на Бороди́нское по́ле.", "Ich fahre zum Schlachtfeld von Borodino."),
              laden="Die Elektritschka hält in Borodino …", farbe="#7d8a4a", nebenan=["borodino_muzey", "vokzal"],
              hinweis="Du bist mit dem Vorortzug nach Borodino gekommen, etwa zwei Stunden westlich von Moskau. Hier wurde 1812 gekämpft, heute ist es ein stiller Gedenkort. Tippe alles an: Jedes Ding hat einen Namen. Das Feld ist stark verdichtet; in Wirklichkeit liegen die Denkmäler über viele Kilometer verstreut.")

W = [
    ("pole", "по́ле", "das Feld", "n", "Вокру́г большо́е по́ле.", "Ringsum ist ein großes Feld.", "по́ле ist sächlich, deshalb большо́е. Mehrzahl: поля́."),
    ("kholm", "холм", "der Hügel", "m", "Па́мятник стои́т на холме́.", "Das Denkmal steht auf dem Hügel.", "на холме́ – Präpositiv, denn wo? Die Betonung rückt auf die Endung."),
    ("pamyatnik", "па́мятник", "das Denkmal", "m", "Мы идём к па́мятнику.", "Wir gehen zum Denkmal.", "к па́мятнику – Dativ, denn к (zu) verlangt ihn. Endung -у."),
    ("mogila", "моги́ла", "das Grab", "f", "Э́то моги́ла генера́ла.", "Das ist das Grab eines Generals.", "генера́ла – Genitiv, denn wessen Grab?"),
    ("obelisk", "обели́ск", "der Obelisk", "m", "На обели́ске орёл.", "Auf dem Obelisken ist ein Adler.", "на обели́ске – Präpositiv, denn wo? Endung -е."),
    ("oryol", "орёл", "der Adler", "m", "Орёл сиди́т высоко́.", "Der Adler sitzt hoch oben.", "Mehrzahl: орлы́ – das ё fällt weg."),
    ("venok", "вено́к", "der Kranz", "m", "У моги́лы лежи́т вено́к.", "Am Grab liegt ein Kranz.", "у моги́лы – Genitiv, denn у (bei, an) verlangt ihn. вено́к → венки́: das о fällt aus."),
    ("pushka", "пу́шка", "die Kanone", "f", "Ста́рая пу́шка молчи́т.", "Die alte Kanone schweigt.", "ста́рая – weiblich wie пу́шка."),
    ("yadro", "ядро́", "die Kanonenkugel", "n", "Во́зле пу́шки лежа́т я́дра.", "Neben der Kanone liegen Kugeln.", "во́зле пу́шки – Genitiv, denn во́зле (neben) verlangt ihn. Mehrzahl: я́дра."),
    ("bereza", "берёза", "die Birke", "f", "Под берёзой тень.", "Unter der Birke ist Schatten.", "под берёзой – Instrumental, denn wo? под (unter)."),
    ("monastyr", "монасты́рь", "das Kloster", "m", "Вдали́ стои́т монасты́рь.", "In der Ferne steht ein Kloster.", "монасты́рь ist männlich: в монастыре́ – im Kloster."),
    ("derevnya", "дере́вня", "das Dorf", "f", "За реко́й дере́вня.", "Hinter dem Fluss liegt ein Dorf.", "за реко́й – Instrumental, denn wo? за (hinter)."),
    ("reka", "река́", "der Fluss", "f", "Че́рез ре́ку идёт мост.", "Über den Fluss führt eine Brücke.", "че́рез ре́ку – Akkusativ, denn че́рез (über) verlangt ihn; die Betonung springt nach vorn."),
    ("karta", "ка́рта", "die Karte", "f", "Посмотри́ на ка́рту!", "Schau auf die Karte!", "на ка́рту – Akkusativ, denn wohin schaust du? Endung -а → -у."),
    ("ukazatel", "указа́тель", "der Wegweiser", "m", "Указа́тель пока́зывает доро́гу.", "Der Wegweiser zeigt den Weg.", "доро́гу – Akkusativ, denn was zeigt er? Endung -а → -у."),
    ("flesh", "фле́ши", "die Schanzen (Flèchen)", "pl", "Фле́ши – э́то земляны́е валы́.", "Die Flèchen sind Erdwälle.", "фле́ши – meist in der Mehrzahl. земляны́е валы́ – Wälle aus Erde."),
    ("tank", "танк", "der Panzer", "m", "Танк стои́т в па́мять о 1941 го́де.", "Der Panzer steht zur Erinnerung an das Jahr 1941.", "о го́де – Präpositiv, denn о (an, über) verlangt ihn."),
]

U = [
    ("tropa", "доро́жка", "der Weg", "f", "Доро́жка ведёт к холму́.", "Der Weg führt zum Hügel.", "к холму́ – Dativ, denn к (zu) verlangt ihn."),
    ("nebo", "не́бо", "der Himmel", "n", "Сего́дня не́бо се́рое.", "Heute ist der Himmel grau.", "се́рое – sächlich wie не́бо."),
    ("oblako", "о́блако", "die Wolke", "n", "По не́бу плывёт о́блако.", "Am Himmel zieht eine Wolke.", "по не́бу – Dativ, denn по (entlang, über) verlangt ihn."),
    ("trava", "трава́", "das Gras", "f", "Трава́ ещё зелёная.", "Das Gras ist noch grün.", "ещё – noch. зелёная – weiblich wie трава́."),
    ("romashka", "рома́шка", "die Kamille (Margerite)", "f", "Ма́ша рвёт рома́шки.", "Mascha pflückt Margeriten.", "рома́шки – Akkusativ Mehrzahl, denn was pflückt sie?"),
    ("kust", "куст", "der Busch", "m", "За кусто́м сиди́т пти́ца.", "Hinter dem Busch sitzt ein Vogel.", "за кусто́м – Instrumental, denn wo? за (hinter)."),
    ("list", "ли́стья", "die Blätter", "pl", "Ли́стья на берёзе желте́ют.", "Die Blätter an der Birke werden gelb.", "Einzahl лист, Mehrzahl ли́стья. на берёзе – Präpositiv, denn wo?"),
    ("most", "мост", "die Brücke", "m", "Мы стои́м на мосту́.", "Wir stehen auf der Brücke.", "на мосту́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("stog", "стог", "der Heuhaufen", "m", "В по́ле стои́т стог.", "Auf dem Feld steht ein Heuhaufen.", "в по́ле – Präpositiv, denn wo? по́ле bleibt gleich."),
    ("vorona", "воро́на", "die Krähe", "f", "Воро́на сиди́т на фонаре́.", "Eine Krähe sitzt auf der Laterne.", "на фонаре́ – Präpositiv, denn wo? Endung -е́."),
    ("fonar", "фона́рь", "die Laterne", "m", "Фона́рь стои́т у доро́жки.", "Die Laterne steht am Weg.", "у доро́жки – Genitiv, denn у (bei) verlangt ihn."),
    ("skameyka", "скаме́йка", "die Bank", "f", "Дава́й ся́дем на скаме́йку!", "Setzen wir uns auf die Bank!", "на скаме́йку – Akkusativ, denn wohin? Endung -а → -у."),
    ("urna", "у́рна", "der Abfalleimer", "f", "Брось бума́жку в у́рну.", "Wirf das Papier in den Abfalleimer.", "в у́рну – Akkusativ, denn wohin?"),
    ("ryukzak", "рюкза́к", "der Rucksack", "m", "Рюкза́к лежи́т на скаме́йке.", "Der Rucksack liegt auf der Bank.", "на скаме́йке – Präpositiv, denn wo? Endung -е."),
    ("termos", "те́рмос", "die Thermoskanne", "m", "В те́рмосе горя́чий чай.", "In der Thermoskanne ist heißer Tee.", "в те́рмосе – Präpositiv, denn wo?"),
    ("korzina", "корзи́на с землёй", "der Schanzkorb", "f", "Корзи́ны с землёй защища́ли солда́т.", "Körbe mit Erde schützten die Soldaten.", "с землёй – Instrumental, denn с (mit). солда́т – Akkusativ Mehrzahl, denn wen?"),
    ("koleso", "колесо́", "das Rad", "n", "У пу́шки два колеса́.", "Die Kanone hat zwei Räder.", "Nach два steht der Genitiv Einzahl: колеса́."),
    ("lafet", "лафе́т", "die Lafette (das Kanonengestell)", "m", "Ствол лежи́т на лафе́те.", "Das Rohr liegt auf dem Gestell.", "на лафе́те – Präpositiv, denn wo?"),
    ("doska", "мемориа́льная доска́", "die Gedenktafel", "f", "На доске́ золоты́е бу́квы.", "Auf der Tafel sind goldene Buchstaben.", "на доске́ – Präpositiv, denn wo? Endung -а́ → -е́."),
    ("nadpis", "на́дпись", "die Inschrift", "f", "Прочита́й на́дпись.", "Lies die Inschrift.", "на́дпись ist weiblich und bleibt im Akkusativ gleich."),
    ("kupol", "купо́льчик", "die kleine Kuppel", "m", "На па́мятнике золото́й купо́льчик.", "Auf dem Denkmal ist eine kleine goldene Kuppel.", "купо́льчик ist die Verkleinerung von ку́пол."),
    ("krest", "крест", "das Kreuz", "m", "На ку́поле крест.", "Auf der Kuppel ist ein Kreuz.", "на ку́поле – Präpositiv, denn wo?"),
    ("tsep", "цепь", "die Kette", "f", "Вокру́г моги́лы виси́т цепь.", "Um das Grab hängt eine Kette.", "вокру́г моги́лы – Genitiv, denn вокру́г (um … herum) verlangt ihn."),
    ("lenta", "ле́нта", "die Schleife, das Band", "f", "На венке́ кра́сная ле́нта.", "Am Kranz ist ein rotes Band.", "на венке́ – Präpositiv, denn wo? вено́к → венке́."),
    ("postament", "постаме́нт", "der Sockel", "m", "Танк стои́т на постаме́нте.", "Der Panzer steht auf einem Sockel.", "на постаме́нте – Präpositiv, denn wo?"),
    ("gid", "экскурсово́д", "die Führerin", "m", "Наш экскурсово́д расска́зывает споко́йно.", "Unsere Führerin erzählt ruhig.", "экскурсово́д ist grammatisch männlich, auch für eine Frau."),
    ("masha", "Ма́ша", "Mascha", "f", "Ма́ша несёт рома́шки.", "Mascha trägt Margeriten.", "несёт – sie trägt (zu Fuß, in eine Richtung)."),
    ("papa", "па́па", "Papa", "m", "Па́па чита́ет ка́рту.", "Papa liest die Karte.", "па́па ist männlich, obwohl es auf -а endet. ка́рту – Akkusativ."),
]

_F = dict(gid=dict(x=13.6, z=-10.4, ry=0.3), masha=dict(x=12.5, z=-8.8, ry=2.2), papa=dict(x=11.7, z=-9.8, ry=1.3))


def _g(gx, gz, gry, mx, mz, mry, px, pz, pry):
    return dict(gid=dict(x=gx, z=gz, ry=gry), masha=dict(x=mx, z=mz, ry=mry), papa=dict(x=px, z=pz, ry=pry))


MITTE = _g(12.4, -9.7, 0.6, 11.9, -8.9, 1.4, 11.3, -10.3, 1.0)
AN_MAHNMAL = _g(12.6, -12.2, 0.5, 14.4, -11.0, -2.4, 15.6, -11.4, -2.0)
AN_PUSHKA = _g(7.8, -10.8, 0.4, 9.2, -10.0, -2.2, 9.8, -11.2, -1.8)
AN_KARTE = _g(18.05, -6.3, 0.5, 21.0, -6.2, -0.5, 17.2, -5.7, 0.7)

RAUM = dict(
    ansicht=dict(pole=dict(x=28.6, z=-8.4, auf=dict(x=45.0, y=0.2, z=-10.5))),     # weiter Blick übers Feld nach Osten, mit Heuschober
    start=dict(x=15, z=-2.2, dreh=0, neig=0.06), boden="trava", himmel=True, helligkeit=1.8, raster=2.5, grenzen=[1.0, -21.0, 29.0, -0.8],
    orte=[dict(ru="Всё по́ле", de="ganzer Platz"), dict(ru="Гла́вный па́мятник", de="Hauptdenkmal", x=15, z=-11.0, dreh=0, neig=0.16),
          dict(ru="Пу́шки", de="die Kanonen", x=10.5, z=-9.5, dreh=0.75, neig=0.0), dict(ru="Па́мятники полка́м", de="Regimentsdenkmäler", x=19.5, z=-7.5, dreh=-0.9, neig=0.05),
          dict(ru="Монасты́рь", de="Blick zum Kloster", x=9.0, z=-20.5, dreh=0.6, neig=0.05), dict(ru="Па́мять о 1941 го́де", de="der Panzer", x=22.0, z=-18.0, dreh=-0.75, neig=0.0),
          dict(ru="Ка́рта и скаме́йка", de="Karte und Bank", x=14.2, z=-0.9, auf=dict(x=14.2, y=1.0, z=-7.1))],
    spiegel=[15, 3, -12],
    figuren=dict(
        gid=dict(name="А́нна Па́вловна", stimme="weiblich", frau=True, haar="#8a6a4a", oben="#3f6b4c", hose="#3a3f4a", **_F["gid"]),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, **_F["masha"]),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", **_F["papa"])),
)

Q_FELD = ["Бородинское поле (Википедия)", "https://ru.wikipedia.org/wiki/Бородинское_поле"]
Q_SCHLACHT = ["Бородинское сражение (Википедия)", "https://ru.wikipedia.org/wiki/Бородинское_сражение"]
Q_KRIEG = ["Отечественная война 1812 года (Википедия)", "https://ru.wikipedia.org/wiki/Отечественная_война_1812_года"]
Q_KLOSTER = ["Спасо-Бородинский монастырь (Википедия)", "https://ru.wikipedia.org/wiki/Спасо-Бородинский_монастырь"]
Q_FILI = ["Совет в Филях (Российская газета)", "https://rg.ru/post/sovet-v-filiah-pochemu-kutuzov-ostavil-moskvu.html"]


def _s(ru, de, wer=None, blick=None, ort=None, figuren=None):
    d = dict(ru=ru, de=de)
    for k, v in (("wer", wer), ("blick", blick), ("ort", ort), ("figuren", figuren)):
        if v is not None:
            d[k] = v
    return d


GESCHICHTEN = [
    dict(id="vojna", ru="Почему́ пришёл Наполео́н", de="Warum Napoleon kam", zeichen="🗺️", thema="1812: die Vorgeschichte", quellen=[Q_KRIEG],
         szenen=[
             _s("Мы с тобо́й в Бородине́.", "Wir sind in Borodino.", blick="gid", figuren=MITTE),
             _s("Почему́ здесь па́мятники?", "Warum stehen hier Denkmäler?", wer="masha", blick="pamyatnik", ort=1),
             _s("В 1812 году́ здесь была́ би́тва.", "Im Jahr 1812 war hier eine Schlacht.", wer="gid", blick="pamyatnik", ort=1),
             _s("Наполео́н был импера́тором Фра́нции.", "Napoleon war Kaiser von Frankreich.", wer="gid", blick="karta", figuren=AN_KARTE),
             _s("Он хоте́л, что́бы Росси́я не торгова́ла с А́нглией.", "Er wollte, dass Russland nicht mit England handelt.", wer="gid", blick="karta"),
             _s("А Росси́я продолжа́ла торгова́ть.", "Aber Russland handelte weiter.", wer="papa", blick="karta"),
             _s("В ию́не его́ а́рмия перешла́ ре́ку Не́ман.", "Im Juni überschritt seine Armee den Fluss Memel.", wer="gid", blick="karta"),
             _s("Э́то была́ о́чень больша́я а́рмия.", "Das war eine sehr große Armee.", wer="papa"),
             _s("Ру́сские а́рмии отступа́ли на восто́к.", "Die russischen Armeen zogen sich nach Osten zurück.", wer="gid", blick="karta"),
             _s("Лю́ди хоте́ли большо́го сраже́ния.", "Die Menschen wollten eine große Schlacht.", wer="gid"),
             _s("В а́вгусте кома́ндовать стал Куту́зов.", "Im August übernahm Kutusow den Oberbefehl.", wer="gid", blick="karta"),
             _s("И он реши́л дать бой здесь.", "Und er beschloss, hier zu kämpfen.", wer="gid", blick="pole", ort=0, figuren=MITTE),
         ],
         fragen=[
             ("Когда́ была́ би́тва?", "Wann war die Schlacht?", ("В 1812 году́.", "Im Jahr 1812."), [("В 1941 году́.", "Im Jahr 1941.", "Das ist eine spätere Zeit. Denk an die erste Antwort der Führerin."), ("В 1721 году́.", "Im Jahr 1721.", "So weit zurück geht die Geschichte nicht.")]),
             ("Отку́да пришла́ а́рмия Наполео́на?", "Woher kam Napoleons Armee?", ("Из Фра́нции.", "Aus Frankreich."), [("Из А́нглии.", "Aus England.", "Mit England sollte Russland nicht handeln."), ("Из Кита́я.", "Aus China.", "Der Kaiser war Kaiser eines westlichen Landes.")]),
             ("Что сде́лала а́рмия в ию́не?", "Was tat die Armee im Juni?", ("Перешла́ ре́ку Не́ман.", "Sie überschritt die Memel."), [("Постро́ила мост в Москве́.", "Sie baute eine Brücke in Moskau.", "Moskau lag im Juni noch weit entfernt."), ("Ушла́ домо́й.", "Sie ging nach Hause.", "Das Gegenteil: Sie kam nach Russland.")]),
             ("Кто стал кома́ндовать в а́вгусте?", "Wer übernahm im August den Oberbefehl?", ("Куту́зов.", "Kutusow."), [("Наполео́н.", "Napoleon.", "Napoleon führte die andere Seite."), ("Толсто́й.", "Tolstoi.", "Tolstoi hat später darüber geschrieben.")]),
         ], ordnen=[3, 7, 9, 11]),
    dict(id="den", ru="Оди́н день в Бородине́", de="Der Tag von Borodino", zeichen="🕯️", thema="26. August (7. September) 1812, ruhig erzählt", quellen=[Q_SCHLACHT],
         szenen=[
             _s("Э́то бы́ло 26 а́вгуста по ста́рому сти́лю.", "Es war am 26. August nach dem alten Kalender.", wer="gid", blick="gid", figuren=MITTE),
             _s("По но́вому сти́лю э́то 7 сентября́.", "Nach dem neuen Kalender ist das der 7. September.", wer="gid"),
             _s("Бой начался́ ра́но у́тром.", "Der Kampf begann früh am Morgen.", wer="gid", blick="pole", ort=0),
             _s("Сле́ва бы́ли фле́ши Багратио́на.", "Links waren die Schanzen Bagrations.", wer="gid", blick="flesh"),
             _s("Там сража́лись мно́го часо́в.", "Dort kämpfte man viele Stunden.", wer="gid", blick="flesh"),
             _s("Генера́ла Багратио́на ра́нили в но́гу.", "General Bagration wurde am Bein verwundet.", wer="gid", blick="mogila", ort=1),
             _s("В це́нтре стоя́ла батаре́я Рае́вского.", "In der Mitte stand die Rajewski-Batterie.", wer="gid", blick="kholm", ort=1, figuren=AN_MAHNMAL),
             _s("Её взя́ли то́лько по́сле обе́да.", "Sie wurde erst am Nachmittag genommen.", wer="gid", blick="pushka", ort=2, figuren=AN_PUSHKA),
             _s("Ве́чером стреля́ть переста́ли.", "Am Abend hörte das Schießen auf.", wer="gid", blick="pole", ort=0, figuren=MITTE),
             _s("Ско́лько люде́й поги́бло?", "Wie viele Menschen sind gefallen?", wer="masha"),
             _s("Ру́сские потеря́ли о́коло со́рока пяти́ ты́сяч.", "Die Russen verloren etwa fünfundvierzigtausend.", wer="gid"),
             _s("Францу́зы – ме́ньше, но то́же о́чень мно́го.", "Die Franzosen weniger, aber auch sehr viele.", wer="gid"),
             _s("Дава́йте помолчи́м мину́ту.", "Lasst uns eine Minute schweigen.", wer="papa", blick="venok", ort=1),
         ],
         fragen=[
             ("Где бы́ли фле́ши Багратио́на?", "Wo waren die Schanzen Bagrations?", ("Сле́ва.", "Links."), [("Спра́ва.", "Rechts.", "Die Führerin sagt die andere Seite."), ("В лесу́.", "Im Wald.", "Vom Wald ist nicht die Rede.")]),
             ("Что случи́лось с Багратио́ном?", "Was geschah mit Bagration?", ("Его́ ра́нили.", "Er wurde verwundet."), [("Он уе́хал домо́й.", "Er fuhr nach Hause.", "Er blieb beim Kampf."), ("Он стал импера́тором.", "Er wurde Kaiser.", "Kaiser war Napoleon.")]),
             ("Когда́ взя́ли батаре́ю?", "Wann wurde die Batterie genommen?", ("По́сле обе́да.", "Am Nachmittag."), [("Ра́но у́тром.", "Früh am Morgen.", "Früh am Morgen begann der Kampf erst."), ("Но́чью.", "In der Nacht.", "Am Abend hörte man schon auf.")]),
             ("Кто потеря́л ме́ньше солда́т?", "Wer verlor weniger Soldaten?", ("Францу́зы.", "Die Franzosen."), [("Ру́сские.", "Die Russen.", "Die Russen verloren etwa fünfundvierzigtausend, die andere Seite weniger."), ("Никто́.", "Niemand.", "Beide Seiten verloren sehr viele.")]),
         ], ordnen=[2, 3, 7, 8]),
    dict(id="fili", ru="Сове́т в Филя́х и пожа́р", de="Der Rat in Fili und der Brand", zeichen="🔥", thema="Wer hat gewonnen? Moskau wird aufgegeben", quellen=[Q_SCHLACHT, Q_FILI],
         szenen=[
             _s("Кто победи́л?", "Wer hat gewonnen?", wer="masha", blick="gid", figuren=MITTE),
             _s("Э́то тру́дный вопро́с.", "Das ist eine schwere Frage.", wer="gid"),
             _s("Ка́ждая сторона́ говори́ла: мы победи́ли.", "Jede Seite sagte: Wir haben gesiegt.", wer="gid"),
             _s("А пото́м Куту́зов отошёл к Москве́.", "Dann zog sich Kutusow nach Moskau zurück.", wer="gid", blick="karta", figuren=AN_KARTE),
             _s("1 сентября́ был вое́нный сове́т в Филя́х.", "Am 1. September war ein Kriegsrat in Fili.", wer="gid", blick="karta"),
             _s("Куту́зов реши́л оста́вить Москву́.", "Kutusow beschloss, Moskau aufzugeben.", wer="gid"),
             _s("Без а́рмии нет Росси́и, поду́мал он.", "Ohne Armee gibt es kein Russland, dachte er.", wer="papa"),
             _s("2 сентября́ Наполео́н вошёл в Москву́.", "Am 2. September zog Napoleon in Moskau ein.", wer="gid", blick="karta"),
             _s("Го́род почти́ опусте́л и на́чал горе́ть.", "Die Stadt war fast leer und begann zu brennen.", wer="gid"),
             _s("Наполео́н не получи́л ми́ра.", "Napoleon bekam keinen Frieden.", wer="gid"),
             _s("В октябре́ францу́зы ушли́ из Москвы́.", "Im Oktober verließen die Franzosen Moskau.", wer="gid"),
             _s("Обра́тный путь был о́чень тяжёлым.", "Der Rückweg war sehr schwer.", wer="papa", blick="pole"),
         ],
         fragen=[
             ("Что реши́л Куту́зов в Филя́х?", "Was beschloss Kutusow in Fili?", ("Оста́вить Москву́.", "Moskau aufzugeben."), [("Взять Пари́ж.", "Paris zu nehmen.", "Fili liegt bei Moskau, um Paris ging es nicht."), ("Постро́ить монасты́рь.", "Ein Kloster zu bauen.", "Das Kloster gehört zu einer anderen Geschichte.")]),
             ("Что случи́лось с Москво́й?", "Was geschah mit Moskau?", ("Она́ горе́ла.", "Sie brannte."), [("Она́ стоя́ла по́лная люде́й.", "Sie stand voller Menschen da.", "Die Stadt war fast leer."), ("Она́ замёрзла.", "Sie ist erfroren.", "Von Kälte ist hier nicht die Rede.")]),
             ("Получи́л ли Наполео́н мир?", "Bekam Napoleon Frieden?", ("Нет.", "Nein."), [("Да, сра́зу.", "Ja, sofort.", "Der Satz mit ми́р sagt das Gegenteil."), ("Да, в ию́не.", "Ja, im Juni.", "Im Juni kam er erst nach Russland.")]),
             ("Когда́ францу́зы ушли́?", "Wann gingen die Franzosen?", ("В октябре́.", "Im Oktober."), [("В ма́е.", "Im Mai.", "Der Einzug war erst im September."), ("В а́вгусте.", "Im August.", "Im August war die Schlacht noch nicht geschlagen.")]),
         ], ordnen=[3, 5, 7, 10]),
    dict(id="tuchkova", ru="Маргари́та Тучко́ва", de="Margarita Tutschkowa", zeichen="⛪", thema="Eine Witwe gründet das Kloster", quellen=[Q_KLOSTER],
         szenen=[
             _s("Что э́то там вдали́?", "Was ist das dort in der Ferne?", wer="masha", blick="monastyr", ort=4, figuren=AN_PUSHKA),
             _s("Э́то Спа́со-Бороди́нский монасты́рь.", "Das ist das Spaso-Borodinski-Kloster.", wer="gid", blick="monastyr", ort=4),
             _s("Его́ основа́ла же́нщина.", "Eine Frau hat es gegründet.", wer="gid", blick="monastyr", ort=4),
             _s("Её зва́ли Маргари́та Тучко́ва.", "Sie hieß Margarita Tutschkowa.", wer="gid"),
             _s("Её муж был генера́лом.", "Ihr Mann war General.", wer="gid"),
             _s("Он поги́б здесь, в 1812 году́.", "Er ist hier gefallen, im Jahr 1812.", wer="gid", blick="pole", ort=0, figuren=MITTE),
             _s("Она́ до́лго иска́ла его́ на по́ле.", "Sie suchte ihn lange auf dem Feld.", wer="gid", blick="pole"),
             _s("Пото́м постро́ила здесь це́рковь.", "Dann baute sie hier eine Kirche.", wer="gid", blick="monastyr", ort=4),
             _s("Ря́дом вы́рос монасты́рь.", "Daneben wuchs ein Kloster heran.", wer="gid", blick="monastyr", ort=4),
             _s("Она́ ста́ла мона́хиней Мари́ей.", "Sie wurde Nonne und nahm den Namen Maria an.", wer="gid"),
             _s("Кака́я гру́стная и си́льная исто́рия.", "Was für eine traurige und starke Geschichte.", wer="papa"),
             _s("Дава́йте принесём ей цветы́.", "Bringen wir ihr Blumen.", wer="masha", blick="romashka"),
         ],
         fragen=[
             ("Кто основа́л монасты́рь?", "Wer hat das Kloster gegründet?", ("Маргари́та Тучко́ва.", "Margarita Tutschkowa."), [("Куту́зов.", "Kutusow.", "Kutusow war Heerführer, nicht der Gründer."), ("Наполео́н.", "Napoleon.", "Er kam von der anderen Seite.")]),
             ("Кем был её муж?", "Was war ihr Mann?", ("Генера́лом.", "General."), [("Учи́телем.", "Lehrer.", "Er war bei der Armee."), ("Мона́хом.", "Mönch.", "Ins Kloster ging später seine Frau.")]),
             ("Что она́ постро́ила снача́ла?", "Was baute sie zuerst?", ("Це́рковь.", "Eine Kirche."), [("Музе́й.", "Ein Museum.", "Das Museum entstand viel später."), ("Мост.", "Eine Brücke.", "Sie dachte an das Gedenken.")]),
             ("Кем она́ ста́ла?", "Was wurde sie?", ("Мона́хиней.", "Nonne."), [("Генера́лом.", "General.", "Das war ihr Mann."), ("Худо́жницей.", "Malerin.", "Sie ging ins Kloster.")]),
         ], ordnen=[5, 7, 8, 9]),
    dict(id="sorokpervyj", ru="Бородино́ в 1941 году́", de="Borodino 1941 und das Fest im September", zeichen="🎗️", thema="Dasselbe Feld, ein zweiter Krieg; heute Gedenktag", quellen=[Q_FELD],
         szenen=[
             _s("Почему́ здесь стои́т танк?", "Warum steht hier ein Panzer?", wer="masha", blick="tank", ort=5, figuren=AN_PUSHKA),
             _s("В 1941 году́ здесь сно́ва была́ война́.", "Im Jahr 1941 war hier wieder Krieg.", wer="gid", blick="tank", ort=5),
             _s("Начала́сь она́ не здесь, а на за́паде.", "Er begann nicht hier, sondern im Westen.", wer="gid", blick="karta"),
             _s("В октябре́ фро́нт пришёл в Бородино́.", "Im Oktober kam die Front nach Borodino.", wer="gid", blick="pole", ort=0),
             _s("Тогда́ здесь держа́лась 32-я диви́зия.", "Damals hielt sich hier die 32. Division.", wer="gid", blick="tank", ort=5),
             _s("Е́ю кома́ндовал полко́вник Полосу́хин.", "Ihr Kommandeur war Oberst Polosuchin.", wer="gid"),
             _s("Они́ защища́ли доро́гу на Москву́.", "Sie verteidigten den Weg nach Moskau.", wer="gid", blick="tank", ort=5),
             _s("Э́то о́чень серьёзное ме́сто.", "Das ist ein sehr ernster Ort.", wer="papa", blick="postament", ort=5),
             _s("Ка́ждый сентя́брь здесь быва́ет День Бородина́.", "Jeden September gibt es hier den Tag von Borodino.", wer="gid", blick="pole", ort=0, figuren=MITTE),
             _s("Лю́ди в стари́нных мунди́рах иду́т по по́лю.", "Menschen in alten Uniformen gehen über das Feld.", wer="gid", blick="pole"),
             _s("Мо́жно прие́хать и посмотре́ть.", "Man kann herkommen und zusehen.", wer="gid"),
             _s("Я бу́ду по́мнить э́то по́ле.", "Ich werde dieses Feld in Erinnerung behalten.", wer="masha", blick="venok", ort=1),
         ],
         fragen=[
             ("Когда́ здесь была́ втора́я би́тва?", "Wann war hier die zweite Schlacht?", ("В 1941 году́.", "Im Jahr 1941."), [("В 1812 году́.", "Im Jahr 1812.", "Das war die erste Schlacht."), ("В 2000 году́.", "Im Jahr 2000.", "Das ist viel zu spät.")]),
             ("Что стои́т здесь в па́мять о войне́?", "Was steht hier zur Erinnerung an diesen Krieg?", ("Танк.", "Ein Panzer."), [("Самолёт.", "Ein Flugzeug.", "Auf dem Sockel steht etwas mit Ketten."), ("Кора́бль.", "Ein Schiff.", "Hier ist nur Land.")]),
             ("Что быва́ет в сентябре́?", "Was findet im September statt?", ("День Бородина́.", "Der Tag von Borodino."), [("Рождество́.", "Weihnachten.", "Weihnachten ist im Winter."), ("Ма́сленица.", "Die Butterwoche.", "Die Butterwoche ist am Ende des Winters.")]),
             ("Кто говори́т, что бу́дет по́мнить по́ле?", "Wer sagt, dass er das Feld behalten wird?", ("Ма́ша.", "Mascha."), [("Па́па.", "Papa.", "Papa spricht vom ernsten Ort."), ("Наполео́н.", "Napoleon.", "Er kommt in diesem Gespräch nicht vor.")]),
         ], ordnen=[1, 3, 6, 8]),
]


# Kameras: die Sprechenden im Bild, keine Laterne davor, Karte ganz, weiter Blick statt leerem Gras
O_MITTE = dict(x=13.7, z=-6.4, auf=dict(x=12.3, y=1.3, z=-10.0))
O_KARTE = dict(x=19.5, z=-3.9, auf=dict(x=19.5, y=1.45, z=-7.2))
O_WEIT = dict(x=8.5, z=-18.5, auf=dict(x=1.0, y=1.4, z=-33.0))
O_BLUMEN = dict(x=13.5, z=-1.5, auf=dict(x=12.0, y=0.65, z=-3.6))


def _stelle(anfang, **neu):
    (szene,) = [z for g in GESCHICHTEN for z in g["szenen"] if z["ru"].startswith(anfang)]
    for k, v in neu.items():
        if v is None:
            szene.pop(k, None)
        else:
            szene[k] = v


for _g_ in GESCHICHTEN:
    for _z in _g_["szenen"]:
        if _z.get("blick") == "karta":
            _z["ort"] = O_KARTE
for _anfang in ("Мы с тобо́й", "Э́то бы́ло 26", "Кто победи́л"):
    _stelle(_anfang, ort=O_MITTE, blick=None)
_stelle("Обра́тный путь", ort=O_WEIT, blick=None, figuren=_g(9.9, -19.6, 0.5, 9.9, -20.8, 0.3, 7.8, -20.9, 0.3))     # Andrej spricht vorn
_stelle("Она́ до́лго", ort=O_WEIT, blick=None, figuren=_g(7.8, -20.9, 0.3, 9.9, -19.6, 0.5, 9.9, -20.8, 0.3))       # Anna Pawlowna spricht vorn
_stelle("Пото́м постро́ила", figuren=AN_PUSHKA)
_stelle("Дава́йте принесём ей", ort=O_BLUMEN, blick=None, figuren=_g(10.2, -4.6, 1.2, 11.7, -3.7, 0.8, 10.0, -3.4, 1.3))


def _a(ru, de, ziel, hinweis, danach, **falsch):
    return dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach, falsch=falsch)


AUFTRAG = dict(stufe="Spurensuche mit der Führerin", titel="Следы́ исто́рии", text="Anna Pawlowna bittet dich, Dinge zu finden. Hör zu und tippe an, was sie meint.", runde=8, aufgaben=[
    _a("Найди́ гла́вный па́мятник.", "Finde das Hauptdenkmal.", "pamyatnik", "Die hohe schwarze Säule mit dem Kreuz auf dem Hügel.", ("Да, э́то он.", "Ja, das ist es."), obelisk="Das ist ein Denkmal für ein Regiment. Gesucht ist das größte auf dem Hügel."),
    _a("Где похоро́нен Багратио́н?", "Wo ist Bagration begraben?", "mogila", "Die dunkle Platte vor dem großen Denkmal.", ("Да, здесь его́ моги́ла.", "Ja, hier ist sein Grab."), venok="Der Kranz liegt nur am Grab."),
    _a("Покажи́ вено́к.", "Zeig den Kranz.", "venok", "Er steht am Grab, grün mit roten und weißen Blüten.", ("Вено́к лежи́т в па́мять о солда́тах.", "Der Kranz liegt zum Gedenken an die Soldaten.")),
    _a("Найди́ пу́шку.", "Finde eine Kanone.", "pushka", "Am Hügel, auf grünem Gestell mit Rädern.", ("Ста́рая пу́шка молчи́т.", "Die alte Kanone schweigt."), yadro="Das sind die Kugeln.", koleso="Das ist nur das Rad."),
    _a("Где лежа́т я́дра?", "Wo liegen die Kanonenkugeln?", "yadro", "Kleine schwarze Haufen neben den Kanonen.", ("Да, ста́рые я́дра.", "Ja, alte Kugeln."), pushka="Das ist die Kanone selbst."),
    _a("Покажи́ орла́.", "Zeig einen Adler.", "oryol", "Oben auf einem Regimentsdenkmal.", ("Орёл смо́трит на по́ле.", "Der Adler blickt aufs Feld."), vorona="Das ist eine Krähe, kein Adler."),
    _a("Где фле́ши?", "Wo sind die Schanzen?", "flesh", "Die pfeilförmigen Erdwälle links.", ("Да, э́то фле́ши.", "Ja, das sind die Flèchen."), kholm="Das ist der große Hügel in der Mitte."),
    _a("Найди́ монасты́рь.", "Finde das Kloster.", "monastyr", "Weiße Mauern und goldene Kuppel in der Ferne links.", ("Вдали́ стои́т Спа́со-Бороди́нский монасты́рь.", "In der Ferne steht das Kloster."), derevnya="Das sind Holzhäuser im Dorf."),
    _a("Где танк?", "Wo ist der Panzer?", "tank", "Rechts hinten auf einem Sockel.", ("Он напомина́ет о 1941 го́де.", "Er erinnert an das Jahr 1941."), postament="Das ist nur der Sockel."),
    _a("Покажи́ берёзу.", "Zeig eine Birke.", "bereza", "Der weiße Stamm mit schwarzen Streifen.", ("Берёзы тут везде́.", "Birken gibt es hier überall."), list="Das sind die Blätter; tippe auf den Stamm."),
    _a("Где указа́тель на ста́нцию?", "Wo ist der Wegweiser zum Bahnhof?", "ukazatel", "Links vom Weg, mit zwei Schildern.", ("Ста́нция там.", "Der Bahnhof ist dort."), karta="Das ist die Karte."),
    _a("Посмотри́ на ка́рту.", "Schau auf die Karte.", "karta", "Die große Tafel rechts.", ("Здесь всё по́ле.", "Hier ist das ganze Feld.")),
])

REGEL_WO = ("<p><b>Wo?</b> Nach <b>в</b> und <b>на</b> steht der <b>Präpositiv</b> (на холм<b>е́</b>, в по́л<b>е</b>).</p><table><tr><td>за (hinter), под (unter)</td><td>Instrumental: за реко́<b>й</b></td></tr>"
            "<tr><td>у, во́зле, вокру́г</td><td>Genitiv: у моги́л<b>ы</b></td></tr><tr><td>к (zu)</td><td>Dativ: к холм<b>у́</b></td></tr></table>")
REGEL_VERG = ("<p><b>Vergangenheit:</b> Das Wort richtet sich nach dem Geschlecht: <b>был</b> (m), <b>была́</b> (f), <b>бы́ло</b> (n), <b>бы́ли</b> (Mehrzahl).</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="gde", titel="Wo ist was?", zeichen="🧭", art="luecke", regel=REGEL_WO, runde=8, aufgaben=[
        _l("Па́мятник стои́т на ….", "Das Denkmal steht auf dem Hügel.", "холме́", "на холме́ – Präpositiv, denn wo? Endung -е́.", ("холм", "der Hügel", "Das ist die Grundform. Nach на (wo?) steht der Präpositiv."), ("холму́", "dem Hügel (Dativ)", "Der Dativ steht nach к.")),
        _l("Мы идём к ….", "Wir gehen zum Hügel.", "холму́", "к + Dativ: холм → холму́.", ("холме́", "auf dem Hügel", "Das ist Präpositiv (wo?). Nach к steht der Dativ."), ("холм", "den Hügel", "Nach к steht nicht der Akkusativ.")),
        _l("За … дере́вня.", "Hinter dem Fluss ist ein Dorf.", "реко́й", "за (wo?) – Instrumental: река́ → реко́й.", ("реке́", "im Fluss", "Präpositiv passt nicht zu за bei „wo?“."), ("ре́ку", "den Fluss", "Akkusativ nach за heißt „wohin?“.")),
        _l("У … лежи́т вено́к.", "Am Grab liegt ein Kranz.", "моги́лы", "у + Genitiv: моги́ла → моги́лы.", ("моги́ле", "im Grab", "Nach у steht der Genitiv."), ("моги́лу", "das Grab", "Akkusativ passt nicht nach у.")),
        _l("Под … тень.", "Unter der Birke ist Schatten.", "берёзой", "под (wo?) – Instrumental: берёза → берёзой.", ("берёзу", "die Birke", "Akkusativ nach под heißt „wohin?“."), ("берёзы", "der Birke", "Genitiv passt nicht nach под.")),
        _l("Танк стои́т на ….", "Der Panzer steht auf einem Sockel.", "постаме́нте", "на + Präpositiv: постаме́нт → постаме́нте.", ("постаме́нт", "den Sockel", "Das ist die Grundform bzw. „wohin?“."), ("постаме́нту", "dem Sockel", "Dativ passt nach на hier nicht.")),
        _l("Вокру́г … виси́т цепь.", "Um das Grab hängt eine Kette.", "моги́лы", "вокру́г + Genitiv.", ("моги́ле", "im Grab", "Nach вокру́г steht der Genitiv."), ("моги́ла", "das Grab", "Das ist die Grundform.")),
        _l("Орёл сиди́т на ….", "Der Adler sitzt auf dem Obelisken.", "обели́ске", "на + Präpositiv: обели́ск → обели́ске.", ("обели́ск", "den Obelisken", "Das ist die Grundform."), ("обели́ску", "dem Obelisken", "Das ist der Dativ.")),
        _l("Воро́на сиди́т на ….", "Die Krähe sitzt auf der Laterne.", "фонаре́", "на + Präpositiv: фона́рь → фонаре́.", ("фона́рь", "die Laterne", "Grundform; nach на (wo?) steht der Präpositiv."), ("фонарю́", "der Laterne (Dativ)", "Der Dativ passt nicht.")),
    ]),
    dict(id="bylo", titel="Es war einmal", zeichen="🕰️", art="luecke", regel=REGEL_VERG, runde=8, aufgaben=[
        _l("В 1812 году́ здесь … би́тва.", "Im Jahr 1812 war hier eine Schlacht.", "была́", "би́тва ist weiblich: была́.", ("был", "war (männlich)", "Das passt zu бой."), ("бы́ло", "war (sächlich)", "би́тва ist weiblich.")),
        _l("Наполео́н … импера́тором.", "Napoleon war Kaiser.", "был", "Napoleon ist männlich: был.", ("была́", "war (weiblich)", "Er ist ein Mann."), ("бы́ли", "waren", "Es ist nur eine Person.")),
        _l("А́рмии … о́чень больши́е.", "Die Armeen waren sehr groß.", "бы́ли", "Mehrzahl: бы́ли.", ("была́", "war (weiblich)", "а́рмии ist Mehrzahl."), ("был", "war (männlich)", "а́рмии ist Mehrzahl.")),
        _l("Го́род … почти́ пусто́й.", "Die Stadt war fast leer.", "был", "го́род ist männlich.", ("была́", "war (weiblich)", "Im Deutschen ist „Stadt“ weiblich, го́род aber männlich."), ("бы́ло", "war (sächlich)", "го́род ist männlich.")),
        _l("Моги́ла Багратио́на … ря́дом.", "Bagrations Grab war in der Nähe.", "была́", "моги́ла ist weiblich.", ("был", "war (männlich)", "Das Grab ist im Russischen weiblich."), ("бы́ли", "waren", "Es ist eines.")),
        _l("Всё по́ле … в дыму́.", "Das ganze Feld war voll Rauch.", "бы́ло", "по́ле ist sächlich: бы́ло.", ("был", "war (männlich)", "по́ле ist sächlich."), ("была́", "war (weiblich)", "по́ле ist sächlich.")),
        _l("Куту́зов … вое́нный сове́т.", "Kutusow hielt einen Kriegsrat.", "провёл", "Er (männlich) hielt ihn: провёл.", ("провела́", "sie hielt", "Kutusow ist ein Mann."), ("провели́", "sie hielten", "Es ist eine Person.")),
        _l("Маргари́та … здесь це́рковь.", "Margarita baute hier eine Kirche.", "постро́ила", "Sie ist eine Frau: постро́ила.", ("постро́ил", "er baute", "Margarita ist eine Frau."), ("постро́или", "sie bauten", "Es ist eine Person.")),
    ]),
    dict(id="fraza", titel="Sätze auf dem Feld", zeichen="🧩", art="bauen", runde=7, regel="<p>Lege den Satz aus den Wörtern. Achte auf Fall und Wortfolge.</p>", aufgaben=[
        dict(ru="Па́мятник стои́т на холме́.", de="Das Denkmal steht auf dem Hügel.", dazu=["холм"], auch=["На холме́ стои́т па́мятник."], erkl="на холме́ – Präpositiv, denn wo? Endung -е́."),
        dict(ru="В 1812 году́ здесь была́ би́тва.", de="Im Jahr 1812 war hier eine Schlacht.", dazu=["год"], auch=["Здесь в 1812 году́ была́ би́тва."], erkl="в … году́ – Präpositiv mit Sonderendung -у́."),
        dict(ru="Мы идём к па́мятнику.", de="Wir gehen zum Denkmal.", dazu=["па́мятнике"], auch=["К па́мятнику мы идём."], erkl="к + Dativ: па́мятник → па́мятнику."),
        dict(ru="Вдали́ стои́т ста́рый монасты́рь.", de="In der Ferne steht ein altes Kloster.", dazu=["ста́рая"], auch=["Ста́рый монасты́рь стои́т вдали́."], erkl="монасты́рь ist männlich, deshalb ста́рый."),
        dict(ru="Дава́йте помолчи́м мину́ту.", de="Lasst uns eine Minute schweigen.", dazu=["мину́та"], auch=[], erkl="мину́ту – Akkusativ, denn wie lange? дава́йте помолчи́м – Aufforderung an alle."),
        dict(ru="Ста́рая пу́шка молчи́т.", de="Die alte Kanone schweigt.", dazu=["ста́рый"], auch=["Пу́шка ста́рая молчи́т."], erkl="пу́шка ist weiblich, deshalb ста́рая."),
        dict(ru="Танк напомина́ет о войне́.", de="Der Panzer erinnert an den Krieg.", dazu=["война́"], auch=["О войне́ напомина́ет танк."], erkl="о + Präpositiv: война́ → войне́."),
    ]),
]
