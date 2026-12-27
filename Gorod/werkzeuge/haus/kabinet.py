"""Arbeitszimmer (кабине́т) von Андре́й: Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen.
Grammatik: Instrumental – womit? (писа́ть ру́чкой), Beruf (рабо́тать инжене́ром), sich interessieren (интересова́ться исто́рией).
Raum: werkzeuge/haus_blender/kabinet.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py kabinet"""
from math import pi

ZIMMER = dict(titel=("Кабине́т", "Arbeitszimmer"), praep="в", hin=("Я иду́ в кабине́т.", "Ich gehe ins Arbeitszimmer."),
              laden="Papas Papiere werden sortiert …", farbe="#5d7a62", nebenan=["spalnya", "detskaya", "vannaya"],
              hinweis="Schau dich in Andrejs Arbeitszimmer um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("knizhny_shkaf", "кни́жный шкаф", "der Bücherschrank", "m", "Кни́ги стоя́т в кни́жном шкафу́.", "Die Bücher stehen im Bücherschrank.", "в кни́жном шкафу́ – Präpositiv, denn wo? Adjektiv -ом, шкаф mit Sonderendung -у́."),
    ("pismenny_stol", "пи́сьменный стол", "der Schreibtisch", "m", "Андре́й сиди́т за пи́сьменным столо́м.", "Andrej sitzt am Schreibtisch.", "за пи́сьменным столо́м – Instrumental, denn за (hinter, am) bei „wo?“. Adjektiv -ым, Hauptwort -о́м."),
    ("kompyuter", "компью́тер", "der Computer", "m", "Андре́й рабо́тает за компью́тером.", "Andrej arbeitet am Computer.", "за компью́тером – Instrumental, denn за bei „wo?“. Endung -ом."),
    ("printer", "при́нтер", "der Drucker", "m", "Я печа́таю докуме́нт на при́нтере.", "Ich drucke das Dokument mit dem Drucker.", "на при́нтере – Präpositiv: Bei Geräten, „auf“ denen etwas entsteht, sagt man на + Präpositiv. Endung -е."),
    ("telefon", "телефо́н", "das Telefon", "m", "Па́па говори́т по телефо́ну.", "Papa telefoniert.", "по телефо́ну – по + Dativ: telefonieren heißt говори́ть по телефо́ну. Endung -у."),
    ("globus", "гло́бус", "der Globus", "m", "Де́душка интересу́ется гло́бусом.", "Opa interessiert sich für den Globus.", "гло́бусом – Instrumental, denn интересова́ться (sich interessieren) verlangt ihn: wofür? Endung -ом."),
    ("kreslo", "кре́сло", "der Sessel", "n", "Де́душка сиди́т в кре́сле.", "Opa sitzt im Sessel.", "в кре́сле – Präpositiv, denn wo? Endung -о → -е."),
    ("lampa", "ла́мпа", "die (Schreibtisch-)Lampe", "f", "Ла́мпа све́тит на стол.", "Die Lampe leuchtet auf den Tisch.", "на стол – Akkusativ, denn wohin (leuchtet sie)? Männlich und unbelebt: wie im Nominativ."),
    ("ruchka", "ру́чка", "der Kugelschreiber", "f", "Андре́й пи́шет ру́чкой.", "Andrej schreibt mit dem Kuli.", "ру́чкой – Instrumental, denn womit? Endung -а → -ой, ohne Präposition."),
    ("dokument", "догово́р", "der Vertrag", "m", "Андре́й подпи́сывает догово́р.", "Andrej unterschreibt den Vertrag.", "догово́р – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("shakhmaty", "ша́хматы", "das Schachspiel", "pl", "Мы игра́ем в ша́хматы.", "Wir spielen Schach.", "в ша́хматы – Akkusativ (Mehrzahl), denn игра́ть в nennt das Spiel. ша́хматы gibt es nur in der Mehrzahl."),
    ("karta", "ка́рта", "die Landkarte", "f", "Де́душка пока́зывает Каза́нь на ка́рте.", "Opa zeigt Kasan auf der Karte.", "на ка́рте – Präpositiv, denn wo? Endung -а → -е. Каза́нь – Akkusativ, denn was zeigt er?"),
    ("papka", "па́пка", "der Ordner", "f", "Догово́р лежи́т в па́пке.", "Der Vertrag liegt im Ordner.", "в па́пке – Präpositiv, denn wo? Endung -а → -е."),
    ("klaviatura", "клавиату́ра", "die Tastatur", "f", "Андре́й печа́тает на клавиату́ре.", "Andrej tippt auf der Tastatur.", "на клавиату́ре – Präpositiv, denn wo? Endung -а → -е."),
    ("podstakannik", "подстака́нник", "der Teeglashalter (mit Tee im Glas)", "m", "Чай в подстака́ннике о́чень горя́чий.", "Der Tee im Glashalter ist sehr heiß.", "в подстака́ннике – Präpositiv, denn wo? под + стака́н: „unter dem Glas“."),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ стоя́т на по́лке.", "Die Uhr steht im Regal.", "часы́ gibt es als Uhr nur in der Mehrzahl, deshalb стоя́т. на по́лке – Präpositiv, denn wo?"),
]

U = [
    ("mysh", "мышь", "die Maus (am Computer)", "f", "Мышь лежи́т на ко́врике.", "Die Maus liegt auf dem Mauspad.", "на ко́врике – Präpositiv, denn wo? мышь ist weiblich (Wörter auf -ь)."),
    ("stul", "стул", "der (Büro-)Stuhl", "m", "Андре́й кру́тится на сту́ле.", "Andrej dreht sich auf dem Stuhl.", "на сту́ле – Präpositiv, denn wo? Endung -е."),
    ("stolik", "сто́лик", "das Tischchen", "m", "Ша́хматы стоя́т на сто́лике.", "Das Schach steht auf dem Tischchen.", "на сто́лике – Präpositiv, denn wo? -ик macht klein: стол → сто́лик."),
    ("taburet", "табуре́тка", "der Hocker", "f", "Андре́й сади́тся на табуре́тку.", "Andrej setzt sich auf den Hocker.", "на табуре́тку – Akkusativ, denn wohin? Endung -а → -у."),
    ("pled", "плед", "die Wolldecke", "m", "Плед лежи́т на кре́сле.", "Die Wolldecke liegt auf dem Sessel.", "на кре́сле – Präpositiv, denn wo? Endung -о → -е."),
    ("torsher", "торше́р", "die Stehlampe", "m", "Торше́р стои́т за кре́слом.", "Die Stehlampe steht hinter dem Sessel.", "за кре́слом – Instrumental, denn за (hinter) bei „wo?“. Endung -ом."),
    ("knigi", "кни́ги", "die Bücher", "pl", "Па́па интересу́ется кни́гами по исто́рии.", "Papa interessiert sich für Geschichtsbücher.", "кни́гами – Instrumental Mehrzahl, denn интересова́ться чем? Endung -ами."),
    ("fotografiya", "фотогра́фия", "das Foto", "f", "На фотогра́фии вся семья́.", "Auf dem Foto ist die ganze Familie.", "на фотогра́фии – Präpositiv, denn wo? Wörter auf -ия bekommen -ии."),
    ("korablik", "кора́блик", "das Schiffsmodell, das Schiffchen", "m", "Па́па лю́бит свой кора́блик.", "Papa liebt sein Schiffchen.", "свой кора́блик – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("korobka", "коро́бка", "die Schachtel, die Kiste", "f", "В коро́бке ста́рые пи́сьма.", "In der Kiste sind alte Briefe.", "в коро́бке – Präpositiv, denn wo? Endung -а → -е."),
    ("vaza", "ва́за", "die Vase", "f", "Ва́за стои́т на шкафу́.", "Die Vase steht auf dem Schrank.", "на шкафу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("tsvetok", "цвето́к", "die (Zimmer-)Pflanze, die Blume", "m", "Ве́ра полива́ет цвето́к водо́й.", "Wera gießt die Pflanze mit Wasser.", "цвето́к – Akkusativ, denn was? водо́й – Instrumental, denn womit?"),
    ("tumbochka", "ту́мбочка", "das Schränkchen", "f", "При́нтер стои́т на ту́мбочке.", "Der Drucker steht auf dem Schränkchen.", "на ту́мбочке – Präpositiv, denn wo? Endung -а → -е."),
    ("bumaga", "бума́га", "das Papier", "f", "Бума́га для при́нтера ко́нчилась.", "Das Druckerpapier ist alle.", "для при́нтера – Genitiv, denn для (für) verlangt ihn: при́нтер → при́нтера."),
    ("diplom", "дипло́м", "das Diplom", "m", "Па́па горди́тся свои́м дипло́мом.", "Papa ist stolz auf sein Diplom.", "свои́м дипло́мом – Instrumental, denn горди́ться (stolz sein) verlangt ihn: worauf?"),
    ("kalendar", "календа́рь", "der Kalender", "m", "На календаре́ март.", "Auf dem Kalender ist März.", "на календаре́ – Präpositiv, denn wo? Endung -е́. Monatsnamen schreibt man klein."),
    ("korzina", "корзи́на", "der Papierkorb", "f", "Па́па броса́ет бума́гу в корзи́ну.", "Papa wirft das Papier in den Korb.", "в корзи́ну – Akkusativ, denn wohin? Endung -а → -у."),
    ("kot", "кот", "der Kater", "m", "Кота́ зову́т Ба́рсик.", "Der Kater heißt Barsik.", "кота́ – Akkusativ, denn wen (nennt man so)? Lebewesen: wie im Genitiv."),
    ("kovyor", "ковёр", "der Teppich", "m", "Ковёр лежи́т посереди́не ко́мнаты.", "Der Teppich liegt mitten im Zimmer.", "посереди́не ко́мнаты – Genitiv, denn посереди́не (in der Mitte) verlangt ihn."),
    ("lyustra", "лю́стра", "die Deckenlampe", "f", "Лю́стра виси́т над ковро́м.", "Die Lampe hängt über dem Teppich.", "над ковро́м – Instrumental, denn над (über) verlangt ihn."),
    ("stena", "стена́", "die Wand", "f", "Ка́рта виси́т на стене́.", "Die Karte hängt an der Wand.", "на стене́ – Präpositiv, denn wo? Endung -а → -е."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Ла́мпа виси́т под потолко́м.", "Die Lampe hängt unter der Decke.", "под потолко́м – Instrumental, denn под bei „wo?“. Das о fällt aus: потоло́к → потолко́м."),
    ("pol", "пол", "der Fußboden", "m", "Бума́жка лежи́т на полу́.", "Ein Zettel liegt auf dem Boden.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус тёмный.", "Die Fußleiste ist dunkel.", "männlich: тёмный пли́нтус."),
    ("okno", "окно́", "das Fenster", "n", "Стол стои́т пе́ред окно́м.", "Der Tisch steht vor dem Fenster.", "пе́ред окно́м – Instrumental, denn пе́ред (vor) verlangt ihn: окно́ → окно́м."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Подоко́нник широ́кий.", "Die Fensterbank ist breit.", "männlich: широ́кий подоко́нник."),
    ("dver", "дверь", "die Tür", "f", "Закро́й, пожа́луйста, дверь.", "Mach bitte die Tür zu.", "дверь – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Кот спит у батаре́и.", "Der Kater schläft an der Heizung.", "у батаре́и – Genitiv, denn у (bei, an) verlangt ihn. Endung -я → -и."),
    ("karniz", "карни́з", "die Gardinenstange", "m", "Што́ры вися́т на карни́зе.", "Die Vorhänge hängen an der Stange.", "на карни́зе – Präpositiv, denn wo? Endung -е."),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Андре́й задёргивает што́ры.", "Andrej zieht die Vorhänge zu.", "што́ры – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у verlangt ihn: дверь → две́ри."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "При́нтер включён в розе́тку.", "Der Drucker steckt in der Steckdose.", "в розе́тку – Akkusativ, denn wohin (eingesteckt)? Endung -а → -у."),
    ("papa", "па́па", "der Papa", "m", "Па́па рабо́тает инжене́ром.", "Papa arbeitet als Ingenieur.", "инжене́ром – Instrumental, denn рабо́тать кем? (als was?) Endung -ом."),
]

PAPA = dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a")
DED = dict(name="Ива́н Ильи́ч", stimme="maennlich", haar="#d8d5ce", oben="#7a6a4a", hose="#4a4238")
RAUM = dict(
    helligkeit=1.5, start=dict(x=0.95, z=-0.55, dreh=-0.6, neig=-0.22),
    orte=[dict(ru="Весь кабине́т", de="ganzes Zimmer"),
          dict(ru="Пи́сьменный стол", de="Schreibtisch", x=2.45, z=-2.3, dreh=-pi / 2, neig=-0.3),
          dict(ru="Кни́жный шкаф", de="Bücherschrank", x=1.6, z=-1.7, dreh=0, neig=-0.02),
          dict(ru="Ша́хматы", de="Sessel und Schach", x=2.3, z=-1.6, dreh=0.9, neig=-0.3),
          dict(ru="При́нтер", de="Drucker und Urkunden", x=2.7, z=-2.0, dreh=pi, neig=-0.12)],
    spiegel=[2.3, 1.4, -1.8],
    figuren=dict(
        papa=dict(PAPA, x=3.22, z=-2.3, ry=pi / 2, sitzt=True, beine=True, podest=0.06, arme="vor"),
        dedushka=dict(DED, x=1.55, z=-1.55, ry=1.9, weg=True),
        kolya=dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, x=1.0, z=-1.1, ry=1.2, weg=True),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, x=1.2, z=-1.0, ry=1.2, weg=True),
        mama=dict(name="Ве́ра", stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66", x=1.0, z=-0.9, ry=pi * 0.8, weg=True)),
)

_AM_TISCH = dict(x=3.22, z=-2.3, ry=pi / 2, sitzt=True, beine=True, podest=0.06, arme="vor")

# fester Blick auf beide Spieler (module/kabinet/raum3d.js: kamera, katze)
_OPA_SCHACH = dict(weg=False, x=0.55, z=-2.87, ry=pi / 2, sitzt=True, beine=True, podest=0.03, kamera=[1.62, -1.05, 1.28, 0.92, -2.85])

GESCHICHTEN = [
    dict(id="zvonok", ru="Ва́жный звоно́к", de="Ein wichtiger Anruf", zeichen="📞", thema="Telefonieren und Homeoffice",
         szenen=[
             dict(ru="Андре́й рабо́тает до́ма за компью́тером.", de="Andrej arbeitet zu Hause am Computer.", blick="kompyuter", figuren=dict(papa=dict(_AM_TISCH), dedushka=dict(weg=True))),
             dict(ru="Вдруг звони́т телефо́н. Э́то нача́льник.", de="Plötzlich klingelt das Telefon. Es ist der Chef.", blick="telefon", ort=dict(x=2.3, z=-2.2, auf=dict(x=2.8, y=1.0, z=-4.0))),
             dict(ru="Ти́хо! У меня́ ва́жный звоно́к!", de="Leise! Ich habe einen wichtigen Anruf!", wer="papa"),
             dict(ru="«Да, догово́р я уже́ прочита́л».", de="„Ja, den Vertrag habe ich schon gelesen.“", wer="papa", blick="dokument"),
             dict(ru="В кабине́т вхо́дит Ко́ля.", de="Kolja kommt ins Arbeitszimmer.", blick="dver", figuren=dict(kolya=dict(x=1.9, z=-1.5, ry=1.9, weg=False))),
             dict(ru="Па́па, где мой се́рый слон?", de="Papa, wo ist mein grauer Elefant?", wer="kolya"),
             dict(ru="«Слон? Мину́точку… Нет, не догово́р».", de="„Elefant? Moment … Nein, nicht der Vertrag.“", wer="papa"),
             dict(ru="Нача́льник спра́шивает: «А како́й слон?»", de="Der Chef fragt: „Was für ein Elefant?“"),
             dict(ru="«Се́рый, с больши́ми уша́ми».", de="„Ein grauer, mit großen Ohren.“", wer="papa"),
             dict(ru="Нача́льник ду́мает и говори́т:", de="Der Chef denkt nach und sagt:"),
             dict(ru="«А вы посмотри́те под крова́тью».", de="„Schauen Sie doch mal unter dem Bett.“"),
             dict(ru="«У мои́х дете́й слоны́ всегда́ там».", de="„Bei meinen Kindern sind Elefanten immer dort.“"),
         ],
         fragen=[
             ("Кто звони́т Андре́ю?", "Wer ruft Andrej an?", ("Ему́ звони́т нача́льник.", "Ihn ruft der Chef an."),
              [("Ему́ звони́т де́душка.", "Ihn ruft Opa an.", "Schau in den zweiten Satz: Wer ist am Apparat?"), ("Ему́ звони́т Ве́ра.", "Ihn ruft Wera an.", "Wera kommt in der Geschichte nicht vor. Es geht um die Arbeit.")]),
             ("Что и́щет Ко́ля?", "Was sucht Kolja?", ("Он и́щет слона́.", "Er sucht den Elefanten."),
              [("Он и́щет догово́р.", "Er sucht den Vertrag.", "Vom Vertrag spricht Papa am Telefon. Kolja sucht etwas anderes."), ("Он и́щет ру́чку.", "Er sucht den Kuli.", "Kolja fragt nach einem Tier mit großen Ohren.")]),
             ("Како́й слон у Ко́ли?", "Was für ein Elefant ist es bei Kolja?", ("Се́рый, с больши́ми уша́ми.", "Grau, mit großen Ohren."),
              [("Бе́лый, с ма́ленькими уша́ми.", "Weiß, mit kleinen Ohren.", "Im Text stehen eine andere Farbe und eine andere Größe."), ("Зелёный, без уше́й.", "Grün, ohne Ohren.", "Ein Elefant ohne Ohren? Papa beschreibt ihn anders.")]),
             ("Где, по слова́м нача́льника, слоны́ всегда́?", "Wo sind laut Chef Elefanten immer?", ("Они́ под крова́тью.", "Sie sind unter dem Bett."),
              [("Они́ в шкафу́.", "Sie sind im Schrank.", "Der Chef nennt ein Möbel, unter das man schauen muss."), ("Они́ на ку́хне.", "Sie sind in der Küche.", "Von der Küche sagt der Chef nichts.")]),
         ], ordnen=[2, 5, 7, 9, 11]),
    dict(id="dogovor", ru="Пропа́вший догово́р", de="Der verschwundene Vertrag", zeichen="📄", thema="Suchen: in, auf, unter",
         szenen=[
             dict(ru="Андре́й и́щет догово́р.", de="Andrej sucht den Vertrag.", blick="papa", figuren=dict(papa=dict(x=2.6, z=-2.4, ry=-pi / 2, sitzt=False, podest=0, arme=""), dedushka=dict(weg=True))),
             dict(ru="Где мой догово́р? За́втра встре́ча!", de="Wo ist mein Vertrag? Morgen ist das Treffen!", wer="papa"),
             dict(ru="Он смо́трит в па́пке. Там пу́сто.", de="Er schaut in den Ordner. Dort ist nichts.", blick="papka", figuren=dict(papa=dict(x=2.3, z=-3.0, ry=pi, sitzt=False, podest=0, arme=""))),
             dict(ru="Пото́м он смо́трит в корзи́не.", de="Dann schaut er in den Papierkorb.", figuren=dict(papa=dict(kamera=[1.4, -2.0, 3.0, 0.9, -1.2], x=2.8, z=-1.3, ry=pi / 2, sitzt=False, podest=0, arme=""))),
             dict(ru="В при́нтере то́же ничего́ нет.", de="Im Drucker ist auch nichts.", blick="printer", figuren=dict(papa=dict(x=2.7, z=-1.0, ry=0.0, sitzt=False, podest=0, arme=""))),
             dict(ru="Вдруг вхо́дит Ма́ша с бума́жным кора́бликом.", de="Plötzlich kommt Mascha mit einem Papierschiffchen herein.", figuren=dict(masha=dict(x=1.3, z=-0.85, ry=2.5, weg=False), papa=dict(kamera=[0.9, -2.2, 2.0, 1.0, -1.1], x=2.5, z=-1.5, ry=-1.9, sitzt=False, podest=0, arme=""))),
             dict(ru="Смотри́, па́па! Како́й краси́вый кора́бль!", de="Schau, Papa! Was für ein schönes Schiff!", wer="masha"),
             dict(ru="Где ты взяла́ э́ту бума́гу?", de="Wo hast du dieses Papier her?", wer="papa"),
             dict(ru="На столе́. Там бы́ло мно́го бу́квочек.", de="Vom Tisch. Da waren viele kleine Buchstaben drauf.", wer="masha"),
             dict(ru="Андре́й развора́чивает кора́блик. Э́то догово́р!", de="Andrej faltet das Schiffchen auf. Es ist der Vertrag!", figuren=dict(papa=dict(kamera=[0.9, -1.4, 2.5, 1.05, -1.5], x=2.5, z=-1.5, ry=-1.9, sitzt=False, podest=0, arme=""))),
             dict(ru="А на оборо́те нарисо́ван па́па.", de="Und auf der Rückseite ist Papa gemalt."),
             dict(ru="Ну что ж, за́втра нача́льник уви́дит мой портре́т.", de="Na gut, morgen sieht der Chef mein Porträt.", wer="papa"),
         ],
         fragen=[
             ("Что и́щет Андре́й?", "Was sucht Andrej?", ("Он и́щет догово́р.", "Er sucht den Vertrag."),
              [("Он и́щет ру́чку.", "Er sucht den Kuli.", "Es geht um etwas für das Treffen morgen."), ("Он и́щет фотогра́фию.", "Er sucht das Foto.", "Das Foto hängt an seinem Platz. Er sucht etwas auf Papier mit vielen Buchstaben.")]),
             ("Где пу́сто?", "Wo ist nichts?", ("В па́пке пу́сто.", "Im Ordner ist nichts."),
              [("В шкафу́ пу́сто.", "Im Schrank ist nichts.", "Vom Schrank erzählt die Geschichte nichts."), ("В коро́бке пу́сто.", "In der Kiste ist nichts.", "Gemeint ist das erste Versteck, in das er schaut.")]),
             ("Что сде́лала Ма́ша из догово́ра?", "Was hat Mascha aus dem Vertrag gemacht?", ("Она́ сде́лала кора́блик.", "Sie hat ein Schiffchen gemacht."),
              [("Она́ сде́лала самолёт.", "Sie hat ein Flugzeug gemacht.", "Es schwimmt, statt zu fliegen."), ("Она́ сде́лала ша́пку.", "Sie hat einen Hut gemacht.", "Schau, womit Mascha hereinkommt.")]),
             ("Кто нарисо́ван на оборо́те?", "Wer ist auf der Rückseite gemalt?", ("Там нарисо́ван па́па.", "Dort ist Papa gemalt."),
              [("Там нарисо́ван нача́льник.", "Dort ist der Chef gemalt.", "Den Chef kennt Mascha gar nicht."), ("Там нарисо́ван кот.", "Dort ist der Kater gemalt.", "Andrej spricht am Ende von seinem eigenen Porträt.")]),
         ], ordnen=[1, 3, 6, 10, 12]),
    dict(id="shakhmaty", ru="Ша́хматы с де́душкой", de="Schach mit Opa", zeichen="♟️", thema="Schach, Instrumental: кем? чем?",
         szenen=[
             dict(ru="Ве́чером Андре́й игра́ет с де́душкой в ша́хматы.", de="Abends spielt Andrej mit Opa Schach.", licht="abend", figuren=dict(papa=dict(x=1.97, z=-2.8, ry=-pi / 2, sitzt=True, beine=True, podest=0.0, arme=""), dedushka=dict(_OPA_SCHACH))),
             dict(ru="Де́душка о́чень интересу́ется исто́рией.", de="Opa interessiert sich sehr für Geschichte."),
             dict(ru="Зна́ешь, кто был пе́рвым чемпио́ном ми́ра?", de="Weißt du, wer der erste Weltmeister war?", wer="dedushka"),
             dict(ru="Па́па слу́шает и забыва́ет про свой ход.", de="Papa hört zu und vergisst seinen Zug."),
             dict(ru="Стоп! Ты взял моего́ слона́!", de="Stopp! Du hast meinen Läufer geschlagen!", wer="papa"),
             dict(ru="Како́го слона́? Я то́лько расска́зывал.", de="Welchen Läufer? Ich habe nur erzählt.", wer="dedushka"),
             dict(ru="Вдруг Ба́рсик пры́гает на сто́лик.", de="Plötzlich springt Barsik auf das Tischchen.", figuren=dict(dedushka=dict(_OPA_SCHACH, katze=True))),
             dict(ru="Все фигу́ры лета́ют по всей ко́мнате.", de="Alle Figuren fliegen durch das Zimmer."),
             dict(ru="Я выи́грывал!", de="Ich lag vorn!", wer="papa"),
             dict(ru="Нет, выи́грывал я!", de="Nein, ich lag vorn!", wer="dedushka"),
             dict(ru="Ба́рсик сиди́т на доске́ и умыва́ется.", de="Barsik sitzt auf dem Brett und putzt sich."),
             dict(ru="Всё я́сно: победи́л Ба́рсик.", de="Alles klar: Barsik hat gewonnen.", wer="dedushka"),
         ],
         fragen=[
             ("С кем игра́ет Андре́й?", "Mit wem spielt Andrej?", ("Он игра́ет с де́душкой.", "Er spielt mit Opa."),
              [("Он игра́ет с Ма́шей.", "Er spielt mit Mascha.", "Im ersten Satz steht, wer mit am Brett sitzt."), ("Он игра́ет с нача́льником.", "Er spielt mit dem Chef.", "Es ist Abend zu Hause, kein Arbeitstag.")]),
             ("Чем интересу́ется де́душка?", "Wofür interessiert sich Opa?", ("Он интересу́ется исто́рией.", "Er interessiert sich für Geschichte."),
              [("Он интересу́ется му́зыкой.", "Er interessiert sich für Musik.", "Er erzählt vom ersten Weltmeister."), ("Он интересу́ется спо́ртом.", "Er interessiert sich für Sport.", "Schach ist auch Sport, doch der Text nennt ein anderes Fach.")]),
             ("Кто пры́гает на сто́лик?", "Wer springt auf das Tischchen?", ("Пры́гает Ба́рсик.", "Barsik springt."),
              [("Пры́гает Ко́ля.", "Kolja springt.", "Wer da springt, ist kein Mensch. Lies den siebten Satz."), ("Пры́гает де́душка.", "Opa springt.", "Opa sitzt gemütlich im Sessel.")]),
             ("Кто, по слова́м де́душки, победи́л?", "Wer hat laut Opa gewonnen?", ("Победи́л Ба́рсик.", "Barsik hat gewonnen."),
              [("Победи́л па́па.", "Papa hat gewonnen.", "Am Ende einigen sie sich auf jemand anderen."), ("Победи́л де́душка.", "Opa hat gewonnen.", "Das behauptet er erst, dann ändert er die Meinung.")]),
         ], ordnen=[1, 2, 7, 9, 12]),
]

AUFTRAG = dict(stufe="Papa im Büro helfen", titel="Помоги́ па́пе", text="Andrej arbeitet zu Hause und braucht dich. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Включи́, пожа́луйста, ла́мпу.", de="Schalte bitte die Lampe ein.", ziel="lampa", hinweis="Sie hat einen grünen Schirm und steht auf dem Schreibtisch.", danach=("Спаси́бо, так лу́чше.", "Danke, so ist es besser."), falsch=dict(torsher="Das ist die Stehlampe beim Sessel. Gesucht ist die kleine Lampe auf dem Tisch.", lyustra="лю́стра hängt an der Decke.")),
    dict(ru="Сними́ тру́бку: звони́т телефо́н.", de="Heb ab: Das Telefon klingelt.", ziel="telefon", hinweis="Das rote Ding im Bücherschrank.", danach=("Алло́! Э́то кабине́т Андре́я.", "Hallo! Hier ist Andrejs Büro."), falsch=dict(printer="Der Drucker klingelt nicht.", chasy="Die Uhr klingelt nicht, sie tickt nur.")),
    dict(ru="Напеча́тай докуме́нт на при́нтере.", de="Druck das Dokument auf dem Drucker aus.", ziel="printer", hinweis="Er steht auf dem Schränkchen neben der Tür.", danach=("Гото́во! Бума́га тёплая.", "Fertig! Das Papier ist warm."), falsch=dict(kompyuter="Der Computer schickt nur. Gedruckt wird auf dem anderen Gerät.")),
    dict(ru="Возьми́ ру́чку и подпиши́.", de="Nimm den Kuli und unterschreibe.", ziel="ruchka", hinweis="Sie liegt auf dem Schreibtisch.", danach=("Тепе́рь подпи́сано.", "Jetzt ist unterschrieben."), falsch=dict(dokument="Das ist das Papier. Unterschreiben kann man damit nicht.")),
    dict(ru="Дай мне догово́р.", de="Gib mir den Vertrag.", ziel="dokument", hinweis="Das beschriebene Blatt auf dem Schreibtisch.", danach=("Вот он! А я иска́л…", "Da ist er! Und ich habe gesucht …"), falsch=dict(bumaga="Das ist leeres Druckerpapier. Der Vertrag liegt auf dem Schreibtisch.")),
    dict(ru="Принеси́ мне мой чай.", de="Bring mir meinen Tee.", ziel="podstakannik", hinweis="Er steht im Glashalter auf dem Schreibtisch.", danach=("М-м, горя́чий!", "Mhm, heiß!"), falsch=dict(vaza="Aus der Vase trinkt man nicht.")),
    dict(ru="Напеча́тай письмо́ на клавиату́ре.", de="Tipp den Brief auf der Tastatur.", ziel="klaviatura", hinweis="Sie liegt vor dem Bildschirm.", danach=("Ты печа́таешь бы́стро!", "Du tippst schnell!"), falsch=dict(mysh="мышь ist die Maus. Getippt wird auf der Tastatur.", kompyuter="Auf dem Bildschirm kann man nicht tippen.")),
    dict(ru="Ско́лько вре́мени? Посмотри́ на часы́.", de="Wie spät ist es? Schau auf die Uhr.", ziel="chasy", hinweis="Sie steht im Bücherschrank.", danach=("Уже́ пять! Пора́ на встре́чу.", "Schon fünf! Zeit für das Treffen."), falsch=dict(kalendar="Der Kalender zeigt Tage, nicht die Uhrzeit.")),
    dict(ru="Где моя́ па́пка? Она́ на по́лке.", de="Wo ist mein Ordner? Er steht im Regal.", ziel="papka", hinweis="Die bunten breiten Rücken im Bücherschrank.", danach=("Нашёл! Спаси́бо.", "Gefunden! Danke."), falsch=dict(knigi="Das sind Bücher. па́пка ist der Ordner mit Etikett.")),
    dict(ru="Покажи́, где Каза́нь.", de="Zeig, wo Kasan ist.", ziel="karta", hinweis="An der Wand neben dem Sessel hängt Russland.", danach=("Вот она́, на Во́лге!", "Da ist sie, an der Wolga!"), falsch=dict(globus="Auf dem Globus ist Kasan zu klein. Nimm die Karte an der Wand.")),
    dict(ru="Покрути́ гло́бус!", de="Dreh den Globus!", ziel="globus", hinweis="Er steht in der Ecke auf drei Beinen.", danach=("Кру́тится, кру́тится!", "Er dreht sich, er dreht sich!"), falsch=dict(karta="Eine Karte kann man nicht drehen.")),
    dict(ru="Сде́лай ход! Ты игра́ешь бе́лыми.", de="Mach einen Zug! Du spielst Weiß.", ziel="shakhmaty", hinweis="Das Schachbrett auf dem Tischchen.", danach=("Како́й у́мный ход!", "Was für ein kluger Zug!"), falsch=dict(stolik="Fast: Das ist das Tischchen. Die Figuren stehen auf dem Brett.")),
    dict(ru="Вы́брось бума́жку в корзи́ну.", de="Wirf den Zettel in den Korb.", ziel="korzina", hinweis="в корзи́ну – Akkusativ, denn wohin? Der Korb neben dem Schreibtisch.", danach=("Чи́сто! Молоде́ц.", "Sauber! Gut gemacht."), falsch=dict(korobka="In die Kiste kommen die alten Briefe.")),
    dict(ru="Поле́й цвето́к, пожа́луйста.", de="Gieß bitte die Pflanze.", ziel="tsvetok", hinweis="Die große Pflanze steht an der Wand beim Drucker.", danach=("Цвето́к дово́лен.", "Die Pflanze ist zufrieden."), falsch=dict(vaza="Das ist eine leere Vase.")),
    dict(ru="Отдохни́ в кре́сле!", de="Ruh dich im Sessel aus!", ziel="kreslo", hinweis="Der große braune Sessel aus Leder.", danach=("Как удо́бно!", "Wie bequem!"), falsch=dict(stul="Das ist der Bürostuhl. Ausruhen kann man im tiefen Ledersessel.")),
    dict(ru="Не буди́ кота́! Где он?", de="Weck den Kater nicht! Wo ist er?", ziel="kot", hinweis="Er döst beim Heizkörper.", danach=("Тсс! Пусть спит.", "Pst! Lass ihn schlafen."), falsch=dict(batareya="Das ist die Heizung. Der Kater liegt davor auf dem Boden.")),
], auch_ziele=["mysh", "bumaga"])

REGEL_INSTR = ("<p><b>Instrumental</b> heißt: <b>womit?</b> oder <b>als was?</b> (ohne Präposition).</p>"
               "<table><tr><th></th><th>männlich/sächlich</th><th>weiblich</th></tr>"
               "<tr><td>Endung</td><td><b>-ом / -ем</b></td><td><b>-ой / -ей</b></td></tr>"
               "<tr><td>Beispiel</td><td>при́нтер<b>ом</b>, инжене́р<b>ом</b></td><td>ру́чк<b>ой</b></td></tr></table>"
               "<p>Er steht bei <b>писа́ть чем?</b>, <b>рабо́тать кем?</b>, <b>быть кем?</b> (war/wird), <b>интересова́ться чем?</b>, <b>горди́ться чем?</b></p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="instr", titel="Womit? Als was?", zeichen="✒️", art="luecke", regel=REGEL_INSTR, runde=8, aufgaben=[
        _l("Андре́й пи́шет ….", "Andrej schreibt mit dem Kuli.", "ру́чкой", "Instrumental, denn womit? Weiblich: -а → -ой.", ("ру́чка", "der Kuli", "Das ist der Nominativ. womit? verlangt den Instrumental."), ("ру́чку", "den Kuli", "Akkusativ: was? Hier fragt man womit?"), blick="ruchka"),
        _l("Па́па рабо́тает ….", "Papa arbeitet als Ingenieur.", "инжене́ром", "Instrumental, denn рабо́тать кем? (als was?). Endung -ом.", ("инжене́р", "der Ingenieur", "Nach рабо́тать steht der Instrumental."), ("инжене́ра", "des Ingenieurs", "Genitiv passt nicht: „als“ drückt der Instrumental aus."), blick="diplom"),
        _l("Де́душка был ….", "Opa war Lehrer.", "учи́телем", "Instrumental nach был (war). Nach -ь: -ем.", ("учи́тель", "Lehrer", "Nach был steht gern der Instrumental: кем он был?"), ("учи́телю", "dem Lehrer", "Dativ: wem? Hier geht es um seinen Beruf."), blick="kreslo"),
        _l("Ма́ша интересу́ется ….", "Mascha interessiert sich für Geschichte.", "исто́рией", "Instrumental, denn интересова́ться чем? Wörter auf -ия bekommen -ией.", ("исто́рию", "die Geschichte", "Akkusativ geht hier nicht: интересова́ться verlangt den Instrumental."), ("исто́рии", "der Geschichte", "Genitiv passt nicht. интересова́ться чем?")),
        _l("Ко́ля хо́чет быть ….", "Kolja will Astronaut sein.", "космона́втом", "Instrumental nach быть: хочу́ быть кем? Endung -ом.", ("космона́вт", "der Astronaut", "Nach быть steht hier der Instrumental."), ("космона́вта", "den Astronauten", "Akkusativ/Genitiv passt nicht nach быть.")),
        _l("Па́па горди́тся свои́м ….", "Papa ist stolz auf sein Diplom.", "дипло́мом", "Instrumental, denn горди́ться чем? Endung -ом.", ("дипло́м", "das Diplom", "Nach горди́ться steht der Instrumental."), ("дипло́ма", "des Diploms", "Genitiv passt nicht: stolz auf was? Instrumental."), blick="diplom"),
        _l("Андре́й открыва́ет шкаф ….", "Andrej öffnet den Schrank mit dem Schlüssel.", "ключо́м", "Instrumental, denn womit? ключ → ключо́м, die Betonung springt auf die Endung.", ("ключ", "der Schlüssel", "Nominativ. womit? braucht den Instrumental."), ("ключу́", "dem Schlüssel", "Dativ: wem? Hier ist es womit?"), blick="knizhny_shkaf"),
        _l("Ве́ра полива́ет цвето́к ….", "Wera gießt die Pflanze mit Wasser.", "водо́й", "Instrumental, denn womit? вода́ → водо́й.", ("во́ду", "das Wasser", "Akkusativ: was? Die Pflanze ist schon das Objekt, womit wird gegossen?"), ("воды́", "des Wassers", "Genitiv passt nicht: womit? ist Instrumental."), blick="tsvetok"),
        _l("Андре́й ест суп ….", "Andrej isst die Suppe mit dem Löffel.", "ло́жкой", "Instrumental, denn womit? Endung -ой.", ("ло́жка", "der Löffel", "Nominativ. womit? braucht -ой."), ("ло́жку", "den Löffel", "Akkusativ: was? Er isst doch nicht den Löffel.")),
        _l("Де́душка интересу́ется ….", "Opa interessiert sich für Schach.", "ша́хматами", "Instrumental Mehrzahl, denn чем? Endung -ами.", ("ша́хматы", "das Schach", "Nominativ/Akkusativ. интересова́ться verlangt den Instrumental."), ("ша́хмат", "des Schachs", "Genitiv passt nicht."), blick="shakhmaty"),
    ]),
    dict(id="buero", titel="Sätze aus dem Büro", zeichen="💼", art="bauen", runde=7,
         regel="<p>Lege den Satz aus den Wörtern. Achte auf die Endungen: womit? <b>-ом</b>, <b>-ой</b>.</p>", aufgaben=[
        dict(ru="Андре́й рабо́тает до́ма за компью́тером.", de="Andrej arbeitet zu Hause am Computer.", dazu=["компью́тер"], namen=["Андре́й"], auch=["Андре́й до́ма рабо́тает за компью́тером.", "До́ма Андре́й рабо́тает за компью́тером."], erkl="за компью́тером – Instrumental, denn wo? (hinter/am)."),
        dict(ru="Па́па говори́т по телефо́ну.", de="Papa telefoniert.", dazu=["телефо́ном"], auch=["По телефо́ну говори́т па́па."], erkl="по телефо́ну – по + Dativ, so sagt man „am Telefon“."),
        dict(ru="Я пишу́ письмо́ ру́чкой.", de="Ich schreibe den Brief mit dem Kuli.", dazu=["ру́чка"], auch=["Я пишу́ ру́чкой письмо́.", "Письмо́ я пишу́ ру́чкой."], erkl="письмо́ – Akkusativ (was?), ру́чкой – Instrumental (womit?)."),
        dict(ru="Де́душка интересу́ется исто́рией.", de="Opa interessiert sich für Geschichte.", dazu=["исто́рия"], auch=["Исто́рией интересу́ется де́душка."], erkl="исто́рией – Instrumental, denn интересова́ться чем?"),
        dict(ru="Мы игра́ем в ша́хматы ве́чером.", de="Wir spielen abends Schach.", dazu=["ша́хматами"], auch=["Ве́чером мы игра́ем в ша́хматы.", "Мы ве́чером игра́ем в ша́хматы."], erkl="в ша́хматы – Akkusativ, denn das Spiel nennt man mit в. ве́чером – Instrumental der Zeit."),
        dict(ru="Догово́р лежи́т в па́пке.", de="Der Vertrag liegt im Ordner.", dazu=["па́пку"], auch=["В па́пке лежи́т догово́р."], erkl="в па́пке – Präpositiv, denn wo? в па́пку wäre wohin?"),
        dict(ru="Ко́ля хо́чет быть космона́втом.", de="Kolja will Astronaut werden.", dazu=["космона́вт"], namen=["Ко́ля"], auch=["Космона́втом хо́чет быть Ко́ля."], erkl="космона́втом – Instrumental nach быть."),
        dict(ru="Звони́т телефо́н, а па́па рабо́тает.", de="Das Telefon klingelt, aber Papa arbeitet.", dazu=["па́пу"], auch=["Телефо́н звони́т, а па́па рабо́тает."], erkl="а stellt zwei Sachen gegenüber: „und/aber“."),
    ]),
    dict(id="paare", titel="Büro und Berufe", zeichen="🗂️", art="paare", runde=3,
         regel="<p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Auf dem Schreibtisch", paare=[["компью́тер", "der Computer"], ["ру́чка", "der Kuli"], ["догово́р", "der Vertrag"], ["па́пка", "der Ordner"], ["клавиату́ра", "die Tastatur"]]),
        dict(titel="Berufe", paare=[["инжене́р", "der Ingenieur"], ["учи́тель", "der Lehrer"], ["врач", "der Arzt"], ["нача́льник", "der Chef"], ["космона́вт", "der Astronaut"]]),
        dict(titel="Was man tut", paare=[["звони́ть", "anrufen"], ["печа́тать", "drucken, tippen"], ["подпи́сывать", "unterschreiben"], ["рабо́тать", "arbeiten"], ["отдыха́ть", "sich ausruhen"]]),
        dict(titel="Am Schachbrett", paare=[["ход", "der Zug"], ["фигу́ра", "die Figur"], ["доска́", "das Brett"], ["выи́грывать", "gewinnen"], ["прои́грывать", "verlieren"]]),
    ]),
]
