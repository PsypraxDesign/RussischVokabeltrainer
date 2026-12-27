"""Basilius-Kathedrale (außen): Wörter, Drumherum, Raum, sieben Lektionen (Bau, der heilige Narr, Orthodoxie, Kirchenspaltung, Kirche und Staat früher/sowjetisch/heute), Aufträge, Übungen.
Grammatik: Reihenfolge und Zeit, „man“-Sätze (Mehrzahl ohne они́), Farben. Raum: haus_blender/khram.py · Fakten: haus_blender/kreml_quellen.md · python -X utf8 werkzeuge/haus_inhalt.py khram"""
from math import pi

ZIMMER = dict(titel=("Храм Васи́лия Блаже́нного", "Die Basilius-Kathedrale"), praep="у", hin=("Я иду́ к хра́му.", "Ich gehe zur Kathedrale."),
              laden="Die Kuppeln werden gedreht und gemustert …", farbe="#3f7a55", nebenan=["khram_vnutri", "kreml"],
              hinweis="Du stehst vor der bekanntesten Kirche Russlands. Tippe alles an: Jedes Ding hat einen Namen. Geh auch links und rechts um die Kathedrale herum.")

W = [
    ("khram", "храм", "die Kirche (das Gotteshaus)", "m", "Э́тот храм зна́ет весь мир.", "Diese Kirche kennt die ganze Welt.", "храм – Akkusativ, denn was kennt sie? весь мир – Nominativ, denn wer kennt sie? храм klingt feierlicher als це́рковь."),
    ("kupol", "ку́пол", "die Kuppel", "m", "Ка́ждый ку́пол друго́й.", "Jede Kuppel ist anders.", "ка́ждый, друго́й – männlich, denn ку́пол ist männlich. Mehrzahl: купола́."),
    ("krest", "крест", "das Kreuz", "m", "На ку́поле золото́й крест.", "Auf der Kuppel ist ein goldenes Kreuz.", "на ку́поле – Präpositiv, denn wo? Endung -е."),
    ("shatyor", "шатёр", "das Zeltdach", "m", "В це́нтре высо́кий шатёр.", "In der Mitte ist ein hohes Zeltdach.", "в це́нтре – Präpositiv, denn wo? шатёр heißt auch das große Zelt. Mehrzahl: шатры́."),
    ("glavka", "гла́вка", "die kleine Kuppel", "f", "На шатре́ золота́я гла́вка.", "Auf dem Zeltdach ist eine kleine goldene Kuppel.", "на шатре́ – Präpositiv, denn wo? Das ё fällt aus: шатёр → на шатре́. гла́вка ist wörtlich „Köpfchen“."),
    ("kokoshnik", "коко́шник", "der Zierbogen", "m", "Коко́шник похо́ж на же́нский головно́й убо́р.", "Der Zierbogen ähnelt einem Frauenkopfschmuck.", "похо́ж на – ähnlich wie, mit Akkusativ. коко́шник ist eigentlich ein russischer Kopfschmuck."),
    ("galereya", "галере́я", "die Galerie (der Umgang)", "f", "Галере́я идёт вокру́г хра́ма.", "Die Galerie führt um die Kirche herum.", "вокру́г хра́ма – Genitiv, denn вокру́г (um … herum) verlangt ihn. Endung -а."),
    ("pridel", "приде́л", "die Seitenkapelle", "m", "В э́том приде́ле моги́ла Васи́лия.", "In dieser Kapelle ist das Grab von Wassili.", "в э́том приде́ле – Präpositiv, denn wo? Васи́лия – Genitiv, denn wessen Grab?"),
    ("kolokolnya", "колоко́льня", "der Glockenturm", "f", "Колоко́льня стои́т отде́льно.", "Der Glockenturm steht für sich.", "Im Russischen weiblich: э́та колоко́льня."),
    ("kryltso", "крыльцо́", "der Treppenvorbau", "n", "Во вре́мя дождя́ мы стои́м на крыльце́.", "Bei Regen stehen wir im Treppenvorbau.", "на крыльце́ – Präpositiv, denn wo? во вре́мя дождя́ – Genitiv, denn во вре́мя (während) verlangt ihn."),
    ("pamyatnik", "па́мятник", "das Denkmal", "m", "Э́то па́мятник Ми́нину и Пожа́рскому.", "Das ist das Denkmal für Minin und Poscharski.", "Ми́нину и Пожа́рскому – Dativ, denn wem gilt das Denkmal? Sie führten 1612 die Befreiung Moskaus an."),
    ("lobnoye", "Ло́бное ме́сто", "die Steintribüne (Lobnoje Mesto)", "n", "На Ло́бном ме́сте чита́ли ука́зы царя́.", "Auf der Steintribüne verlas man die Erlasse des Zaren.", "на Ло́бном ме́сте – Präpositiv, denn wo? чита́ли ohne они́ heißt „man las“."),
    ("kassa", "ка́сса", "die Kasse", "f", "Биле́ты продаю́т в ка́ссе.", "Karten verkauft man an der Kasse.", "в ка́ссе – Präpositiv, denn wo? продаю́т ohne они́ heißt „man verkauft“."),
    ("dver", "дверь", "die Tür", "f", "За две́рью у́зкая ле́стница.", "Hinter der Tür ist eine schmale Treppe.", "за две́рью – Instrumental, denn за (hinter) bei „wo?“. Weiblich auf -ь: Endung -ью."),
    ("uzor", "узо́р", "das Muster", "m", "На сте́нах я́ркие узо́ры.", "An den Wänden sind bunte Muster.", "на сте́нах – Präpositiv Mehrzahl, denn wo? Endung -ах. Die bunten Muster kamen erst im 17. Jahrhundert dazu."),
    ("bashnya", "ба́шня", "der Turm", "f", "Спра́ва стои́т Спа́сская ба́шня.", "Rechts steht der Erlöserturm.", "спра́ва – rechts, auf die Frage wo? ба́шня ist weiblich: Спа́сская."),
]

U = [
    ("mostovaya", "брусча́тка", "das Kopfsteinpflaster", "f", "По брусча́тке иду́т тури́сты.", "Über das Pflaster gehen Touristen.", "по брусча́тке – Dativ, denn по (über, entlang) verlangt ihn. Endung -а → -е."),
    ("nebo", "не́бо", "der Himmel", "n", "Ку́пол смо́трит в не́бо.", "Die Kuppel blickt in den Himmel.", "в не́бо – Akkusativ, denn wohin? Sächlich: wie im Nominativ."),
    ("okno", "окно́", "das Fenster", "n", "В окне́ гори́т свет.", "Im Fenster brennt Licht.", "в окне́ – Präpositiv, denn wo? Endung -о → -е́."),
    ("baraban", "бараба́н", "der Kuppelturm (die Trommel)", "m", "Под ку́полом бараба́н с о́кнами.", "Unter der Kuppel ist die Trommel mit Fenstern.", "под ку́полом – Instrumental, denn под (unter) bei „wo?“. с о́кнами – Instrumental Mehrzahl, denn mit."),
    ("krysha", "кры́ша", "das Dach", "f", "Кры́ша зелёная.", "Das Dach ist grün.", "кры́ша ist weiblich: зелёная."),
    ("kolokola", "колокола́", "die Glocken", "pl", "Колокола́ зову́т на слу́жбу.", "Die Glocken rufen zum Gottesdienst.", "на слу́жбу – Akkusativ, denn wohin? Endung -а → -у."),
    ("postament", "постаме́нт", "der Sockel", "m", "Постаме́нт из грани́та.", "Der Sockel ist aus Granit.", "из грани́та – Genitiv, denn из (aus) verlangt ihn. Endung -а."),
    ("nadpis", "на́дпись", "die Inschrift", "f", "Прочита́йте на́дпись на па́мятнике.", "Lesen Sie die Inschrift am Denkmal.", "на́дпись – Akkusativ, denn was? Weiblich auf -ь: unverändert. РОССІЯ mit І ist die alte Schreibung vor 1918."),
    ("reshotka", "решётка", "das Gitter", "f", "Решётка закры́та.", "Das Gitter ist geschlossen.", "закры́та – Kurzform, weiblich: ist geschlossen."),
    ("stena", "стена́", "die Mauer", "f", "За стено́й Кремль.", "Hinter der Mauer ist der Kreml.", "за стено́й – Instrumental, denn за (hinter) bei „wo?“. Endung -а́ → -о́й."),
    ("zubtsy", "зубцы́", "die Zinnen", "pl", "На стене́ зубцы́.", "Auf der Mauer sind Zinnen.", "на стене́ – Präpositiv, denn wo? Einzahl: зубе́ц."),
    ("kuranty", "кура́нты", "die Turmuhr", "pl", "Кура́нты пока́зывают три часа́.", "Die Turmuhr zeigt drei Uhr.", "кура́нты gibt es nur in der Mehrzahl. Nach три steht der Genitiv Einzahl: часа́."),
    ("zvezda", "звезда́", "der Stern", "f", "Звезда́ на ба́шне из руби́нового стекла́.", "Der Stern auf dem Turm ist aus Rubinglas.", "из стекла́ – Genitiv, denn из (aus) verlangt ihn. Endung -о́ → -а́."),
    ("derevo", "де́рево", "der Baum", "n", "Под де́ревом прохла́дно.", "Unter dem Baum ist es kühl.", "под де́ревом – Instrumental, denn под (unter) bei „wo?“. Endung -о → -ом."),
    ("fonar", "фона́рь", "die Laterne", "m", "Ве́чером гори́т фона́рь.", "Abends brennt die Laterne.", "ве́чером – abends: Instrumental der Zeit, ohne Präposition."),
    ("tablichka", "табли́чка", "die Infotafel", "f", "На табли́чке исто́рия хра́ма.", "Auf der Tafel steht die Geschichte der Kirche.", "на табли́чке – Präpositiv, denn wo? хра́ма – Genitiv, denn wessen Geschichte?"),
    ("raspisanie", "расписа́ние", "die Öffnungszeiten", "n", "Посмотри́ расписа́ние!", "Schau dir die Öffnungszeiten an!", "расписа́ние – Akkusativ, denn was? Sächlich: unverändert. Am Bahnhof ist es der Fahrplan."),
    ("skameyka", "скаме́йка", "die Bank", "f", "Ба́бушка отдыха́ет на скаме́йке.", "Die Oma ruht sich auf der Bank aus.", "на скаме́йке – Präpositiv, denn wo? Endung -а → -е."),
    ("golub", "го́лубь", "die Taube", "m", "Го́лубь и́щет кро́шки.", "Die Taube sucht Krümel.", "кро́шки – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ. го́лубь ist im Russischen männlich."),
    ("gid", "гид", "die Reiseführerin", "m", "Гид расска́зывает интере́сно.", "Die Reiseführerin erzählt interessant.", "гид ist grammatisch männlich, auch für eine Frau."),
    ("masha", "Ма́ша", "Mascha", "f", "Ма́ша счита́ет купола́.", "Mascha zählt die Kuppeln.", "купола́ – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ."),
    ("babushka", "ба́бушка", "die Großmutter", "f", "Ба́бушка хо́дит в це́рковь.", "Die Oma geht regelmäßig in die Kirche.", "хо́дит – geht immer wieder. в це́рковь – Akkusativ, denn wohin?"),
    ("dedushka", "де́душка", "der Großvater", "m", "Де́душка лю́бит спо́рить.", "Der Opa diskutiert gern.", "де́душка endet auf -а, ist aber männlich."),
]


def _gr(gx, gz, gry, mx, mz, bx, bz, dx, dz, ry):
    """Führerin links, Zuhörer (Mascha, Oma, Opa) mit Blickrichtung ry."""
    return dict(gid=dict(x=gx, z=gz, ry=gry), masha=dict(x=mx, z=mz, ry=ry), babushka=dict(x=bx, z=bz, ry=ry), dedushka=dict(x=dx, z=dz, ry=ry))


VOR = _gr(27.4, -7.6, 0.2, 26.2, -4.6, 27.6, -4.2, 29.0, -4.6, pi)
AM_PRIDEL = _gr(18.9, -14.6, 0.3, 17.6, -11.6, 19.0, -11.3, 20.4, -11.7, pi)
AM_DENKMAL = _gr(32.0, -10.4, 0.4, 33.0, -7.8, 34.4, -7.6, 35.8, -8.0, pi)
AN_LOBNOYE = _gr(16.6, -5.6, 1.1, 18.8, -4.0, 19.2, -5.4, 18.6, -6.8, -1.6)
BANK = _gr(28.0, -11.4, 0.3, 30.8, -10.8, 29.4, -12.6, 31.6, -12.2, -0.9)

RAUM = dict(
    start=dict(x=28, z=8.5, dreh=0.05, neig=0.24), boden="mostovaya", himmel=True, helligkeit=1.8, raster=3.0, grenzen=[4.4, -42, 47.6, 12.5],
    orte=[dict(ru="Храм", de="ganze Kathedrale"), dict(ru="Вход", de="Eingang", x=26, z=-10.5, dreh=0, neig=0.2), dict(ru="Приде́л Васи́лия", de="Grabkapelle", x=16.5, z=-10.5, dreh=0.2, neig=0.15),
          dict(ru="Па́мятник", de="Minin und Poscharski", x=33.6, z=-7.6, dreh=-0.1, neig=0.08), dict(ru="Ло́бное ме́сто", de="Steintribüne", x=15.4, z=-1.4, dreh=0.35, neig=-0.05),
          dict(ru="Колоко́льня", de="Glockenturm", x=6.5, z=-26, dreh=-0.75, neig=0.3), dict(ru="Ка́сса", de="Kasse", x=44.5, z=-12.6, dreh=-0.1, neig=0.0), dict(ru="Спа́сская ба́шня", de="Erlöserturm", x=33, z=2, dreh=-1.05, neig=0.35)],
    spiegel=[28, 3, -4],
    figuren=dict(
        gid=dict(name="Еле́на Серге́евна", stimme="weiblich", frau=True, haar="#7a4a2c", oben="#2f4a6b", hose="#2c3038", **VOR["gid"]),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, **VOR["masha"]),
        babushka=dict(name="Ни́на Петро́вна", stimme="weiblich", frau=True, haar="#c9c4bc", oben="#8a6f9a", hose="#5a4a58", **VOR["babushka"]),
        dedushka=dict(name="Ива́н Ильи́ч", stimme="maennlich", haar="#d8d5ce", oben="#7a6a4a", hose="#4a4238", **VOR["dedushka"])),
)

SHM = ["Historisches Museum: Pokrowski-Kathedrale", "https://shm.ru/visit/tickets/hvb/"]
KULTURA = ["culture.ru: 7 Fakten zur Kathedrale", "https://www.culture.ru/materials/211445/7-interesnykh-faktov-o-khrame-vasiliya-blazhennogo"]
VERF = ["Verfassung der Russischen Föderation", "https://ru.wikisource.org/wiki/Конституция_Российской_Федерации"]

GESCHICHTEN = [
    dict(id="stroika", ru="Де́вять церкве́й в одно́й", de="Neun Kirchen in einer", zeichen="🏗️", thema="1555–1561: Sieg, Bau und eine grausame Legende", quellen=[KULTURA, ["Узнай Москву", "https://um.mos.ru/houses/pokrovskiy-sobor-na-rvu-sobor-vasiliya-blazhennogo/"]],
         szenen=[
             dict(ru="Раз, два, три… Ско́лько здесь куполо́в?", de="Eins, zwei, drei … Wie viele Kuppeln sind das?", wer="masha", blick="kupol", figuren=VOR),
             dict(ru="Снача́ла постро́или де́вять церкве́й.", de="Zuerst baute man neun Kirchen.", wer="gid", blick="khram"),
             dict(ru="Они́ стоя́т на одно́м фунда́менте.", de="Sie stehen auf einem gemeinsamen Fundament.", wer="gid", blick="galereya"),
             dict(ru="В 1552 году́ Ива́н Гро́зный взял Каза́нь.", de="1552 eroberte Iwan der Schreckliche Kasan.", wer="dedushka"),
             dict(ru="В честь побе́ды он постро́ил э́тот храм.", de="Zu Ehren des Sieges baute er diese Kirche.", wer="gid", blick="shatyor"),
             dict(ru="Строи́тели рабо́тали шесть лет.", de="Die Bauleute arbeiteten sechs Jahre.", wer="gid"),
             dict(ru="Мастера́ми бы́ли Ба́рма и По́стник.", de="Die Baumeister waren Barma und Postnik.", wer="gid", blick="tablichka"),
             dict(ru="Говоря́т, царь ослепи́л мастеро́в.", de="Man sagt, der Zar habe die Meister geblendet.", wer="babushka"),
             dict(ru="Как стра́шно! Почему́?", de="Wie schrecklich! Warum?", wer="masha"),
             dict(ru="Что́бы они́ не постро́или друго́й тако́й храм.", de="Damit sie keine zweite solche Kirche bauen.", wer="babushka"),
             dict(ru="Но э́то то́лько леге́нда.", de="Aber das ist nur eine Legende.", wer="gid"),
             dict(ru="По́сле э́того По́стник стро́ил в Каза́ни.", de="Danach baute Postnik in Kasan.", wer="gid"),
             dict(ru="Слепо́й ма́стер стро́ить не мо́жет!", de="Ein blinder Meister kann nicht bauen!", wer="masha"),
         ],
         fragen=[
             ("Ско́лько церкве́й постро́или снача́ла?", "Wie viele Kirchen baute man zuerst?", ("Де́вять.", "Neun."), [("Одну́.", "Eine.", "Es sieht aus wie eine, besteht aber aus mehreren."), ("Шесть.", "Sechs.", "Sechs Jahre dauerte der Bau.")]),
             ("Почему́ царь постро́ил храм?", "Warum baute der Zar die Kirche?", ("В честь побе́ды.", "Zu Ehren eines Sieges."), [("В честь сва́дьбы.", "Zu Ehren einer Hochzeit.", "Von einer Hochzeit ist keine Rede. Denk an Kasan."), ("Для мастеро́в.", "Für die Meister.", "Die Meister bauten sie nur.")]),
             ("Что говори́т леге́нда?", "Was sagt die Legende?", ("Царь ослепи́л мастеро́в.", "Der Zar habe die Meister geblendet."), [("Царь сам постро́ил храм.", "Der Zar habe die Kirche selbst gebaut.", "Er gab den Auftrag. Die Legende handelt von den Meistern."), ("Мастера́ уе́хали в Ита́лию.", "Die Meister seien nach Italien gefahren.", "Italien gehört zur Geschichte des Kremls.")]),
             ("Почему́ э́то то́лько леге́нда?", "Warum ist es nur eine Legende?", ("По́стник стро́ил и пото́м.", "Postnik baute auch danach."), [("Царь был до́брый.", "Der Zar war gutmütig.", "Er heißt nicht umsonst „der Schreckliche“. Entscheidend ist, was Postnik später tat."), ("Храм постро́или италья́нцы.", "Die Kirche bauten Italiener.", "Die Baumeister hießen Barma und Postnik.")]),
         ], ordnen=[4, 5, 6, 12]),
    dict(id="yurodivyy", ru="Челове́к, кото́рого боя́лся царь", de="Der Mann, den der Zar fürchtete", zeichen="🧣", thema="Wer war Wassili? Der heilige Narr", quellen=[KULTURA],
         szenen=[
             dict(ru="А кто тако́й Васи́лий Блаже́нный?", de="Und wer ist Wassili der Selige?", wer="masha", blick="pridel", ort=2, figuren=AM_PRIDEL),
             dict(ru="Он был юро́дивый, свято́й челове́к.", de="Er war ein „Narr in Christus“, ein heiliger Mann.", wer="babushka"),
             dict(ru="У него́ не́ было ни до́ма, ни де́нег.", de="Er hatte weder ein Haus noch Geld.", wer="babushka"),
             dict(ru="По преда́нию, он ходи́л босико́м да́же зимо́й.", de="Der Überlieferung nach ging er sogar im Winter barfuß.", wer="gid"),
             dict(ru="Он говори́л лю́дям пра́вду.", de="Er sagte den Menschen die Wahrheit.", wer="babushka"),
             dict(ru="И царю́ то́же?", de="Auch dem Zaren?", wer="masha"),
             dict(ru="Да, и царь его́ слу́шал.", de="Ja, und der Zar hörte ihm zu.", wer="gid"),
             dict(ru="Говоря́т, да́же Ива́н Гро́зный его́ боя́лся.", de="Man sagt, sogar Iwan der Schreckliche fürchtete ihn.", wer="dedushka"),
             dict(ru="В 1588 году́ над его́ моги́лой постро́или приде́л.", de="1588 baute man über seinem Grab eine Kapelle.", wer="gid", blick="pridel", ort=2),
             dict(ru="Поэ́тому лю́ди так называ́ют весь храм.", de="Deshalb nennen die Leute die ganze Kirche so.", wer="gid", blick="khram", ort=0),
             dict(ru="Официа́льно он называ́ется Покро́вский собо́р.", de="Offiziell heißt sie Mariä-Schutz-Kathedrale.", wer="gid", blick="tablichka", ort=1),
             dict(ru="Челове́к без де́нег, а по́мнят его́, а не царя́!", de="Ein Mann ohne Geld, und man erinnert sich an ihn und nicht an den Zaren!", wer="dedushka"),
         ],
         fragen=[
             ("Что бы́ло у Васи́лия?", "Was besaß Wassili?", ("У него́ ничего́ не́ было.", "Er besaß nichts."), [("У него́ был большо́й дом.", "Er hatte ein großes Haus.", "Hör den dritten Satz noch einmal: ни … ни heißt „weder … noch“."), ("У него́ бы́ли де́ньги.", "Er hatte Geld.", "Ohne Geld – gerade deshalb hörte man auf ihn.")]),
             ("Что де́лал Васи́лий?", "Was tat Wassili?", ("Он говори́л пра́вду.", "Er sagte die Wahrheit."), [("Он стро́ил хра́мы.", "Er baute Kirchen.", "Das taten Barma und Postnik."), ("Он писа́л ука́зы.", "Er schrieb Erlasse.", "Das tat der Zar.")]),
             ("Что постро́или в 1588 году́?", "Was baute man 1588?", ("Приде́л над моги́лой.", "Eine Kapelle über dem Grab."), [("Весь храм.", "Die ganze Kirche.", "Die stand schon seit 1561."), ("Колоко́льню.", "Den Glockenturm.", "Der heutige Glockenturm ist jünger. Es geht um Wassilis Grab.")]),
             ("Како́е официа́льное назва́ние у хра́ма?", "Wie heißt die Kirche offiziell?", ("Покро́вский собо́р.", "Mariä-Schutz-Kathedrale."), [("Успе́нский собо́р.", "Mariä-Entschlafens-Kathedrale.", "Die steht im Kreml."), ("Храм Христа́ Спаси́теля.", "Christ-Erlöser-Kathedrale.", "Das ist eine andere Moskauer Kirche, die mit der goldenen Hauptkuppel an der Moskwa.")]),
         ], ordnen=[4, 7, 9, 10]),
    dict(id="pravoslavie", ru="Почему́ Па́сха в друго́й день?", de="Warum ist Ostern an einem anderen Tag?", zeichen="🥚", thema="Orthodoxie: Taufe der Rus, Trennung von Rom, Kalender, Feste", quellen=[["Pravmir: Orthodoxe Bibliothek", "https://lib.pravmir.ru/"]],
         hinweis="Orthodoxe Kirchen anderer Länder, zum Beispiel in Griechenland, feiern Weihnachten am 25. Dezember; Ostern berechnen fast alle orthodoxen Kirchen nach dem alten Kalender.",
         szenen=[
             dict(ru="Ба́бушка, мы правосла́вные?", de="Oma, sind wir orthodox?", wer="masha", figuren=BANK),
             dict(ru="Я ве́рю, а де́душка сомнева́ется.", de="Ich glaube, und Opa zweifelt.", wer="babushka"),
             dict(ru="В 988 году́ князь Влади́мир крести́л Русь.", de="Im Jahr 988 taufte Fürst Wladimir die Rus.", wer="gid"),
             dict(ru="Ве́ра пришла́ из Византи́и.", de="Der Glaube kam aus Byzanz.", wer="gid", blick="krest", ort=0),
             dict(ru="В 1054 году́ це́рковь раздели́лась.", de="1054 spaltete sich die Kirche.", wer="gid"),
             dict(ru="На за́паде като́лики, на восто́ке правосла́вные.", de="Im Westen die Katholiken, im Osten die Orthodoxen.", wer="gid"),
             dict(ru="У правосла́вных нет па́пы ри́мского.", de="Die Orthodoxen haben keinen Papst.", wer="babushka"),
             dict(ru="У ру́сской це́ркви есть патриа́рх.", de="Die russische Kirche hat einen Patriarchen.", wer="gid"),
             dict(ru="А почему́ у нас Рождество́ седьмо́го января́?", de="Und warum ist bei uns Weihnachten am siebten Januar?", wer="masha"),
             dict(ru="Це́рковь живёт по ста́рому календарю́.", de="Die Kirche lebt nach dem alten Kalender.", wer="gid"),
             dict(ru="Ра́зница сейча́с трина́дцать дней.", de="Der Unterschied beträgt jetzt dreizehn Tage.", wer="dedushka"),
             dict(ru="На Па́сху мы кра́сим я́йца и печём кули́ч.", de="Zu Ostern färben wir Eier und backen Kulitsch.", wer="babushka"),
             dict(ru="Кули́ч лю́бит да́же де́душка!", de="Kulitsch mag sogar Opa!", wer="masha"),
         ],
         fragen=[
             ("Кто крести́л Русь?", "Wer taufte die Rus?", ("Князь Влади́мир.", "Fürst Wladimir."), [("Ива́н Гро́зный.", "Iwan der Schreckliche.", "Er lebte mehr als fünfhundert Jahre später."), ("Васи́лий Блаже́нный.", "Wassili der Selige.", "Er war ein heiliger Narr im 16. Jahrhundert.")]),
             ("Отку́да пришла́ ве́ра?", "Woher kam der Glaube?", ("Из Византи́и.", "Aus Byzanz."), [("Из Ри́ма.", "Aus Rom.", "Rom blieb das Zentrum der Katholiken."), ("Из Каза́ни.", "Aus Kasan.", "Kasan eroberte der Zar 1552.")]),
             ("Когда́ в Росси́и Рождество́?", "Wann ist in Russland Weihnachten?", ("Седьмо́го января́.", "Am siebten Januar."), [("Два́дцать пя́того декабря́.", "Am fünfundzwanzigsten Dezember.", "So ist es im Westen. Die russische Kirche rechnet nach dem alten Kalender."), ("Пе́рвого января́.", "Am ersten Januar.", "Das ist Neujahr.")]),
             ("Кто сомнева́ется?", "Wer zweifelt?", ("Де́душка.", "Der Opa."), [("Ба́бушка.", "Die Oma.", "Sie sagt: Я ве́рю."), ("Гид.", "Die Reiseführerin.", "Sie erzählt nur, was war. Hör den zweiten Satz.")]),
         ], ordnen=[3, 5, 8, 10]),
    dict(id="raskol", ru="Два па́льца и́ли три?", de="Zwei Finger oder drei?", zeichen="✋", thema="17. Jahrhundert: Kirchenspaltung und Altgläubige", quellen=[["Wikipedia: Раскол Русской церкви", "https://ru.wikipedia.org/wiki/Раскол_Русской_церкви"]],
         szenen=[
             dict(ru="Ба́бушка, покажи́, как ты кре́стишься.", de="Oma, zeig mir, wie du dich bekreuzigst.", wer="masha", figuren=AN_LOBNOYE),
             dict(ru="Три па́льца вме́сте, вот так.", de="Drei Finger zusammen, so.", wer="babushka"),
             dict(ru="Из-за э́того когда́-то была́ больша́я беда́.", de="Deswegen gab es einmal großes Unglück.", wer="dedushka"),
             dict(ru="Ра́ньше на Руси́ крести́лись двумя́ па́льцами.", de="Früher bekreuzigte man sich in der Rus mit zwei Fingern.", wer="gid"),
             dict(ru="В 1653 году́ патриа́рх Ни́кон на́чал рефо́рму.", de="1653 begann Patriarch Nikon eine Reform.", wer="gid"),
             dict(ru="Он исправля́л кни́ги и обря́ды.", de="Er verbesserte Bücher und Bräuche.", wer="gid"),
             dict(ru="Не все бы́ли согла́сны.", de="Nicht alle waren einverstanden.", wer="gid"),
             dict(ru="Э́тих люде́й называ́ют старообря́дцами.", de="Diese Menschen nennt man Altgläubige.", wer="gid"),
             dict(ru="Госуда́рство их пресле́довало.", de="Der Staat verfolgte sie.", wer="dedushka"),
             dict(ru="Мно́гие ушли́ в леса́ и в Сиби́рь.", de="Viele gingen in die Wälder und nach Sibirien.", wer="gid"),
             dict(ru="Их протопо́па Авваку́ма сожгли́.", de="Ihren Erzpriester Awwakum verbrannte man.", wer="dedushka"),
             dict(ru="Старообря́дцы есть и сего́дня.", de="Altgläubige gibt es auch heute.", wer="gid"),
             dict(ru="Лю́ди, не спо́рьте из-за па́льцев!", de="Leute, streitet euch nicht wegen Fingern!", wer="masha"),
         ],
         fragen=[
             ("Как крести́лись ра́ньше?", "Wie bekreuzigte man sich früher?", ("Двумя́ па́льцами.", "Mit zwei Fingern."), [("Тремя́ па́льцами.", "Mit drei Fingern.", "So macht es die Oma heute, nach der Reform."), ("Ле́вой руко́й.", "Mit der linken Hand.", "Um die Hand ging es nicht, sondern um die Finger.")]),
             ("Кто на́чал рефо́рму?", "Wer begann die Reform?", ("Патриа́рх Ни́кон.", "Patriarch Nikon."), [("Протопо́п Авваку́м.", "Erzpriester Awwakum.", "Er war ihr bekanntester Gegner."), ("Пётр Пе́рвый.", "Peter der Erste.", "Peters Kirchenreform kam später.")]),
             ("Кто таки́е старообря́дцы?", "Wer sind die Altgläubigen?", ("Лю́ди, кото́рые не при́няли рефо́рму.", "Menschen, die die Reform nicht annahmen."), [("Ста́рые свяще́нники.", "Alte Priester.", "ста́рый meint hier den alten Brauch, nicht das Alter."), ("Строи́тели хра́ма.", "Die Bauleute der Kirche.", "Die Kirche war da schon hundert Jahre alt.")]),
             ("Куда́ они́ ушли́?", "Wohin gingen sie?", ("В леса́ и в Сиби́рь.", "In die Wälder und nach Sibirien."), [("В Рим.", "Nach Rom.", "Dort sitzt das Oberhaupt der Katholiken."), ("В Кремль.", "In den Kreml.", "Von dort kam die Verfolgung.")]),
         ], ordnen=[4, 5, 7, 10, 12]),
    dict(id="tsar_tserkov", ru="Царь и патриа́рх", de="Zar und Patriarch", zeichen="⚖️", thema="Kirche und Staat I: 1589–1917", quellen=[["Smolitsch: Geschichte der russischen Kirche 1700–1917", "https://azbyka.ru/otechnik/Igor_Smolich/istorija-russkoj-tserkvi-1700-1917/2"]],
         szenen=[
             dict(ru="Кто был важне́е: царь и́ли патриа́рх?", de="Wer war wichtiger: der Zar oder der Patriarch?", wer="masha", figuren=AN_LOBNOYE),
             dict(ru="Хоро́ший вопро́с! Они́ ча́сто спо́рили.", de="Gute Frage! Sie stritten oft.", wer="gid"),
             dict(ru="В 1589 году́ в Москве́ появи́лся пе́рвый патриа́рх.", de="1589 bekam Moskau den ersten Patriarchen.", wer="gid"),
             dict(ru="Раз в год он приезжа́л сюда́ на осле́.", de="Einmal im Jahr ritt er auf einem Esel hierher.", wer="gid", blick="lobnoye", ort=4),
             dict(ru="Осла́ вёл сам царь.", de="Den Esel führte der Zar selbst.", wer="gid"),
             dict(ru="На са́мом де́ле э́то была́ ло́шадь.", de="In Wirklichkeit war es ein Pferd.", wer="dedushka"),
             dict(ru="Осло́в в Москве́ не́ было.", de="Esel gab es in Moskau nicht.", wer="dedushka"),
             dict(ru="Пётр Пе́рвый всё измени́л.", de="Peter der Erste änderte alles.", wer="gid"),
             dict(ru="В 1721 году́ он созда́л Сино́д.", de="1721 schuf er den Synod.", wer="gid"),
             dict(ru="Патриа́рха бо́льше не́ было.", de="Einen Patriarchen gab es nicht mehr.", wer="gid"),
             dict(ru="Це́рковью управля́ли чино́вники.", de="Die Kirche verwalteten Beamte.", wer="dedushka"),
             dict(ru="Так бы́ло почти́ две́сти лет.", de="So war es fast zweihundert Jahre.", wer="gid"),
             dict(ru="Зна́чит, победи́л царь.", de="Also hat der Zar gewonnen.", wer="masha"),
         ],
         fragen=[
             ("Когда́ появи́лся пе́рвый патриа́рх?", "Wann gab es den ersten Patriarchen?", ("В 1589 году́.", "Im Jahr 1589."), [("В 1721 году́.", "Im Jahr 1721.", "Da schaffte Peter das Amt ab."), ("В 988 году́.", "Im Jahr 988.", "Das ist die Taufe der Rus.")]),
             ("Кто вёл осла́?", "Wer führte den Esel?", ("Царь.", "Der Zar."), [("Патриа́рх.", "Der Patriarch.", "Er saß darauf."), ("Чино́вник.", "Ein Beamter.", "Beamte bekamen erst unter Peter das Sagen.")]),
             ("Что сде́лал Пётр Пе́рвый?", "Was tat Peter der Erste?", ("Он созда́л Сино́д.", "Er schuf den Synod."), [("Он вы́брал патриа́рха.", "Er wählte einen Patriarchen.", "Im Gegenteil: Danach gab es keinen mehr."), ("Он постро́ил э́тот храм.", "Er baute diese Kirche.", "Das war Iwan der Schreckliche.")]),
             ("Кто управля́л це́рковью по́сле 1721 го́да?", "Wer verwaltete die Kirche nach 1721?", ("Чино́вники.", "Beamte."), [("Па́па ри́мский.", "Der Papst.", "Mit der russischen Kirche hat er nichts zu tun."), ("Старообря́дцы.", "Die Altgläubigen.", "Sie wurden vom Staat verfolgt.")]),
         ], ordnen=[3, 5, 9, 12]),
    dict(id="sssr_tserkov", ru="Храм и динами́т", de="Kirche und Dynamit", zeichen="💥", thema="Kirche und Staat II: 1917–1991", quellen=[["Orthodoxe Enzyklopädie: Gewissensfreiheit", "https://www.pravenc.ru/text/2662068.html"], KULTURA],
         szenen=[
             dict(ru="В 1917 году́ це́рковь вы́брала патриа́рха Ти́хона.", de="1917 wählte die Kirche Tichon zum Patriarchen.", wer="gid", figuren=BANK),
             dict(ru="Но в стране́ уже́ была́ револю́ция.", de="Aber im Land war schon Revolution.", wer="dedushka"),
             dict(ru="В 1918 году́ це́рковь отдели́ли от госуда́рства.", de="1918 trennte man die Kirche vom Staat.", wer="gid"),
             dict(ru="Э́то ведь хорошо́?", de="Das ist doch gut?", wer="masha"),
             dict(ru="Но у неё отобра́ли всё иму́щество.", de="Aber man nahm ihr den ganzen Besitz weg.", wer="gid"),
             dict(ru="Ты́сячи свяще́нников арестова́ли и расстреля́ли.", de="Tausende Priester verhaftete und erschoss man.", wer="gid"),
             dict(ru="В 1931 году́ взорва́ли храм Христа́ Спаси́теля.", de="1931 sprengte man die Christ-Erlöser-Kathedrale.", wer="dedushka"),
             dict(ru="А наш храм?", de="Und unsere Kirche?", wer="masha", blick="khram", ort=0),
             dict(ru="Он уже́ был музе́ем и уцеле́л.", de="Sie war schon ein Museum und blieb erhalten.", wer="gid", blick="khram", ort=0),
             dict(ru="В 1943 году́, во вре́мя войны́, Ста́лин разреши́л вы́брать патриа́рха.", de="1943, während des Krieges, erlaubte Stalin, einen Patriarchen zu wählen.", wer="gid"),
             dict(ru="Госуда́рству нужна́ была́ по́мощь це́ркви.", de="Der Staat brauchte die Hilfe der Kirche.", wer="dedushka"),
             dict(ru="Моя́ ма́ма та́йно меня́ крести́ла.", de="Meine Mutter ließ mich heimlich taufen.", wer="babushka"),
             dict(ru="С 1991 го́да здесь опя́ть есть слу́жбы.", de="Seit 1991 gibt es hier wieder Gottesdienste.", wer="gid", blick="dver"),
         ],
         fragen=[
             ("Что случи́лось в 1918 году́?", "Was geschah 1918?", ("Це́рковь отдели́ли от госуда́рства.", "Man trennte die Kirche vom Staat."), [("Взорва́ли э́тот храм.", "Man sprengte diese Kirche.", "Diese Kirche blieb stehen."), ("Вы́брали патриа́рха.", "Man wählte einen Patriarchen.", "Das war 1917 und dann wieder 1943.")]),
             ("Како́й храм взорва́ли в 1931 году́?", "Welche Kirche sprengte man 1931?", ("Храм Христа́ Спаси́теля.", "Die Christ-Erlöser-Kathedrale."), [("Храм Васи́лия Блаже́нного.", "Die Basilius-Kathedrale.", "Du stehst gerade davor!"), ("Успе́нский собо́р.", "Die Mariä-Entschlafens-Kathedrale.", "Sie steht bis heute im Kreml.")]),
             ("Почему́ наш храм уцеле́л?", "Warum blieb unsere Kirche erhalten?", ("Он был музе́ем.", "Sie war ein Museum."), [("Он был о́чень ма́ленький.", "Sie war sehr klein.", "Mit 65 Metern ist sie nicht zu übersehen."), ("Там жил Ста́лин.", "Dort wohnte Stalin.", "Stalin wohnte im Kreml.")]),
             ("Когда́ Ста́лин разреши́л вы́брать патриа́рха?", "Wann erlaubte Stalin, einen Patriarchen zu wählen?", ("Во вре́мя войны́.", "Während des Krieges."), [("По́сле 1991 го́да.", "Nach 1991.", "Stalin starb 1953."), ("В 1917 году́.", "Im Jahr 1917.", "Da wählte die Kirche ohne Stalin.")]),
         ], ordnen=[1, 3, 7, 10, 13]),
    dict(id="segodnya", ru="Це́рковь и госуда́рство сего́дня", de="Kirche und Staat heute", zeichen="📰", thema="Kirche und Staat III: Was im Gesetz steht und was man sieht",
         quellen=[VERF, ["WZIOM-Umfrage 2026 (Newsler)", "https://www.newsler.ru/society/2026/05/27/vera-po-vyboru-a-ne-po-privychke-kak-za-15-let-izmenilos-pravoslavie-v-rossii"],
                  ["Novaya Gazeta Europe zu Ioann Kowal", "https://novayagazeta.eu/en/articles/2023/05/14/moscow-ecclesiastical-court-defrocks-priest-who-replaced-victory-with-peace-in-prayer-en-news"], ["Carnegie zur Kirche und zum Krieg", "https://carnegieendowment.org/russia-eurasia/politika/2024/02/the-anti-war-faction-in-the-russian-orthodox-church-has-yet-to-find-its-voice"]],
         hinweis="Umfrage des staatlichen Instituts WZIOM: 2011 nannten sich 76 % orthodox, 2026 waren es 66 %. Das Moskauer Kirchengericht enthob Ioann Kowal im Mai 2023 seines Amtes; das Patriarchat von Konstantinopel setzte ihn im Juni 2023 wieder ein.",
         szenen=[
             dict(ru="По Конститу́ции Росси́я све́тское госуда́рство.", de="Laut Verfassung ist Russland ein weltlicher Staat.", wer="gid", figuren=AM_DENKMAL),
             dict(ru="Све́тское? Э́то зна́чит све́тлое?", de="Weltlich? Heißt das hell?", wer="masha"),
             dict(ru="Нет. Э́то зна́чит: нет госуда́рственной рели́гии.", de="Nein. Das heißt: Es gibt keine Staatsreligion.", wer="gid"),
             dict(ru="В Росси́и живу́т христиа́не, мусульма́не, иуде́и, будди́сты.", de="In Russland leben Christen, Muslime, Juden und Buddhisten.", wer="gid"),
             dict(ru="А кто́-то ни во что не ве́рит.", de="Und manche glauben an nichts.", wer="dedushka"),
             dict(ru="Две тре́ти называ́ют себя́ правосла́вными.", de="Zwei Drittel nennen sich orthodox.", wer="gid"),
             dict(ru="Но в храм хо́дят не все.", de="Aber nicht alle gehen in die Kirche.", wer="babushka", blick="khram", ort=1),
             dict(ru="На пра́здники президе́нт и патриа́рх ча́сто вме́сте.", de="An Feiertagen sind Präsident und Patriarch oft zusammen.", wer="gid"),
             dict(ru="Патриа́рх Кири́лл подде́рживает войну́ в Украи́не.", de="Patriarch Kirill unterstützt den Krieg in der Ukraine.", wer="gid"),
             dict(ru="Оди́н свяще́нник моли́лся о ми́ре вме́сто побе́ды.", de="Ein Priester betete um Frieden statt um den Sieg.", wer="gid"),
             dict(ru="Церко́вный суд лиши́л его́ са́на.", de="Das Kirchengericht nahm ihm die Priesterwürde.", wer="gid"),
             dict(ru="Я то́же молю́сь о ми́ре.", de="Ich bete auch um Frieden.", wer="babushka"),
             dict(ru="Зна́чит, зако́н и жизнь – э́то не всегда́ одно́ и то же.", de="Das Gesetz und das Leben sind also nicht immer dasselbe.", wer="dedushka"),
         ],
         fragen=[
             ("Что зна́чит «све́тское госуда́рство»?", "Was heißt „weltlicher Staat“?", ("Нет госуда́рственной рели́гии.", "Es gibt keine Staatsreligion."), [("В стране́ нет рели́гии.", "Im Land gibt es keine Religion.", "Religion darf es geben, viele sogar. Nur keine staatliche."), ("Патриа́рх – глава́ госуда́рства.", "Der Patriarch ist das Staatsoberhaupt.", "Staatsoberhaupt ist der Präsident.")]),
             ("Ско́лько люде́й называ́ют себя́ правосла́вными?", "Wie viele Menschen nennen sich orthodox?", ("Две тре́ти.", "Zwei Drittel."), [("Все.", "Alle.", "In Russland leben auch Muslime, Juden, Buddhisten und Nichtgläubige."), ("Две ты́сячи.", "Zweitausend.", "две тре́ти heißt „zwei Drittel“, две ты́сячи „zweitausend“.")]),
             ("О чём моли́лся свяще́нник?", "Worum betete der Priester?", ("О ми́ре.", "Um Frieden."), [("О побе́де.", "Um den Sieg.", "So stand es im Text. Er sagte ein anderes Wort."), ("О деньга́х.", "Um Geld.", "Geld kommt in der Lektion nicht vor.")]),
             ("Что сде́лал церко́вный суд?", "Was tat das Kirchengericht?", ("Он лиши́л свяще́нника са́на.", "Es nahm dem Priester die Würde."), [("Он помо́г свяще́ннику.", "Es half dem Priester.", "Geholfen hat ihm später Konstantinopel, nicht Moskau."), ("Он вы́брал патриа́рха.", "Es wählte den Patriarchen.", "Ein Gericht wählt keinen Patriarchen.")]),
         ], ordnen=[1, 3, 6, 10, 11]),
]


def _a(ru, de, ziel, hinweis, danach, **falsch):
    return dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach, falsch=falsch)


AUFTRAG = dict(stufe="Rätsel vor der Kirche", titel="Зага́дки у хра́ма", text="Mascha und die Großeltern raten. Hör zu und tippe an, was gemeint ist.", runde=8, aufgaben=[
    _a("Здесь продаю́т биле́ты.", "Hier verkauft man Karten.", "kassa", "Ein Holzhäuschen rechts hinten.", ("Да, э́то ка́сса.", "Ja, das ist die Kasse."), raspisanie="Hier liest man nur, wann geöffnet ist."),
    _a("Здесь моги́ла Васи́лия Блаже́нного.", "Hier ist das Grab von Wassili dem Seligen.", "pridel", "Der niedrige Anbau vorn links.", ("Пра́вильно, э́то приде́л.", "Richtig, das ist die Kapelle."), khram="Das ist die ganze Kirche. Gesucht ist der kleine Anbau links."),
    _a("Что стои́т на ка́ждом ку́поле?", "Was steht auf jeder Kuppel?", "krest", "Golden, ganz oben.", ("Ве́рно, крест.", "Richtig, ein Kreuz."), kupol="Das ist die Kuppel. Schau noch höher."),
    _a("Он стои́т в це́нтре, са́мый высо́кий.", "Es steht in der Mitte, ganz hoch.", "shatyor", "Das spitze rote Dach hinter den bunten Kuppeln. Geh ein Stück zurück.", ("Да, э́то шатёр.", "Ja, das ist das Zeltdach."), kupol="Die bunten Kuppeln stehen ringsum. Gesucht ist das spitze Dach in der Mitte."),
    _a("Покажи́ па́мятник двум геро́ям.", "Zeig das Denkmal für zwei Helden.", "pamyatnik", "Zwei Männer aus Bronze, einer steht, einer sitzt.", ("Ми́нин и Пожа́рский освободи́ли Москву́ в 1612 году́.", "Minin und Poscharski befreiten 1612 Moskau."), postament="Das ist nur der Sockel. Schau darüber."),
    _a("Здесь чита́ли ука́зы царя́.", "Hier verlas man die Erlasse des Zaren.", "lobnoye", "Eine runde Tribüne aus Stein, links vorn.", ("Да, Ло́бное ме́сто.", "Ja, die Steintribüne."), tablichka="Auf der Tafel liest du heute etwas. Gesucht ist die runde Tribüne."),
    _a("Там вися́т колокола́. Что э́то?", "Dort hängen Glocken. Was ist das?", "kolokolnya", "Ein eigener Turm mit grünem Spitzdach, links hinten.", ("Пра́вильно, колоко́льня.", "Richtig, der Glockenturm."), kolokola="Das sind die Glocken selbst. Gesucht ist das Gebäude."),
    _a("Де́душка хо́чет знать, когда́ откры́т музе́й.", "Der Opa will wissen, wann das Museum geöffnet hat.", "raspisanie", "Ein weißes Blatt an der Kasse.", ("С десяти́ до шести́.", "Von zehn bis sechs."), kassa="Fast! An der Kasse hängt ein Blatt mit den Zeiten."),
    _a("Ба́бушка уста́ла. Где мо́жно посиде́ть?", "Die Oma ist müde. Wo kann man sitzen?", "skameyka", "Vor der Kirche, aus Holz.", ("Спаси́бо, дорога́я.", "Danke, meine Liebe."), kryltso="Auf der Treppe sitzt man nicht. Gesucht ist etwas aus Holz."),
    _a("Он похо́ж на же́нский головно́й убо́р.", "Er ähnelt einem Frauenkopfschmuck.", "kokoshnik", "Die spitzen weißen Bögen unter den Kuppeln.", ("Да, э́то коко́шник!", "Ja, das ist ein Zierbogen!"), okno="Das ist ein Fenster. Schau auf die Bögen darüber."),
    _a("Кто счита́ет купола́?", "Wer zählt die Kuppeln?", "masha", "Sie ist acht Jahre alt.", ("Де́вять, де́сять… Всё!", "Neun, zehn … Fertig!"), gid="Die Reiseführerin kennt die Zahl schon."),
    _a("Как войти́ в храм? Найди́ вход.", "Wie kommt man in die Kirche? Finde den Eingang.", "dver", "Aus Holz, in der Mitte der Galerie.", ("Входи́те, пожа́луйста!", "Treten Sie bitte ein!"), okno="Durch das Fenster lieber nicht."),
    _a("Что пока́зывает вре́мя?", "Was zeigt die Zeit?", "kuranty", "An dem Turm rechts.", ("То́чное моско́вское вре́мя!", "Die genaue Moskauer Zeit!"), bashnya="Das ist der Turm. Gesucht ist, was daran die Zeit zeigt."),
])

REGEL_MAN = ("<p>„<b>man</b>“ gibt es im Russischen nicht. Man nimmt die <b>Mehrzahl ohne они́</b>:</p><table><tr><td>man sagt</td><td><b>говоря́т</b></td></tr><tr><td>man verkauft</td><td><b>продаю́т</b></td></tr><tr><td>man baute</td><td><b>постро́или</b></td></tr></table>"
             "<p>Es ist egal, wer es tat, auch wenn es nur einer war: Храм <b>взорва́ли</b> – die Kirche wurde gesprengt.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="man", titel="„Man“ auf Russisch", zeichen="👥", art="luecke", regel=REGEL_MAN, runde=8, aufgaben=[
        _l("…, царь ослепи́л мастеро́в.", "Man sagt, der Zar habe die Meister geblendet.", "Говоря́т", "„man sagt“ – Mehrzahl ohne они́.", ("Говори́т", "Er/sie sagt", "Das ist eine bestimmte Person. „man“ braucht die Mehrzahl."), ("Говоря́щий", "Der Sprechende", "Das ist kein Satzverb, sondern ein Partizip.")),
        _l("Биле́ты … в ка́ссе.", "Karten verkauft man an der Kasse.", "продаю́т", "„man verkauft“ – Mehrzahl, Gegenwart.", ("продаёт", "verkauft (er, sie)", "Dann müsste dastehen, wer verkauft."), ("продава́ть", "verkaufen", "Das ist die Grundform. Hier fehlt das gebeugte Verb."), blick="kassa"),
        _l("Храм … шесть лет.", "Die Kirche baute man sechs Jahre lang.", "стро́или", "„man baute“ – Vergangenheit, Mehrzahl auf -ли.", ("стро́ил", "baute (er)", "Dann wäre die Kirche selbst der Baumeister."), ("стро́ят", "baut man (jetzt)", "Das ist Gegenwart. Der Bau war im 16. Jahrhundert."), blick="khram"),
        _l("На Ло́бном ме́сте … ука́зы царя́.", "Auf der Steintribüne verlas man die Erlasse des Zaren.", "чита́ли", "„man las“ – Vergangenheit, Mehrzahl auf -ли.", ("чита́л", "las (er)", "Das ist eine bestimmte Person. Sie müsste genannt werden."), ("чита́ла", "las (sie)", "Das ist eine bestimmte Frau. „man“ braucht die Mehrzahl."), blick="lobnoye"),
        _l("В 1931 году́ … храм Христа́ Спаси́теля.", "1931 sprengte man die Christ-Erlöser-Kathedrale.", "взорва́ли", "Wer es tat, bleibt offen: Mehrzahl ohne они́.", ("взорва́л", "sprengte (er)", "Dann müsste ein Täter genannt sein."), ("взрыва́ют", "sprengt man (gerade)", "Das ist Gegenwart. 1931 ist lange vorbei.")),
        _l("Э́тих люде́й … старообря́дцами.", "Diese Menschen nennt man Altgläubige.", "называ́ют", "„man nennt“ – Mehrzahl, Gegenwart. Danach steht der Name im Instrumental: старообря́дцами.", ("называ́ются", "heißen (sie)", "Mit -ся braucht der Satz den Nominativ: Э́ти лю́ди называ́ются …"), ("называ́ет", "nennt (er, sie)", "Dann müsste dastehen, wer sie so nennt.")),
        _l("На Па́сху … я́йца.", "Zu Ostern färbt man Eier.", "кра́сят", "„man färbt“ – Mehrzahl, Gegenwart: кра́сить → кра́сят.", ("кра́сит", "färbt (er, sie)", "Das ist nur eine Person."), ("кра́сили", "färbte man (früher)", "Das ist Vergangenheit. Eier färbt man jedes Jahr.")),
        _l("В хра́ме … ти́хо.", "In der Kirche spricht man leise.", "говоря́т", "„man spricht“ – Mehrzahl ohne они́.", ("говорю́", "spreche (ich)", "Das bin nur ich."), ("говори́ть", "sprechen", "Das ist die Grundform. Hier fehlt das gebeugte Verb."), blick="dver"),
    ]),
    dict(id="saetze", titel="Kirche und Staat in Sätzen", zeichen="🧩", art="bauen", runde=7, regel="<p>Lege den Satz aus den Wörtern. Oft steht vorn, <b>wann</b> etwas geschah, und am Ende das Neue.</p><p><b>от + Genitiv</b>: weg von – от госуда́рств<b>а</b>. <b>без + Genitiv</b>: ohne – без де́н<b>ег</b>.</p>", aufgaben=[
        dict(ru="Це́рковь отдели́ли от госуда́рства.", de="Man trennte die Kirche vom Staat.", dazu=["госуда́рство"], auch=["От госуда́рства отдели́ли це́рковь."], erkl="от госуда́рства – Genitiv, denn от (von … weg) verlangt ihn. Endung -о → -а."),
        dict(ru="Васи́лий жил без де́нег.", de="Wassili lebte ohne Geld.", dazu=["де́ньги"], namen=["Васи́лий"], auch=["Без де́нег жил Васи́лий."], erkl="без де́нег – Genitiv, denn без (ohne) verlangt ihn. де́ньги gibt es nur in der Mehrzahl."),
        dict(ru="Он говори́л лю́дям пра́вду.", de="Er sagte den Menschen die Wahrheit.", dazu=["лю́ди"], auch=["Он говори́л пра́вду лю́дям.", "Лю́дям он говори́л пра́вду."], erkl="лю́дям – Dativ, denn wem? пра́вду – Akkusativ, denn was?"),
        dict(ru="Мы кра́сим я́йца на Па́сху.", de="Wir färben zu Ostern Eier.", dazu=["Па́сха"], namen=["Па́сху", "Па́сха"], auch=["На Па́сху мы кра́сим я́йца."], erkl="на Па́сху – Akkusativ, denn на bei Festen auf die Frage wann? Endung -а → -у."),
        dict(ru="В Росси́и нет госуда́рственной рели́гии.", de="In Russland gibt es keine Staatsreligion.", dazu=["рели́гия"], namen=["Росси́и"], auch=["Госуда́рственной рели́гии в Росси́и нет.", "Нет в Росси́и госуда́рственной рели́гии."], erkl="рели́гии – Genitiv, denn nach нет (es gibt nicht) steht immer der Genitiv."),
        dict(ru="Ба́бушка мо́лится о ми́ре.", de="Die Oma betet um Frieden.", dazu=["мир"], auch=["О ми́ре мо́лится ба́бушка."], erkl="о ми́ре – Präpositiv, denn worum? о verlangt ihn. Endung -е."),
        dict(ru="Храм стои́т на Кра́сной пло́щади.", de="Die Kirche steht auf dem Roten Platz.", dazu=["пло́щадь"], namen=["Кра́сной"], auch=["На Кра́сной пло́щади стои́т храм."], erkl="на пло́щади – Präpositiv, denn wo? Weiblich auf -ь: Endung -и."),
    ]),
    dict(id="paare", titel="Wörter rund um die Kirche", zeichen="🗝️", art="paare", runde=3, regel="<p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Menschen", paare=[["патриа́рх", "der Patriarch"], ["свяще́нник", "der Priester"], ["свято́й", "der Heilige"], ["чино́вник", "der Beamte"], ["ве́рующий", "der Gläubige"]]),
        dict(titel="Was man tut", paare=[["ве́рить", "glauben"], ["моли́ться", "beten"], ["крести́ть", "taufen"], ["сомнева́ться", "zweifeln"], ["спо́рить", "streiten"]]),
        dict(titel="Feste und Begriffe", paare=[["Па́сха", "Ostern"], ["Рождество́", "Weihnachten"], ["ве́ра", "der Glaube"], ["слу́жба", "der Gottesdienst"], ["госуда́рство", "der Staat"]]),
    ]),
]
