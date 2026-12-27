"""Schlafzimmer (спа́льня): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Grammatik: Verben auf -ся und der Tagesablauf.
Raum: werkzeuge/haus_blender/spalnya.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py spalnya"""
from math import pi

ZIMMER = dict(titel=("Спа́льня", "Schlafzimmer"), praep="в", hin=("Я иду́ в спа́льню.", "Ich gehe ins Schlafzimmer."),
              laden="Die Betten werden gemacht …", farbe="#6f8f8a", nebenan=["detskaya", "vannaya", "kabinet"],
              hinweis="Schau dich im Schlafzimmer um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("krovat", "крова́ть", "das Bett", "f", "Я ложу́сь в крова́ть.", "Ich lege mich ins Bett.", "в крова́ть – ins Bett: Akkusativ, denn wohin? крова́ть ist weiblich und bleibt im Akkusativ unverändert."),
    ("podushka", "поду́шка", "das Kissen", "f", "Голова́ лежи́т на поду́шке.", "Der Kopf liegt auf dem Kissen.", "на поду́шке – Präpositiv, denn wo? Endung -а → -е."),
    ("odeyalo", "одея́ло", "die Bettdecke", "n", "Под одея́лом тепло́.", "Unter der Decke ist es warm.", "под одея́лом – Instrumental, denn под (unter) bei „wo?“ verlangt ihn. Endung -о → -ом."),
    ("prostynya", "простыня́", "das Bettlaken", "f", "Простыня́ чи́стая и бе́лая.", "Das Laken ist sauber und weiß.", "чи́стая, бе́лая – weibliche Adjektive auf -ая, denn простыня́ ist weiblich."),
    ("shkaf", "шкаф", "der Schrank", "m", "Пла́тье виси́т в шкафу́.", "Das Kleid hängt im Schrank.", "в шкафу́ – Präpositiv, denn wo? Sonderendung -у́ wie в саду́, на полу́."),
    ("tumbochka", "ту́мбочка", "der Nachttisch", "f", "Буди́льник стои́т на ту́мбочке.", "Der Wecker steht auf dem Nachttisch.", "на ту́мбочке – Präpositiv, denn wo? Endung -а → -е."),
    ("budilnik", "буди́льник", "der Wecker", "m", "Буди́льник звони́т в семь часо́в.", "Der Wecker klingelt um sieben Uhr.", "в семь часо́в – um sieben Uhr: в + Akkusativ bei der Uhrzeit; nach семь steht часо́в (Genitiv Mehrzahl). Verwandt mit буди́ть – wecken."),
    ("nochnik", "ночни́к", "die Nachttischlampe", "m", "Я включа́ю ночни́к и чита́ю.", "Ich schalte die Nachttischlampe ein und lese.", "ночни́к – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ. Von ночь – Nacht."),
    ("zerkalo", "зе́ркало", "der Spiegel", "n", "Ве́ра смо́трится в зе́ркало.", "Wera betrachtet sich im Spiegel.", "в зе́ркало – Akkusativ, denn wohin schaut sie? Sächlich: wie im Nominativ. смотре́ться – sich betrachten."),
    ("komod", "комо́д", "die Kommode", "m", "Носки́ лежа́т в комо́де.", "Die Socken liegen in der Kommode.", "в комо́де – Präpositiv, denn wo? Endung -е."),
    ("khalat", "хала́т", "der Bademantel", "m", "Утром я надева́ю хала́т.".replace("Утром", "У́тром"), "Morgens ziehe ich den Bademantel an.", "хала́т – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ. надева́ть – etwas anziehen."),
    ("tapochki", "та́почки", "die Hausschuhe", "pl", "Где мои́ та́почки?", "Wo sind meine Hausschuhe?", "мои́ та́почки – Mehrzahl. Einer davon: та́почка (umgangssprachlich auch та́пок)."),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Ве́ра открыва́ет што́ры.", "Wera zieht die Vorhänge auf.", "што́ры – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ."),
    ("kovyor", "ковёр", "der Teppich", "m", "Ковёр лежи́т у крова́ти.", "Der Teppich liegt am Bett.", "у крова́ти – Genitiv, denn у (bei, an) verlangt ihn: крова́ть → крова́ти. In den anderen Fällen verliert ковёр sein ё: ковра́."),
    ("pled", "плед", "die Wolldecke", "m", "Дай мне, пожа́луйста, плед.", "Gib mir bitte die Wolldecke.", "мне – Dativ, denn wem? плед – Akkusativ, denn was?"),
    ("noski", "носки́", "die Socken", "pl", "Я и́щу́ чи́стые носки́.".replace("и́щу́", "ищу́"), "Ich suche saubere Socken.", "чи́стые носки́ – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ. Einzahl: носо́к."),
]

U = [
    ("matras", "матра́с", "die Matratze", "m", "Матра́с о́чень мя́гкий.", "Die Matratze ist sehr weich.", "матра́с ist männlich: мя́гкий матра́с."),
    ("kniga", "кни́га", "das Buch", "f", "Пе́ред сном я чита́ю кни́гу.", "Vor dem Schlafen lese ich ein Buch.", "пе́ред сном – Instrumental, denn пе́ред (vor) verlangt ihn: сон → сном. кни́гу – Akkusativ, denn was?"),
    ("stakan", "стака́н", "das Trinkglas", "m", "В стака́не вода́.", "Im Glas ist Wasser.", "в стака́не – Präpositiv, denn wo? Endung -е."),
    ("ochki", "очки́", "die Brille", "pl", "Андре́й чита́ет в очка́х.", "Andrej liest mit Brille.", "очки́ gibt es nur in der Mehrzahl. в очка́х – Präpositiv Mehrzahl: „in der Brille“."),
    ("korobka", "коро́бка", "die Schachtel", "f", "Коро́бка стои́т на шкафу́.", "Die Schachtel steht auf dem Schrank.", "на шкафу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("yashchik", "я́щик", "die Schublade", "m", "Ве́рхний я́щик откры́т.", "Die obere Schublade ist offen.", "ве́рхний – der obere: weiches Adjektiv, männlich. откры́т – Kurzform: ist offen."),
    ("zerkaltse", "зе́ркальце", "der kleine Spiegel", "n", "Зе́ркальце стои́т на комо́де.", "Der kleine Spiegel steht auf der Kommode.", "Verkleinerung von зе́ркало. на комо́де – Präpositiv, denn wo?"),
    ("shkatulka", "шкату́лка", "das Schmuckkästchen", "f", "В шкату́лке лежи́т кольцо́.", "Im Kästchen liegt ein Ring.", "в шкату́лке – Präpositiv, denn wo? Endung -а → -е."),
    ("dukhi", "духи́", "das Parfüm", "pl", "Э́то люби́мые духи́ Ве́ры.", "Das ist Weras Lieblingsparfüm.", "духи́ gibt es nur in der Mehrzahl. Ве́ры – Genitiv, denn wessen? Endung -а → -ы."),
    ("buket", "буке́т", "der Blumenstrauß", "m", "Андре́й подари́л Ве́ре буке́т.", "Andrej hat Wera einen Blumenstrauß geschenkt.", "Ве́ре – Dativ, denn wem? буке́т – Akkusativ, denn was?"),
    ("fotografiya", "фотогра́фия", "das Foto", "f", "На фотогра́фии жени́х и неве́ста.", "Auf dem Foto sind Bräutigam und Braut.", "на фотогра́фии – Präpositiv, denn wo? Wörter auf -ия bekommen -ии."),
    ("kreslo", "кре́сло", "der Sessel", "n", "Кот спит в кре́сле.", "Der Kater schläft im Sessel.", "в кре́сле – Präpositiv, denn wo? Endung -о → -е."),
    ("kot", "кот", "der Kater", "m", "Кота́ зову́т Ба́рсик.", "Der Kater heißt Barsik.", "кота́ – Akkusativ, denn wen (nennt man so)? Lebewesen: wie im Genitiv."),
    ("korzina", "корзи́на", "der Wäschekorb", "f", "Корзи́на стои́т в углу́.", "Der Korb steht in der Ecke.", "в углу́ – Präpositiv, denn wo? у́гол → в углу́ mit Sonderendung -у́."),
    ("odezhda", "оде́жда", "die Kleidung", "f", "В корзи́не гря́зная оде́жда.", "Im Korb ist schmutzige Kleidung.", "оде́жда steht nur in der Einzahl. в корзи́не – Präpositiv, denn wo?"),
    ("kalendar", "календа́рь", "der Kalender", "m", "На календаре́ ию́нь.", "Auf dem Kalender ist Juni.", "на календаре́ – Präpositiv, denn wo? Endung -е́. Monatsnamen schreibt man klein."),
    ("kartina", "карти́на", "das Bild", "f", "На карти́не мо́ре и кора́бль.", "Auf dem Bild sind das Meer und ein Schiff.", "на карти́не – Präpositiv, denn wo? Endung -а → -е."),
    ("oboi", "обо́и", "die Tapete", "pl", "На стене́ све́тлые обо́и.", "An der Wand ist eine helle Tapete.", "обо́и gibt es nur in der Mehrzahl. на стене́ – Präpositiv, denn wo?"),
    ("pol", "пол", "der Fußboden", "m", "Та́почки стоя́т на полу́.", "Die Hausschuhe stehen auf dem Boden.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Ла́мпа виси́т под потолко́м.", "Die Lampe hängt unter der Decke.", "под потолко́м – Instrumental, denn под bei „wo?“. Das о fällt aus: потоло́к → потолко́м."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "männlich: бе́лый пли́нтус."),
    ("okno", "окно́", "das Fenster", "n", "Ве́ра смо́трит в окно́.", "Wera schaut aus dem Fenster.", "смотре́ть в окно́ – wörtlich „ins Fenster schauen“: Akkusativ, denn wohin?"),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Подоко́нник под окно́м широ́кий.", "Die Fensterbank unter dem Fenster ist breit.", "под окно́м – Instrumental, denn под bei „wo?“: окно́ → окно́м."),
    ("dver", "дверь", "die Tür", "f", "Закро́й, пожа́луйста, дверь.", "Mach bitte die Tür zu.", "дверь – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Зимо́й батаре́я горя́чая.", "Im Winter ist der Heizkörper heiß.", "зимо́й – im Winter: Instrumental der Zeit, ohne Präposition."),
    ("karniz", "карни́з", "die Gardinenstange", "m", "Што́ры вися́т на карни́зе.", "Die Vorhänge hängen an der Stange.", "на карни́зе – Präpositiv, denn wo? Endung -е."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у (bei, an) verlangt ihn: дверь → две́ри."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Ночни́к включён в розе́тку.", "Die Nachttischlampe steckt in der Steckdose.", "в розе́тку – Akkusativ, denn wohin (eingesteckt)? Endung -а → -у."),
    ("lyustra", "лю́стра", "die Deckenlampe", "f", "Ве́чером гори́т лю́стра.", "Abends brennt die Deckenlampe.", "ве́чером – abends: Instrumental der Zeit, ohne Präposition."),
    ("mama", "ма́ма", "die Mama", "f", "Ма́му зову́т Ве́ра.", "Die Mama heißt Wera.", "ма́му – Akkusativ, denn wen (nennt man so)? Endung -а → -у."),
    ("papa", "па́па", "der Papa", "m", "Па́па ещё не вы́спался.", "Der Papa ist noch nicht ausgeschlafen.", "па́па endet auf -а, ist aber männlich: вы́спался (nicht вы́спалась). вы́спаться – sich ausschlafen."),
]

VERA = dict(name="Ве́ра", stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66")
RAUM = dict(
    start=dict(x=3.75, z=-0.6, dreh=0.8, neig=-0.2),
    orte=[dict(ru="Вся спа́льня", de="ganzes Zimmer"), dict(ru="Крова́ть", de="Bett", x=2.5, z=-1.15, dreh=0, neig=-0.3),
          dict(ru="Шкаф", de="Schrank", x=3.0, z=-1.7, dreh=-pi / 2, neig=-0.05), dict(ru="Комо́д", de="Kommode", x=2.85, z=-1.75, dreh=pi, neig=-0.35),
          dict(ru="Окно́ и кре́сло", de="Fenster und Sessel", x=1.35, z=-1.75, dreh=0.75, neig=-0.2)],
    spiegel=[2.5, 1.4, -1.6],
    figuren=dict(
        mama=dict(VERA, x=1.05, z=-1.95, ry=0.9),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", x=1.8, z=-2.9, ry=-pi / 2, sitzt=True, beine=True, podest=0.15),
        kolya=dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, x=1.0, z=-1.5, ry=0.6, weg=True)),
)

GESCHICHTEN = [
    dict(id="voskresenye", ru="Андре́й опа́здывает", de="Andrej kommt zu spät", zeichen="⏰", thema="Morgens: aufwachen, aufstehen, sich anziehen",
         szenen=[
             dict(ru="Семь часо́в утра́.", de="Sieben Uhr morgens.", blick="budilnik", licht="morgen", figuren=dict(papa=dict(x=1.8, z=-2.9), mama=dict(weg=True))),
             dict(ru="Буди́льник звони́т о́чень гро́мко.", de="Der Wecker klingelt sehr laut.", blick="budilnik"),
             dict(ru="Андре́й просыпа́ется и сади́тся на крова́ть.", de="Andrej wacht auf und setzt sich aufs Bett.", blick="papa"),
             dict(ru="Ой! Я опа́здываю на рабо́ту!", de="Oh! Ich komme zu spät zur Arbeit!", wer="papa"),
             dict(ru="Он бы́стро встаёт и и́щет носки́.", de="Er steht schnell auf und sucht seine Socken.", blick="noski", licht=None, figuren=dict(papa=dict(x=3.0, z=-1.35, ry=pi, sitzt=False, podest=0))),
             dict(ru="Пото́м он одева́ется пе́ред зе́ркалом.", de="Dann zieht er sich vor dem Spiegel an.", blick="zerkalo", figuren=dict(papa=dict(x=3.5, z=-1.75, ry=pi / 2, sitzt=False, podest=0))),
             dict(ru="В спа́льню вхо́дит Ве́ра.", de="Wera kommt ins Schlafzimmer.", blick="mama", figuren=dict(mama=dict(x=1.5, z=-1.2, ry=1.2, weg=False))),
             dict(ru="Андре́й, куда́ ты идёшь?", de="Andrej, wohin gehst du?", wer="mama"),
             dict(ru="Как куда́? На рабо́ту!", de="Wie, wohin? Zur Arbeit!", wer="papa", figuren=dict(papa=dict(x=3.5, z=-1.75, ry=-1.3, sitzt=False, podest=0))),
             dict(ru="Посмотри́ на календа́рь!", de="Schau auf den Kalender!", wer="mama", blick="kalendar"),
             dict(ru="Сего́дня воскресе́нье.", de="Heute ist Sonntag.", wer="mama"),
             dict(ru="Андре́й смеётся и сно́ва ложи́тся в крова́ть.", de="Andrej lacht und legt sich wieder ins Bett.", blick="krovat", figuren=dict(papa=dict(weg=True))),
         ],
         fragen=[
             ("Почему́ Андре́й просыпа́ется?", "Warum wacht Andrej auf?", ("Звони́т буди́льник.", "Der Wecker klingelt."),
              [("Его́ бу́дит Ве́ра.", "Wera weckt ihn.", "Wera kommt erst später ins Zimmer. Zuerst hört man etwas anderes."), ("Он хо́чет есть.", "Er will essen.", "Vom Essen ist in der Geschichte keine Rede. Denk an den zweiten Satz.")]),
             ("Что и́щет Андре́й?", "Was sucht Andrej?", ("Он и́щет носки́.", "Er sucht die Socken."),
              [("Он и́щет очки́.", "Er sucht die Brille.", "очки́ klingt ähnlich, ist aber die Brille. Er schaut in die Kommode."), ("Он и́щет кота́.", "Er sucht den Kater.", "Den Kater sucht niemand: Er schläft im Sessel.")]),
             ("Како́й сего́дня день?", "Was für ein Tag ist heute?", ("Сего́дня воскресе́нье.", "Heute ist Sonntag."),
              [("Сего́дня понеде́льник.", "Heute ist Montag.", "Am Montag müsste er zur Arbeit. Wera sagt etwas anderes."), ("Сего́дня суббо́та.", "Heute ist Samstag.", "Auch frei, aber Wera nennt den anderen Tag des Wochenendes.")]),
             ("Что де́лает Андре́й в конце́?", "Was macht Andrej am Ende?", ("Он сно́ва ложи́тся в крова́ть.", "Er legt sich wieder ins Bett."),
              [("Он идёт на рабо́ту.", "Er geht zur Arbeit.", "Das wollte er, bis Wera ihm den Kalender zeigte."), ("Он одева́ется.", "Er zieht sich an.", "Das hat er vorher getan, vor dem Spiegel.")]),
         ], ordnen=[2, 5, 6, 10, 12]),
    dict(id="tapok", ru="Где моя́ та́почка?", de="Wo ist mein Hausschuh?", zeichen="🐈", thema="Suchen: в, на, под + Fall",
         szenen=[
             dict(ru="Ве́чер. Ве́ра хо́чет отдохну́ть.", de="Abend. Wera möchte sich ausruhen.", licht="abend", blick="mama", figuren=dict(mama=dict(x=1.5, z=-1.3, ry=0.9), papa=dict(x=1.8, z=-2.9))),
             dict(ru="Андре́й, где моя́ та́почка?", de="Andrej, wo ist mein Hausschuh?", wer="mama"),
             dict(ru="Мо́жет быть, под крова́тью?", de="Vielleicht unter dem Bett?", wer="papa", blick="krovat"),
             dict(ru="Ве́ра смо́трит под крова́ть. Там пу́сто.", de="Wera schaut unter das Bett. Dort ist nichts.", blick="krovat", figuren=dict(mama=dict(x=2.3, z=-1.7, ry=pi))),
             dict(ru="Она́ и́щет в шкафу́ и на шкафу́.", de="Sie sucht im Schrank und auf dem Schrank.", blick="shkaf", figuren=dict(mama=dict(x=3.55, z=-1.5, ry=pi / 2))),
             dict(ru="В шкафу́ то́лько оде́жда, а на шкафу́ коро́бки.", de="Im Schrank ist nur Kleidung und auf dem Schrank sind Schachteln.", blick="korobka"),
             dict(ru="Мо́жет быть, та́почка в комо́де?", de="Vielleicht ist der Hausschuh in der Kommode?", wer="papa", blick="komod"),
             dict(ru="Нет, в комо́де то́лько носки́.", de="Nein, in der Kommode sind nur Socken.", wer="mama", figuren=dict(mama=dict(x=2.85, z=-1.05, ry=0))),
             dict(ru="Вдруг Ве́ра ви́дит кота́.", de="Plötzlich sieht Wera den Kater.", blick="kot", figuren=dict(mama=dict(x=1.1, z=-2.7, ry=pi + 0.6))),
             dict(ru="Ба́рсик сла́дко спит в кре́сле.", de="Barsik schläft süß im Sessel.", blick="kot"),
             dict(ru="А под Ба́рсиком лежи́т та́почка!", de="Und unter Barsik liegt der Hausschuh!", blick="kot"),
             dict(ru="Ну что ж, э́то тепе́рь его́ поду́шка.", de="Na gut, das ist jetzt sein Kissen.", wer="mama"),
         ],
         fragen=[
             ("Что и́щет Ве́ра?", "Was sucht Wera?", ("Она́ и́щет та́почку.", "Sie sucht den Hausschuh."),
              [("Она́ и́щет носки́.", "Sie sucht die Socken.", "Die Socken liegen in der Kommode, die sucht sie nicht."), ("Она́ и́щет поду́шку.", "Sie sucht das Kissen.", "Das Kissen kommt erst im letzten Satz vor, und da ist es ein Scherz.")]),
             ("Что лежи́т на шкафу́?", "Was liegt auf dem Schrank?", ("Там коро́бки.", "Dort sind Schachteln."),
              [("Там оде́жда.", "Dort ist Kleidung.", "Die Kleidung ist в шкафу́ – im Schrank. Gefragt ist на шкафу́ – auf dem Schrank."), ("Там пу́сто.", "Dort ist nichts.", "Leer war es unter dem Bett.")]),
             ("Где та́почка?", "Wo ist der Hausschuh?", ("Она́ под кото́м.", "Er ist unter dem Kater."),
              [("Она́ под крова́тью.", "Er ist unter dem Bett.", "Das vermutet Andrej zuerst, aber dort ist nichts."), ("Она́ в комо́де.", "Er ist in der Kommode.", "In der Kommode sind nur Socken.")]),
             ("Где спит Ба́рсик?", "Wo schläft Barsik?", ("Он спит в кре́сле.", "Er schläft im Sessel."),
              [("Он спит на крова́ти.", "Er schläft auf dem Bett.", "Gemütlich wäre es dort auch, aber er liegt woanders."), ("Он спит на ковре́.", "Er schläft auf dem Teppich.", "Schau in die Ecke am Fenster.")]),
         ], ordnen=[2, 4, 8, 9, 12]),
    dict(id="groza", ru="Ночна́я гроза́", de="Nächtliches Gewitter", zeichen="⛈️", thema="Nachts: боя́ться + Genitiv, einschlafen",
         szenen=[
             dict(ru="Ночь. В до́ме темно́ и ти́хо.", de="Nacht. Im Haus ist es dunkel und still.", licht="nacht", blick="krovat", figuren=dict(mama=dict(x=1.95, z=-3.0, ry=-pi / 2, sitzt=True, beine=True, podest=0.15), papa=dict(weg=True))),
             dict(ru="Вдруг начина́ется гроза́.", de="Plötzlich beginnt ein Gewitter.", blick="okno"),
             dict(ru="Дверь открыва́ется. Э́то Ко́ля.", de="Die Tür geht auf. Es ist Kolja.", blick="dver", figuren=dict(kolya=dict(x=1.0, z=-0.75, ry=pi, weg=False))),
             dict(ru="Ма́ма, я бою́сь грозы́!", de="Mama, ich habe Angst vor dem Gewitter!", wer="kolya", figuren=dict(kolya=dict(x=1.15, z=-2.1, ry=2.6, weg=False))),
             dict(ru="Не бо́йся! Иди́ ко мне.", de="Hab keine Angst! Komm zu mir.", wer="mama"),
             dict(ru="Ма́ма включа́ет ночни́к.", de="Mama schaltet die Nachttischlampe ein.", blick="nochnik", licht="abend"),
             dict(ru="А где мой ми́шка?", de="Und wo ist mein Teddy?", wer="kolya"),
             dict(ru="Он спит в твое́й ко́мнате.", de="Er schläft in deinem Zimmer.", wer="mama"),
             dict(ru="Зна́чит, он не бои́тся?", de="Heißt das, er hat keine Angst?", wer="kolya"),
             dict(ru="Нет, он о́чень сме́лый. Как ты!", de="Nein, er ist sehr mutig. Wie du!", wer="mama"),
             dict(ru="Гроза́ конча́ется, и Ко́ля улыба́ется.", de="Das Gewitter hört auf, und Kolja lächelt.", blick="okno"),
             dict(ru="Ско́ро все засыпа́ют.", de="Bald schlafen alle ein.", licht="nacht", blick="podushka", figuren=dict(kolya=dict(weg=True), mama=dict(weg=True))),
         ],
         fragen=[
             ("Чего́ бои́тся Ко́ля?", "Wovor hat Kolja Angst?", ("Он бои́тся грозы́.", "Er hat Angst vor dem Gewitter."),
              [("Он бои́тся кота́.", "Er hat Angst vor dem Kater.", "Der Kater kommt in dieser Geschichte nicht vor. Denk ans Wetter."), ("Он бои́тся ма́мы.", "Er hat Angst vor der Mama.", "Im Gegenteil: Zu ihr läuft er.")]),
             ("Что де́лает ма́ма?", "Was macht die Mama?", ("Она́ включа́ет ночни́к.", "Sie schaltet die Nachttischlampe ein."),
              [("Она́ закрыва́ет окно́.", "Sie macht das Fenster zu.", "Vernünftig bei Gewitter, aber davon steht nichts in der Geschichte."), ("Она́ чита́ет кни́гу.", "Sie liest ein Buch.", "Das Buch liegt auf dem Nachttisch. Sie nimmt etwas anderes daneben.")]),
             ("Где ми́шка?", "Wo ist der Teddy?", ("Он в ко́мнате Ко́ли.", "Er ist in Koljas Zimmer."),
              [("Он в крова́ти ма́мы.", "Er ist in Mamas Bett.", "Kolja kommt ohne den Teddy. Wo hat er ihn gelassen?"), ("Он под одея́лом.", "Er ist unter der Decke.", "Mama nennt einen Ort außerhalb des Schlafzimmers.")]),
             ("Что де́лают все в конце́?", "Was tun alle am Ende?", ("Все засыпа́ют.", "Alle schlafen ein."),
              [("Все просыпа́ются.", "Alle wachen auf.", "Genau umgekehrt: про-сыпа́ться heißt aufwachen, за-сыпа́ть einschlafen."), ("Все встаю́т.", "Alle stehen auf.", "Es ist noch Nacht. Niemand steht auf.")]),
         ], ordnen=[2, 4, 6, 11, 12]),
]

AUFTRAG = dict(stufe="Zimmer in Ordnung bringen", titel="По́мощь в спа́льне", text="Wera bittet dich um Hilfe. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Откро́й, пожа́луйста, што́ры!", de="Zieh bitte die Vorhänge auf!", ziel="shtory", hinweis="Sie hängen am Fenster.", danach=("Спаси́бо! Тепе́рь светло́.", "Danke! Jetzt ist es hell."), falsch=dict(okno="Das ist окно́ – das Fenster. Die Vorhänge hängen links und rechts davon.")),
    dict(ru="Вы́ключи буди́льник!", de="Schalte den Wecker aus!", ziel="budilnik", hinweis="Er steht rechts auf dem Nachttisch.", danach=("Ура́! Как ти́хо!", "Hurra! Wie still!"), falsch=dict(nochnik="ночни́к ist die Nachttischlampe. Gesucht ist, was morgens klingelt.")),
    dict(ru="Включи́, пожа́луйста, ночни́к.", de="Schalte bitte die Nachttischlampe ein.", ziel="nochnik", hinweis="Eine Lampe auf dem Nachttisch.", danach=("Тепе́рь мо́жно чита́ть.", "Jetzt kann man lesen."), falsch=dict(lyustra="лю́стра hängt an der Decke. Gesucht ist die kleine Lampe für die Nacht.")),
    dict(ru="Положи́ носки́ в комо́д.", de="Leg die Socken in die Kommode.", ziel="komod", hinweis="в комо́д – Akkusativ, denn wohin? Tippe das Möbel an.", danach=("Тепе́рь носки́ в комо́де.", "Jetzt sind die Socken in der Kommode."), falsch=dict(shkaf="шкаф ist der Schrank. Die Socken gehören in das niedrige Möbel mit Schubladen.")),
    dict(ru="Пове́сь пла́тье в шкаф.", de="Häng das Kleid in den Schrank.", ziel="shkaf", hinweis="в шкаф – Akkusativ, denn wohin? Tippe das Möbel an.", danach=("Пла́тье виси́т в шкафу́.", "Das Kleid hängt im Schrank."), falsch=dict(komod="In der Kommode kann man nichts aufhängen: пове́сь heißt „häng auf“.")),
    dict(ru="Поста́вь стака́н на ту́мбочку.", de="Stell das Glas auf den Nachttisch.", ziel="tumbochka", hinweis="на ту́мбочку – Akkusativ, denn wohin? Das kleine Möbel neben dem Bett.", danach=("Стака́н стои́т на ту́мбочке.", "Das Glas steht auf dem Nachttisch."), falsch=dict(komod="Das ist die Kommode. Der Nachttisch steht direkt am Bett.")),
    dict(ru="Дай мне плед, мне хо́лодно.", de="Gib mir die Wolldecke, mir ist kalt.", ziel="pled", hinweis="Sie ist gelb und liegt am Fußende des Bettes.", danach=("Спаси́бо, мне уже́ тепло́.", "Danke, mir ist schon warm."), falsch=dict(odeyalo="одея́ло ist die Bettdecke. Der плед liegt darüber.")),
    dict(ru="Я не ви́жу! Где мои́ очки́?", de="Ich sehe nichts! Wo ist meine Brille?", ziel="ochki", hinweis="Sie liegt auf dem rechten Nachttisch.", danach=("Вот они́! Спаси́бо.", "Da ist sie! Danke."), falsch=dict(noski="носки́ sind die Socken. очки́ setzt man auf die Nase.")),
    dict(ru="Принеси́ мне та́почки.", de="Bring mir die Hausschuhe.", ziel="tapochki", hinweis="Sie stehen neben dem Bett auf dem Boden.", danach=("Каки́е тёплые та́почки!", "Was für warme Hausschuhe!"), falsch=dict(noski="Das sind Socken. Gesucht sind die Schuhe für zu Hause.")),
    dict(ru="Посмотри́сь в зе́ркало!", de="Schau dich im Spiegel an!", ziel="zerkalo", hinweis="Der große Spiegel ist am Schrank.", danach=("Ты прекра́сно вы́глядишь!", "Du siehst wunderbar aus!"), falsch=dict(okno="Das ist das Fenster. Du sollst dich selbst sehen: посмотри́сь.")),
    dict(ru="Не буди́ кота́! А где он?", de="Weck den Kater nicht! Und wo ist er?", ziel="kot", hinweis="Er schläft im Sessel.", danach=("Тсс! Ба́рсик спит.", "Pst! Barsik schläft."), falsch=dict(kreslo="Fast! Das ist der Sessel. Darin liegt jemand.")),
    dict(ru="Положи́ гря́зную руба́шку в корзи́ну.", de="Leg das schmutzige Hemd in den Wäschekorb.", ziel="korzina", hinweis="в корзи́ну – Akkusativ, denn wohin? Der Korb steht in der Ecke neben dem Schrank.", danach=("За́втра бу́дет сти́рка.", "Morgen wird gewaschen."), falsch=dict(shkaf="In den Schrank kommt nur Sauberes. гря́зная heißt schmutzig.")),
    dict(ru="Како́й сего́дня день? Посмотри́ на календа́рь.", de="Welcher Tag ist heute? Schau auf den Kalender.", ziel="kalendar", hinweis="Er hängt an der Wand neben dem Fenster.", danach=("Сего́дня воскресе́нье!", "Heute ist Sonntag!"), falsch=dict(kartina="Das ist ein Bild mit dem Meer. Der Kalender hat Zahlen.")),
    dict(ru="Пора́ спать. Ложи́сь в крова́ть!", de="Zeit zu schlafen. Leg dich ins Bett!", ziel="krovat", hinweis="в крова́ть – Akkusativ, denn wohin?", danach=("Споко́йной но́чи!", "Gute Nacht!"), falsch=dict(kreslo="Im Sessel schläft schon der Kater.")),
], auch_ziele=["podushka", "zerkaltse"])

REGEL_SJA = ("<p><b>Verben auf -ся</b> – die Handlung bleibt bei der Person: <b>одева́ть</b> (jemanden anziehen) → <b>одева́ться</b> (sich anziehen).</p>"
             "<table><tr><th>wer?</th><th>sich anziehen</th></tr><tr><td>я</td><td><b>одева́юсь</b></td></tr><tr><td>ты</td><td><b>одева́ешься</b></td></tr><tr><td>он, она́</td><td><b>одева́ется</b></td></tr>"
             "<tr><td>мы</td><td><b>одева́емся</b></td></tr><tr><td>вы</td><td><b>одева́етесь</b></td></tr><tr><td>они́</td><td><b>одева́ются</b></td></tr></table>"
             "<p>Nach Vokal steht <b>-сь</b> (я одева́ю<b>сь</b>), sonst <b>-ся</b>. Man spricht -ться und -тся wie „-ца“.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="sja", titel="Verben auf -ся", zeichen="🪞", art="luecke", regel=REGEL_SJA, runde=8, aufgaben=[
        _l("У́тром я … в семь часо́в.", "Morgens wache ich um sieben Uhr auf.", "просыпа́юсь", "я → Endung -юсь: Nach dem Vokal ю steht -сь.", ("просыпа́ется", "wacht auf (er, sie)", "Das ist die Form für он, она́. Bei я endet das Verb auf -юсь."), ("просыпа́ешься", "wachst auf (du)", "Das ist die Form für ты."), blick="budilnik"),
        _l("Андре́й … пе́ред зе́ркалом.", "Andrej zieht sich vor dem Spiegel an.", "одева́ется", "он → Endung -ется. Er zieht sich selbst an, deshalb -ся.", ("одева́ет", "zieht (jemanden) an", "Ohne -ся fehlt die Person, die er anzieht. Er zieht sich selbst an."), ("одева́юсь", "ziehe mich an (ich)", "Das ist die Form für я."), blick="zerkalo"),
        _l("Ма́ма … Ко́лю.", "Die Mama zieht Kolja an.", "одева́ет", "Sie zieht jemand anderen an: Ко́лю (Akkusativ, denn wen?). Deshalb ohne -ся.", ("одева́ется", "zieht sich an", "Mit -ся zöge sie sich selbst an. Hier steht aber eine andere Person: Ко́лю."), ("одева́ют", "ziehen (jemanden) an (sie)", "Das ist Mehrzahl. ма́ма ist eine Person.")),
        _l("Де́ти … спать в де́вять часо́в.", "Die Kinder gehen um neun Uhr schlafen.", "ложа́тся", "они́ → Endung -атся. ложи́ться спать – schlafen gehen.", ("ложи́тся", "legt sich (er, sie)", "Das ist Einzahl. де́ти sind mehrere."), ("ложи́мся", "legen uns (wir)", "Das ist die Form für мы."), blick="krovat"),
        _l("Ты … холо́дной водо́й?", "Wäschst du dich mit kaltem Wasser?", "умыва́ешься", "ты → Endung -ешься: Nach dem Konsonanten ш steht -ся.", ("умыва́юсь", "wasche mich (ich)", "Das ist die Form für я."), ("умыва́етесь", "wascht euch, waschen Sie sich", "Das ist die Form für вы. Gefragt ist ты.")),
        _l("Ко́ля … грозы́.", "Kolja hat Angst vor dem Gewitter.", "бои́тся", "боя́ться gibt es nur mit -ся. Danach steht der Genitiv: гроза́ → грозы́.", ("бою́сь", "habe Angst (ich)", "Das ist die Form für я."), ("боя́тся", "haben Angst (sie)", "Das ist Mehrzahl. Ко́ля ist einer."), blick="okno"),
        _l("Мы … у́тром о́чень ра́но.", "Wir stehen morgens sehr früh auf.", "встаём", "встава́ть (aufstehen) hat im Russischen kein -ся. мы → Endung -ём.", ("встаёмся", "(diese Form gibt es nicht)", "Aufstehen ist im Russischen kein Verb auf -ся: встава́ть."), ("встаю́т", "stehen auf (sie)", "Das ist die Form für они́.")),
        _l("Ве́ра … в зе́ркало.", "Wera betrachtet sich im Spiegel.", "смо́трится", "она́ → Endung -ится. Sie schaut sich selbst an, deshalb -ся.", ("смотрю́сь", "betrachte mich (ich)", "Das ist die Form für я."), ("смо́трятся", "betrachten sich (sie)", "Das ist Mehrzahl. Ве́ра ist eine Person."), blick="zerkalo"),
        _l("Вы хорошо́ …?", "Fühlen Sie sich gut?", "чу́вствуете себя́", "„Sich fühlen“ heißt чу́вствовать себя́ – ohne -ся, dafür mit себя́ (sich).", ("чу́вствуетесь", "(diese Form gibt es nicht)", "Hier steht im Russischen себя́ statt -ся."), ("чу́вствуешь себя́", "fühlst dich (du)", "Das ist die Form für ты. Gefragt ist вы.")),
        _l("Гроза́ …, и сно́ва ти́хо.", "Das Gewitter hört auf, und es ist wieder still.", "конча́ется", "Etwas hört von selbst auf: конча́ться mit -ся. гроза́ → Endung -ется.", ("конча́ет", "beendet (etwas)", "Ohne -ся müsste dastehen, was beendet wird. Das Gewitter hört von selbst auf."), ("конча́ются", "hören auf (sie)", "Das ist Mehrzahl. гроза́ ist Einzahl."), blick="okno"),
    ]),
    dict(id="den", titel="Ein Tag in Sätzen", zeichen="🧩", art="bauen", runde=7,
         regel="<p>Lege den Satz aus den Wörtern. Oft steht vorn, <b>wann</b> etwas geschieht: <b>У́тром</b> (morgens), <b>днём</b> (tagsüber), <b>ве́чером</b> (abends), <b>но́чью</b> (nachts). Das ist der Instrumental der Zeit, ohne Präposition.</p><p>Das Verb bleibt danach gern hinter der Person: <b>У́тром я встаю́</b>.</p>", aufgaben=[
        dict(ru="У́тром я встаю́ в семь часо́в.", de="Morgens stehe ich um sieben Uhr auf.", dazu=["встаёт"], auch=["Я встаю́ у́тром в семь часо́в.", "Я встаю́ в семь часо́в у́тром.", "У́тром в семь часо́в я встаю́."], erkl="я встаю́ – Endung -ю. в семь часо́в – Akkusativ, denn um wie viel Uhr?"),
        dict(ru="Ве́чером мы ложи́мся спать.", de="Abends gehen wir schlafen.", dazu=["ложу́сь"], auch=["Мы ложи́мся спать ве́чером.", "Мы ве́чером ложи́мся спать."], erkl="мы ложи́мся – Endung -имся."),
        dict(ru="Пе́ред сном Ве́ра чита́ет кни́гу.", de="Vor dem Schlafen liest Wera ein Buch.", dazu=["кни́га"], auch=["Ве́ра чита́ет кни́гу пе́ред сном.", "Ве́ра пе́ред сном чита́ет кни́гу."], erkl="кни́гу – Akkusativ, denn was liest sie? Endung -а → -у."),
        dict(ru="Но́чью все спят.", de="Nachts schlafen alle.", dazu=["спит"], auch=["Все спят но́чью.", "Все но́чью спят."], erkl="все (alle) ist Mehrzahl: спят. спит wäre Einzahl."),
        dict(ru="Кот спит в кре́сле.", de="Der Kater schläft im Sessel.", dazu=["кре́сло"], auch=["В кре́сле спит кот.", "Кот в кре́сле спит."], erkl="в кре́сле – Präpositiv, denn wo? Endung -о → -е."),
        dict(ru="Я надева́ю тёплый хала́т.", de="Ich ziehe den warmen Bademantel an.", dazu=["одева́юсь"], erkl="Etwas anziehen heißt надева́ть. одева́юсь (ich ziehe mich an) steht ohne Kleidungsstück."),
        dict(ru="Андре́й и́щет носки́ в комо́де.", de="Andrej sucht die Socken in der Kommode.", dazu=["комо́д"], namen=["Андре́й"], auch=["Андре́й и́щет в комо́де носки́.", "В комо́де Андре́й и́щет носки́."], erkl="в комо́де – Präpositiv, denn wo sucht er? Endung -е."),
        dict(ru="Ко́ля бои́тся грозы́.", de="Kolja hat Angst vor dem Gewitter.", dazu=["гроза́"], namen=["Ко́ля"], auch=["Грозы́ бои́тся Ко́ля."], erkl="грозы́ – Genitiv, denn боя́ться verlangt ihn. Endung -а → -ы."),
    ]),
    dict(id="paare", titel="Aufwachen, einschlafen …", zeichen="🌙", art="paare", runde=3,
         regel="<p>Russische Verben verändern ihren Sinn mit der <b>Vorsilbe</b>: <b>за</b>сыпа́ть – einschlafen, <b>про</b>сыпа́ться – aufwachen, <b>вы</b>сыпа́ться – ausschlafen.</p><p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Der Tagesablauf", paare=[["просыпа́ться", "aufwachen"], ["встава́ть", "aufstehen"], ["умыва́ться", "sich waschen"], ["одева́ться", "sich anziehen"], ["засыпа́ть", "einschlafen"]]),
        dict(titel="Wann?", paare=[["у́тром", "morgens"], ["днём", "tagsüber"], ["ве́чером", "abends"], ["но́чью", "nachts"], ["по́здно", "spät"], ["ра́но", "früh"]]),
        dict(titel="Ausziehen, hinlegen, ausmachen", paare=[["раздева́ться", "sich ausziehen"], ["ложи́ться", "sich hinlegen"], ["включа́ть", "einschalten"], ["выключа́ть", "ausschalten"], ["закрыва́ть", "schließen"]]),
        dict(titel="Was man wünscht", paare=[["Споко́йной но́чи!", "Gute Nacht!"], ["До́брое у́тро!", "Guten Morgen!"], ["Сла́дких снов!", "Süße Träume!"], ["Вставай!".replace("Вставай", "Встава́й"), "Steh auf!"]]),
    ]),
]
