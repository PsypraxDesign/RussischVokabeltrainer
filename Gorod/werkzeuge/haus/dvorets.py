"""Saal im Großen Kremlpalast (зал): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Grammatik: Genitiv und Kurzform des Passivs.
Raum: werkzeuge/haus_blender/dvorets.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py dvorets · Fakten: haus_blender/kreml_quellen.md"""
from math import pi

ZIMMER = dict(titel=("Зал дворца́", "Saal im Kremlpalast"), praep="в", hin=("Я иду́ во дворе́ц.", "Ich gehe in den Palast."),
              laden="Die Kronleuchter werden angezündet …", farbe="#a9863a", nebenan=["kreml", "pressa"],
              hinweis="Schau dich im Saal um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("gerb", "герб", "das Wappen", "m", "Над трибу́ной виси́т герб Росси́и.", "Über dem Rednerpult hängt das Wappen Russlands.", "Росси́и – Genitiv, denn wessen Wappen? Endung -я → -и."),
    ("flag", "флаг", "die Flagge", "m", "Флаг Росси́и бе́лый, си́ний и кра́сный.", "Die Flagge Russlands ist weiß, blau und rot.", "Росси́и – Genitiv, denn wessen Flagge? Endung -и."),
    ("konstitutsiya", "конститу́ция", "die Verfassung", "f", "Конститу́ция — гла́вный зако́н страны́.", "Die Verfassung ist das oberste Gesetz des Landes.", "страны́ – Genitiv, denn wessen Gesetz? Endung -а → -ы."),
    ("tribuna", "трибу́на", "das Rednerpult", "f", "Ора́тор стои́т на трибу́не.", "Der Redner steht am Rednerpult.", "на трибу́не – Präpositiv, denn wo? Endung -а → -е. Auf dem трибу́на steht man: на."),
    ("mikrofon", "микрофо́н", "das Mikrofon", "m", "Микрофо́н стои́т на трибу́не.", "Das Mikrofon steht auf dem Rednerpult.", "на трибу́не – Präpositiv, denn wo? Endung -е."),
    ("stend", "стенд", "die Schautafel", "m", "На сте́нде схе́ма трёх ветве́й вла́сти.", "Auf der Schautafel ist ein Schema der drei Gewalten.", "вла́сти – Genitiv, denn Zweige wessen? Weibliches Wort auf -ь: власть → вла́сти."),
    ("kolonna", "коло́нна", "die Säule", "f", "В за́ле стоя́т бе́лые коло́нны.", "Im Saal stehen weiße Säulen.", "в за́ле – Präpositiv, denn wo? коло́нны – Mehrzahl."),
    ("lyustra", "лю́стра", "der Kronleuchter", "f", "Под потолко́м гори́т лю́стра.", "Unter der Decke leuchtet ein Kronleuchter.", "под потолко́м – Instrumental, denn под bei „wo?“: потоло́к → потолко́м."),
    ("karta", "ка́рта", "die Landkarte", "f", "На ка́рте города́ Росси́и.", "Auf der Karte sind Städte Russlands.", "Росси́и – Genitiv, denn wessen Städte? на ка́рте – Präpositiv, denn wo?"),
    ("vitrina", "витри́на", "die Vitrine", "f", "В витри́не лежи́т ста́рая гра́мота.", "In der Vitrine liegt eine alte Urkunde.", "в витри́не – Präpositiv, denn wo? Endung -а → -е."),
    ("stol", "стол", "der Tisch", "m", "На столе́ лежи́т кни́га под стекло́м.", "Auf dem Tisch liegt ein Buch unter Glas.", "на столе́ – Präpositiv, denn wo? под стекло́м – Instrumental, denn под bei „wo?“."),
    ("stul", "стул", "der Stuhl", "m", "Го́сти сидя́т на сту́льях.", "Die Gäste sitzen auf Stühlen.", "на сту́льях – Präpositiv Mehrzahl, denn wo? стул → сту́лья → на сту́льях."),
    ("dorozhka", "доро́жка", "der Läufer (Teppich)", "f", "Кра́сная доро́жка ведёт к трибу́не.", "Ein roter Läufer führt zum Rednerpult.", "к трибу́не – Dativ, denn zu wem/was hin? Nach к steht der Dativ."),
    ("dver", "дверь", "die Tür", "f", "Дверь за́ла закры́та.", "Die Saaltür ist geschlossen.", "за́ла – Genitiv, denn wessen Tür? закры́та – Kurzform, weiblich wie дверь."),
    ("okno", "окно́", "das Fenster", "n", "Из окна́ ви́ден Кремль.", "Vom Fenster aus sieht man den Kreml.", "из окна́ – Genitiv, denn из (aus) verlangt ihn. ви́ден – Kurzform: ist zu sehen."),
    ("gid", "гид", "die Führerin", "m", "Гид расска́зывает о дворце́.", "Die Führerin erzählt vom Palast.", "гид ist grammatisch männlich, auch wenn es eine Frau ist. о дворце́ – Präpositiv, denn worüber?"),
]

U = [
    ("parket", "парке́т", "das Parkett", "m", "Парке́т на полу́ о́чень краси́вый.", "Das Parkett auf dem Boden ist sehr schön.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("gramota", "гра́мота", "die Urkunde", "f", "Э́то гра́мота про́шлых веко́в.", "Das ist eine Urkunde aus vergangenen Jahrhunderten.", "веко́в – Genitiv Mehrzahl, denn wessen/aus welcher Zeit? век → веко́в."),
    ("orden", "о́рден", "der Orden", "m", "О́рден лежи́т под стекло́м.", "Der Orden liegt unter Glas.", "под стекло́м – Instrumental, denn под bei „wo?“."),
    ("kolpak", "стекля́нный колпа́к", "die Glashaube", "m", "Кни́га лежи́т под стекля́нным колпако́м.", "Das Buch liegt unter einer Glashaube.", "под колпако́м – Instrumental, denn под bei „wo?“: колпа́к → колпако́м."),
    ("ograzhdenie", "огражде́ние", "die Absperrung", "n", "Не заходи́те за огражде́ние!", "Gehen Sie nicht hinter die Absperrung!", "за огражде́ние – Akkusativ, denn wohin? sächlich: wie im Nominativ."),
    ("tablichka", "табли́чка", "das Hinweisschild", "f", "На табли́чке напи́сано: не тро́гать.", "Auf dem Schild steht: nicht berühren.", "на табли́чке – Präpositiv, denn wo? напи́сано – Kurzform: steht geschrieben."),
    ("drevko", "дре́вко", "die Fahnenstange", "n", "Флаг виси́т на дре́вке.", "Die Flagge hängt an der Stange.", "на дре́вке – Präpositiv, denn wo? Endung -о → -е."),
    ("pomost", "помо́ст", "das Podest", "m", "Трибу́на стои́т на помо́сте.", "Das Rednerpult steht auf dem Podest.", "на помо́сте – Präpositiv, denn wo? Endung -е."),
    ("lepnina", "лепни́на", "der Stuck", "f", "На стене́ бе́лая лепни́на и зо́лото.", "An der Wand sind weißer Stuck und Gold.", "лепни́на steht nur in der Einzahl. на стене́ – Präpositiv, denn wo?"),
    ("kapitel", "капите́ль", "das Kapitell", "f", "Капите́ль коло́нны золота́я.", "Das Kapitell der Säule ist golden.", "коло́нны – Genitiv, denn wessen Kapitell? Endung -а → -ы."),
    ("svecha", "свеча́", "die Kerze", "f", "На лю́стре мно́го свече́й.", "Am Leuchter sind viele Kerzen.", "свече́й – Genitiv Mehrzahl nach мно́го. свеча́ → свече́й."),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Кра́сные што́ры вися́т на о́кнах.", "Rote Vorhänge hängen an den Fenstern.", "на о́кнах – Präpositiv Mehrzahl, denn wo?"),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Подоко́нник о́чень широ́кий.", "Die Fensterbank ist sehr breit.", "männlich: широ́кий подоко́нник."),
    ("stena", "стена́", "die Wand", "f", "Ка́рта виси́т на стене́.", "Die Karte hängt an der Wand.", "на стене́ – Präpositiv, denn wo? Endung -а → -е."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Высо́кий потоло́к укра́шен зо́лотом.", "Die hohe Decke ist mit Gold geschmückt.", "зо́лотом – Instrumental, denn womit? укра́шен – Kurzform: ist geschmückt."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус золото́й.", "Die Fußleiste ist golden.", "männlich: золото́й пли́нтус."),
    ("vaza", "ва́за", "die Vase", "f", "В ва́зе стоя́т цветы́.", "In der Vase stehen Blumen.", "в ва́зе – Präpositiv, denn wo? Endung -а → -е."),
    ("buket", "буке́т", "der Blumenstrauß", "m", "Буке́т для госте́й краси́вый.", "Der Strauß für die Gäste ist schön.", "для госте́й – Genitiv, denn для (für) verlangt ihn: гость → госте́й."),
    ("postament", "постаме́нт", "der Sockel", "m", "Ва́за стои́т на постаме́нте.", "Die Vase steht auf einem Sockel.", "на постаме́нте – Präpositiv, denn wo? Endung -е."),
    ("skameyka", "скаме́йка", "die Sitzbank", "f", "У стены́ стои́т скаме́йка.", "An der Wand steht eine Bank.", "у стены́ – Genitiv, denn у (bei, an) verlangt ihn: стена́ → стены́."),
    ("stolik", "сто́лик", "das Tischchen", "m", "Брошю́ры лежа́т на сто́лике.", "Die Broschüren liegen auf dem Tischchen.", "на сто́лике – Präpositiv, denn wo? Endung -е."),
    ("broshyura", "брошю́ра", "die Broschüre", "f", "Я беру́ брошю́ру о дворце́.", "Ich nehme eine Broschüre über den Palast.", "брошю́ру – Akkusativ, denn was? о дворце́ – Präpositiv, denn worüber?"),
    ("sumka", "су́мка", "die Tasche", "f", "На сту́ле чья́-то су́мка.", "Auf dem Stuhl liegt jemandes Tasche.", "на сту́ле – Präpositiv, denn wo? чья́-то – irgendjemandes (weiblich wie су́мка)."),
    ("bloknot", "блокно́т", "der Notizblock", "m", "Мой блокно́т лежи́т на сту́ле.", "Mein Notizblock liegt auf dem Stuhl.", "на сту́ле – Präpositiv, denn wo? Endung -е."),
    ("chasy", "часы́", "die Uhr (Standuhr)", "pl", "Больши́е часы́ стоя́т у стены́.", "Die große Uhr steht an der Wand.", "часы́ gibt es nur in der Mehrzahl. у стены́ – Genitiv nach у."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у verlangt ihn: дверь → две́ри."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка внизу́ у стены́.", "Die Steckdose ist unten an der Wand.", "у стены́ – Genitiv nach у."),
    ("masha", "Ма́ша", "Mascha (Tochter)", "f", "Ма́ша смо́трит на орла́.", "Mascha schaut den Adler an.", "орла́ – Akkusativ, denn auf wen? на орла́: männlich belebt wie im Genitiv."),
    ("dedushka", "де́душка", "der Opa", "m", "Де́душка был учи́телем исто́рии.", "Opa war Geschichtslehrer.", "учи́телем – Instrumental nach был (früherer Beruf). исто́рии – Genitiv, denn welcher Lehrer?"),
    ("studentka", "студе́нтка", "die Studentin", "f", "Студе́нтка пи́шет о вла́сти.", "Die Studentin schreibt über die Staatsgewalt.", "о вла́сти – Präpositiv, denn worüber? власть (weiblich) → о вла́сти."),
]

RAUM = dict(
    start=dict(x=8.0, z=-0.9, dreh=0, neig=0.05), boden="parket",
    orte=[dict(ru="Весь зал", de="ganzer Saal"), dict(ru="Трибу́на", de="Rednerpult", x=8.0, z=-6.0, dreh=0, neig=0.12),
          dict(ru="Конститу́ция", de="Verfassung", x=10.4, z=-5.6, dreh=-0.4, neig=-0.25), dict(ru="Стенд", de="Schautafel", x=3.9, z=-5.6, dreh=0.45, neig=-0.05),
          dict(ru="Витри́на и ка́рта", de="Vitrine und Karte", x=12.8, z=-5.0, dreh=-pi / 2, neig=0), dict(ru="О́кна", de="Fenster", x=4.0, z=-5.0, dreh=pi / 2, neig=0.1)],
    spiegel=[8.0, 1.6, -5.0],
    figuren=dict(
        gid=dict(name="Еле́на Серге́евна", stimme="weiblich", frau=True, haar="#7a4a2c", oben="#2f4a6b", hose="#2c3038", x=9.3, z=-5.9, ry=-0.3),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, x=7.7, z=-5.4, ry=0.5),
        dedushka=dict(name="Ива́н Ильи́ч", stimme="maennlich", haar="#d8d5ce", oben="#7a6a4a", hose="#4a4238", x=6.5, z=-5.7, ry=0.7),
        studentka=dict(name="А́нна", stimme="weiblich", frau=True, haar="#2c2420", oben="#b0674a", hose="#3a4a5f", x=4.2, z=-6.3, ry=pi + 0.7)),
)

GESCHICHTEN = [
    dict(id="ekskursiya", ru="Экску́рсия Ма́ши", de="Maschas Klassenausflug", zeichen="🏛️", thema="Im Saal: wessen? Der Genitiv",
         szenen=[
             dict(ru="Ма́ша на экску́рсии во дворце́.", de="Mascha ist auf einem Ausflug im Palast.", blick="masha", figuren=dict(gid=dict(x=9.3, z=-5.9, ry=-0.3), masha=dict(x=7.7, z=-5.4, ry=0.5))),
             dict(ru="С ней де́душка, бы́вший учи́тель.", de="Bei ihr ist Opa, ein früherer Lehrer.", blick="dedushka"),
             dict(ru="Э́то пара́дный зал дворца́.", de="Das ist der Prunksaal des Palastes.", wer="gid"),
             dict(ru="Наверху́ вы ви́дите герб Росси́и.", de="Oben sehen Sie das Wappen Russlands.", wer="gid", blick="gerb"),
             dict(ru="А почему́ у орла́ две головы́?", de="Und warum hat der Adler zwei Köpfe?", wer="masha", blick="gerb"),
             dict(ru="Ча́сто говоря́т: он смо́трит на восто́к и на за́пад.", de="Oft sagt man: Er schaut nach Osten und nach Westen.", wer="dedushka"),
             dict(ru="Ма́ша идёт к столу́ с кни́гой.", de="Mascha geht zum Tisch mit dem Buch.", blick="konstitutsiya", figuren=dict(masha=dict(x=10.2, z=-5.8, ry=pi - 0.4))),
             dict(ru="Не тро́гай! Э́то гла́вный зако́н страны́.", de="Nicht anfassen! Das ist das oberste Gesetz des Landes.", wer="gid", blick="konstitutsiya"),
             dict(ru="А кто гла́вный в стране́?", de="Und wer ist in dem Land der Oberste?", wer="masha"),
             dict(ru="По Конститу́ции, исто́чник вла́сти — наро́д.", de="Laut Verfassung ist das Volk die Quelle der Macht.", wer="dedushka"),
             dict(ru="А кто гла́вный у нас до́ма?", de="Und wer ist bei uns zu Hause der Oberste?", wer="masha"),
             dict(ru="Коне́чно, ба́бушка!", de="Natürlich Oma!", wer="dedushka"),
         ],
         fragen=[
             ("Где Ма́ша?", "Wo ist Mascha?", ("Она́ во дворце́.", "Sie ist im Palast."),
              [("Она́ в шко́ле.", "Sie ist in der Schule.", "Die Klasse macht einen Ausflug. Denk an den ersten Satz."), ("Она́ в музе́е теа́тра.", "Sie ist im Theatermuseum.", "Ein Theater kommt nicht vor.")]),
             ("Кто де́душка?", "Wer ist Opa?", ("Он бы́вший учи́тель.", "Er ist ein früherer Lehrer."),
              [("Он гид во дворце́.", "Er ist Führer im Palast.", "Führerin ist Elena Sergejewna."), ("Он де́тский врач.", "Er ist Kinderarzt.", "Vom Beruf Arzt ist nicht die Rede.")]),
             ("Что нельзя́ тро́гать?", "Was darf man nicht anfassen?", ("Конститу́цию.", "Die Verfassung."),
              [("Герб.", "Das Wappen.", "Das Wappen hängt hoch oben, dorthin kommt Mascha gar nicht."), ("Флаг.", "Die Flagge.", "Mascha geht zum Tisch mit dem Buch.")]),
             ("Кто гла́вный до́ма?", "Wer ist zu Hause der Oberste?", ("Ба́бушка.", "Die Oma."),
              [("Ма́ма.", "Die Mama.", "Opa nennt eine andere Person."), ("Ма́ша.", "Mascha.", "Mascha fragt nur. Die Antwort gibt Opa.")]),
         ], ordnen=[1, 4, 7, 8, 12]),
]

AUFTRAG = dict(stufe="Führung im Saal", titel="Экску́рсия во дворце́", text="Elena führt durch den Saal. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Покажи́ мне герб Росси́и.", de="Zeig mir das Wappen Russlands.", ziel="gerb", hinweis="Der Adler mit zwei Köpfen hängt hoch an der Nordwand.", danach=("Ве́рно, э́то герб!", "Richtig, das ist das Wappen!"), falsch=dict(flag="Das ist флаг – die Flagge. Gesucht ist das Wappen mit dem Adler.")),
    dict(ru="Найди́ флаг Росси́и.", de="Finde die Flagge Russlands.", ziel="flag", hinweis="Sie hat drei Streifen: weiß, blau, rot.", danach=("Молоде́ц!", "Gut gemacht!"), falsch=dict(drevko="Das ist дре́вко, die Stange. Gesucht ist das Tuch daran.", gerb="Das ist герб – das Wappen. Die Flagge hat Streifen.")),
    dict(ru="Где гла́вный зако́н страны́?", de="Wo ist das oberste Gesetz des Landes?", ziel="konstitutsiya", hinweis="Ein rotes Buch unter Glas.", danach=("Э́то Конститу́ция.", "Das ist die Verfassung."), falsch=dict(gramota="гра́мота ist eine alte Urkunde. Das oberste Gesetz ist die Verfassung.", kolpak="Das ist die Glashaube. Darunter liegt das Buch.")),
    dict(ru="Покажи́ схе́му трёх ветве́й вла́сти.", de="Zeig das Schema der drei Gewalten.", ziel="stend", hinweis="Eine Tafel auf einem Gestell.", danach=("Здесь три ве́тви вла́сти.", "Hier sind die drei Gewalten."), falsch=dict(karta="Das ist die Landkarte. Die Gewalten stehen auf der Tafel am Gestell.")),
    dict(ru="Покажи́ ме́сто ора́тора.", de="Zeig den Platz des Redners.", ziel="tribuna", hinweis="Ein hohes Holzpult mit Mikrofon.", danach=("Э́то трибу́на.", "Das ist das Rednerpult."), falsch=dict(mikrofon="Fast! Das ist das Mikrofon. Der Redner steht am Pult.")),
    dict(ru="Найди́ ка́рту городо́в Росси́и.", de="Finde die Karte der Städte Russlands.", ziel="karta", hinweis="Sie hängt an der Ostwand.", danach=("Вот Москва́!", "Da ist Moskau!"), falsch=dict(stend="Das ist die Tafel mit dem Schema. Die Karte hängt an der Wand.")),
    dict(ru="Где ста́рая гра́мота?", de="Wo ist die alte Urkunde?", ziel="gramota", hinweis="Sie liegt in der Vitrine an der Ostwand.", danach=("Ей мно́го веко́в.", "Sie ist viele Jahrhunderte alt."), falsch=dict(konstitutsiya="Das ist die Verfassung. Die Urkunde ist ein einzelnes Blatt.")),
    dict(ru="Покажи́ мне о́рден.", de="Zeig mir den Orden.", ziel="orden", hinweis="Er liegt neben der Urkunde.", danach=("Краси́вый о́рден!", "Ein schöner Orden!"), falsch=dict(gerb="Das ist das Wappen. Der Orden ist klein und liegt in der Vitrine.")),
    dict(ru="Посмотри́ на капите́ль коло́нны.", de="Schau das Kapitell der Säule an.", ziel="kapitel", hinweis="Ganz oben an der Säule, golden.", danach=("Краси́во, пра́вда?", "Schön, nicht wahr?"), falsch=dict(kolonna="Das ist die Säule selbst. Das Kapitell ist ihr Kopf oben.")),
    dict(ru="Закро́й, пожа́луйста, дверь за́ла.", de="Mach bitte die Saaltür zu.", ziel="dver", hinweis="Die weiße Tür mit Gold.", danach=("Спаси́бо! Тепе́рь ти́хо.", "Danke! Jetzt ist es still."), falsch=dict(okno="Das ist das Fenster. Gesucht ist die Tür.")),
    dict(ru="Прочита́й табли́чку у стола́.", de="Lies das Schild am Tisch.", ziel="tablichka", hinweis="Es hängt an der Absperrung.", danach=("Рука́ми не тро́гать!", "Nicht berühren!"), falsch=dict(ograzhdenie="Das ist die Absperrung. Das Schild daran hat Schrift.")),
    dict(ru="Возьми́ брошю́ру о дворце́.", de="Nimm eine Broschüre über den Palast.", ziel="broshyura", hinweis="Sie liegen auf dem kleinen Tisch neben der Tür.", danach=("Прия́тного чте́ния!", "Viel Freude beim Lesen!"), falsch=dict(bloknot="Das ist der Notizblock. Die Broschüren sind dunkelblau.")),
    dict(ru="Ско́лько вре́мени? Посмотри́ на часы́.", de="Wie spät ist es? Schau auf die Uhr.", ziel="chasy", hinweis="Die hohe Uhr steht an der Ostwand.", danach=("Уже́ по́лдень.", "Es ist schon Mittag."), falsch=dict(lyustra="Das ist der Kronleuchter. Die Uhr steht auf dem Boden.")),
    dict(ru="Покажи́, где включа́ют лю́стру.", de="Zeig, wo man den Kronleuchter einschaltet.", ziel="vyklyuchatel", hinweis="Ein kleines weißes Ding an der Wand neben der großen Tür.", danach=("Ве́рно!", "Richtig!"), falsch=dict(rozetka="Das ist die Steckdose. Gesucht ist der Schalter.")),
], auch_ziele=["kolonna", "lyustra"])

REGEL_GEN = ("<p><b>Genitiv – wessen?</b> Nach einem Hauptwort steht das zweite, das zu ihm gehört, im Genitiv: <b>президе́нт Росси́и</b> (der Präsident Russlands).</p>"
             "<table><tr><th>Grundform</th><th>Genitiv</th></tr><tr><td>страна́</td><td><b>страны́</b></td></tr><tr><td>Росси́я</td><td><b>Росси́и</b></td></tr><tr><td>госуда́рство</td><td><b>госуда́рства</b></td></tr>"
             "<tr><td>зал</td><td><b>за́ла</b></td></tr><tr><td>власть</td><td><b>вла́сти</b></td></tr></table><p>Weiblich -а → -ы, -я und -ь → -и; männlich und sächlich meist -а / -я.</p>")
REGEL_PAS = ("<p><b>Kurzform des Passivs</b> – „ist angenommen“, „ist geöffnet“: Die Form endet auf <b>-н, -на, -но, -ны</b> oder <b>-т, -та, -то, -ты</b> und richtet sich nach dem Hauptwort.</p>"
             "<table><tr><th>männlich</th><td>зако́н <b>при́нят</b></td></tr><tr><th>weiblich</th><td>конститу́ция <b>принята́</b></td></tr><tr><th>sächlich</th><td>пра́вило <b>при́нято</b></td></tr><tr><th>Mehrzahl</th><td>зако́ны <b>при́няты</b></td></tr></table>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="genitiv", titel="Wessen? – der Genitiv", zeichen="🏛️", art="luecke", regel=REGEL_GEN, runde=8, aufgaben=[
        _l("Президе́нт — глава́ …", "Der Präsident ist das Staatsoberhaupt.", "госуда́рства", "глава́ чего́? Genitiv: госуда́рство → госуда́рства.", ("госуда́рство", "der Staat", "Das ist der Nominativ. Nach глава́ steht der Genitiv."), ("госуда́рству", "dem Staat", "Das ist der Dativ (wem?). Gefragt ist wessen?")),
        _l("Конститу́ция — гла́вный зако́н …", "Die Verfassung ist das oberste Gesetz des Landes.", "страны́", "Wessen Gesetz? Genitiv: страна́ → страны́.", ("страна́", "das Land", "Das ist der Nominativ."), ("страну́", "das Land (Akk.)", "Das ist der Akkusativ (wen, was?). Gefragt ist wessen?"), blick="konstitutsiya"),
        _l("Москва́ — столи́ца …", "Moskau ist die Hauptstadt Russlands.", "Росси́и", "Wessen Hauptstadt? Genitiv: Росси́я → Росси́и.", ("Росси́я", "Russland", "Das ist der Nominativ."), ("Росси́ю", "Russland (Akk.)", "Das ist der Akkusativ.")),
        _l("Над трибу́ной виси́т герб …", "Über dem Rednerpult hängt das Wappen des Landes.", "страны́", "Wessen Wappen? Genitiv: страна́ → страны́.", ("стране́", "im Land / dem Land", "стране́ ist Dativ oder Präpositiv. Hier fragt man wessen."), ("страна́", "das Land", "Das ist die Grundform."), blick="gerb"),
        _l("Депута́ты — представи́тели …", "Die Abgeordneten sind Vertreter des Volkes.", "наро́да", "Wessen Vertreter? Genitiv: наро́д → наро́да.", ("наро́д", "das Volk", "Das ist der Nominativ."), ("наро́ду", "dem Volk", "Das ist der Dativ.")),
        _l("Гид говори́т об исто́рии …", "Die Führerin spricht über die Geschichte des Saals.", "за́ла", "Geschichte wessen? Genitiv: зал → за́ла.", ("зал", "der Saal", "Das ist der Nominativ."), ("за́ле", "im Saal", "в за́ле heißt „im Saal“; ohne в passt das nicht.")),
        _l("Три ве́тви … — законода́тельная, исполни́тельная и суде́бная.", "Die drei Gewalten sind die gesetzgebende, die ausführende und die richterliche.", "вла́сти", "Zweige wessen? Genitiv: власть → вла́сти.", ("власть", "die Macht", "Das ist der Nominativ."), ("вла́стью", "mit der Macht", "Das ist der Instrumental (womit?)."), blick="stend"),
        _l("Дверь … закры́та.", "Die Saaltür ist geschlossen.", "за́ла", "Wessen Tür? Genitiv: зал → за́ла.", ("за́лу", "dem Saal / in den Saal", "Das ist der Dativ."), ("зал", "der Saal", "Das ist der Nominativ."), blick="dver"),
        _l("Одна́ па́лата … называ́ется Сове́т Федера́ции.", "Eine Kammer der Versammlung heißt Föderationsrat.", "Собра́ния", "Kammer wessen? Genitiv: Собра́ние → Собра́ния.", ("Собра́ние", "die Versammlung", "Das ist der Nominativ."), ("Собра́нию", "der Versammlung (Dativ)", "Das ist der Dativ (wem?).")),
        _l("Ка́рта … виси́т на стене́.", "Die Karte Russlands hängt an der Wand.", "Росси́и", "Wessen Karte? Genitiv: Росси́я → Росси́и.", ("Росси́я", "Russland", "Das ist der Nominativ."), ("Росси́ей", "mit Russland", "Das ist der Instrumental."), blick="karta"),
    ]),
    dict(id="passiv", titel="Ist angenommen, ist offen", zeichen="📜", art="bauen", runde=7, regel=REGEL_PAS, aufgaben=[
        dict(ru="Конститу́ция принята́ в ты́сяча девятьсо́т девяно́сто тре́тьем году́.", de="Die Verfassung ist 1993 angenommen worden.", dazu=["при́нят"], auch=["В ты́сяча девятьсо́т девяно́сто тре́тьем году́ принята́ Конститу́ция."], erkl="принята́ ist weiblich, weil Конститу́ция weiblich ist."),
        dict(ru="Зако́н при́нят Ду́мой.", de="Das Gesetz ist von der Duma angenommen.", dazu=["принята́"], auch=["Ду́мой при́нят зако́н."], erkl="зако́н ist männlich: при́нят. Ду́мой – Instrumental, denn von wem?"),
        dict(ru="Зал откры́т для посети́телей.", de="Der Saal ist für Besucher geöffnet.", dazu=["откры́та"], auch=["Для посети́телей откры́т зал."], erkl="зал ist männlich: откры́т. для + Genitiv."),
        dict(ru="Дверь сего́дня закры́та.", de="Die Tür ist heute geschlossen.", dazu=["закры́т"], auch=["Сего́дня дверь закры́та."], erkl="дверь ist weiblich: закры́та."),
        dict(ru="Окно́ откры́то.", de="Das Fenster ist offen.", dazu=["откры́т"], erkl="окно́ ist sächlich: откры́то."),
        dict(ru="Кни́га поло́жена на стол.", de="Das Buch ist auf den Tisch gelegt.", dazu=["поло́жен"], auch=["На стол поло́жена кни́га."], erkl="кни́га ist weiblich: поло́жена. на стол – Akkusativ, denn wohin?"),
        dict(ru="На табли́чке напи́сано: не тро́гать.", de="Auf dem Schild steht: nicht berühren.", dazu=["напи́сан"], erkl="напи́сано ist sächlich: Ohne Hauptwort steht die sächliche Form."),
        dict(ru="Цветы́ поста́влены в ва́зу.", de="Die Blumen sind in die Vase gestellt.", dazu=["поста́влена"], auch=["В ва́зу поста́влены цветы́."], erkl="цветы́ ist Mehrzahl: поста́влены."),
    ]),
    dict(id="paare", titel="Staat und Saal", zeichen="⚖️", art="paare", runde=3, regel="<p>Merke dir die Wörter rund um den Staat: <b>власть</b> (Macht, Gewalt), <b>зако́н</b> (Gesetz), <b>суд</b> (Gericht).</p><p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Der Staat", paare=[["госуда́рство", "der Staat"], ["наро́д", "das Volk"], ["зако́н", "das Gesetz"], ["суд", "das Gericht"], ["власть", "die Macht"]]),
        dict(titel="Die Ämter", paare=[["президе́нт", "der Präsident"], ["прави́тельство", "die Regierung"], ["депута́т", "der Abgeordnete"], ["судья́", "der Richter"], ["глава́", "das Oberhaupt"]]),
        dict(titel="Im Saal", paare=[["герб", "das Wappen"], ["флаг", "die Flagge"], ["коло́нна", "die Säule"], ["лю́стра", "der Kronleuchter"], ["трибу́на", "das Rednerpult"]]),
    ]),
]
