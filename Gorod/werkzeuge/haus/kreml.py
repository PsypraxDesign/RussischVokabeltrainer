"""Kreml, Kathedralenplatz: Wörter, Drumherum, Raum, fünf Geschichtslektionen, Aufträge, Übungen. Grammatik: Jahreszahlen, „wurde gebaut“ (по́строен), wessen? (Genitiv).
Raum: werkzeuge/haus_blender/kreml.py · Fakten: werkzeuge/haus_blender/kreml_quellen.md · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py kreml"""
from math import pi

ZIMMER = dict(titel=("Моско́вский Кремль", "Der Moskauer Kreml"), praep="в", hin=("Я иду́ в Кремль.", "Ich gehe in den Kreml."),
              laden="Die Glocken werden poliert …", farbe="#a63d32", nebenan=["dvorets", "pressa", "khram"],
              hinweis="Du stehst auf dem Kathedralenplatz, dem ältesten Platz Moskaus. Tippe alles an: Jedes Ding hat einen Namen. Der Platz ist verdichtet: In Wirklichkeit stehen Kanone und Glocke hinter dem Glockenturm.")

W = [
    ("bashnya", "ба́шня", "der Turm", "f", "На ба́шне кра́сная звезда́.", "Auf dem Turm ist ein roter Stern.", "на ба́шне – Präpositiv, denn wo? Endung -я → -е. Es ist der Erlöserturm: Спа́сская ба́шня."),
    ("stena", "стена́", "die Mauer", "f", "Стена́ Кремля́ из кирпича́.", "Die Mauer des Kremls ist aus Ziegeln.", "Кремля́ – Genitiv, denn wessen Mauer? Das е fällt aus: Кремль → Кремля́. из кирпича́ – Genitiv, denn из (aus) verlangt ihn."),
    ("uspenskiy", "Успе́нский собо́р", "die Mariä-Entschlafens-Kathedrale", "m", "В Успе́нском собо́ре короно́ва́ли царе́й.".replace("короно́ва́ли", "коронова́ли"), "In der Mariä-Entschlafens-Kathedrale krönte man die Zaren.", "в Успе́нском собо́ре – Präpositiv, denn wo? царе́й – Akkusativ Mehrzahl, denn wen? Lebewesen: wie im Genitiv."),
    ("arkhangelskiy", "Арха́нгельский собо́р", "die Erzengel-Kathedrale", "m", "В Арха́нгельском собо́ре моги́лы царе́й.", "In der Erzengel-Kathedrale sind die Gräber der Zaren.", "в Арха́нгельском собо́ре – Präpositiv, denn wo? царе́й – Genitiv Mehrzahl, denn wessen Gräber?"),
    ("blagoveshchenskiy", "Благове́щенский собо́р", "die Mariä-Verkündigungs-Kathedrale", "m", "У Благове́щенского собо́ра де́вять куполо́в.", "Die Mariä-Verkündigungs-Kathedrale hat neun Kuppeln.", "у собо́ра – Genitiv, denn у (bei) verlangt ihn: „bei der Kathedrale sind …“ = sie hat. Nach де́вять steht der Genitiv Mehrzahl: куполо́в."),
    ("palata", "Гранови́тая пала́та", "der Facettenpalast", "f", "В Гранови́той пала́те сидя́т го́сти царя́.", "Im Facettenpalast sitzen die Gäste des Zaren.", "в пала́те – Präpositiv, denn wo? царя́ – Genitiv, denn wessen Gäste? Der Name kommt von den geschliffenen Steinen der Fassade: гра́нь ist die Facette."),
    ("kolokolnya", "колоко́льня", "der Glockenturm", "f", "Колоко́льня «Ива́н Вели́кий» о́чень высо́кая.", "Der Glockenturm „Iwan der Große“ ist sehr hoch.", "высо́кая – weibliches Adjektiv, denn колоко́льня ist weiblich. In Wirklichkeit ist der Turm 81 Meter hoch."),
    ("kupol", "ку́пол", "die Kuppel", "m", "Ку́пол бле́сти́т на со́лнце.".replace("бле́сти́т", "блести́т"), "Die Kuppel glänzt in der Sonne.", "на со́лнце – Präpositiv, denn wo? Mehrzahl mit Betonung auf der Endung: купола́."),
    ("krest", "крест", "das Kreuz", "m", "Крест стои́т на ку́поле.", "Das Kreuz steht auf der Kuppel.", "на ку́поле – Präpositiv, denn wo? Endung -е. Das orthodoxe Kreuz hat unten einen schrägen Balken."),
    ("pushka", "царь-пу́шка", "die Zarenkanone", "f", "Царь-пу́шка не стреля́ла на войне́.", "Die Zarenkanone hat im Krieg nicht geschossen.", "стреля́ла – Vergangenheit, weiblich auf -ла, denn пу́шка ist weiblich. на войне́ – Präpositiv, denn wo?"),
    ("yadro", "ядро́", "die Kanonenkugel", "n", "Ядро́ лежи́т пе́ред пу́шкой.", "Die Kugel liegt vor der Kanone.", "пе́ред пу́шкой – Instrumental, denn пе́ред (vor) verlangt ihn. Endung -а → -ой. Mehrzahl: я́дра."),
    ("kolokol", "царь-ко́локол", "die Zarenglocke", "m", "Царь-ко́локол никогда́ не звони́л.", "Die Zarenglocke hat nie geläutet.", "никогда́ не – nie: Im Russischen steht zusätzlich не. звони́л – männlich, denn ко́локол ist männlich."),
    ("oskolok", "оско́лок", "das Bruchstück", "m", "Оско́лок ве́сит оди́ннадцать тонн.", "Das Bruchstück wiegt elf Tonnen.", "Nach оди́ннадцать steht der Genitiv Mehrzahl: тонн – die Endung fällt weg. Genau sind es elfeinhalb Tonnen."),
    ("kuranty", "кура́нты", "die Turmuhr", "pl", "Кура́нты бьют в по́лночь.", "Die Turmuhr schlägt um Mitternacht.", "кура́нты gibt es nur in der Mehrzahl, deshalb бьют (sie schlagen). в по́лночь – Akkusativ, denn wann genau?"),
    ("zvezda", "звезда́", "der Stern", "f", "Но́чью звезда́ све́тится.", "Nachts leuchtet der Stern.", "но́чью – nachts: Instrumental der Zeit, ohne Präposition. Mehrzahl mit ё: звёзды."),
    ("ikona", "ико́на", "die Ikone", "f", "Над две́рью больша́я ико́на.", "Über der Tür ist eine große Ikone.", "над две́рью – Instrumental, denn над (über) verlangt ihn. Weiblich auf -ь: дверь → две́рью."),
    ("lestnitsa", "Кра́сное крыльцо́", "die Rote Treppe", "n", "Царь спуска́ется с Кра́сного крыльца́.", "Der Zar kommt die Rote Treppe herunter.", "с крыльца́ – Genitiv, denn с (von … herunter) verlangt ihn. кра́сный hieß früher auch „schön“ – wie beim Roten Platz."),
    ("karaulnyy", "карау́льный", "der Wachsoldat", "m", "Карау́льный стои́т и молчи́т.", "Der Wachsoldat steht da und schweigt.", "карау́льный ist der Form nach ein Adjektiv und wird auch so gebeugt: ви́жу карау́льного."),
]

U = [
    ("mostovaya", "брусча́тка", "das Kopfsteinpflaster", "f", "Голубь сиди́т на брусча́тке.".replace("Голубь", "Го́лубь"), "Die Taube sitzt auf dem Pflaster.", "на брусча́тке – Präpositiv, denn wo? Endung -а → -е."),
    ("nebo", "не́бо", "der Himmel", "n", "Над Москво́й голубо́е не́бо.", "Über Moskau ist blauer Himmel.", "над Москво́й – Instrumental, denn над (über) verlangt ihn. голубо́е – sächlich wie не́бо."),
    ("zvonnitsa", "звонни́ца", "der Glockenstuhl", "f", "На звонни́це вися́т колокола́.", "Im Glockenstuhl hängen Glocken.", "на звонни́це – Präpositiv, denn wo? Mehrzahl auf betontes -а́: ко́локол → колокола́."),
    ("kolokola", "колокола́", "die Glocken", "pl", "В пра́здник звоня́т колокола́.", "Am Feiertag läuten die Glocken.", "в пра́здник – Akkusativ, denn wann? Mehrzahl von ко́локол mit betontem -а́."),
    ("baraban", "бараба́н", "der Kuppelturm (die Trommel)", "m", "Ку́пол стои́т на бараба́не.", "Die Kuppel steht auf der Trommel.", "бараба́н heißt auch das Musikinstrument. на бараба́не – Präpositiv, denn wo?"),
    ("krysha", "кры́ша", "das Dach", "f", "На кры́ше лежи́т снег то́лько зимо́й.", "Auf dem Dach liegt nur im Winter Schnee.", "на кры́ше – Präpositiv, denn wo? зимо́й – im Winter: Instrumental der Zeit."),
    ("okno", "окно́", "das Fenster", "n", "О́кна в собо́ре у́зкие.", "Die Fenster in der Kathedrale sind schmal.", "Mehrzahl: окно́ → о́кна, die Betonung rückt nach vorn. в собо́ре – Präpositiv, denn wo?"),
    ("dver", "дверь", "die Tür", "f", "Дверь собо́ра откры́та.", "Die Tür der Kathedrale ist offen.", "собо́ра – Genitiv, denn wessen Tür? откры́та – Kurzform, weiblich: ist offen."),
    ("rakushka", "раку́шка", "die Muschel", "f", "Раку́шки на собо́ре сде́лал италья́нец.", "Die Muscheln an der Kathedrale hat ein Italiener gemacht.", "раку́шки – Akkusativ, denn was hat er gemacht? Unbelebt: wie im Nominativ. Der Baumeister war Alewis der Neue."),
    ("arka", "а́рка", "der Bogen", "f", "В а́рке виси́т ко́локол.", "Im Bogen hängt eine Glocke.", "в а́рке – Präpositiv, denn wo? Endung -а → -е."),
    ("nadpis", "на́дпись", "die Inschrift", "f", "На́дпись на ба́шне золота́я.", "Die Inschrift am Turm ist golden.", "на́дпись ist weiblich, deshalb золота́я. Sie nennt den Zaren Boris Godunow und das Jahr 1600."),
    ("perila", "пери́ла", "das Geländer", "pl", "Держи́сь за пери́ла!", "Halt dich am Geländer fest!", "пери́ла gibt es nur in der Mehrzahl. держа́ться за – mit Akkusativ: sich festhalten an."),
    ("postament", "постаме́нт", "der Sockel", "m", "Ко́локол стои́т на постаме́нте.", "Die Glocke steht auf einem Sockel.", "на постаме́нте – Präpositiv, denn wo? Endung -е."),
    ("lafet", "лафе́т", "das Kanonengestell (die Lafette)", "m", "Пу́шка лежи́т на лафе́те.", "Die Kanone liegt auf dem Gestell.", "на лафе́те – Präpositiv, denn wo? Endung -е."),
    ("koleso", "колесо́", "das Rad", "n", "Колесо́ из чугуна́.", "Das Rad ist aus Gusseisen.", "из чугуна́ – Genitiv, denn из (aus) verlangt ihn: чугу́н → чугуна́. Mehrzahl: колёса."),
    ("tablichka", "табли́чка", "die Infotafel", "f", "Прочита́й табли́чку!", "Lies die Infotafel!", "табли́чку – Akkusativ, denn was? Endung -а → -у."),
    ("derzhava", "золото́й шар", "die goldene Kugel", "m", "На ко́локоле золото́й шар с кресто́м.", "Auf der Glocke ist eine goldene Kugel mit einem Kreuz.", "с кресто́м – Instrumental, denn с (mit) verlangt ihn: крест → кресто́м."),
    ("zubtsy", "зубцы́", "die Zinnen", "pl", "Зубцы́ похо́жи на ла́сточкин хвост.", "Die Zinnen sehen aus wie ein Schwalbenschwanz.", "похо́жи на – ähnlich wie, mit Akkusativ. Einzahl: зубе́ц, wörtlich „Zähnchen“."),
    ("fonar", "фона́рь", "die Laterne", "m", "Фона́рь гори́т ве́чером.", "Die Laterne brennt am Abend.", "ве́чером – abends: Instrumental der Zeit, ohne Präposition."),
    ("skameyka", "скаме́йка", "die Bank", "f", "Дава́й ся́дем на скаме́йку!", "Setzen wir uns auf die Bank!", "на скаме́йку – Akkusativ, denn wohin? Endung -а → -у."),
    ("urna", "у́рна", "der Abfalleimer", "f", "Брось биле́т в у́рну.", "Wirf die Eintrittskarte in den Abfalleimer.", "в у́рну – Akkusativ, denn wohin? Endung -а → -у."),
    ("karta", "план", "der Plan", "m", "На пла́не весь Кремль.", "Auf dem Plan ist der ganze Kreml.", "на пла́не – Präpositiv, denn wo? Endung -е."),
    ("klumba", "клу́мба", "das Blumenbeet", "f", "На клу́мбе расту́т тюльпа́ны.", "Auf dem Beet wachsen Tulpen.", "на клу́мбе – Präpositiv, denn wo? Endung -а → -е."),
    ("tyulpany", "тюльпа́ны", "die Tulpen", "pl", "Кра́сные тюльпа́ны уже́ цвету́т.", "Die roten Tulpen blühen schon.", "Mehrzahl von тюльпа́н. цвету́т – sie blühen."),
    ("golub", "го́лубь", "die Taube", "m", "Ма́ша ко́рмит голубе́й.", "Mascha füttert die Tauben.", "голубе́й – Akkusativ Mehrzahl, denn wen? Lebewesen: wie im Genitiv. го́лубь ist im Russischen männlich."),
    ("gid", "гид", "die Reiseführerin", "m", "Наш гид зна́ет всё.", "Unsere Reiseführerin weiß alles.", "гид ist grammatisch männlich, auch für eine Frau: наш гид."),
    ("masha", "Ма́ша", "Mascha", "f", "Ма́ша в Кремле́ в пе́рвый раз.", "Mascha ist zum ersten Mal im Kreml.", "в Кремле́ – Präpositiv, denn wo? Das е fällt aus: Кремль → в Кремле́. в пе́рвый раз – zum ersten Mal."),
    ("dedushka", "де́душка", "der Großvater", "m", "Де́душка был учи́телем исто́рии.", "Der Großvater war Geschichtslehrer.", "был учи́телем – Instrumental, denn nach был steht der Beruf in diesem Fall. исто́рии – Genitiv: Lehrer wessen?"),
]

_F = dict(gid=dict(x=24.6, z=-24.0, ry=0.4), masha=dict(x=26.2, z=-22.6, ry=-2.4), dedushka=dict(x=27.1, z=-23.4, ry=-1.9))


def _gruppe(gx, gz, gry, mx, mz, dx, dz, ry):
    """Führerin mit Zuhörern umstellen: Lage der Führerin, Maschas und des Großvaters (beide schauen in Richtung ry)."""
    return dict(gid=dict(x=gx, z=gz, ry=gry), masha=dict(x=mx, z=mz, ry=ry), dedushka=dict(x=dx, z=dz, ry=ry))


AN_PUSHKA = _gruppe(35.4, -31.2, -0.9, 33.4, -30.6, 32.6, -31.8, 1.9)
AN_KOLOKOL = _gruppe(36.0, -21.6, -1.6, 33.8, -20.6, 33.6, -22.0, 1.4)
AN_USPENSKIY = _gruppe(27.6, -34.6, 0.1, 26.4, -32.6, 28.4, -32.4, pi)
AN_ARKH = _gruppe(29.4, -16.2, pi, 28.2, -18.4, 30.4, -18.6, 0.0)
AN_BLAGO = _gruppe(14.6, -17.6, 1.5, 17.0, -17.0, 16.8, -18.4, -1.6)
MITTE = _gruppe(24.6, -24.0, 0.9, 26.8, -22.6, 27.2, -23.9, -2.0)

RAUM = dict(
    start=dict(x=27, z=-16.6, dreh=0.12, neig=0.12), boden="mostovaya", himmel=True, helligkeit=1.8, raster=3.0, grenzen=[12.6, -37.6, 43.4, -13.2],
    orte=[dict(ru="Собо́рная пло́щадь", de="ganzer Platz"), dict(ru="Успе́нский собо́р", de="Krönungskirche", x=27.5, z=-25.5, dreh=0, neig=0.28),
          dict(ru="Царь-пу́шка", de="Zarenkanone", x=34.0, z=-29.2, dreh=-0.75, neig=0.0), dict(ru="Ива́н Вели́кий", de="Glockenturm", x=27, z=-24, dreh=-pi / 2, neig=0.42),
          dict(ru="Царь-ко́локол", de="Zarenglocke", x=34.6, z=-21.6, dreh=-2.2, neig=0.08), dict(ru="Арха́нгельский собо́р", de="Gräber der Zaren", x=31.5, z=-26, dreh=pi, neig=0.22),
          dict(ru="Гранови́тая пала́та", de="Facettenpalast", x=24.5, z=-26.5, dreh=pi / 2, neig=0.1), dict(ru="Благове́щенский собо́р", de="Hauskirche der Zaren", x=20.5, z=-23, dreh=2.2, neig=0.25)],
    spiegel=[27, 3, -25],
    ansicht=dict(karaulnyy=dict(x=16.9, z=-26.0, dreh=pi / 2, neig=-0.08), uspenskiy=1, arkhangelskiy=5, palata=6, blagoveshchenskiy=7, kolokolnya=3, pushka=2, kolokol=4, lestnitsa=7,
                 bashnya=dict(x=28.4, z=-24.2, dreh=-pi / 2 - 0.33, neig=0.42), kuranty=dict(x=28.4, z=-24.2, dreh=-pi / 2 - 0.33, neig=0.42), zvezda=dict(x=28.4, z=-24.2, dreh=-pi / 2 - 0.33, neig=0.42)),
    figuren=dict(
        gid=dict(name="Еле́на Серге́евна", stimme="weiblich", frau=True, haar="#7a4a2c", oben="#2f4a6b", hose="#2c3038", **_F["gid"]),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, **_F["masha"]),
        dedushka=dict(name="Ива́н Ильи́ч", stimme="maennlich", haar="#d8d5ce", oben="#7a6a4a", hose="#4a4238", **_F["dedushka"]),
        karaulnyy=dict(name="Карау́льный", stimme="maennlich", haar="#3a2a20", oben="#33507a", hose="#22304a", muetze="#22304a", x=14.2, z=-26.0, ry=pi / 2)),
)

Q_MUS = ["Museen des Moskauer Kremls", "https://www.kreml.ru/"]

GESCHICHTEN = [
    dict(id="nachalo", ru="Как роди́лся Кремль", de="Wie der Kreml entstand", zeichen="🧱", thema="1147–1495: aus Holz, aus weißem Stein, aus Ziegeln", quellen=[Q_MUS],
         szenen=[
             dict(ru="Мы стои́м в це́нтре Москвы́.", de="Wir stehen im Zentrum von Moskau.", blick="gid", figuren=MITTE),
             dict(ru="Здесь начала́сь исто́рия го́рода.", de="Hier begann die Geschichte der Stadt.", wer="gid"),
             dict(ru="О Москве́ впервы́е написа́ли в 1147 году́.", de="Über Moskau schrieb man zum ersten Mal im Jahr 1147.", wer="gid", blick="karta"),
             dict(ru="Пото́м на холме́ постро́или кре́пость.", de="Dann baute man auf dem Hügel eine Festung.", blick="stena"),
             dict(ru="Она́ была́ из ка́мня?", de="War sie aus Stein?", wer="masha"),
             dict(ru="Нет, снача́ла она́ была́ из де́рева.", de="Nein, zuerst war sie aus Holz.", wer="gid"),
             dict(ru="Де́рево ча́сто горе́ло.", de="Das Holz brannte oft.", wer="dedushka"),
             dict(ru="Поэ́тому в 1367 году́ постро́или бе́лые ка́менные сте́ны.", de="Deshalb baute man 1367 weiße Mauern aus Stein.", wer="gid", blick="stena"),
             dict(ru="С тех пор Москву́ называ́ют белока́менной.", de="Seitdem nennt man Moskau „die Weißsteinerne“.", wer="dedushka"),
             dict(ru="А почему́ сте́ны сейча́с кра́сные?", de="Und warum sind die Mauern jetzt rot?", wer="masha", blick="stena"),
             dict(ru="При Ива́не Тре́тьем их постро́или из кирпича́.", de="Unter Iwan dem Dritten baute man sie aus Ziegeln.", wer="gid", blick="stena"),
             dict(ru="Мастера́ прие́хали из Ита́лии.", de="Die Baumeister kamen aus Italien.", wer="gid", blick="rakushka", ort=5),
             dict(ru="Зна́чит, Кремль немно́го италья́нец!", de="Dann ist der Kreml ein bisschen Italiener!", wer="masha"),
         ],
         fragen=[
             ("Когда́ впервы́е написа́ли о Москве́?", "Wann schrieb man zum ersten Mal über Moskau?", ("В 1147 году́.", "Im Jahr 1147."), [("В 1367 году́.", "Im Jahr 1367.", "Da baute man die weißen Steinmauern."), ("В 1812 году́.", "Im Jahr 1812.", "Das ist viel später: das Jahr Napoleons.")]),
             ("Из чего́ была́ пе́рвая кре́пость?", "Woraus war die erste Festung?", ("Из де́рева.", "Aus Holz."), [("Из кирпича́.", "Aus Ziegeln.", "Die Ziegelmauer kam erst unter Iwan dem Dritten."), ("Из бе́лого ка́мня.", "Aus weißem Stein.", "Weißer Stein kam als Zweites, nach den vielen Bränden.")]),
             ("Почему́ Москву́ называ́ют белока́менной?", "Warum nennt man Moskau „die Weißsteinerne“?", ("Там бы́ли бе́лые ка́менные сте́ны.", "Dort waren weiße Steinmauern."), [("Там всегда́ лежи́т снег.", "Dort liegt immer Schnee.", "Im Wort steckt ка́мень – Stein, nicht Schnee."), ("Там живу́т бе́лые го́луби.", "Dort leben weiße Tauben.", "Es geht um die Mauern von 1367.")]),
             ("Отку́да прие́хали мастера́?", "Woher kamen die Baumeister?", ("Из Ита́лии.", "Aus Italien."), [("Из Герма́нии.", "Aus Deutschland.", "Denk an Maschas Scherz am Ende."), ("Из Фра́нции.", "Aus Frankreich.", "Aus Frankreich kam später Napoleon, aber nicht als Baumeister.")]),
         ], ordnen=[3, 6, 8, 11]),
    dict(id="velikany", ru="Два велика́на", de="Zwei Riesen", zeichen="🔔", thema="Zarenkanone und Zarenglocke: wer nie schoss und nie läutete", quellen=[Q_MUS],
         szenen=[
             dict(ru="Де́душка, смотри́, кака́я пу́шка!", de="Großvater, schau, was für eine Kanone!", wer="masha", figuren=AN_PUSHKA),
             dict(ru="Э́то царь-пу́шка.", de="Das ist die Zarenkanone.", wer="gid", blick="pushka", ort=2),
             dict(ru="Её сде́лал ма́стер Андре́й Чо́хов в 1586 году́.", de="Meister Andrej Tschochow hat sie 1586 gemacht.", wer="gid", blick="tablichka"),
             dict(ru="Пу́шка ве́сит почти́ со́рок тонн.", de="Die Kanone wiegt fast vierzig Tonnen.", blick="pushka", ort=2),
             dict(ru="Она́ стреля́ла в Наполео́на?", de="Hat sie auf Napoleon geschossen?", wer="masha", blick="yadro"),
             dict(ru="Нет. На войне́ она́ никогда́ не стреля́ла.", de="Nein. Im Krieg hat sie nie geschossen.", wer="dedushka"),
             dict(ru="А вот царь-ко́локол.", de="Und hier ist die Zarenglocke.", wer="gid", blick="kolokol", ort=4, figuren=AN_KOLOKOL),
             dict(ru="Он ве́сит о́коло двухсо́т тонн!", de="Sie wiegt ungefähr zweihundert Tonnen!", wer="gid", blick="kolokol", ort=4),
             dict(ru="В 1737 году́ в Москве́ был большо́й пожа́р.", de="1737 war in Moskau ein großer Brand.", wer="gid", blick="kolokol", ort=4),
             dict(ru="Ко́локол был горя́чий, и на него́ попа́ла вода́.", de="Die Glocke war heiß, und Wasser kam darauf.", wer="gid", blick="kolokol", ort=4),
             dict(ru="От него́ отпа́л большо́й кусо́к.", de="Ein großes Stück fiel von ihr ab.", blick="oskolok", ort=4),
             dict(ru="Пу́шка не стреля́ет, ко́локол не звони́т!", de="Die Kanone schießt nicht, die Glocke läutet nicht!", wer="masha"),
             dict(ru="Зато́ все прихо́дят на них посмотре́ть.", de="Dafür kommen alle, um sie anzuschauen.", wer="dedushka"),
         ],
         fragen=[
             ("Кто сде́лал царь-пу́шку?", "Wer hat die Zarenkanone gemacht?", ("Андре́й Чо́хов.", "Andrej Tschochow."), [("Наполео́н.", "Napoleon.", "Napoleon kam mehr als zweihundert Jahre später."), ("Ива́н Вели́кий.", "Iwan der Große.", "So heißt der Glockenturm nebenan.")]),
             ("Пу́шка стреля́ла на войне́?", "Hat die Kanone im Krieg geschossen?", ("Нет, никогда́.", "Nein, nie."), [("Да, в 1812 году́.", "Ja, im Jahr 1812.", "Das dachte Mascha auch. Der Großvater weiß es besser."), ("Да, ка́ждый день.", "Ja, jeden Tag.", "Hör den sechsten Satz noch einmal.")]),
             ("Почему́ от ко́локола отпа́л кусо́к?", "Warum fiel von der Glocke ein Stück ab?", ("Был пожа́р, и на ко́локол попа́ла вода́.", "Es brannte, und Wasser kam auf die Glocke."), [("Он упа́л с колоко́льни.", "Sie fiel vom Glockenturm.", "Sie hing nie im Turm. Heißes Metall und Wasser vertragen sich nicht."), ("В него́ попа́ло ядро́.", "Eine Kugel traf sie.", "Geschossen hat hier niemand. Denk an das Jahr 1737.")]),
             ("Ско́лько ве́сит ко́локол?", "Wie viel wiegt die Glocke?", ("О́коло двухсо́т тонн.", "Ungefähr zweihundert Tonnen."), [("Почти́ со́рок тонн.", "Fast vierzig Tonnen.", "So viel wiegt die Kanone."), ("Оди́ннадцать тонн.", "Elf Tonnen.", "So viel wiegt nur das abgebrochene Stück.")]),
         ], ordnen=[2, 6, 7, 9, 11]),
    dict(id="tsari", ru="День коро́ны", de="Der Tag der Krone", zeichen="👑", thema="Krönung, Hochzeit, Grab: wozu der Zar drei Kathedralen brauchte", quellen=[Q_MUS],
         szenen=[
             dict(ru="Почему́ здесь так мно́го собо́ров?", de="Warum gibt es hier so viele Kathedralen?", wer="masha", figuren=AN_USPENSKIY),
             dict(ru="У ка́ждого собо́ра была́ своя́ роль.", de="Jede Kathedrale hatte ihre eigene Rolle.", wer="gid"),
             dict(ru="В Успе́нском собо́ре коронова́ли царе́й.", de="In der Mariä-Entschlafens-Kathedrale krönte man die Zaren.", wer="gid", blick="uspenskiy", ort=1),
             dict(ru="Пе́рвым царём стал Ива́н Гро́зный в 1547 году́.", de="Der erste Zar wurde 1547 Iwan der Schreckliche.", wer="gid", blick="ikona", ort=1),
             dict(ru="Ему́ бы́ло шестна́дцать лет.", de="Er war sechzehn Jahre alt.", wer="dedushka"),
             dict(ru="В Благове́щенском собо́ре моли́лась семья́ царя́.", de="In der Mariä-Verkündigungs-Kathedrale betete die Familie des Zaren.", wer="gid", blick="blagoveshchenskiy", figuren=AN_BLAGO),
             dict(ru="По́сле пра́здника царь выходи́л на Кра́сное крыльцо́.", de="Nach dem Fest trat der Zar auf die Rote Treppe hinaus.", wer="gid", blick="lestnitsa", ort=6),
             dict(ru="А в Арха́нгельском собо́ре царе́й хорони́ли.", de="Und in der Erzengel-Kathedrale begrub man die Zaren.", wer="gid", blick="arkhangelskiy", ort=5, figuren=AN_ARKH),
             dict(ru="А Пётр Пе́рвый то́же там?", de="Ist Peter der Erste auch dort?", wer="masha"),
             dict(ru="Нет, он постро́ил но́вую столи́цу, Петербу́рг.", de="Nein, er baute eine neue Hauptstadt, Petersburg.", wer="dedushka"),
             dict(ru="Но короно́ва́ться цари́ е́здили в Москву́.".replace("короно́ва́ться", "коронова́ться"), de="Aber zur Krönung fuhren die Zaren nach Moskau.", wer="dedushka", blick="uspenskiy"),
             dict(ru="После́дняя корона́ция была́ в 1896 году́.", de="Die letzte Krönung war 1896.", wer="gid", blick="uspenskiy"),
         ],
         fragen=[
             ("Где коронова́ли царе́й?", "Wo krönte man die Zaren?", ("В Успе́нском собо́ре.", "In der Mariä-Entschlafens-Kathedrale."), [("В Арха́нгельском собо́ре.", "In der Erzengel-Kathedrale.", "Dort begrub man sie."), ("На колоко́льне.", "Auf dem Glockenturm.", "Dort hängen nur Glocken.")]),
             ("Кто был пе́рвым царём?", "Wer war der erste Zar?", ("Ива́н Гро́зный.", "Iwan der Schreckliche."), [("Пётр Пе́рвый.", "Peter der Erste.", "Peter lebte viel später und baute Petersburg."), ("Ива́н Тре́тий.", "Iwan der Dritte.", "Er baute die roten Mauern, war aber Großfürst. Der Enkel wurde der erste gekrönte Zar.")]),
             ("Ско́лько лет бы́ло Ива́ну Гро́зному?", "Wie alt war Iwan der Schreckliche?", ("Шестна́дцать.", "Sechzehn."), [("Шестьдеся́т.", "Sechzig.", "Klingt ähnlich: шестна́дцать ist 16, шестьдеся́т ist 60."), ("Шесть.", "Sechs.", "Er war jung, aber kein Kind mehr.")]),
             ("Почему́ Петра́ нет в Арха́нгельском собо́ре?", "Warum ist Peter nicht in der Erzengel-Kathedrale?", ("Он постро́ил другу́ю столи́цу.", "Er baute eine andere Hauptstadt."), [("Он не́ был царём.", "Er war kein Zar.", "Doch, er war Zar und später Kaiser. Achte auf Petersburg."), ("Он жил в Ита́лии.", "Er lebte in Italien.", "Aus Italien kamen die Baumeister des Kremls.")]),
         ], ordnen=[3, 6, 8, 12]),
    dict(id="napoleon", ru="Наполео́н в Кремле́", de="Napoleon im Kreml", zeichen="🔥", thema="1812: Ein Kaiser wartet auf einen Brief", quellen=[["Museum „Vaterländischer Krieg 1812“ (GIM)", "https://shm.ru/"]],
         szenen=[
             dict(ru="Сентя́брь 1812 го́да.", de="September 1812.", licht="abend", blick="bashnya", ort=0, figuren=MITTE),
             dict(ru="А́рмия Наполео́на вхо́дит в Москву́.", de="Napoleons Armee zieht in Moskau ein.", blick="stena", ort=7),
             dict(ru="На у́лицах почти́ никого́ нет.", de="Auf den Straßen ist fast niemand.", blick="mostovaya", ort=0),
             dict(ru="Наполео́н живёт в Кремле́ и ждёт письма́.", de="Napoleon wohnt im Kreml und wartet auf einen Brief.", blick="palata", ort=6),
             dict(ru="Како́го письма́?", de="Was für einen Brief?", wer="masha"),
             dict(ru="Он ждёт ми́ра. Но царь молчи́т.", de="Er wartet auf Frieden. Aber der Zar schweigt.", wer="dedushka"),
             dict(ru="В го́роде начина́ется огро́мный пожа́р.", de="In der Stadt beginnt ein riesiger Brand.", blick="nebo", ort=0),
             dict(ru="Скоро́ зима́, а еды́ ма́ло.".replace("Скоро́", "Ско́ро"), de="Bald ist Winter, und es gibt wenig zu essen.", wer="dedushka"),
             dict(ru="Че́рез ме́сяц францу́зы ухо́дят.", de="Nach einem Monat ziehen die Franzosen ab.", blick="bashnya", ort=7),
             dict(ru="Они́ взрыва́ют часть Кремля́.", de="Sie sprengen einen Teil des Kremls.", blick="zvonnitsa", ort=dict(x=28.4, z=-24.2, dreh=-pi / 2, neig=0.42)),
             dict(ru="Звонни́ца па́дает, а Ива́н Вели́кий стои́т.", de="Der Glockenstuhl stürzt ein, aber „Iwan der Große“ bleibt stehen.", blick="kolokolnya", ort=dict(x=28.4, z=-24.2, dreh=-pi / 2, neig=0.42)),
             dict(ru="Пото́м Кремль до́лго восстана́вливали.", de="Danach baute man den Kreml lange wieder auf.", wer="gid", licht=None),
         ],
         fragen=[
             ("Чего́ ждал Наполео́н?", "Worauf wartete Napoleon?", ("Он ждал ми́ра.", "Er wartete auf Frieden."), [("Он ждал зимы́.", "Er wartete auf den Winter.", "Vor dem Winter hatte er eher Angst. Er wartete auf einen Brief."), ("Он ждал обе́да.", "Er wartete auf das Mittagessen.", "Essen war knapp, aber es ging ihm um etwas Größeres.")]),
             ("Что случи́лось в го́роде?", "Was geschah in der Stadt?", ("Начался́ пожа́р.", "Ein Brand brach aus."), [("Начался́ пра́здник.", "Ein Fest begann.", "Nach Feiern war niemandem zumute."), ("Пошёл снег.", "Es begann zu schneien.", "Der Winter kam erst später.")]),
             ("Когда́ ушли́ францу́зы?", "Wann zogen die Franzosen ab?", ("Че́рез ме́сяц.", "Nach einem Monat."), [("Че́рез год.", "Nach einem Jahr.", "So lange reichte das Essen nicht."), ("Че́рез день.", "Nach einem Tag.", "Etwas länger wartete Napoleon schon.")]),
             ("Что не упа́ло?", "Was stürzte nicht ein?", ("Колоко́льня «Ива́н Вели́кий».", "Der Glockenturm „Iwan der Große“."), [("Звонни́ца.", "Der Glockenstuhl.", "Gerade er stürzte ein. Der heutige wurde danach neu gebaut."), ("Царь-ко́локол.", "Die Zarenglocke.", "Sie lag damals in ihrer Gussgrube in der Erde und kommt hier nicht vor.")]),
         ], ordnen=[2, 7, 9, 11, 12]),
    dict(id="zvezdy", ru="Орлы́ и звёзды", de="Adler und Sterne", zeichen="⭐", thema="Das 20. Jahrhundert: Revolution, rote Sterne, neue Fahne", quellen=[["Archiv des Kremls: Rubinsterne (kreml.ru)", "https://www.kreml.ru/"]],
         szenen=[
             dict(ru="Де́душка, почему́ на ба́шне звезда́?", de="Großvater, warum ist auf dem Turm ein Stern?", wer="masha", blick="zvezda", ort=dict(x=28.4, z=-24.2, dreh=-pi / 2, neig=0.42), figuren=MITTE),
             dict(ru="Ра́ньше там был орёл, си́мвол царя́.", de="Früher war dort ein Adler, das Symbol des Zaren.", wer="dedushka", blick="zvezda", ort=dict(x=28.4, z=-24.2, dreh=-pi / 2, neig=0.42)),
             dict(ru="В 1917 году́ произошла́ револю́ция.", de="1917 geschah die Revolution.", wer="dedushka"),
             dict(ru="В 1918 году́ Москва́ сно́ва ста́ла столи́цей.", de="1918 wurde Moskau wieder Hauptstadt.", wer="gid"),
             dict(ru="В Кремле́ посели́лся Ле́нин, а пото́м Ста́лин.", de="In den Kreml zog Lenin ein, später Stalin.", wer="gid", blick="palata", ort=6),
             dict(ru="Обы́чные лю́ди войти́ сюда́ не могли́.", de="Gewöhnliche Menschen konnten hier nicht hinein.", wer="dedushka", blick="stena"),
             dict(ru="В 1935 году́ сня́ли орло́в и поста́вили звёзды.", de="1935 nahm man die Adler ab und setzte Sterne auf.", wer="gid", blick="zvezda"),
             dict(ru="Че́рез два го́да звёзды ста́ли руби́новыми.", de="Zwei Jahre später wurden es Rubinsterne.", wer="gid", blick="zvezda"),
             dict(ru="С 1955 го́да Кремль откры́т для всех.", de="Seit 1955 ist der Kreml für alle offen.", wer="gid", blick="dver", ort=0),
             dict(ru="Я пришёл сюда́ ма́льчиком. Я по́мню э́тот день!", de="Ich kam als Junge hierher. Ich erinnere mich an diesen Tag!", wer="dedushka"),
             dict(ru="В декабре́ 1991 го́да Сове́тский Сою́з распа́лся.", de="Im Dezember 1991 zerfiel die Sowjetunion.", wer="gid"),
             dict(ru="Кра́сный флаг спусти́ли, а звёзды оста́лись.", de="Die rote Fahne holte man ein, aber die Sterne blieben.", wer="gid", blick="zvezda"),
         ],
         fragen=[
             ("Что бы́ло на ба́шне ра́ньше?", "Was war früher auf dem Turm?", ("Орёл.", "Ein Adler."), [("Крест.", "Ein Kreuz.", "Kreuze stehen auf den Kirchen. Auf dem Turm war ein Vogel."), ("Го́лубь.", "Eine Taube.", "Ein Vogel, ja – aber das Symbol des Zaren.")]),
             ("Когда́ Москва́ сно́ва ста́ла столи́цей?", "Wann wurde Moskau wieder Hauptstadt?", ("В 1918 году́.", "Im Jahr 1918."), [("В 1955 году́.", "Im Jahr 1955.", "Da wurde der Kreml für alle geöffnet."), ("В 1991 году́.", "Im Jahr 1991.", "Da zerfiel die Sowjetunion.")]),
             ("Что измени́лось в 1955 году́?", "Was änderte sich 1955?", ("Кремль откры́ли для всех.", "Man öffnete den Kreml für alle."), [("На ба́шне появи́лась звезда́.", "Auf dem Turm erschien ein Stern.", "Die Sterne kamen schon in den dreißiger Jahren."), ("Кремль закры́ли.", "Man schloss den Kreml.", "Genau umgekehrt: откры́т heißt offen.")]),
             ("Что оста́лось по́сле 1991 го́да?", "Was blieb nach 1991?", ("Звёзды на ба́шнях.", "Die Sterne auf den Türmen."), [("Кра́сный флаг.", "Die rote Fahne.", "Die Fahne holte man ein."), ("Сове́тский Сою́з.", "Die Sowjetunion.", "Sie zerfiel gerade in diesem Jahr.")]),
         ], ordnen=[3, 4, 7, 9, 11]),
]


def _a(ru, de, ziel, hinweis, danach, **falsch):
    return dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach, falsch=falsch)


AUFTRAG = dict(stufe="Rätsel der Reiseführerin", titel="Зага́дки ги́да", text="Elena Sergejewna gibt dir Rätsel auf. Hör zu und tippe an, was sie meint.", runde=8, aufgaben=[
    _a("Она́ больша́я, но никогда́ не стреля́ла на войне́.", "Sie ist groß, hat aber nie im Krieg geschossen.", "pushka", "Am Glockenstuhl, vor ihr liegen Kugeln.", ("Ве́рно! Э́то царь-пу́шка.", "Richtig! Das ist die Zarenkanone."), yadro="Das ist die Kugel. Gesucht ist, woraus man schießt.", kolokol="Die Glocke schießt nicht, sie läutet. Und она́ ist weiblich."),
    _a("Он тяжёлый и никогда́ не звони́л.", "Sie ist schwer und hat nie geläutet.", "kolokol", "Sie steht neben der Erzengel-Kathedrale auf einem Sockel. он, denn ко́локол ist im Russischen männlich.", ("Да, э́то царь-ко́локол.", "Ja, das ist die Zarenglocke."), kolokola="Diese Glocken läuten. Gesucht ist die ganz große."),
    _a("Найди́ кусо́к, кото́рый отпа́л от ко́локола.", "Finde das Stück, das von der Glocke abfiel.", "oskolok", "Es lehnt gleich vor der Glocke.", ("Он ве́сит оди́ннадцать тонн!", "Es wiegt elf Tonnen!"), kolokol="Das ist die Glocke selbst. Daneben steht, was fehlt."),
    _a("Где коронова́ли царе́й?", "Wo krönte man die Zaren?", "uspenskiy", "Die große weiße Kathedrale mit fünf goldenen Kuppeln im Norden.", ("Пра́вильно, в Успе́нском собо́ре.", "Richtig, in der Mariä-Entschlafens-Kathedrale."), arkhangelskiy="Dort begrub man die Zaren.", blagoveshchenskiy="Dort betete die Familie des Zaren."),
    _a("Где лежа́т цари́?", "Wo liegen die Zaren begraben?", "arkhangelskiy", "Die Kathedrale mit den Muscheln über den Fenstern.", ("Да, в Арха́нгельском собо́ре.", "Ja, in der Erzengel-Kathedrale."), uspenskiy="Hier wurden sie gekrönt, nicht begraben."),
    _a("У э́того собо́ра де́вять куполо́в.", "Diese Kathedrale hat neun Kuppeln.", "blagoveshchenskiy", "Die kleinste Kathedrale, links hinten bei der Treppe.", ("Де́вять! Молоде́ц!", "Neun! Gut gemacht!"), uspenskiy="Zähl nach: Hier sind es nur fünf.", arkhangelskiy="Hier sind es fünf: vier silberne und eine goldene."),
    _a("Покажи́ са́мую высо́кую колоко́льню.", "Zeig den höchsten Glockenturm.", "kolokolnya", "Er heißt „Iwan der Große“ und steht im Osten.", ("Э́то «Ива́н Вели́кий».", "Das ist „Iwan der Große“."), bashnya="Das ist ein Turm der Mauer. Gesucht ist der weiße mit Glocken.", zvonnitsa="Das ist der Glockenstuhl daneben. Der Turm ist höher."),
    _a("Что бьёт в по́лночь?", "Was schlägt um Mitternacht?", "kuranty", "Sie sind am roten Turm hinten im Osten.", ("Да! Под бой кура́нтов встреча́ют Но́вый год.", "Ja! Unter dem Schlag der Turmuhr begrüßt man das neue Jahr."), bashnya="Fast! Das ist der Turm. Gesucht ist die Uhr daran."),
    _a("Что здесь си́мвол сове́тского вре́мени?", "Was ist hier ein Symbol der Sowjetzeit?", "zvezda", "Ganz oben auf dem roten Turm.", ("Ве́рно, руби́новая звезда́.", "Richtig, der Rubinstern."), krest="Das Kreuz ist ein Symbol der Kirche."),
    _a("Царь выхо́дит к лю́дям. Отку́да он спуска́ется?", "Der Zar kommt zu den Menschen heraus. Wovon steigt er herab?", "lestnitsa", "Die weiße Treppe neben dem Facettenpalast.", ("Да, с Кра́сного крыльца́.", "Ja, von der Roten Treppe."), kolokolnya="Auf den Glockenturm steigen nur die Glöckner."),
    _a("Кто стои́т и молчи́т?", "Wer steht da und schweigt?", "karaulnyy", "Er trägt eine Mütze und steht vor dem Facettenpalast.", ("Тсс! Он на слу́жбе.", "Pst! Er ist im Dienst."), dedushka="Der Großvater erzählt gern. Gesucht ist jemand in Uniform."),
    _a("Где мо́жно посмотре́ть, где что нахо́дится?", "Wo kann man nachsehen, was sich wo befindet?", "karta", "Eine Tafel nahe bei der Bank im Süden.", ("Пра́вильно, на пла́не.", "Richtig, auf dem Plan."), tablichka="Diese Tafel erzählt nur von einem Ding. Gesucht ist der Plan des ganzen Kremls."),
    _a("Го́сти царя́ сиде́ли здесь за столо́м.", "Die Gäste des Zaren saßen hier am Tisch.", "palata", "Die Fassade aus geschliffenen Steinen im Westen.", ("Да, в Гранови́той пала́те.", "Ja, im Facettenpalast."), uspenskiy="In einer Kirche isst man nicht. Gesucht ist ein Palast."),
    _a("Ма́ша хо́чет покорми́ть птиц. Где они́?", "Mascha möchte die Vögel füttern. Wo sind sie?", "golub", "Sie sitzen auf dem Pflaster.", ("Не бо́йтесь, го́луби!", "Habt keine Angst, Tauben!")),
])

REGEL_JAHR = ("<p><b>Wann?</b> Das Jahr steht im <b>Präpositiv</b> mit в: <b>в</b> 1812 (ты́сяча восемьсо́т двена́дцат<b>ом</b>) <b>году́</b>.</p><p>Nur das letzte Wort der Zahl ist eine Ordnungszahl und wird gebeugt.</p>"
              "<table><tr><td>im Jahr …</td><td>в … <b>году́</b></td></tr><tr><td>seit dem Jahr …</td><td>с … <b>го́да</b></td></tr><tr><td>im September 1812</td><td>в сентябре́ 1812 <b>го́да</b></td></tr></table>")
REGEL_BAU = ("<p>„<b>wurde gebaut</b>“: Das Kurzwort richtet sich nach dem Ding, das gebaut wurde.</p><table><tr><td>собо́р (m)</td><td><b>постро́ен</b></td></tr><tr><td>ба́шня (f)</td><td><b>постро́ена</b></td></tr>"
             "<tr><td>крыльцо́ (n)</td><td><b>постро́ено</b></td></tr><tr><td>сте́ны (Mehrzahl)</td><td><b>постро́ены</b></td></tr></table><p>Genauso: со́здан (geschaffen), откры́т (geöffnet), сде́лан (gemacht).</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="postroen", titel="Wurde gebaut, wurde gemacht", zeichen="🏗️", art="luecke", regel=REGEL_BAU, runde=8, aufgaben=[
        _l("Успе́нский собо́р … при Ива́не Тре́тьем.", "Die Mariä-Entschlafens-Kathedrale wurde unter Iwan dem Dritten gebaut.", "постро́ен", "собо́р ist männlich: Kurzform ohne Endung.", ("постро́ена", "gebaut (weiblich)", "Das passt zu ба́шня oder стена́. собо́р ist männlich."), ("постро́ены", "gebaut (Mehrzahl)", "Es ist nur eine Kathedrale."), blick="uspenskiy"),
        _l("Колоко́льня … из ка́мня.", "Der Glockenturm wurde aus Stein gebaut.", "постро́ена", "колоко́льня ist weiblich: Endung -а.", ("постро́ен", "gebaut (männlich)", "Im Deutschen ist der Turm männlich, im Russischen ist колоко́льня weiblich."), ("постро́ено", "gebaut (sächlich)", "Das passt zu sächlichen Wörtern auf -о."), blick="kolokolnya"),
        _l("Кра́сные сте́ны … из кирпича́.", "Die roten Mauern wurden aus Ziegeln gebaut.", "постро́ены", "сте́ны ist Mehrzahl: Endung -ы.", ("постро́ена", "gebaut (weiblich, Einzahl)", "Das wäre richtig bei einer Mauer: стена́."), ("постро́или", "bauten (sie)", "Das sagt, wer baute. Hier geht es darum, was gebaut wurde."), blick="stena"),
        _l("Царь-пу́шка … в 1586 году́.", "Die Zarenkanone wurde im Jahr 1586 gemacht.", "сде́лана", "пу́шка ist weiblich: Endung -а.", ("сде́лан", "gemacht (männlich)", "Das passt zu ко́локол, nicht zu пу́шка."), ("сде́лал", "machte (er)", "Das sagt, wer sie machte: Чо́хов сде́лал пу́шку."), blick="pushka"),
        _l("Царь-ко́локол … в Москве́.", "Die Zarenglocke wurde in Moskau gemacht.", "сде́лан", "ко́локол ist männlich: Kurzform ohne Endung.", ("сде́лана", "gemacht (weiblich)", "Die Glocke ist nur im Deutschen weiblich."), ("сде́лано", "gemacht (sächlich)", "Das passt zu Wörtern wie ядро́."), blick="kolokol"),
        _l("Кремль … для всех с 1955 го́да.", "Der Kreml ist seit 1955 für alle offen.", "откры́т", "Кремль ist männlich: откры́т ohne Endung.", ("откры́та", "offen (weiblich)", "Das passt zu дверь: Дверь откры́та."), ("откры́л", "öffnete (er)", "Das sagt, wer etwas öffnete. Hier geht es um den Zustand.")),
        _l("Кра́сное крыльцо́ … из бе́лого ка́мня.", "Die Rote Treppe ist aus weißem Stein gemacht.", "сде́лано", "крыльцо́ ist sächlich: Endung -о.", ("сде́лана", "gemacht (weiblich)", "Im Deutschen ist die Treppe weiblich, aber крыльцо́ ist sächlich."), ("сде́ланы", "gemacht (Mehrzahl)", "Es ist nur eine Treppe."), blick="lestnitsa"),
        _l("Звёзды … в 1937 году́.", "Die Sterne wurden im Jahr 1937 geschaffen.", "со́зданы", "звёзды ist Mehrzahl: Endung -ы.", ("со́здана", "geschaffen (weiblich, Einzahl)", "Das passt zu einem einzelnen Stern: звезда́."), ("со́здан", "geschaffen (männlich)", "Das passt zu Wörtern wie собо́р."), blick="zvezda"),
    ]),
    dict(id="gody", titel="Jahre und Ereignisse", zeichen="📅", art="luecke", regel=REGEL_JAHR, runde=7, aufgaben=[
        _l("Наполео́н пришёл в Москву́ в 1812 ….", "Napoleon kam im Jahr 1812 nach Moskau.", "году́", "в … году́ – Präpositiv, denn wann? Sonderendung -у́.", ("го́да", "des Jahres", "Das ist Genitiv. Er steht nach с (seit) oder nach einem Monat."), ("год", "das Jahr", "Das ist die Grundform. Nach в mit einer Jahreszahl steht der Präpositiv.")),
        _l("С 1955 … мо́жно войти́ в Кремль.", "Seit dem Jahr 1955 kann man in den Kreml hinein.", "го́да", "с (seit) verlangt den Genitiv: год → го́да.", ("году́", "(im) Jahr", "Das steht nach в: в 1955 году́."), ("лет", "Jahre (nach Zahlen ab fünf)", "лет zählt Jahre: пять лет. Hier geht es um ein bestimmtes Jahr.")),
        _l("Наполео́н вошёл в Москву́ в … 1812 го́да.", "Napoleon zog im September 1812 in Moskau ein.", "сентябре́", "в сентябре́ – Präpositiv, denn wann? Endung -ь → -е́.", ("сентя́брь", "der September", "Das ist die Grundform. Nach в auf die Frage wann? steht der Präpositiv."), ("сентября́", "des Septembers", "Das ist Genitiv, zum Beispiel beim Datum: пе́рвое сентября́.")),
        _l("Ива́ну Гро́зному бы́ло шестна́дцать ….", "Iwan der Schreckliche war sechzehn Jahre alt.", "лет", "Nach Zahlen ab fünf steht лет.", ("го́да", "Jahre (nach zwei, drei, vier)", "два го́да, aber шестна́дцать лет."), ("год", "ein Jahr", "Das steht nach eins: оди́н год.")),
        _l("Че́рез два … звёзды ста́ли руби́новыми.", "Zwei Jahre später wurden es Rubinsterne.", "го́да", "Nach два steht der Genitiv Einzahl: го́да.", ("лет", "Jahre (ab fünf)", "Erst ab fünf heißt es лет."), ("году́", "(im) Jahr", "Das steht nach в: в 1937 году́."), blick="zvezda"),
        _l("Францу́зы ушли́ че́рез ….", "Die Franzosen zogen nach einem Monat ab.", "ме́сяц", "че́рез (nach Ablauf von) verlangt den Akkusativ. Männlich, unbelebt: wie im Nominativ.", ("ме́сяца", "des Monats", "Das ist Genitiv. Er steht nach два, три, четы́ре: два ме́сяца."), ("ме́сяце", "(im) Monat", "Das ist Präpositiv, zum Beispiel: в э́том ме́сяце.")),
        _l("В 1547 году́ Ива́н стал ….", "Im Jahr 1547 wurde Iwan Zar.", "царём", "стать (werden) verlangt den Instrumental: царь → царём.", ("царь", "der Zar", "Das ist die Grundform. Nach стал steht der Instrumental."), ("царя́", "des Zaren", "Das ist Genitiv: семья́ царя́.")),
    ]),
    dict(id="fraza", titel="Sätze einer Reiseführerin", zeichen="🧩", art="bauen", runde=7, regel="<p>Lege den Satz aus den Wörtern. <b>Wessen?</b> steht im Russischen im <b>Genitiv</b> hinter dem Wort, ohne Artikel: центр Москв<b>ы́</b> – das Zentrum Moskaus, семья́ цар<b>я́</b> – die Familie des Zaren.</p>", aufgaben=[
        dict(ru="Мы стои́м в це́нтре Москвы́.", de="Wir stehen im Zentrum von Moskau.", dazu=["Москва́"], namen=["Москвы́", "Москва́"], auch=["В це́нтре Москвы́ мы стои́м."], erkl="в це́нтре – Präpositiv, denn wo? Москвы́ – Genitiv, denn das Zentrum wovon? Endung -а → -ы."),
        dict(ru="Здесь моли́лась семья́ царя́.", de="Hier betete die Familie des Zaren.", dazu=["царь"], auch=["Семья́ царя́ моли́лась здесь.", "Семья́ царя́ здесь моли́лась."], erkl="царя́ – Genitiv, denn wessen Familie? Endung -ь → -я."),
        dict(ru="Пу́шка никогда́ не стреля́ла.", de="Die Kanone hat nie geschossen.", dazu=["стреля́л"], auch=["Никогда́ не стреля́ла пу́шка."], erkl="Bei никогда́ (nie) steht im Russischen zusätzlich не. стреля́ла – weiblich, denn пу́шка."),
        dict(ru="Мастера́ прие́хали из Ита́лии.", de="Die Baumeister kamen aus Italien.", dazu=["Ита́лия"], namen=["Ита́лии", "Ита́лия"], auch=["Из Ита́лии прие́хали мастера́."], erkl="из Ита́лии – Genitiv, denn из (aus) verlangt ihn. Wörter auf -ия bekommen -ии."),
        dict(ru="На ба́шне больша́я звезда́.", de="Auf dem Turm ist ein großer Stern.", dazu=["ба́шню"], auch=["Больша́я звезда́ на ба́шне."], erkl="на ба́шне – Präpositiv, denn wo? ба́шню wäre Akkusativ, denn wohin?"),
        dict(ru="В го́роде был большо́й пожа́р.", de="In der Stadt war ein großer Brand.", dazu=["го́род"], auch=["Большо́й пожа́р был в го́роде."], erkl="в го́роде – Präpositiv, denn wo? Endung -е."),
        dict(ru="Ко́локол стои́т у собо́ра.", de="Die Glocke steht bei der Kathedrale.", dazu=["собо́ре"], auch=["У собо́ра стои́т ко́локол."], erkl="у собо́ра – Genitiv, denn у (bei) verlangt ihn. Endung -а."),
    ]),
    dict(id="slova", titel="Wörter der Geschichte", zeichen="🗝️", art="paare", runde=3, regel="<p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Bauen und Zerstören", paare=[["стро́ить", "bauen"], ["постро́ить", "fertig bauen"], ["горе́ть", "brennen"], ["взрыва́ть", "sprengen"], ["откры́ть", "öffnen"]]),
        dict(titel="Menschen und Macht", paare=[["царь", "der Zar"], ["ма́стер", "der Meister"], ["а́рмия", "die Armee"], ["коро́на", "die Krone"], ["столи́ца", "die Hauptstadt"]]),
        dict(titel="Ereignisse", paare=[["война́", "der Krieg"], ["мир", "der Frieden"], ["пожа́р", "der Brand"], ["револю́ция", "die Revolution"], ["корона́ция", "die Krönung"]]),
    ]),
]
