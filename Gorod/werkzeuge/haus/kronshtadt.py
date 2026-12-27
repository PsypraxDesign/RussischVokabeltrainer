"""Kronstadt: Wörter, Drumherum, Raum, fünf Lektionen (Insel, Pegel, Damm, Marinekathedrale, Matrosenaufstand 1921), Aufträge, Übungen.
Grammatik: Höhe und Vergleich (вы́ше, ни́же, над у́ровнем мо́ря), от/до, Zahlen mit Maßen. Raum: haus_blender/kronshtadt.py · Fakten: petersburg/quellen.md
python -X utf8 werkzeuge/haus_inhalt.py kronshtadt"""
from math import pi

ZIMMER = dict(titel=("Кроншта́дт", "Kronstadt"), praep="в", hin=("Мы е́дем в Кроншта́дт.", "Wir fahren nach Kronstadt."),
              laden="Die Schiffe legen an …", farbe="#2b5fa8", nebenan=["nevskiy"],
              hinweis="Die Seefestung vor Sankt Petersburg. Tippe alles an: Jedes Ding hat einen Namen. Links ist der berühmte Pegel, rechts der Hafen.")

W = [
    ("sobor", "собо́р", "die Kathedrale", "m", "Морско́й собо́р ви́ден издалека́.", "Die Marinekathedrale sieht man von weitem.", "собо́р ist männlich: морско́й."),
    ("kupol", "ку́пол", "die Kuppel", "m", "У собо́ра огро́мный ку́пол.", "Die Kathedrale hat eine riesige Kuppel.", "у собо́ра – Genitiv: „die Kathedrale hat …“ heißt у + Genitiv."),
    ("yakor", "я́корь", "der Anker", "m", "На пло́щади стои́т большо́й я́корь.", "Auf dem Platz steht ein großer Anker.", "на пло́щади – Präpositiv, denn wo? Endung -ь → -и."),
    ("most", "мост", "die Brücke", "m", "Че́рез кана́л ведёт си́ний мост.", "Über den Kanal führt eine blaue Brücke.", "че́рез кана́л – Akkusativ, denn че́рез (über, durch) verlangt ihn."),
    ("kanal", "кана́л", "der Kanal", "m", "В кана́ле пла́вают у́тки.", "Im Kanal schwimmen Enten.", "в кана́ле – Präpositiv, denn wo? Endung -е."),
    ("futshtok", "футшто́к", "der Pegel (die Messlatte)", "m", "Футшто́к пока́зывает у́ровень воды́.", "Der Pegel zeigt den Wasserstand.", "у́ровень – Akkusativ, denn was? воды́ – Genitiv, denn wessen Stand?"),
    ("korabl", "кора́бль", "das Schiff", "m", "У прича́ла стои́т вое́нный кора́бль.", "Am Kai liegt ein Kriegsschiff.", "у прича́ла – Genitiv, denn у (an, bei). кора́бль ist männlich; Genitiv: корабля́."),
    ("prichal", "прича́л", "der Kai (die Anlegestelle)", "m", "Ка́тер подхо́дит к прича́лу.", "Das Boot kommt an den Kai.", "к прича́лу – Dativ, denn к (zu, an … heran)."),
    ("more", "мо́ре", "das Meer", "n", "Вокру́г о́строва мо́ре.", "Rings um die Insel ist Meer.", "вокру́г о́строва – Genitiv, denn вокру́г verlangt ihn."),
    ("damba", "да́мба", "der Damm", "f", "Да́мба защища́ет го́род от наводне́ний.", "Der Damm schützt die Stadt vor Überschwemmungen.", "от наводне́ний – Genitiv Mehrzahl, denn от (vor, von)."),
    ("mayak", "мая́к", "der Leuchtturm", "m", "Но́чью све́тит мая́к.", "Nachts leuchtet der Leuchtturm.", "но́чью – nachts: Instrumental der Zeit."),
    ("fort", "форт", "das Fort", "m", "В мо́ре стои́т ста́рый форт.", "Im Meer steht ein altes Fort.", "в мо́ре – Präpositiv, denn wo? мо́ре → в мо́ре."),
    ("chayka", "ча́йка", "die Möwe", "f", "Ча́йка сиди́т на ма́чте.", "Die Möwe sitzt auf dem Mast.", "на ма́чте – Präpositiv, denn wo? ма́чта → на ма́чте."),
    ("kanat", "кана́т", "das Tau", "m", "Матро́с тя́нет кана́т.", "Der Matrose zieht am Tau.", "кана́т – Akkusativ, denn тяну́ть nimmt das Objekt direkt."),
    ("machta", "ма́чта", "der Mast", "f", "Ма́чта вы́ше труб.", "Der Mast ist höher als die Schornsteine.", "труб – Genitiv Mehrzahl: nach dem Komparativ вы́ше steht „als“ ohne чем mit Genitiv."),
    ("truba", "труба́", "der Schornstein", "f", "Из трубы́ идёт дым.", "Aus dem Schornstein kommt Rauch.", "из трубы́ – Genitiv, denn из (aus)."),
    ("krug", "спаса́тельный круг", "der Rettungsring", "m", "Спаса́тельный круг виси́т на столбе́.", "Der Rettungsring hängt am Pfosten.", "на столбе́ – Präpositiv, denn wo? столб → на столбе́ (Betonung auf der Endung)."),
]

U = [
    ("bruschatka", "брусча́тка", "das Kopfsteinpflaster", "f", "По брусча́тке е́дет велосипе́д.", "Über das Pflaster fährt ein Fahrrad.", "по брусча́тке – Dativ, denn по (über, entlang)."),
    ("naberezhnaya", "на́бережная", "die Uferstraße (Ufermauer)", "f", "Мы гуля́ем по на́бережной.", "Wir spazieren am Ufer entlang.", "на́бережная wird wie ein Adjektiv gebeugt: по на́бережной."),
    ("perila", "пери́ла", "das Geländer", "pl", "Держи́сь за пери́ла!", "Halt dich am Geländer fest!", "пери́ла gibt es nur in der Mehrzahl. за + Akkusativ: woran festhalten."),
    ("tablichka", "табли́чка", "das Schild", "f", "На табли́чке напи́сано назва́ние.", "Auf dem Schild steht der Name.", "на табли́чке – Präpositiv, denn wo?"),
    ("plastinka", "пласти́на", "die Kupferplatte", "f", "На пласти́не горизонта́льная черта́.", "Auf der Platte ist ein waagerechter Strich.", "на пласти́не – Präpositiv, denn wo?"),
    ("domik", "до́мик", "das Häuschen", "m", "В до́мике рабо́тает самопи́сец.", "In dem Häuschen arbeitet der Schreibpegel.", "в до́мике – Präpositiv, denn wo?"),
    ("samopisets", "самопи́сец", "der Schreibpegel", "m", "Самопи́сец рису́ет ли́нию.", "Der Schreibpegel zeichnet eine Linie.", "ли́нию – Akkusativ, denn was? самопи́сец → самопи́сца: das е fällt aus."),
    ("postament", "постаме́нт", "der Sockel", "m", "Постаме́нт из грани́та.", "Der Sockel ist aus Granit.", "из грани́та – Genitiv, denn из (aus)."),
    ("tsep", "цепь", "die Kette", "f", "Цепь о́чень тяжёлая.", "Die Kette ist sehr schwer.", "цепь ist weiblich: тяжёлая."),
    ("kamen", "ка́мень", "der Gedenkstein", "m", "На ка́мне стои́т год.", "Auf dem Stein steht eine Jahreszahl.", "на ка́мне – Präpositiv; das е fällt aus: ка́мень → ка́мне."),
    ("plakat", "плака́т", "die Tafel mit den Forderungen", "m", "На плака́те тре́бования матро́сов.", "Auf der Tafel stehen die Forderungen der Matrosen.", "матро́сов – Genitiv Mehrzahl, denn wessen Forderungen?"),
    ("plan", "план", "der Plan (die Karte)", "m", "На пла́не видна́ вся да́мба.", "Auf dem Plan sieht man den ganzen Damm.", "на пла́не – Präpositiv, denn wo? вся да́мба – Nominativ."),
    ("derevo", "де́рево", "der Baum", "n", "Под де́ревом ла́вочка.", "Unter dem Baum ist eine Bank.", "под де́ревом – Instrumental, denn wo? под."),
    ("fonar", "фона́рь", "die Laterne", "m", "Фона́рь стои́т у скаме́йки.", "Die Laterne steht bei der Bank.", "у скаме́йки – Genitiv, denn у."),
    ("skameyka", "скаме́йка", "die Bank", "f", "Дава́й ся́дем на скаме́йку.", "Komm, wir setzen uns auf die Bank.", "на скаме́йку – Akkusativ, denn wohin?"),
    ("lodka", "ло́дка", "das Ruderboot", "f", "Ло́дка плывёт под мосто́м.", "Das Boot fährt unter der Brücke durch.", "под мосто́м – Instrumental: unter (wo?)."),
    ("veslo", "весло́", "das Ruder", "n", "В ло́дке два весла́.", "Im Boot sind zwei Ruder.", "два весла́ – nach два der Genitiv Einzahl."),
    ("utka", "у́тка", "die Ente", "f", "У́тка ныря́ет за ры́бой.", "Die Ente taucht nach einem Fisch.", "за ры́бой – Instrumental, denn за bei „holen, nach“."),
    ("illyuminator", "иллюмина́тор", "das Bullauge", "m", "В иллюмина́торе ви́ден матро́с.", "Im Bullauge sieht man einen Matrosen.", "в иллюмина́торе – Präpositiv, denn wo?"),
    ("flag", "флаг", "die Flagge", "m", "На ма́чте Андре́евский флаг.", "Am Mast weht die Andreasflagge.", "Андре́евский флаг: die Flagge der russischen Marine, weiß mit blauem Kreuz."),
    ("pushka", "пу́шка", "das Geschütz", "f", "Пу́шка смо́трит в мо́ре.", "Das Geschütz zeigt aufs Meer.", "в мо́ре – Akkusativ, denn wohin?"),
    ("kater", "ка́тер", "das Motorboot (Schlepper)", "m", "Ка́тер везёт тури́стов на форт.", "Das Boot bringt Touristen zum Fort.", "на форт – Akkusativ, denn wohin? тури́стов – Akkusativ wie Genitiv, denn Personen."),
    ("yashchik", "я́щик", "die Kiste", "m", "В я́щике ры́ба и лёд.", "In der Kiste sind Fisch und Eis.", "в я́щике – Präpositiv, denn wo?"),
    ("bochka", "бо́чка", "das Fass", "f", "Бо́чка по́лная.", "Das Fass ist voll.", "по́лный – voll: по́лная (weiblich)."),
    ("tumba", "кне́хт", "der Poller", "m", "Кана́т намо́тан на кне́хт.", "Das Tau ist um den Poller gewickelt.", "на кне́хт – Akkusativ, denn wohin?"),
    ("stolb", "столб", "der Pfosten", "m", "Круг виси́т на столбе́.", "Der Ring hängt am Pfosten.", "на столбе́ – Präpositiv; Betonung auf der Endung."),
    ("dom", "дом", "das Haus", "m", "Дом стои́т на на́бережной.", "Das Haus steht an der Uferstraße.", "на на́бережной – Präpositiv wie ein Adjektiv."),
    ("okno", "окно́", "das Fenster", "n", "Из окна́ ви́ден кана́л.", "Aus dem Fenster sieht man den Kanal.", "из окна́ – Genitiv, denn из."),
    ("krysha", "кры́ша", "das Dach", "f", "У до́мика зелёная кры́ша.", "Das Häuschen hat ein grünes Dach.", "у до́мика – Genitiv: „hat“."),
    ("dver", "дверь", "die Tür", "f", "Дверь до́мика закры́та.", "Die Tür des Häuschens ist zu.", "до́мика – Genitiv, denn wessen Tür?"),
    ("krest", "крест", "das Kreuz", "m", "На ку́поле золото́й крест.", "Auf der Kuppel ist ein goldenes Kreuz.", "на ку́поле – Präpositiv, denn wo?"),
    ("bashnya", "ба́шня", "der Turm", "f", "Сле́ва и спра́ва стоя́т две ба́шни.", "Links und rechts stehen zwei Türme.", "две ба́шни – nach две der Genitiv Einzahl."),
    ("stena", "стена́", "die Mauer", "f", "За стено́й у́лица.", "Hinter der Mauer ist eine Straße.", "за стено́й – Instrumental, denn за bei „wo?“."),
    ("nebo", "не́бо", "der Himmel", "n", "Не́бо над мо́рем се́рое.", "Der Himmel über dem Meer ist grau.", "над мо́рем – Instrumental, denn над."),
    ("gid", "экскурсово́д", "der Fremdenführer", "m", "Экскурсово́д слу́жил на фло́те.", "Der Führer hat bei der Marine gedient.", "на фло́те – bei der Marine: на + Präpositiv."),
    ("masha", "Ма́ша", "Mascha (Tochter)", "f", "Ма́ше во́семь лет.", "Mascha ist acht Jahre alt.", "Ма́ше – Dativ, denn das Alter steht im Dativ."),
    ("kolya", "Ко́ля", "Kolja (Sohn)", "m", "Ко́ля хо́чет стать матро́сом.", "Kolja will Matrose werden.", "матро́сом – Instrumental, denn стать + Instrumental."),
    ("papa", "па́па", "der Papa", "m", "Па́па смо́трит на план.", "Papa schaut auf den Plan.", "на план – Akkusativ, denn смотре́ть на."),
]

VOR = dict(gid=dict(x=16.0, z=-12.0, ry=0.2), masha=dict(x=14.6, z=-11.6, ry=0.3), kolya=dict(x=21.6, z=-11.8, ry=-0.2), papa=dict(x=22.9, z=-12.2, ry=-0.2))
AM_PEGEL = dict(gid=dict(x=10.6, z=-9.6, ry=-2.2), masha=dict(x=9.3, z=-8.6, ry=-2.6), kolya=dict(x=9.1, z=-10.2, ry=-1.9), papa=dict(x=11.4, z=-8.2, ry=-2.4))
AM_PLAN = dict(gid=dict(x=25.6, z=-13.6, ry=0.5), masha=dict(x=24.8, z=-12.8, ry=1.6), kolya=dict(x=28.8, z=-13.6, ry=-0.6), papa=dict(x=29.4, z=-12.8, ry=-1.2))
AM_HAFEN = dict(gid=dict(x=30.6, z=-15.4, ry=1.2), masha=dict(x=31.0, z=-13.8, ry=1.6), kolya=dict(x=31.4, z=-17.0, ry=1.4), papa=dict(x=29.6, z=-14.2, ry=1.3))
AM_SOBOR = dict(gid=dict(x=16.4, z=-24.0, ry=0.2), masha=dict(x=15.2, z=-23.6, ry=0.5), kolya=dict(x=21.6, z=-24.2, ry=-0.3), papa=dict(x=22.2, z=-23.4, ry=-0.3))
AM_STEIN = dict(gid=dict(x=14.9, z=-18.2, ry=0.0), masha=dict(x=15.9, z=-18.6, ry=-1.2), kolya=dict(x=9.4, z=-18.8, ry=0.9), papa=dict(x=11.9, z=-17.2, ry=3.0))

RAUM = dict(
    start=dict(x=19, z=-3.0, dreh=0.02, neig=0.17), boden="bruschatka", himmel=True, helligkeit=1.8, raster=3.0, grenzen=[0.8, -34.2, 33.4, -0.9],
    orte=[dict(ru="Вся пло́щадь", de="ganzer Platz"), dict(ru="Собо́р", de="Marinekathedrale", x=19, z=-18.8, dreh=0, neig=0.45), dict(ru="Футшто́к", de="Pegel an der Blauen Brücke", x=9.6, z=-8.6, dreh=0.6, neig=-0.2),
          dict(ru="Га́вань", de="Hafen", x=27, z=-12, dreh=-pi / 2, neig=0.05), dict(ru="Да́мба", de="Plan des Damms", x=27, z=-11.6, dreh=0, neig=-0.05),
          dict(ru="Ка́мень", de="Gedenkstein 1921", x=12.2, z=-16.0, dreh=0.1, neig=-0.1)],
    spiegel=[19, 2.5, -10],
    ansicht=dict(most=dict(x=9.6, z=-12.8, auf=dict(x=5.0, y=0.0, z=-13.6)), kanal=dict(x=8.8, z=-19.0, auf=dict(x=6.0, y=-0.55, z=-23.0)),
                korabl=dict(x=24.0, z=-18.5, auf=dict(x=37.0, y=3.0, z=-18.5))),
    figuren=dict(
        gid=dict(name="Пётр Ива́нович", stimme="maennlich", haar="#d8d5ce", oben="#1f2f4a", hose="#1d2028", **VOR["gid"]),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, **VOR["masha"]),
        kolya=dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, **VOR["kolya"]),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", **VOR["papa"])),
)

WIKI_F = ["ru.wikipedia: Кронштадтский футшток", "https://ru.wikipedia.org/wiki/Кронштадтский_футшток"]
DAMBA = ["dambaspb.ru: Защита от наводнений", "https://dambaspb.ru/flood"]
KZS = ["ru.wikipedia: КЗС", "https://ru.wikipedia.org/wiki/Комплекс_защитных_сооружений_Санкт-Петербурга_от_наводнений"]
AUFST = ["ru.wikipedia: Кронштадтское восстание", "https://ru.wikipedia.org/wiki/Кронштадтское_восстание_(1921)"]
RFE = ["RFE/RL: The crushing of the Kronstadt uprising", "https://www.rferl.org/a/crushing-of-kronstadt-uprising-lenin/31102658.html"]
TRIP = ["Путеводитель по Кронштадту", "https://experience.tripster.ru/articles/kronshtadt/"]


def _f(ru, de, richtig, *falsch):
    return (ru, de, richtig, list(falsch))


GESCHICHTEN = [
    dict(id="ostrov", ru="О́стров с коро́ной", de="Die Insel mit der Krone", zeichen="⚓", thema="Kotlin, 1704: eine Festung im Meer", quellen=[TRIP],
         szenen=[
             dict(ru="Кроншта́дт стои́т на о́строве Ко́тлин.", de="Kronstadt liegt auf der Insel Kotlin.", wer="gid", blick="plan", ort=4, figuren=AM_PLAN),
             dict(ru="Вокру́г о́строва – мо́ре.", de="Rings um die Insel ist Meer.", wer="gid", blick="more", ort=3, figuren=AM_HAFEN),
             dict(ru="В 1704 году́ Пётр постро́ил здесь форт.", de="1704 baute Peter hier ein Fort.", wer="gid", blick="fort", ort=3),
             dict(ru="Форт называ́лся Кроншло́т.", de="Das Fort hieß Kronschlot.", wer="gid", blick="fort", ort=3),
             dict(ru="Крон – э́то коро́на?", de="Kron – ist das die Krone?", wer="masha", ort=3),
             dict(ru="Да. А «штадт» – э́то го́род.", de="Ja. Und „stadt“ bedeutet Stadt.", wer="papa", ort=3),
             dict(ru="Вокру́г о́строва постро́или о́коло двадцати́ фо́ртов.", de="Rings um die Insel baute man etwa zwanzig Forts.", wer="gid", blick="fort", ort=3),
             dict(ru="Они́ защища́ли Петербу́рг с мо́ря.", de="Sie schützten Petersburg von der Seeseite.", wer="gid", blick="pushka", ort=3),
             dict(ru="А э́то мая́к?", de="Und ist das ein Leuchtturm?", wer="kolya", blick="mayak", ort=3),
             dict(ru="Да, он пока́зывает корабля́м путь.", de="Ja, er zeigt den Schiffen den Weg.", wer="gid", blick="mayak", ort=3),
             dict(ru="Я бу́ду капита́ном!", de="Ich werde Kapitän!", wer="kolya", blick="korabl", ort=3),
             dict(ru="Снача́ла научи́сь пла́вать.", de="Lerne erst einmal schwimmen.", wer="papa", blick="krug", ort=3),
         ],
         fragen=[
             _f("Где стои́т Кроншта́дт?", "Wo liegt Kronstadt?", ("На о́строве Ко́тлин.", "Auf der Insel Kotlin."), ("На За́ячьем о́строве.", "Auf der Haseninsel.", "Dort steht die Peter-und-Paul-Festung."), ("На реке́ Во́лге.", "An der Wolga.", "Die Wolga fließt weit weg.")),
             _f("Что постро́ил Пётр в 1704 году́?", "Was baute Peter 1704?", ("Форт.", "Ein Fort."), ("Теа́тр.", "Ein Theater.", "Es ging um Verteidigung."), ("Да́мбу.", "Den Damm.", "Der Damm ist viel jünger.")),
             _f("Заче́м стро́или фо́рты?", "Wozu baute man die Forts?", ("Что́бы защища́ть го́род.", "Um die Stadt zu schützen."), ("Что́бы лови́ть ры́бу.", "Um zu fischen.", "Auf den Forts standen Kanonen."), ("Что́бы принима́ть тури́стов.", "Um Touristen zu empfangen.", "Damals reiste niemand zum Vergnügen hierher.")),
             _f("Что пока́зывает мая́к?", "Was zeigt der Leuchtturm?", ("Корабля́м путь.", "Den Schiffen den Weg."), ("Вре́мя.", "Die Zeit.", "Eine Uhr ist er nicht."), ("Пого́ду.", "Das Wetter.", "Sein Licht dient den Seeleuten anders.")),
         ], ordnen=[1, 3, 7, 10, 11]),
    dict(id="futshtok", ru="Ноль Росси́и", de="Der Nullpunkt Russlands", zeichen="📏", thema="Der Pegel: вы́ше, ни́же, у́ровень мо́ря", quellen=[WIKI_F],
         szenen=[
             dict(ru="Ви́дите ре́йку у моста́?", de="Sehen Sie die Latte an der Brücke?", wer="gid", blick="futshtok", ort=2, figuren=AM_PEGEL),
             dict(ru="Э́то кроншта́дтский футшто́к.", de="Das ist der Kronstädter Pegel.", wer="gid", blick="futshtok", ort=2),
             dict(ru="У́ровень воды́ здесь изме́ряют с 1707 го́да.", de="Den Wasserstand misst man hier seit 1707.", wer="gid", blick="futshtok", ort=2),
             dict(ru="Ты ви́дишь на ре́йке ноль?", de="Siehst du die Null auf der Latte?", wer="papa", blick="plastinka", ort=2),
             dict(ru="Ви́жу! Жёлтая пласти́на.", de="Ja! Die gelbe Platte.", wer="masha", blick="plastinka", ort=2),
             dict(ru="От э́того нуля́ счита́ют высоту́ гор.", de="Von dieser Null aus misst man die Höhe der Berge.", wer="gid", blick="plastinka", ort=2),
             dict(ru="Эльбру́с – 5642 ме́тра над у́ровнем мо́ря.", de="Der Elbrus ist 5642 Meter über dem Meeresspiegel.", wer="papa", ort=2),
             dict(ru="То есть над э́той пласти́ной?", de="Also über dieser Platte?", wer="kolya", blick="plastinka", ort=2),
             dict(ru="Да, почти́ так.", de="Ja, fast so.", wer="gid", ort=2),
             dict(ru="А в до́мике самопи́сец рису́ет ли́нию.", de="Und im Häuschen zeichnet ein Schreibpegel eine Linie.", wer="gid", blick="samopisets", ort=2),
             dict(ru="Когда́ вода́ поднима́ется, ли́ния идёт вверх.", de="Wenn das Wasser steigt, geht die Linie nach oben.", wer="gid", blick="samopisets", ort=2),
             dict(ru="Я то́же нарису́ю ли́нию вверх!", de="Ich male auch eine Linie nach oben!", wer="kolya", blick="samopisets", ort=2),
         ],
         fragen=[
             _f("Что тако́е футшто́к?", "Was ist ein Pegel?", ("Ре́йка для у́ровня воды́.", "Eine Latte für den Wasserstand."), ("Большо́й мост.", "Eine große Brücke.", "Er hängt nur an der Brücke."), ("Ста́рый кора́бль.", "Ein altes Schiff.", "Er schwimmt nicht.")),
             _f("С како́го го́да изме́ряют у́ровень?", "Seit welchem Jahr misst man den Stand?", ("С 1707 го́да.", "Seit 1707."), ("С 1913 го́да.", "Seit 1913.", "Da weihte man die Kathedrale."), ("С 2011 го́да.", "Seit 2011.", "Da ging der Damm in Betrieb.")),
             _f("Что счита́ют от нуля́ футшто́ка?", "Was misst man von der Null des Pegels aus?", ("Высоту́ и глубину́.", "Höhe und Tiefe."), ("Температу́ру.", "Die Temperatur.", "Dafür braucht man ein Thermometer."), ("Вре́мя.", "Die Zeit.", "Dafür gibt es Uhren.")),
             _f("Кто рису́ет ли́нию в до́мике?", "Wer zeichnet im Häuschen die Linie?", ("Самопи́сец.", "Der Schreibpegel."), ("Ко́ля.", "Kolja.", "Er möchte es, tut es aber nicht."), ("Матро́с.", "Der Matrose.", "Das macht ein Gerät.")),
         ], ordnen=[3, 4, 6, 10, 11]),
    dict(id="damba", ru="Как останови́ли наводне́ния", de="Wie man die Fluten stoppte", zeichen="🌊", thema="Die große Flut 1824 und der Damm", quellen=[DAMBA, KZS],
         szenen=[
             dict(ru="Петербу́рг ча́сто затопля́ло.", de="Petersburg wurde oft überflutet.", wer="gid", blick="plan", ort=4, figuren=AM_PLAN),
             dict(ru="В 1824 году́ бы́ло стра́шное наводне́ние.", de="1824 gab es eine schreckliche Flut.", wer="gid", blick="more", ort=4),
             dict(ru="Пото́м инжене́р Базе́н предложи́л постро́ить да́мбу.", de="Danach schlug der Ingenieur Bazaine einen Damm vor.", wer="gid", blick="plan", ort=4),
             dict(ru="Тогда́ ду́мали, что э́то невозмо́жно.", de="Damals hielt man das für unmöglich.", wer="gid", ort=4),
             dict(ru="Да́мбу на́чали стро́ить то́лько в 1979 году́.", de="Erst 1979 begann man, den Damm zu bauen.", wer="gid", blick="damba", ort=3),
             dict(ru="В 1990-х года́х стро́йка стоя́ла.", de="In den 1990er Jahren ruhte der Bau.", wer="papa", blick="damba", ort=3),
             dict(ru="С 2011 го́да да́мба рабо́тает.", de="Seit 2011 ist der Damm in Betrieb.", wer="gid", blick="damba", ort=3),
             dict(ru="Она́ дли́ной два́дцать пять киломе́тров.", de="Er ist fünfundzwanzig Kilometer lang.", wer="gid", blick="plan", ort=4),
             dict(ru="А по да́мбе е́здят маши́ны?", de="Und fahren auf dem Damm Autos?", wer="kolya", blick="damba", ort=3),
             dict(ru="Да, а под мо́рем есть тунне́ль.", de="Ja, und unter dem Meer gibt es einen Tunnel.", wer="gid", blick="plan", ort=4),
             dict(ru="К ию́лю 2025 го́да она́ останови́ла три́дцать во́семь наводне́ний.", de="Bis Juli 2025 hat er 38 Fluten aufgehalten.", wer="gid", blick="damba", ort=3),
             dict(ru="Молоде́ц да́мба!", de="Toll, Damm!", wer="kolya", blick="damba", ort=3),
         ],
         fragen=[
             _f("Когда́ бы́ло стра́шное наводне́ние?", "Wann war die schreckliche Flut?", ("В 1824 году́.", "Im Jahr 1824."), ("В 1979 году́.", "Im Jahr 1979.", "Da begann der Bau des Damms."), ("В 2011 году́.", "Im Jahr 2011.", "Da ging der Damm in Betrieb.")),
             _f("Кто предложи́л постро́ить да́мбу?", "Wer schlug den Damm vor?", ("Инжене́р Базе́н.", "Der Ingenieur Bazaine."), ("Пётр Пе́рвый.", "Peter der Erste.", "Er war 1824 längst tot."), ("Матро́сы.", "Die Matrosen.", "Es war ein Ingenieur.")),
             _f("Что есть под мо́рем?", "Was gibt es unter dem Meer?", ("Тунне́ль.", "Einen Tunnel."), ("Метро́.", "Eine Metro.", "Autos fahren dort, keine Züge."), ("Теа́тр.", "Ein Theater.", "Es geht um den Verkehr.")),
             _f("Что де́лает да́мба?", "Was tut der Damm?", ("Остана́вливает наводне́ния.", "Er hält Fluten auf."), ("Даёт электри́чество.", "Er liefert Strom.", "Davon ist nicht die Rede."), ("Ло́вит ры́бу.", "Er fängt Fische.", "Er schützt die Stadt.")),
         ], ordnen=[2, 3, 5, 7, 11]),
    dict(id="sobor", ru="Морско́й собо́р", de="Die Marinekathedrale", zeichen="⛪", thema="Die Kirche der Seeleute", quellen=[TRIP],
         szenen=[
             dict(ru="Кака́я огро́мная це́рковь!", de="Was für eine riesige Kirche!", wer="masha", blick="sobor", ort=1, figuren=AM_SOBOR),
             dict(ru="Э́то Морско́й собо́р свято́го Никола́я.", de="Das ist die Marinekathedrale des heiligen Nikolaus.", wer="gid", blick="sobor", ort=1),
             dict(ru="Никола́й – покрови́тель моряко́в.", de="Nikolaus ist der Schutzpatron der Seeleute.", wer="gid", blick="krest", ort=1),
             dict(ru="Собо́р освяти́ли в 1913 году́.", de="Die Kathedrale weihte man 1913.", wer="gid", blick="tablichka", ort=1),
             dict(ru="Он похо́ж на Свята́ю Софи́ю в Стамбу́ле.", de="Sie ähnelt der Hagia Sophia in Istanbul.", wer="papa", blick="kupol", ort=1),
             dict(ru="Ку́пол тако́й большо́й!", de="Die Kuppel ist so groß!", wer="masha", blick="kupol", ort=1),
             dict(ru="Под ку́полом круг из о́кон.", de="Unter der Kuppel ist ein Kranz von Fenstern.", wer="gid", blick="okno", ort=1),
             dict(ru="Моряки́ ви́дели ку́пол с мо́ря.", de="Die Seeleute sahen die Kuppel vom Meer aus.", wer="gid", blick="kupol", ort=1),
             dict(ru="Зна́чит, он как мая́к?", de="Also ist sie wie ein Leuchtturm?", wer="masha", blick="mayak", ort=3),
             dict(ru="Да, немно́го.", de="Ja, ein bisschen.", wer="gid", ort=1),
             dict(ru="Внутрь то́же мо́жно зайти́.", de="Man kann auch hineingehen.", wer="gid", blick="dver", ort=1),
             dict(ru="Пойдём посмо́трим, то́лько ти́хо.", de="Gehen wir schauen, aber leise.", wer="papa", blick="dver", ort=1),
         ],
         fragen=[
             _f("Кому́ посвящён собо́р?", "Wem ist die Kathedrale geweiht?", ("Свято́му Никола́ю.", "Dem heiligen Nikolaus."), ("Петру́ Пе́рвому.", "Peter dem Ersten.", "Er war kein Heiliger."), ("Васи́лию Блаже́нному.", "Wassili dem Seligen.", "Seine Kirche steht in Moskau.")),
             _f("Когда́ его́ освяти́ли?", "Wann wurde sie geweiht?", ("В 1913 году́.", "Im Jahr 1913."), ("В 1704 году́.", "Im Jahr 1704.", "Da entstand das erste Fort."), ("В 1824 году́.", "Im Jahr 1824.", "Da kam die große Flut.")),
             _f("На что похо́ж собо́р?", "Woran erinnert die Kathedrale?", ("На Свята́ю Софи́ю.", "An die Hagia Sophia."), ("На кре́мль.", "An einen Kreml.", "Sie hat eine große Kuppel wie eine Kirche in Istanbul."), ("На вокза́л.", "An einen Bahnhof.", "Es geht um ein berühmtes Gotteshaus.")),
             _f("Что ви́дели моряки́ с мо́ря?", "Was sahen die Seeleute vom Meer aus?", ("Ку́пол.", "Die Kuppel."), ("Крова́ть.", "Ein Bett.", "Etwas Großes und Hohes."), ("Ка́мень.", "Einen Stein.", "Ein Stein wäre vom Meer nicht zu sehen.")),
         ], ordnen=[2, 4, 7, 8]),
    dict(id="vosstanie", ru="Восста́ние 1921 го́да", de="Der Aufstand von 1921", zeichen="✊", thema="Die Matrosen fordern Freiheit. Vorsichtig: die Zahlen sind teils umstritten", quellen=[AUFST, RFE],
         szenen=[
             dict(ru="Что напи́сано на э́том ка́мне?", de="Was steht auf diesem Stein?", wer="masha", blick="kamen", ort=5, figuren=AM_STEIN),
             dict(ru="Здесь пи́шут о восста́нии 1921 го́да.", de="Hier steht etwas über den Aufstand von 1921.", wer="gid", blick="tablichka", ort=5),
             dict(ru="По́сле гражда́нской войны́ бы́ло го́лодно.", de="Nach dem Bürgerkrieg herrschte Hunger.", wer="gid", ort=5),
             dict(ru="Матро́сы вы́ставили свои́ тре́бования.", de="Die Matrosen stellten ihre Forderungen.", wer="gid", blick="plakat", ort=5),
             dict(ru="Они́ хоте́ли свобо́дных вы́боров в Сове́ты.", de="Sie wollten freie Wahlen in die Räte.", wer="gid", blick="plakat", ort=5),
             dict(ru="И свобо́ды сло́ва.", de="Und Redefreiheit.", wer="papa", blick="plakat", ort=5),
             dict(ru="Пе́рвого ма́рта на пло́щади бы́ло о́коло пятна́дцати ты́сяч челове́к.", de="Am 1. März waren etwa 15.000 Menschen auf dem Platz.", wer="gid", blick="yakor", ort=0),
             dict(ru="Кра́сная а́рмия атакова́ла по льду.", de="Die Rote Armee griff über das Eis an.", wer="gid", blick="more", ort=3),
             dict(ru="Восста́ние подави́ли в ма́рте.", de="Der Aufstand wurde im März niedergeschlagen.", wer="gid", blick="kamen", ort=5),
             dict(ru="Мно́гих расстреля́ли, а ты́сячи бежа́ли в Финля́ндию.", de="Viele wurden erschossen, Tausende flohen nach Finnland.", wer="gid", ort=5),
             dict(ru="Ско́лько поги́бло, то́чно неизве́стно.", de="Wie viele starben, weiß man nicht genau.", wer="gid", ort=5),
             dict(ru="В 1994 году́ матро́сов реабилити́ровали.", de="1994 wurden die Matrosen rehabilitiert.", wer="gid", blick="tablichka", ort=5),
         ],
         fragen=[
             _f("Когда́ бы́ло восста́ние?", "Wann war der Aufstand?", ("В 1921 году́.", "Im Jahr 1921."), ("В 1905 году́.", "Im Jahr 1905.", "Da gab es frühere Unruhen, hier geht es um die Zeit nach dem Bürgerkrieg."), ("В 1941 году́.", "Im Jahr 1941.", "Da begann der Krieg mit Deutschland.")),
             _f("Чего́ хоте́ли матро́сы?", "Was wollten die Matrosen?", ("Свобо́дных вы́боров.", "Freie Wahlen."), ("Но́вого царя́.", "Einen neuen Zaren.", "Sie wollten die Räte, keine Monarchie."), ("Бо́льше корабле́й.", "Mehr Schiffe.", "Es ging um Rechte und Versorgung.")),
             _f("Куда́ бежа́ли ты́сячи?", "Wohin flohen Tausende?", ("В Финля́ндию.", "Nach Finnland."), ("В По́льшу.", "Nach Polen.", "Das nächste Land ist im Norden."), ("В Москву́.", "Nach Moskau.", "Dort saß die Regierung, gegen die sie sich wandten.")),
             _f("Что изве́стно о поги́бших?", "Was weiß man über die Toten?", ("То́чное число́ неизве́стно.", "Die genaue Zahl ist unbekannt."), ("Поги́бших не́ было.", "Es gab keine Toten.", "Es gab heftige Kämpfe."), ("Поги́б оди́н челове́к.", "Ein Mensch starb.", "Es waren viele, aber die Angaben gehen auseinander.")),
         ], ordnen=[3, 4, 7, 9, 12]),
]


def _a(ru, de, ziel, hinweis, danach, **falsch):
    d = dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach)
    if falsch:
        d["falsch"] = falsch
    return d


AUFTRAG = dict(stufe="Landgang in Kronstadt", titel="Зада́ния на берегу́", text="Der alte Seemann stellt Aufgaben. Hör zu und tippe an, was gemeint ist. Der Knopf „Hinführen“ hilft.", runde=8, aufgaben=[
    _a("Покажи́ футшто́к.", "Zeig den Pegel.", "futshtok", "Eine Latte am Brückenpfeiler, unten im Kanal.", ("Молоде́ц, э́то он.", "Gut, das ist er."), most="Das ist die Brücke. Der Pegel hängt an ihrem Pfeiler.", domik="Das ist das Häuschen. Die Latte steht am Kanal."),
    _a("Где я́корь?", "Wo ist der Anker?", "yakor", "Mitten auf dem Platz.", ("Тяжёлый, пра́вда?", "Schwer, nicht wahr?"), postament="Das ist nur der Sockel. Schau darüber."),
    _a("Как перейти́ че́рез кана́л?", "Wie kommt man über den Kanal?", "most", "Blau mit goldenen Knöpfen.", ("По Си́нему мосту́.", "Über die Blaue Brücke."), kanal="Das ist der Kanal selbst. Gesucht ist der Weg hinüber."),
    _a("Покажи́ самопи́сец.", "Zeig den Schreibpegel.", "samopisets", "Vor dem gelben Häuschen.", ("Он рису́ет у́ровень воды́.", "Er zeichnet den Wasserstand."), domik="Das ist das Häuschen. Das Gerät steht davor."),
    _a("Где мо́жно взять спаса́тельный круг?", "Wo bekommt man einen Rettungsring?", "krug", "Rot-weiß, am Hafen.", ("То́лько для беды́!", "Nur für den Notfall!"), stolb="Das ist der Pfosten. Der Ring hängt daran."),
    _a("Найди́ мая́к.", "Finde den Leuchtturm.", "mayak", "Weit hinten am Meer.", ("Но́чью он све́тит.", "Nachts leuchtet er."), fort="Das ist ein Fort. Der Leuchtturm ist schlank und weiß."),
    _a("Что лежи́т за мо́рем, дли́нное?", "Was liegt draußen im Meer, ganz lang?", "damba", "Ein grauer Streifen am Horizont.", ("Да, э́то да́мба.", "Ja, das ist der Damm."), more="Das ist das Meer. Gesucht ist der lange Streifen darauf."),
    _a("Покажи́ план да́мбы.", "Zeig den Plan des Damms.", "plan", "Eine große Karte auf dem Platz.", ("Два́дцать пять киломе́тров!", "Fünfundzwanzig Kilometer!"), damba="Das ist der Damm selbst. Gesucht ist die Karte."),
    _a("Где тре́бования матро́сов?", "Wo stehen die Forderungen der Matrosen?", "plakat", "Eine Tafel links vom Stein.", ("Прочита́йте внима́тельно.", "Lesen Sie aufmerksam."), kamen="Das ist der Gedenkstein. Die Forderungen stehen daneben."),
    _a("Кто сиди́т на ма́чте?", "Wer sitzt auf dem Mast?", "chayka", "Ein weißer Vogel.", ("Ча́йка хо́чет ры́бу.", "Die Möwe will Fisch."), machta="Das ist der Mast. Wer sitzt ganz oben?"),
    _a("Покажи́ вое́нный кора́бль.", "Zeig das Kriegsschiff.", "korabl", "Grau, am Kai.", ("Како́й большо́й!", "Wie groß!"), kater="Das ist das kleine rote Boot."),
    _a("Где пла́вают у́тки?", "Wo schwimmen die Enten?", "kanal", "Unter der Brücke.", ("В кана́ле, коне́чно.", "Im Kanal natürlich."), more="Im Meer sind keine Enten zu sehen."),
    _a("Мы хоти́м посиде́ть. Где?", "Wir möchten sitzen. Wo?", "skameyka", "Am Rand des Platzes.", ("Дава́йте отдохнём.", "Ruhen wir uns aus."), tumba="Auf dem Poller sitzt man nicht gern."),
    _a("Найди́ крест на собо́ре.", "Finde das Kreuz auf der Kathedrale.", "krest", "Ganz oben auf der Kuppel.", ("Отли́чно.", "Ausgezeichnet."), kupol="Das ist die Kuppel. Schau höher."),
])


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="hoehe", titel="Höher, tiefer, länger", zeichen="📏", art="luecke", runde=8, regel="<p><b>над</b> + Instrumental: über. <b>под</b> + Instrumental: unter. Komparativ: <b>вы́ше</b> (höher), <b>ни́же</b> (tiefer), <b>длинне́е</b> (länger) – danach Genitiv oder <b>чем</b>.</p>", aufgaben=[
        _l("Эльбру́с высоко́ над …", "Der Elbrus liegt hoch über dem Meer.", "мо́рем", "над + Instrumental, denn wo? Endung -ем.", ("мо́ре", "das Meer", "Nach над braucht man den Instrumental."), ("мо́ря", "des Meeres", "Genitiv passt nach у́ровнем: над у́ровнем мо́ря."), blick="more"),
        _l("5642 ме́тра над у́ровнем …", "5642 Meter über dem Meeresspiegel.", "мо́ря", "Genitiv, denn wessen Spiegel? мо́ре → мо́ря.", ("мо́рем", "dem Meer", "Nach у́ровнем steht der Genitiv."), ("мо́ре", "das Meer", "Genitiv: мо́ря.")),
        _l("Ма́чта … трубы́.", "Der Mast ist höher als der Schornstein.", "вы́ше", "Komparativ von высо́кий, danach Genitiv.", ("высо́кая", "hoch (weibl.)", "Für „höher als“ braucht man den Komparativ."), ("ни́же", "tiefer", "Der Mast ist der höhere."), blick="machta"),
        _l("Да́мба … моста́.", "Der Damm ist länger als die Brücke.", "длинне́е", "Komparativ von дли́нный, danach Genitiv.", ("дли́нная", "lang", "Für den Vergleich braucht man den Komparativ."), ("коро́че", "kürzer", "Der Damm ist viel länger.")),
        _l("Ло́дка плывёт под …", "Das Boot fährt unter der Brücke durch.", "мосто́м", "под + Instrumental, denn wo?", ("мосту́", "der Brücke", "Dativ steht nach по, nicht nach под."), ("мост", "die Brücke", "Nach под braucht man einen Fall."), blick="most"),
        _l("Мы идём по … .", "Wir gehen über das Pflaster.", "брусча́тке", "по + Dativ.", ("брусча́тку", "das Pflaster (Akk.)", "по verlangt den Dativ."), ("брусча́тка", "das Pflaster", "Nach по: брусча́тке.")),
        _l("С 2011 … да́мба рабо́тает.", "Seit 2011 ist der Damm in Betrieb.", "го́да", "Genitiv, denn с (seit).", ("году́", "im Jahr", "с verlangt den Genitiv."), ("год", "das Jahr", "с verlangt den Genitiv: го́да.")),
        _l("Да́мба защища́ет от …", "Der Damm schützt vor Fluten.", "наводне́ний", "от + Genitiv Mehrzahl.", ("наводне́ния", "eine Flut / Fluten", "Nach от der Genitiv Mehrzahl auf -ий."), ("наводне́ниям", "den Fluten", "Dativ passt nicht: от verlangt den Genitiv.")),
    ]),
    dict(id="saetze", titel="Kronstadt in Sätzen", zeichen="🧩", art="bauen", runde=7, regel="<p>Lege den Satz aus den Wörtern.</p>", aufgaben=[
        dict(ru="Кроншта́дт стои́т на о́строве.", de="Kronstadt liegt auf einer Insel.", dazu=["о́стров"], auch=["На о́строве стои́т Кроншта́дт."], erkl="на о́строве – Präpositiv, denn wo?"),
        dict(ru="Да́мба защища́ет го́род от наводне́ний.", de="Der Damm schützt die Stadt vor Fluten.", dazu=["наводне́ния"], auch=["От наводне́ний го́род защища́ет да́мба."], erkl="го́род – Akkusativ, denn was? от наводне́ний – Genitiv."),
        dict(ru="Мая́к пока́зывает корабля́м путь.", de="Der Leuchtturm zeigt den Schiffen den Weg.", dazu=["корабли́"], auch=["Мая́к пока́зывает путь корабля́м."], erkl="корабля́м – Dativ, denn wem? путь – Akkusativ, denn was?"),
        dict(ru="У собо́ра огро́мный ку́пол.", de="Die Kathedrale hat eine riesige Kuppel.", dazu=["собо́р"], auch=["Ку́пол у собо́ра огро́мный."], erkl="у собо́ра – Genitiv: „hat“."),
        dict(ru="Матро́сы хоте́ли свобо́дных вы́боров.", de="Die Matrosen wollten freie Wahlen.", dazu=["вы́боры"], auch=["Свобо́дных вы́боров хоте́ли матро́сы."], erkl="вы́боров – Genitiv, denn хоте́ть mit etwas, das es noch nicht gibt, nimmt oft den Genitiv."),
        dict(ru="Ча́йка сиди́т на ма́чте.", de="Die Möwe sitzt auf dem Mast.", dazu=["ма́чту"], auch=["На ма́чте сиди́т ча́йка."], erkl="на ма́чте – Präpositiv, denn wo?"),
        dict(ru="Вода́ поднима́ется вы́ше нуля́.", de="Das Wasser steigt über Null.", dazu=["ноль"], auch=["Вы́ше нуля́ поднима́ется вода́."], erkl="вы́ше нуля́ – Genitiv nach dem Komparativ."),
    ]),
    dict(id="paare", titel="Wörter rund um den Hafen", zeichen="🗝️", art="paare", runde=3, regel="<p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Am Wasser", paare=[["прича́л", "der Kai"], ["да́мба", "der Damm"], ["мая́к", "der Leuchtturm"], ["о́стров", "die Insel"], ["наводне́ние", "die Überschwemmung"]]),
        dict(titel="Auf dem Schiff", paare=[["кора́бль", "das Schiff"], ["ма́чта", "der Mast"], ["матро́с", "der Matrose"], ["капита́н", "der Kapitän"], ["кана́т", "das Tau"]]),
        dict(titel="Was man tut", paare=[["пла́вать", "schwimmen"], ["защища́ть", "schützen"], ["изме́рить", "messen"], ["тяну́ть", "ziehen"], ["стро́ить", "bauen"]]),
    ]),
]
