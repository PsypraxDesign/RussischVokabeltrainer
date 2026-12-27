"""Peter-und-Paul-Festung: Wörter, Drumherum, Raum, fünf Lektionen (Gründung, Spitze und Engel, Zarengräber, Gefangene, Kanone um zwölf), Aufträge, Übungen.
Grammatik: Datum und Uhrzeit (в … году́, в двена́дцать часо́в, с … го́да), „man“-Sätze, wo/wohin. Raum: haus_blender/krepost.py · Fakten: petersburg/quellen.md
python -X utf8 werkzeuge/haus_inhalt.py krepost"""
from math import pi

ZIMMER = dict(titel=("Петропа́вловская кре́пость", "Die Peter-und-Paul-Festung"), praep="в", hin=("Мы идём в кре́пость.", "Wir gehen in die Festung."),
              laden="Die Kanone wird geladen …", farbe="#a8443c", nebenan=["nevskiy"],
              hinweis="Hier begann Sankt Petersburg. Tippe alles an: Jedes Ding hat einen Namen. Schau auch hinauf zum Engel und hinein in die Zelle rechts.")

W = [
    ("sobor", "собо́р", "die Kathedrale", "m", "В це́нтре кре́пости стои́т собо́р.", "In der Mitte der Festung steht die Kathedrale.", "в це́нтре кре́пости – в + Präpositiv (wo?), dann Genitiv (wovon?). Endung -ь → -и."),
    ("shpil", "шпиль", "die Turmspitze", "m", "Золото́й шпиль ви́ден издалека́.", "Die goldene Spitze sieht man von weitem.", "шпиль ist männlich, obwohl es auf -ь endet: золото́й шпиль."),
    ("angel", "а́нгел", "der Engel", "m", "На шпи́ле лета́ет а́нгел.", "Auf der Turmspitze schwebt ein Engel.", "на шпи́ле – Präpositiv, denn wo? Endung -е."),
    ("kolokolnya", "колоко́льня", "der Glockenturm", "f", "Колоко́льня о́чень высо́кая.", "Der Glockenturm ist sehr hoch.", "колоко́льня ist weiblich: высо́кая."),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают двена́дцать.", "Die Uhr zeigt zwölf.", "часы́ gibt es als Uhr nur in der Mehrzahl: пока́зывают."),
    ("grobnitsa", "гробни́ца", "das Grabmal", "f", "Э́то гробни́ца Петра́ Пе́рвого.", "Das ist das Grabmal Peters des Ersten.", "Петра́ Пе́рвого – Genitiv, denn wessen Grab?"),
    ("pushka", "пу́шка", "die Kanone", "f", "Стари́нная пу́шка стои́т на бастио́не.", "Die alte Kanone steht auf der Bastion.", "стари́нная – alt, historisch. на бастио́не – Präpositiv, denn wo? Geschossen wird heute mit der Haubitze daneben."),
    ("yadro", "ядро́", "die Kanonenkugel", "n", "Ядро́ тяжёлое и чёрное.", "Die Kanonenkugel ist schwer und schwarz.", "ядро́ ist sächlich: тяжёлое. Mehrzahl: я́дра."),
    ("vorota", "воро́та", "das Tor", "pl", "Воро́та откры́ты.", "Das Tor ist offen.", "воро́та gibt es nur in der Mehrzahl: откры́ты."),
    ("orel", "орёл", "der Adler", "m", "Над воро́тами двугла́вый орёл.", "Über dem Tor ist ein Doppeladler.", "над воро́тами – Instrumental Mehrzahl, denn над (über) bei „wo?“."),
    ("reka", "река́", "der Fluss", "f", "За воро́тами река́ Нева́.", "Hinter dem Tor ist der Fluss Newa.", "за воро́тами – Instrumental, denn за (hinter) bei „wo?“."),
    ("dvorets", "дворе́ц", "der Palast", "m", "На друго́м берегу́ стои́т Зи́мний дворе́ц.", "Am anderen Ufer steht der Winterpalast.", "на берегу́ – bei бе́рег endet der Präpositiv auf -у́. дворе́ц → дворца́: das е fällt aus."),
    ("stena", "стена́", "die Mauer", "f", "Кре́пость окружа́ет высо́кая стена́.", "Eine hohe Mauer umgibt die Festung.", "кре́пость – Akkusativ (was wird umgeben?), стена́ – Nominativ (wer umgibt?)."),
    ("bastion", "бастио́н", "die Bastion", "m", "Пу́шка стои́т на бастио́не.", "Die Kanone steht auf der Bastion.", "на бастио́не – Präpositiv, denn wo? Endung -е."),
    ("kamera", "ка́мера", "die Gefängniszelle", "f", "В ка́мере темно́ и хо́лодно.", "In der Zelle ist es dunkel und kalt.", "в ка́мере – Präpositiv, denn wo? ка́мера heißt auch „Kamera“."),
    ("koyka", "ко́йка", "die Pritsche (das Bett)", "f", "У стены́ стои́т желе́зная ко́йка.", "An der Wand steht ein eisernes Bett.", "у стены́ – Genitiv, denn у (bei, an) verlangt ihn."),
    ("reshotka", "решётка", "das Gitter", "f", "На окне́ решётка.", "Am Fenster ist ein Gitter.", "на окне́ – Präpositiv, denn wo? Endung -о → -е́."),
    ("flag", "флаг", "die Flagge", "m", "На бастио́не виси́т флаг.", "Auf der Bastion hängt eine Flagge.", "виси́т – hängt, von висе́ть."),
]

U = [
    ("bruschatka", "брусча́тка", "das Kopfsteinpflaster", "f", "По брусча́тке иду́т тури́сты.", "Über das Pflaster gehen Touristen.", "по брусча́тке – Dativ, denn по (über, entlang) verlangt ihn. Endung -а → -е."),
    ("budka", "бу́дка", "das Wachhäuschen", "f", "На углу́ стены́ стои́т бу́дка.", "An der Ecke der Mauer steht ein Wachhäuschen.", "на углу́ – bei у́гол endet der Präpositiv auf -у́."),
    ("kolonna", "коло́нна", "die Säule", "f", "У воро́т бе́лые коло́нны.", "Am Tor stehen weiße Säulen.", "у воро́т – Genitiv Mehrzahl ohne Endung: воро́та → воро́т."),
    ("dver", "дверь", "die Tür", "f", "Тяжёлая дверь откры́та.", "Die schwere Tür ist offen.", "дверь ist weiblich: тяжёлая, откры́та."),
    ("nebo", "не́бо", "der Himmel", "n", "Шпиль смо́трит в не́бо.", "Die Spitze zeigt in den Himmel.", "в не́бо – Akkusativ, denn wohin?"),
    ("krysha", "кры́ша", "das Dach", "f", "Кры́ша зелёная.", "Das Dach ist grün.", "кры́ша ist weiblich: зелёная."),
    ("okno", "окно́", "das Fenster", "n", "Окно́ высо́кое и у́зкое.", "Das Fenster ist hoch und schmal.", "окно́ ist sächlich: высо́кое."),
    ("kupol", "ку́пол", "die Kuppel", "m", "За колоко́льней ви́ден ку́пол.", "Hinter dem Glockenturm sieht man eine Kuppel.", "за колоко́льней – Instrumental, denn за (hinter) bei „wo?“."),
    ("krest", "крест", "das Kreuz", "m", "На ку́поле крест.", "Auf der Kuppel ist ein Kreuz.", "на ку́поле – Präpositiv, denn wo?"),
    ("kolokola", "колокола́", "die Glocken", "pl", "Колокола́ звоня́т.", "Die Glocken läuten.", "Einzahl: ко́локол. Mehrzahl mit -а́: колокола́."),
    ("stupeni", "ступе́ни", "die Stufen", "pl", "Ступе́ни веду́т к две́ри.", "Die Stufen führen zur Tür.", "к две́ри – Dativ, denn к (zu) verlangt ihn."),
    ("tablichka", "табли́чка", "das Schild", "f", "Прочита́й, что напи́сано на табли́чке.", "Lies, was auf dem Schild steht.", "на табли́чке – Präpositiv, denn wo?"),
    ("gaubitsa", "га́убица", "die Haubitze", "f", "Ро́вно в по́лдень стреля́ет га́убица.", "Punkt zwölf schießt die Haubitze.", "в по́лдень – Akkusativ, denn wann? га́убица ist weiblich."),
    ("koleso", "колесо́", "das Rad", "n", "У пу́шки два колеса́.", "Die Kanone hat zwei Räder.", "два колеса́ – nach два der Genitiv Einzahl."),
    ("pol", "пол", "der Fußboden", "m", "Пол в ка́мере холо́дный.", "Der Boden in der Zelle ist kalt.", "в ка́мере – Präpositiv, denn wo?"),
    ("potolok", "потоло́к", "die Decke", "m", "Потоло́к ни́зкий.", "Die Decke ist niedrig.", "Beim Beugen fällt das zweite о aus: потолка́."),
    ("zamok", "замо́к", "das Schloss", "m", "На две́ри виси́т большо́й замо́к.", "An der Tür hängt ein großes Schloss.", "замо́к (Schloss an der Tür) – за́мок ist eine Burg."),
    ("odeyalo", "одея́ло", "die Decke (zum Zudecken)", "n", "Одея́ло то́нкое.", "Die Decke ist dünn.", "одея́ло ist sächlich: то́нкое."),
    ("podushka", "поду́шка", "das Kissen", "f", "Поду́шка жёсткая.", "Das Kissen ist hart.", "поду́шка ist weiblich: жёсткая."),
    ("stol", "стол", "der Tisch", "m", "На столе́ кни́га и кру́жка.", "Auf dem Tisch sind ein Buch und ein Becher.", "на столе́ – Präpositiv, denn wo? Die Betonung wandert: стол → на столе́."),
    ("taburetka", "табуре́тка", "der Hocker", "f", "Ареста́нт сиди́т на табуре́тке.", "Der Häftling sitzt auf dem Hocker.", "на табуре́тке – Präpositiv, denn wo?"),
    ("kniga", "кни́га", "das Buch", "f", "Кни́га лежи́т на столе́.", "Das Buch liegt auf dem Tisch.", "лежи́т – liegt, von лежа́ть."),
    ("kruzhka", "кру́жка", "der Becher", "f", "В кру́жке вода́.", "Im Becher ist Wasser.", "в кру́жке – Präpositiv, denn wo?"),
    ("umyvalnik", "умыва́льник", "das Waschbecken", "m", "Умыва́льник о́чень ма́ленький.", "Das Waschbecken ist sehr klein.", "умыва́льник kommt von умыва́ться – sich waschen."),
    ("vedro", "ведро́", "der Eimer", "n", "В углу́ стои́т ведро́.", "In der Ecke steht ein Eimer.", "в углу́ – bei у́гол endet der Präpositiv auf -у́."),
    ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа гори́т и днём.", "Die Lampe brennt auch am Tag.", "днём – am Tag: Instrumental der Zeit, ohne Präposition."),
    ("trava", "трава́", "das Gras", "f", "По траве́ не ходи́ть!", "Den Rasen nicht betreten!", "по траве́ – Dativ, denn по verlangt ihn. Das Verbot steht im Infinitiv."),
    ("derevo", "де́рево", "der Baum", "n", "Под де́ревом прохла́дно.", "Unter dem Baum ist es kühl.", "под де́ревом – Instrumental, denn под (unter) bei „wo?“."),
    ("fonar", "фона́рь", "die Laterne", "m", "Ве́чером гори́т фона́рь.", "Abends brennt die Laterne.", "ве́чером – abends: Instrumental der Zeit."),
    ("skameyka", "скаме́йка", "die Bank", "f", "Дава́й ся́дем на скаме́йку.", "Komm, wir setzen uns auf die Bank.", "на скаме́йку – Akkusativ, denn wohin?"),
    ("gid", "экскурсово́д", "die Fremdenführerin", "m", "Экскурсово́д расска́зывает о кре́пости.", "Die Führerin erzählt von der Festung.", "экскурсово́д bleibt männlich, auch für eine Frau. о кре́пости – Präpositiv."),
    ("masha", "Ма́ша", "Mascha (Tochter)", "f", "Ма́ше во́семь лет.", "Mascha ist acht Jahre alt.", "Ма́ше – Dativ, denn das Alter steht im Dativ."),
    ("kolya", "Ко́ля", "Kolja (Sohn)", "m", "Ко́ле пять лет.", "Kolja ist fünf Jahre alt.", "Ко́ле – Dativ. Ко́ля endet auf -я, ist aber männlich."),
    ("papa", "па́па", "der Papa", "m", "Па́па фотографи́рует пу́шку.", "Papa fotografiert die Kanone.", "пу́шку – Akkusativ, denn was? па́па endet auf -а, ist aber männlich."),
]

_P = dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a")
VOR = dict(gid=dict(x=16.0, z=-10.0, ry=0.3), masha=dict(x=14.6, z=-9.6, ry=0.3), kolya=dict(x=21.6, z=-9.8, ry=-0.2), papa=dict(x=22.9, z=-10.2, ry=-0.2))

ENGEL = dict(x=18.5, z=-3.0, dreh=0.0, neig=0.75)      # weit zurück und hinauf: Turmspitze mit Engel ganz im Bild

RAUM = dict(
    ansicht=dict(bastion=dict(x=10.8, z=-4.5, auf=dict(x=6.5, y=0.5, z=-10.0)), sobor=dict(x=12.0, z=-4.0, auf=dict(x=17.0, y=7.0, z=-28.0)), kolokolnya=dict(x=18.5, z=-4.0, auf=dict(x=18.5, y=12.0, z=-26.0)),
                reka=dict(x=4.0, z=-18.0, auf=dict(x=-7.0, y=1.0, z=-18.0)), dvorets=dict(x=4.0, z=-18.0, auf=dict(x=-7.0, y=3.3, z=-18.0)),
                chasy=dict(x=18.5, z=-8.0, auf=dict(x=18.5, y=12.0, z=-25.0)), orel=dict(x=13.0, z=-18.0, auf=dict(x=1.1, y=6.6, z=-18.0))),
    start=dict(x=19, z=-2.2, dreh=0.0, neig=0.32), boden="bruschatka", himmel=True, helligkeit=1.8, raster=3.0, grenzen=[1.4, -34.6, 38.6, -0.9],
    orte=[dict(ru="Весь двор", de="ganzer Hof"), dict(ru="Собо́р", de="Kathedrale", x=18.5, z=-14.5, dreh=0, neig=0.5), dict(ru="Гробни́цы", de="Zarengräber", x=24.4, z=-20.5, dreh=0.02, neig=-0.1),
          dict(ru="Пу́шка", de="Mittagskanone", x=9.5, z=-4.6, dreh=0.5, neig=-0.1), dict(ru="Воро́та", de="Tor zur Newa", x=10.5, z=-18, dreh=pi / 2, neig=0.12),
          dict(ru="Ка́мера", de="Gefängniszelle", x=28.5, z=-15.3, dreh=-pi / 2, neig=-0.1)],
    spiegel=[19, 2.5, -8],
    figuren=dict(
        gid=dict(name="О́льга Ви́кторовна", stimme="weiblich", frau=True, haar="#7a4a2c", oben="#2f4a6b", hose="#2c3038", **VOR["gid"]),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, **VOR["masha"]),
        kolya=dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, **VOR["kolya"]),
        papa=dict(_P, **VOR["papa"])),
)

WIKI = ["ru.wikipedia: Петропавловская крепость", "https://ru.wikipedia.org/wiki/Петропавловская_крепость"]
BRE = ["Большая российская энциклопедия", "https://bigenc.ru/c/petropavlovskaia-krepost-cacb6e"]
TEL = ["ru.wikipedia: Телушкин", "https://ru.wikipedia.org/wiki/Телушкин,_Пётр"]
TUR = ["ru.wikipedia: Тюрьма Трубецкого бастиона", "https://ru.wikipedia.org/wiki/Тюрьма_Трубецкого_бастиона"]
GAZ = ["gazeta.ru: перезахоронение 2006", "https://www.gazeta.ru/culture/2006/09/22/a_844918.shtml"]
MUS = ["Музей истории Санкт-Петербурга: Полуденный выстрел", "https://spbmuseum.ru/events/ceremony/1816/"]
FON = ["fontanka.ru: Полуденный выстрел", "https://www.fontanka.ru/2025/03/26/75265916/"]
SNOB = ["snob.ru: останки Николая II", "https://snob.ru/selected/entry/98298/"]
KUL = ["culture.ru: крепость, не знавшая сражений", "https://www.culture.ru/materials/111585/krepost-ne-znavshaya-srazheniy"]


def _f(ru, de, richtig, *falsch):
    return (ru, de, richtig, list(falsch))


AM_GRAB = dict(gid=dict(x=22.0, z=-22.6, ry=0.6), masha=dict(x=23.0, z=-23.2, ry=-2.6), kolya=dict(x=26.6, z=-22.8, ry=-2.8), papa=dict(x=27.4, z=-22.2, ry=-0.9))
AM_TOR = dict(gid=dict(x=6.0, z=-20.6, ry=1.3), masha=dict(x=5.4, z=-19.4, ry=1.6), kolya=dict(x=5.6, z=-15.6, ry=1.8), papa=dict(x=6.6, z=-14.8, ry=1.3))
AN_ZELLE = dict(gid=dict(x=29.6, z=-17.2, ry=-0.9), masha=dict(x=32.4, z=-16.6, ry=-1.2), kolya=dict(x=29.8, z=-13.0, ry=-2.2), papa=dict(x=29.0, z=-13.8, ry=-1.8))
AN_PUSHKA = dict(gid=dict(x=4.6, z=-6.2, ry=0.7), masha=dict(x=6.2, z=-5.8, ry=2.9), kolya=dict(x=8.0, z=-6.2, ry=-2.9), papa=dict(x=11.4, z=-8.0, ry=-1.3))

GESCHICHTEN = [
    dict(id="gorod", ru="Го́род начина́ется здесь", de="Die Stadt beginnt hier", zeichen="🏰", thema="1703: eine Insel, eine Festung, eine Stadt", quellen=[BRE, KUL],
         szenen=[
             dict(ru="Мы в Петропа́вловской кре́пости.", de="Wir sind in der Peter-und-Paul-Festung.", wer="gid", blick="sobor", ort=0, figuren=VOR),
             dict(ru="Кре́пость стои́т на За́ячьем о́строве.", de="Die Festung steht auf der Haseninsel.", wer="gid", blick="tablichka"),
             dict(ru="На о́строве живу́т за́йцы?", de="Leben auf der Insel Hasen?", wer="kolya"),
             dict(ru="Тепе́рь здесь бо́льше тури́стов, чем за́йцев.", de="Heute gibt es hier mehr Touristen als Hasen.", wer="gid"),
             dict(ru="Шестна́дцатого ма́я 1703 го́да Пётр основа́л кре́пость.", de="Am 16. Mai 1703 gründete Peter die Festung.", wer="gid", blick="tablichka"),
             dict(ru="Тогда́ шла война́ со Шве́цией.", de="Damals war Krieg mit Schweden.", wer="papa", blick="bastion"),
             dict(ru="Пу́шки должны́ бы́ли защища́ть ре́ку.", de="Die Kanonen sollten den Fluss schützen.", wer="papa", blick="pushka"),
             dict(ru="Пото́м вокру́г кре́пости вы́рос го́род.", de="Später wuchs um die Festung herum eine Stadt.", wer="gid"),
             dict(ru="Поэ́тому э́тот день – день рожде́ния Петербу́рга.", de="Deshalb ist dieser Tag der Geburtstag Petersburgs.", wer="gid"),
             dict(ru="По но́вому календарю́ э́то два́дцать седьмо́е ма́я.", de="Nach dem neuen Kalender ist das der 27. Mai.", wer="gid"),
             dict(ru="У го́рода два дня рожде́ния? Как хорошо́!", de="Die Stadt hat zwei Geburtstage? Wie schön!", wer="masha"),
             dict(ru="Нет, оди́н. Пода́рки то́лько оди́н раз.", de="Nein, einen. Geschenke gibt es nur einmal.", wer="papa"),
         ],
         fragen=[
             _f("Где стои́т кре́пость?", "Wo steht die Festung?", ("На За́ячьем о́строве.", "Auf der Haseninsel."), ("На Васи́льевском о́строве.", "Auf der Wassiljewski-Insel.", "Das ist eine andere Insel. Hör den zweiten Satz."), ("На Кра́сной пло́щади.", "Auf dem Roten Platz.", "Der ist in Moskau.")),
             _f("Когда́ основа́ли кре́пость?", "Wann gründete man die Festung?", ("В 1703 году́.", "Im Jahr 1703."), ("В 1917 году́.", "Im Jahr 1917.", "Da gab es die Stadt schon über zweihundert Jahre."), ("В 1824 году́.", "Im Jahr 1824.", "Viel später. Peter lebte da nicht mehr.")),
             _f("С кем шла война́?", "Mit wem war Krieg?", ("Со Шве́цией.", "Mit Schweden."), ("С Фра́нцией.", "Mit Frankreich.", "Napoleon kam erst 1812."), ("С Кита́ем.", "Mit China.", "Schau nach Norden: Der Gegner war ein Nachbar an der Ostsee.")),
             _f("Что вы́росло вокру́г кре́пости?", "Was wuchs um die Festung?", ("Го́род.", "Eine Stadt."), ("Лес.", "Ein Wald.", "Eher umgekehrt: Sümpfe und Wald machten Platz."), ("Стена́.", "Eine Mauer.", "Die Mauer ist die Festung selbst.")),
         ], ordnen=[5, 6, 8, 9]),
    dict(id="shpil", ru="Челове́к на шпи́ле", de="Der Mann auf der Turmspitze", zeichen="👼", thema="1830: Teluschkin repariert den Engel. Verben: лезть, подня́ться, спусти́ться", quellen=[TEL],
         szenen=[
             dict(ru="Посмотри́те наве́рх! Там а́нгел.", de="Schauen Sie hinauf! Dort ist ein Engel.", wer="gid", blick="angel", ort=ENGEL, figuren=VOR),
             dict(ru="Колоко́льня со шпи́лем – сто два́дцать два ме́тра.", de="Der Glockenturm mit der Spitze misst 122 Meter.", wer="gid", blick="kolokolnya", ort=ENGEL),
             dict(ru="В 1830 году́ а́нгел слома́лся.", de="1830 ging der Engel kaputt.", wer="gid", blick="angel", ort=ENGEL),
             dict(ru="Ве́тер повреди́л крыло́ и крест.", de="Der Wind hatte Flügel und Kreuz beschädigt.", wer="gid", blick="angel", ort=ENGEL),
             dict(ru="Но строи́ть леса́ о́чень до́рого.", de="Aber ein Gerüst zu bauen ist sehr teuer.", wer="papa", blick="shpil", ort=ENGEL),
             dict(ru="Тогда́ пришёл кро́вельщик Пётр Телу́шкин.", de="Da kam der Dachdecker Pjotr Teluschkin.", wer="gid"),
             dict(ru="Он поле́з на шпиль то́лько с верёвками.", de="Er stieg nur mit Seilen auf die Spitze.", wer="gid", blick="shpil", ort=ENGEL),
             dict(ru="Без лесо́в? Ему́ не́ было стра́шно?", de="Ohne Gerüst? Hatte er keine Angst?", wer="masha"),
             dict(ru="Наве́рное, бы́ло. Но он подня́лся.", de="Wahrscheinlich schon. Aber er kam hinauf.", wer="gid", blick="angel", ort=ENGEL),
             dict(ru="Он почини́л а́нгела и крест.", de="Er reparierte den Engel und das Kreuz.", wer="gid", blick="krest"),
             dict(ru="Пото́м он споко́йно спусти́лся на зе́млю.", de="Dann stieg er ruhig wieder zur Erde hinunter.", wer="gid", ort=ENGEL),
             dict(ru="Я то́же хочу́ наве́рх!", de="Ich will auch hinauf!", wer="kolya", blick="shpil", ort=ENGEL),
             dict(ru="Снача́ла научи́сь ле́зть на стул.", de="Lerne erst einmal, auf einen Stuhl zu klettern.", wer="papa"),
         ],
         fragen=[
             _f("Что слома́лось?", "Was ging kaputt?", ("А́нгел на шпи́ле.", "Der Engel auf der Spitze."), ("Часы́ на колоко́льне.", "Die Uhr am Glockenturm.", "Von der Uhr ist keine Rede."), ("Пу́шка на бастио́не.", "Die Kanone auf der Bastion.", "Es geht um etwas ganz oben.")),
             _f("Кто тако́й Телу́шкин?", "Wer ist Teluschkin?", ("Кро́вельщик.", "Ein Dachdecker."), ("Царь.", "Ein Zar.", "Er arbeitete mit den Händen, hoch oben auf Dächern."), ("Звона́рь.", "Ein Glöckner.", "Er läutete keine Glocken. Er reparierte.")),
             _f("Как он поле́з на шпиль?", "Wie stieg er auf die Spitze?", ("То́лько с верёвками.", "Nur mit Seilen."), ("По леса́м.", "Über ein Gerüst.", "Ein Gerüst wäre zu teuer gewesen."), ("На ли́фте.", "Mit dem Aufzug.", "1830 gab es dort keinen Aufzug.")),
             _f("Что он почини́л?", "Was reparierte er?", ("А́нгела и крест.", "Den Engel und das Kreuz."), ("Кры́шу и окно́.", "Das Dach und ein Fenster.", "Dächer sind sein Beruf, aber hier ging es um etwas Goldenes."), ("Колокола́.", "Die Glocken.", "Die Glocken hängen im Turm, nicht auf der Spitze.")),
         ], ordnen=[3, 6, 7, 10, 11]),
    dict(id="tsari", ru="Где лежа́т цари́?", de="Wo liegen die Zaren?", zeichen="👑", thema="Die Gräber in der Kathedrale: хорони́ть, похорони́ли", quellen=[WIKI, GAZ, SNOB],
         szenen=[
             dict(ru="Трези́ни стро́ил э́тот собо́р два́дцать оди́н год.", de="Trezzini baute an dieser Kathedrale einundzwanzig Jahre.", wer="gid", blick="sobor", ort=1, figuren=AM_GRAB),
             dict(ru="Собо́р освяти́ли в 1733 году́.", de="Die Kathedrale weihte man 1733.", wer="gid", blick="sobor", ort=1),
             dict(ru="Здесь хорони́ли ру́сских царе́й и цари́ц.", de="Hier bestattete man die russischen Zaren und Zarinnen.", wer="gid", blick="grobnitsa", ort=2),
             dict(ru="Пе́рвым был сам Пётр.", de="Der erste war Peter selbst.", wer="gid", blick="grobnitsa", ort=2),
             dict(ru="Почти́ все по́сле него́ то́же лежа́т здесь.", de="Fast alle nach ihm liegen auch hier.", wer="gid", blick="grobnitsa", ort=2),
             dict(ru="Гробни́цы бе́лые, с золоты́ми креста́ми.", de="Die Grabmäler sind weiß, mit goldenen Kreuzen.", wer="masha", blick="grobnitsa", ort=2),
             dict(ru="А после́дний царь?", de="Und der letzte Zar?", wer="papa", ort=2),
             dict(ru="Никола́я Второ́го уби́ли в 1918 году́.", de="Nikolaus den Zweiten tötete man 1918.", wer="gid", blick="tablichka", ort=2),
             dict(ru="Здесь его́ и семью́ похорони́ли в 1998 году́.", de="Hier setzte man ihn und die Familie 1998 bei.", wer="gid", blick="grobnitsa", ort=2),
             dict(ru="Че́рез во́семьдесят лет.", de="Achtzig Jahre später.", wer="papa", ort=2),
             dict(ru="Да. Его́ мать перевезли́ из Да́нии в 2006 году́.", de="Ja. Seine Mutter überführte man 2006 aus Dänemark.", wer="gid", blick="krest", ort=2),
             dict(ru="Никола́й Второ́й лежи́т не ря́дом с Петро́м.", de="Nikolaus der Zweite liegt nicht neben Peter.", wer="gid", blick="grobnitsa", ort=2),
             dict(ru="Его́ моги́ла в отде́льном приде́ле, Екатери́нинском.", de="Sein Grab ist in einem eigenen Nebenraum, der Katharinen-Kapelle.", wer="gid", blick="tablichka", ort=2),
         ],
         fragen=[
             _f("Кого́ хорони́ли в собо́ре?", "Wen bestattete man in der Kathedrale?", ("Царе́й и цари́ц.", "Zaren und Zarinnen."), ("Матро́сов.", "Matrosen.", "In dieser Kirche ruhen die Herrscher."), ("Архите́кторов.", "Architekten.", "Trezzini baute sie nur.")),
             _f("Кто был пе́рвым?", "Wer war der erste?", ("Пётр Пе́рвый.", "Peter der Erste."), ("Никола́й Второ́й.", "Nikolaus der Zweite.", "Er war der letzte, nicht der erste."), ("Трези́ни.", "Trezzini.", "Das ist der Architekt.")),
             _f("Когда́ похорони́ли семью́ после́днего царя́?", "Wann setzte man die Familie des letzten Zaren bei?", ("В 1998 году́.", "Im Jahr 1998."), ("В 1918 году́.", "Im Jahr 1918.", "In diesem Jahr starben sie. Die Beisetzung kam viel später."), ("В 1733 году́.", "Im Jahr 1733.", "Da weihte man die Kathedrale.")),
             _f("Отку́да перевезли́ мать царя́?", "Woher überführte man die Mutter des Zaren?", ("Из Да́нии.", "Aus Dänemark."), ("Из Москвы́.", "Aus Moskau.", "Sie war eine dänische Prinzessin."), ("Из Шве́ции.", "Aus Schweden.", "Nicht ganz: ein anderes Land im Norden.")),
         ], ordnen=[2, 4, 8, 9, 11]),
    dict(id="uzniki", ru="За решёткой", de="Hinter Gittern", zeichen="⛓️", thema="Die Festung als Gefängnis: сиде́ть в тюрьме́", quellen=[TUR, WIKI],
         szenen=[
             dict(ru="Кре́пость никогда́ не воева́ла.", de="Die Festung hat nie gekämpft.", wer="gid", blick="stena", ort=5, figuren=AN_ZELLE),
             dict(ru="Зато́ она́ мно́го лет была́ тюрьмо́й.", de="Dafür war sie viele Jahre ein Gefängnis.", wer="gid", blick="kamera", ort=5),
             dict(ru="В 1718 году́ здесь сиде́л сын Петра́ Алексе́й.", de="1718 saß hier Peters Sohn Alexej ein.", wer="gid", blick="kamera", ort=5),
             dict(ru="Тюрьму́ в Трубецко́м бастио́не постро́или в 1872 году́.", de="Das Gefängnis in der Trubezkoi-Bastion baute man 1872.", wer="gid", blick="bastion", ort=5),
             dict(ru="Здесь сиде́ли бо́лее полу́тора ты́сяч челове́к.", de="Hier saßen mehr als anderthalbtausend Menschen ein.", wer="gid", blick="kamera", ort=5),
             dict(ru="Наприме́р, писа́тель Го́рький и Тро́цкий.", de="Zum Beispiel der Schriftsteller Gorki und Trotzki.", wer="papa", blick="tablichka", ort=5),
             dict(ru="Посмотри́: ко́йка, стол и ма́ленькое окно́.", de="Schau: ein Bett, ein Tisch und ein kleines Fenster.", wer="masha", blick="koyka", ort=5),
             dict(ru="Окно́ так высоко́! Ничего́ не ви́дно.", de="Das Fenster ist so hoch! Man sieht nichts.", wer="kolya", blick="reshotka", ort=5),
             dict(ru="Так и должно́ бы́ло быть.", de="So sollte es auch sein.", wer="gid", blick="reshotka", ort=5),
             dict(ru="С 1924 го́да здесь музе́й.", de="Seit 1924 ist hier ein Museum.", wer="gid", blick="tablichka", ort=5),
             dict(ru="Тепе́рь дверь всегда́ откры́та.", de="Jetzt ist die Tür immer offen.", wer="gid", blick="dver", ort=5),
             dict(ru="Ко́ля, выходи́! Музе́й закрыва́ется.", de="Kolja, komm raus! Das Museum schließt.", wer="papa", ort=5),
         ],
         fragen=[
             _f("Чем была́ кре́пость?", "Was war die Festung?", ("Тюрьмо́й.", "Ein Gefängnis."), ("Ры́нком.", "Ein Markt.", "Hinter diesen Gittern wurde nichts verkauft."), ("Теа́тром.", "Ein Theater.", "Hör den zweiten Satz noch einmal.")),
             _f("Кто здесь сиде́л?", "Wer saß hier ein?", ("Писа́тель Го́рький.", "Der Schriftsteller Gorki."), ("Писа́тель Че́хов.", "Der Schriftsteller Tschechow.", "Er kommt nicht vor."), ("Архите́ктор Трези́ни.", "Der Architekt Trezzini.", "Er baute die Kathedrale.")),
             _f("Что есть в ка́мере?", "Was gibt es in der Zelle?", ("Ко́йка и стол.", "Ein Bett und ein Tisch."), ("Дива́н и телеви́зор.", "Ein Sofa und ein Fernseher.", "Eine Zelle ist keine Wohnstube."), ("Ковёр и пиани́но.", "Ein Teppich und ein Klavier.", "So gemütlich war es nicht.")),
             _f("С како́го го́да здесь музе́й?", "Seit welchem Jahr ist hier ein Museum?", ("С 1924 го́да.", "Seit 1924."), ("С 1718 го́да.", "Seit 1718.", "Da saß Alexej ein."), ("С 1872 го́да.", "Seit 1872.", "Da baute man das Gefängnis.")),
         ], ordnen=[3, 4, 10, 11]),
    dict(id="polden", ru="По́лдень!", de="Zwölf Uhr!", zeichen="💥", thema="Der Mittagsschuss: Uhrzeiten", quellen=[WIKI, MUS, FON],
         szenen=[
             dict(ru="Кото́рый час?", de="Wie spät ist es?", wer="papa", blick="chasy", ort=1, figuren=AN_PUSHKA),
             dict(ru="Без пяти́ двена́дцать.", de="Fünf vor zwölf.", wer="masha", blick="chasy", ort=1),
             dict(ru="Идём скоре́е на бастио́н!", de="Gehen wir schnell auf die Bastion!", wer="gid", blick="bastion", ort=3),
             dict(ru="Ка́ждый день в двена́дцать стреля́ет га́убица.", de="Jeden Tag um zwölf schießt eine Haubitze.", wer="gid", blick="gaubitsa", ort=3),
             dict(ru="А э́та пу́шка стари́нная, она́ не стреля́ет.", de="Und diese Kanone ist historisch, sie schießt nicht.", wer="gid", blick="pushka", ort=3),
             dict(ru="Так сно́ва де́лают с 1957 го́да.", de="So macht man es wieder seit 1957.", wer="gid", blick="tablichka", ort=3),
             dict(ru="По тради́ции стреля́ют с Нары́шкинского бастио́на.", de="Traditionell schießt man von der Naryschkin-Bastion.", wer="gid", blick="bastion", ort=3),
             dict(ru="Иногда́ из-за ремо́нта стреля́ют с друго́го бастио́на.", de="Manchmal schießt man wegen Reparaturen von einer anderen Bastion.", wer="gid", blick="bastion", ort=3),
             dict(ru="А ядро́ лети́т в го́род?", de="Und fliegt die Kugel in die Stadt?", wer="kolya", blick="yadro", ort=3),
             dict(ru="Нет, стреля́ют холосты́ми.", de="Nein, man schießt mit Platzpatronen.", wer="gid", blick="gaubitsa", ort=3),
             dict(ru="Пригото́вьтесь! Закро́йте у́ши!", de="Macht euch bereit! Haltet euch die Ohren zu!", wer="gid", blick="gaubitsa", ort=3),
             dict(ru="Ба-бах! Ой, как гро́мко!", de="Rumms! Oh, wie laut!", wer="masha", blick="gaubitsa", ort=3),
             dict(ru="Прове́рьте часы́: ро́вно двена́дцать.", de="Stellen Sie Ihre Uhr: genau zwölf.", wer="gid", blick="chasy", ort=1),
         ],
         fragen=[
             _f("Когда́ стреля́ет га́убица?", "Wann schießt die Haubitze?", ("В по́лдень.", "Um zwölf Uhr mittags."), ("В по́лночь.", "Um Mitternacht.", "Dann schlafen die Leute. Es geht um den Mittag."), ("Ра́но у́тром.", "Früh am Morgen.", "Hör auf die Uhrzeit.")),
             _f("Как ча́сто стреля́ют?", "Wie oft schießt man?", ("Ка́ждый день.", "Jeden Tag."), ("Раз в год.", "Einmal im Jahr.", "Die Stadt stellt danach ihre Uhren."), ("То́лько зимо́й.", "Nur im Winter.", "Die Kanone kennt keine Jahreszeit.")),
             _f("Что сто́ит сде́лать пе́ред вы́стрелом?", "Was sollte man vor dem Schuss tun?", ("Закры́ть у́ши.", "Sich die Ohren zuhalten."), ("Закры́ть воро́та.", "Das Tor schließen.", "Es geht um etwas am Kopf."), ("Откры́ть зонт.", "Den Schirm öffnen.", "Es regnet nichts herunter.")),
             _f("Лети́т ли ядро́ в го́род?", "Fliegt eine Kugel in die Stadt?", ("Нет, стреля́ют холосты́ми.", "Nein, man schießt mit Platzpatronen."), ("Да, в ре́ку.", "Ja, in den Fluss.", "Es fliegt gar nichts."), ("Да, ка́ждый день.", "Ja, jeden Tag.", "Das wäre gefährlich. Hör die Antwort der Führerin.")),
         ], ordnen=[2, 3, 11, 12, 13]),
]


def _a(ru, de, ziel, hinweis, danach, **falsch):
    d = dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach)
    if falsch:
        d["falsch"] = falsch
    return d


AUFTRAG = dict(stufe="Rallye durch die Festung", titel="Зада́ния в кре́пости", text="Die Führerin stellt Aufgaben. Hör zu und tippe an, was gemeint ist. Der Knopf „Hinführen“ hilft.", runde=8, aufgaben=[
    _a("Найди́ а́нгела.", "Finde den Engel.", "angel", "Ganz oben auf der goldenen Spitze.", ("Вот он, высоко́ в не́бе.", "Da ist er, hoch am Himmel."), shpil="Das ist die Spitze. Schau noch höher.", krest="Das ist ein Kreuz. Der Engel ist auf der höchsten Spitze."),
    _a("Покажи́, отку́да стреля́ют в по́лдень.", "Zeig, woraus man um zwölf schießt.", "gaubitsa", "Grün, auf der Granitplatte hinter der alten Kanone.", ("Ба-бах!", "Rumms!"), bastion="Das ist die Bastion. Gesucht ist das Geschütz darauf.", pushka="Das ist die alte Kanone, ein historisches Stück. Geschossen wird mit der grünen Haubitze."),
    _a("Где лежи́т Пётр Пе́рвый?", "Wo liegt Peter der Erste?", "grobnitsa", "Rechts an der Kathedrale, weiß mit goldenem Kreuz.", ("Да, э́то гробни́ца царя́.", "Ja, das ist das Grab des Zaren."), tablichka="Das ist nur das Schild. Tippe auf das Grabmal selbst."),
    _a("Ско́лько вре́мени? Найди́ часы́.", "Wie spät ist es? Finde die Uhr.", "chasy", "Am Glockenturm, schwarz mit goldenen Zahlen.", ("Без пяти́ двена́дцать.", "Fünf vor zwölf."), kolokola="Das sind die Glocken. Die Uhr ist darunter."),
    _a("Где вы́ход к реке́?", "Wo ist der Ausgang zum Fluss?", "vorota", "In der linken Mauer.", ("Пра́вильно, э́ти воро́та веду́т к Неве́.", "Richtig, dieses Tor führt zur Newa."), dver="Das ist eine Tür. Gesucht ist das große Tor."),
    _a("Кто сиди́т над воро́тами?", "Wer sitzt über dem Tor?", "orel", "Ein Vogel mit zwei Köpfen.", ("Э́то двугла́вый орёл.", "Das ist der Doppeladler."), angel="Der Engel ist auf der Turmspitze."),
    _a("Покажи́ Зи́мний дворе́ц.", "Zeig den Winterpalast.", "dvorets", "Durch das Tor, am anderen Ufer.", ("Да, там тепе́рь Эрмита́ж.", "Ja, dort ist heute die Eremitage."), reka="Das ist der Fluss. Der Palast steht dahinter."),
    _a("Где спал ареста́нт?", "Wo schlief der Häftling?", "koyka", "In der offenen Zelle rechts.", ("На жёсткой ко́йке.", "Auf einem harten Bett."), odeyalo="Das ist nur die Decke. Gesucht ist das Bett.", kamera="Das ist die ganze Zelle. Geh hinein."),
    _a("Что на окне́ ка́меры?", "Was ist am Fenster der Zelle?", "reshotka", "Schwarze Stäbe, hoch oben.", ("Ве́рно, решётка.", "Richtig, ein Gitter."), okno="Das ist das Fenster. Tippe auf die Stäbe davor."),
    _a("Где ареста́нт умыва́лся?", "Wo wusch sich der Häftling?", "umyvalnik", "In der Zelle an der rechten Wand.", ("Холо́дной водо́й.", "Mit kaltem Wasser."), vedro="Das ist der Eimer. Gesucht ist das Becken."),
    _a("Покажи́ ядро́.", "Zeig eine Kanonenkugel.", "yadro", "Ein schwarzer Stapel neben der Kanone.", ("Не поднима́й! Тяжёлое.", "Nicht hochheben! Schwer."), koleso="Das ist ein Rad."),
    _a("Что виси́т на ма́чте?", "Was hängt am Mast?", "flag", "Weiß, blau, rot.", ("Э́то росси́йский флаг.", "Das ist die russische Flagge."), fonar="Das ist eine Laterne."),
    _a("Мы уста́ли. Где мо́жно посиде́ть?", "Wir sind müde. Wo kann man sitzen?", "skameyka", "Am Rand des Rasens.", ("Дава́й отдохнём.", "Ruhen wir uns aus."), taburetka="Der Hocker steht in der Zelle. Draußen gibt es etwas Bequemeres."),
    _a("Найди́ колоко́льню.", "Finde den Glockenturm.", "kolokolnya", "Der hohe gelbe Turm.", ("Отли́чно!", "Ausgezeichnet!"), sobor="Das ist das Kirchenschiff. Gesucht ist der Turm."),
])


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="wann", titel="Wann? Jahr und Uhrzeit", zeichen="🕛", art="luecke", runde=8, regel="<p><b>в</b> + Jahr: в ты́сяча … <b>году́</b> (Präpositiv). <b>в</b> + Uhrzeit: в двена́дцать <b>часо́в</b> (Akkusativ). <b>с</b> + Genitiv: seit – с 1924 <b>го́да</b>.</p>", aufgaben=[
        _l("Пётр основа́л кре́пость в 1703 …", "Peter gründete die Festung im Jahr 1703.", "году́", "Präpositiv, denn wann? в … году́.", ("год", "das Jahr", "Nach в braucht die Jahreszahl den Präpositiv, nicht den Nominativ."), ("го́да", "des Jahres", "Genitiv steht nach с (seit) oder beim Datum: 16 ма́я 1703 го́да.")),
        _l("С 1924 … здесь музе́й.", "Seit 1924 ist hier ein Museum.", "го́да", "Genitiv, denn с (seit) verlangt ihn.", ("году́", "im Jahr", "в … году́ heißt „im Jahr“. с verlangt den Genitiv."), ("год", "das Jahr", "с verlangt den Genitiv, also -а.")),
        _l("Га́убица стреля́ет в двена́дцать …", "Die Haubitze schießt um zwölf Uhr.", "часо́в", "Genitiv Mehrzahl nach двена́дцать, denn ab fünf.", ("часа́", "Stunden (nach 2–4)", "часа́ steht nach два, три, четы́ре."), ("часы́", "die Uhr", "часы́ ist der Gegenstand. Nach двена́дцать steht часо́в."), blick="gaubitsa"),
        _l("Обе́д у нас в два …", "Mittagessen ist bei uns um zwei Uhr.", "часа́", "Genitiv Einzahl nach два, denn два–четы́ре.", ("часо́в", "Stunden (ab 5)", "Nach два steht die Einzahl: часа́."), ("час", "eine Stunde", "Nach два steht der Genitiv: часа́.")),
        _l("Встре́тимся … по́лдень.", "Treffen wir uns um zwölf Uhr mittags.", "в", "в + Akkusativ, denn wann?", ("на", "auf", "Bei Uhrzeiten und по́лдень steht в."), ("с", "seit", "с heißt „seit“ oder „ab“, mit Genitiv: с полу́дня.")),
        _l("Шестна́дцатого … 1703 го́да.", "Am 16. Mai 1703.", "ма́я", "Genitiv, denn beim Datum steht der Monat im Genitiv.", ("май", "der Mai", "Im Datum steht der Monat im Genitiv: ма́я."), ("в ма́е", "im Mai", "Mit Tageszahl steht kein в: шестна́дцатого ма́я.")),
        _l("Гробни́цы нахо́дятся в …", "Die Grabmäler befinden sich in der Kathedrale.", "собо́ре", "Präpositiv, denn wo? Endung -е.", ("собо́р", "die Kathedrale (hinein/Grundform)", "Bei „wo?“ steht nach в der Präpositiv."), ("собо́ру", "der Kathedrale", "Das ist der Dativ. Gefragt ist „wo?“."), blick="sobor"),
        _l("Пу́шка смо́трит на …", "Die Kanone zeigt auf den Fluss.", "ре́ку", "Akkusativ, denn wohin? Endung -а → -у.", ("реке́", "dem Fluss (wo?)", "на реке́ heißt „auf dem Fluss“. Hier ist die Richtung gemeint."), ("река́", "der Fluss (Grundform)", "Nach на braucht man einen Fall, hier den Akkusativ."), blick="pushka"),
        _l("… стреля́ют из пу́шки.", "Jeden Tag schießt man mit der Kanone.", "Ка́ждый день", "Akkusativ der Zeit ohne Präposition: jeden Tag.", ("Ка́ждого дня", "jedes Tages", "Kein Genitiv: „jeden Tag“ steht im Akkusativ."), ("В ка́ждый день", "in jedem Tag", "Ohne Präposition: ка́ждый день.")),
    ]),
    dict(id="saetze", titel="Die Festung in Sätzen", zeichen="🧩", art="bauen", runde=7, regel="<p>Lege den Satz aus den Wörtern. Oft steht vorn, <b>wann</b> oder <b>wo</b> etwas ist.</p><p>„<b>man</b>“: Mehrzahl ohne они́ – постро́или, стреля́ют.</p>", aufgaben=[
        dict(ru="Пётр основа́л кре́пость в 1703 году́.", de="Peter gründete die Festung 1703.", dazu=["год"], auch=["В 1703 году́ Пётр основа́л кре́пость."], erkl="кре́пость – Akkusativ, denn was gründete er? в … году́ – Präpositiv."),
        dict(ru="Ка́ждый день в по́лдень стреля́ет га́убица.", de="Jeden Tag um zwölf schießt die Haubitze.", dazu=["га́убицу"], auch=["В по́лдень ка́ждый день стреля́ет га́убица.", "Га́убица стреля́ет ка́ждый день в по́лдень."], erkl="га́убица – Nominativ, denn wer schießt?"),
        dict(ru="Над собо́ром лета́ет золото́й а́нгел.", de="Über der Kathedrale schwebt ein goldener Engel.", dazu=["собо́р"], auch=["Золото́й а́нгел лета́ет над собо́ром."], erkl="над собо́ром – Instrumental, denn над (über) bei „wo?“."),
        dict(ru="Царе́й хорони́ли в собо́ре.", de="Die Zaren bestattete man in der Kathedrale.", dazu=["цари́"], auch=["В собо́ре хорони́ли царе́й."], erkl="царе́й – Akkusativ Mehrzahl (wie Genitiv, denn Personen). хорони́ли ohne они́: „man bestattete“."),
        dict(ru="В ка́мере стоя́т ко́йка и стол.", de="In der Zelle stehen ein Bett und ein Tisch.", dazu=["ко́йку"], auch=["Ко́йка и стол стоя́т в ка́мере."], erkl="в ка́мере – Präpositiv, denn wo? Zwei Dinge: стоя́т."),
        dict(ru="Воро́та веду́т к реке́.", de="Das Tor führt zum Fluss.", dazu=["ре́ку"], auch=["К реке́ веду́т воро́та."], erkl="к реке́ – Dativ, denn к (zu) verlangt ihn."),
        dict(ru="Телу́шкин поле́з на шпиль без лесо́в.", de="Teluschkin stieg ohne Gerüst auf die Spitze.", dazu=["леса́"], namen=["Телу́шкин"], auch=["Без лесо́в Телу́шкин поле́з на шпиль."], erkl="на шпиль – Akkusativ, denn wohin? без лесо́в – Genitiv, denn без (ohne) verlangt ihn."),
    ]),
    dict(id="paare", titel="Wörter rund um die Festung", zeichen="🗝️", art="paare", runde=3, regel="<p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Die Bauten", paare=[["кре́пость", "die Festung"], ["собо́р", "die Kathedrale"], ["тюрьма́", "das Gefängnis"], ["бастио́н", "die Bastion"], ["о́стров", "die Insel"]]),
        dict(titel="Was man tut", paare=[["стреля́ть", "schießen"], ["хорони́ть", "bestatten"], ["лезть", "klettern"], ["чини́ть", "reparieren"], ["защища́ть", "schützen"]]),
        dict(titel="Zeit", paare=[["по́лдень", "der Mittag"], ["по́лночь", "die Mitternacht"], ["год", "das Jahr"], ["век", "das Jahrhundert"], ["ро́вно", "genau, punkt"]]),
    ]),
]
