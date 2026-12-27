"""Atelier (мастерска́я): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Grammatik: Farben und Adjektive, Farben mischen, рисова́ть/писа́ть.
Raum: werkzeuge/haus_blender/masterskaya.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py masterskaya"""
from math import pi

ZIMMER = dict(titel=("Мастерска́я", "Atelier"), praep="в", hin=("Я иду́ в мастерску́ю.", "Ich gehe ins Atelier."),
              laden="Die Farben werden angerührt …", farbe="#b4624a", nebenan=["sportzal", "zimniy_sad", "cherdak"],
              hinweis="Schau dich in Weras Atelier um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("molbert", "мольбе́рт", "die Staffelei", "m", "Холст стои́т на мольбе́рте.", "Die Leinwand steht auf der Staffelei.", "на мольбе́рте – Präpositiv, denn wo? Endung -е."),
    ("kholst", "холст", "die Leinwand", "m", "Ве́ра смо́трит на холст.", "Wera schaut auf die Leinwand.", "на холст – Akkusativ, denn wohin schaut sie? Männlich und unbelebt: wie im Nominativ."),
    ("palitra", "пали́тра", "die Palette", "f", "Кра́ски на пали́тре.", "Die Farben sind auf der Palette.", "на пали́тре – Präpositiv, denn wo? Endung -а → -е."),
    ("kisti", "ки́сти", "die Pinsel", "pl", "Ки́сти стоя́т в ба́нке.", "Die Pinsel stehen im Glas.", "в ба́нке – Präpositiv, denn wo? Einzahl: кисть (weiblich)."),
    ("fartuk", "фа́ртук", "die Schürze", "m", "Ве́ра надева́ет фа́ртук.", "Wera zieht die Schürze an.", "фа́ртук – Akkusativ, denn was zieht sie an? Männlich und unbelebt: wie im Nominativ."),
    ("kraski", "кра́ски", "die Farben", "pl", "Она́ пи́шет кра́сками.", "Sie malt mit Farben.", "кра́сками – Instrumental Mehrzahl, denn womit? Endung -ами. Einzahl: кра́ска."),
    ("tyubik", "тю́бик", "die Tube", "m", "В тю́бике си́няя кра́ска.", "In der Tube ist blaue Farbe.", "в тю́бике – Präpositiv, denn wo? Endung -е."),
    ("kartina", "карти́на", "das Bild", "f", "На стене́ виси́т карти́на.", "An der Wand hängt ein Bild.", "на стене́ – Präpositiv, denn wo? карти́на – Nominativ: Sie ist es, die hängt."),
    ("vaza", "ва́за", "die Vase", "f", "Цветы́ стоя́т в ва́зе.", "Die Blumen stehen in der Vase.", "в ва́зе – Präpositiv, denn wo? Endung -а → -е. Hier: си́няя ва́за – blaue Vase."),
    ("kuvshin", "кувши́н", "der Krug", "m", "В кувши́не вода́.", "Im Krug ist Wasser.", "в кувши́не – Präpositiv, denn wo? Endung -е."),
    ("yabloko", "я́блоко", "der Apfel", "n", "Я рису́ю кра́сное я́блоко.", "Ich zeichne einen roten Apfel.", "я́блоко ist sächlich: кра́сное. Akkusativ, denn was? Sächlich: wie im Nominativ."),
    ("byust", "бюст", "die Büste (Gipskopf)", "m", "Бюст стои́т в углу́.", "Die Büste steht in der Ecke.", "в углу́ – Präpositiv, denn wo? у́гол → в углу́ mit Sonderendung -у́."),
    ("vedro", "ведро́", "der Eimer", "n", "В ведре́ голуба́я кра́ска.", "Im Eimer ist hellblaue Farbe.", "в ведре́ – Präpositiv, denn wo? ведро́ → ведре́."),
    ("tryapka", "тря́пка", "der Lappen", "f", "Ве́ра вытира́ет кисть тря́пкой.", "Wera wischt den Pinsel mit einem Lappen ab.", "тря́пкой – Instrumental, denn womit? Endung -а → -ой."),
    ("rama", "ра́ма", "der Rahmen", "f", "Карти́на в ра́ме краси́вая.", "Das Bild im Rahmen ist schön.", "в ра́ме – Präpositiv, denn wo? Endung -а → -е."),
    ("eskiz", "эски́з", "die Skizze", "m", "На стене́ виси́т эски́з.", "An der Wand hängt eine Skizze.", "на стене́ – Präpositiv, denn wo? эски́з – Nominativ."),
    ("albom", "альбо́м", "der Zeichenblock", "m", "Я рису́ю в альбо́ме.", "Ich zeichne in den Block.", "в альбо́ме – Präpositiv, denn wo zeichne ich? Endung -е."),
    ("karandash", "каранда́ш", "der Bleistift", "m", "Я рису́ю карандашо́м.", "Ich zeichne mit dem Bleistift.", "карандашо́м – Instrumental, denn womit? Die Betonung wandert auf die Endung -о́м."),
]

U = [
    ("stol", "стол", "der Tisch", "m", "Ва́за стои́т на столе́.", "Die Vase steht auf dem Tisch.", "на столе́ – Präpositiv, denn wo? Endung -е́."),
    ("stolik", "сто́лик", "der Beistelltisch", "m", "Пали́тра лежи́т на сто́лике.", "Die Palette liegt auf dem Tischchen.", "на сто́лике – Präpositiv, denn wo? сто́лик ist die Verkleinerung von стол."),
    ("skatert", "ска́терть", "die Tischdecke", "f", "Ска́терть в кле́тку.", "Die Tischdecke ist kariert.", "в кле́тку – kariert: feste Wendung mit Akkusativ. ска́терть ist weiblich."),
    ("tsvetok", "цвето́к", "die Blume", "m", "Э́тот цвето́к жёлтый.", "Diese Blume ist gelb.", "жёлтый – männlich, denn цвето́к ist männlich. Mehrzahl: цветы́."),
    ("banka", "ба́нка", "das Glas (Behälter)", "f", "В ба́нке вода́ и ки́сти.", "Im Glas sind Wasser und Pinsel.", "в ба́нке – Präpositiv, denn wo? Endung -а → -е."),
    ("taburetka", "табуре́тка", "der Hocker", "f", "Альбо́м лежи́т на табуре́тке.", "Der Block liegt auf dem Hocker.", "на табуре́тке – Präpositiv, denn wo? Endung -а → -е."),
    ("kot", "кот", "der Kater", "m", "Кот сиди́т на подоко́ннике.", "Der Kater sitzt auf der Fensterbank.", "на подоко́ннике – Präpositiv, denn wo? Endung -е."),
    ("radio", "ра́дио", "das Radio", "n", "Ра́дио игра́ет ти́хо.", "Das Radio spielt leise.", "ра́дио ist sächlich und verändert sich nie."),
    ("kreslo", "кре́сло", "der Sessel", "n", "Ба́бушка сиди́т в кре́сле.", "Oma sitzt im Sessel.", "в кре́сле – Präpositiv, denn wo? Endung -о → -е."),
    ("podushka", "поду́шка", "das Kissen", "f", "На кре́сле лежи́т жёлтая поду́шка.", "Auf dem Sessel liegt ein gelbes Kissen.", "на кре́сле – Präpositiv, denn wo? жёлтая – weiblich, denn поду́шка."),
    ("stellazh", "стелла́ж", "das Regal", "m", "Кра́ски стоя́т на стеллаже́.", "Die Farben stehen im Regal.", "на стеллаже́ – Präpositiv, denn wo? Die Betonung wandert ans Ende."),
    ("knigi", "кни́ги", "die Bücher", "pl", "На стеллаже́ стоя́т кни́ги.", "Im Regal stehen Bücher.", "Einzahl: кни́га. на стеллаже́ – Präpositiv, denn wo?"),
    ("chaynik", "ча́йник", "die Teekanne", "m", "Ча́йник ещё горя́чий.", "Die Teekanne ist noch heiß.", "горя́чий – männlich, denn ча́йник ist männlich."),
    ("chashka", "ча́шка", "die Tasse", "f", "Ча́шка си́няя, а ча́йник бе́лый.", "Die Tasse ist blau und die Kanne weiß.", "си́няя – weiches Adjektiv, weiblich auf -яя."),
    ("korobka", "коро́бка", "die Schachtel", "f", "Коро́бка стои́т на стеллаже́.", "Die Schachtel steht im Regal.", "на стеллаже́ – Präpositiv, denn wo?"),
    ("rakovina", "ра́ковина", "das Waschbecken", "f", "Ки́сти мо́ют в ра́ковине.", "Die Pinsel wäscht man im Waschbecken.", "в ра́ковине – Präpositiv, denn wo? Endung -а → -е."),
    ("kran", "кран", "der Wasserhahn", "m", "Закро́й, пожа́луйста, кран.", "Mach bitte den Hahn zu.", "кран – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("mylo", "мы́ло", "die Seife", "n", "Мы́ло лежи́т на ра́ковине.", "Die Seife liegt auf dem Becken.", "на ра́ковине – Präpositiv, denn wo?"),
    ("polotentse", "полоте́нце", "das Handtuch", "n", "Полоте́нце виси́т у ра́ковины.", "Das Handtuch hängt am Becken.", "у ра́ковины – Genitiv, denn у (an, bei) verlangt ihn."),
    ("klyaksa", "кля́кса", "der Farbklecks", "f", "На полу́ больша́я кля́кса.", "Auf dem Boden ist ein großer Klecks.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́. больша́я – weiblich."),
    ("lyustra", "лю́стра", "die Deckenlampe", "f", "Лю́стра виси́т под потолко́м.", "Die Lampe hängt unter der Decke.", "под потолко́м – Instrumental, denn под bei „wo?“."),
    ("okno", "окно́", "das Fenster", "n", "Худо́жнику ну́жно большо́е окно́.", "Ein Maler braucht ein großes Fenster.", "Худо́жнику – Dativ, denn wem ist es nötig? большо́е – sächlich."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Кот лю́бит подоко́нник.", "Der Kater liebt die Fensterbank.", "подоко́нник – Akkusativ, denn was liebt er? Männlich und unbelebt: wie im Nominativ."),
    ("dver", "дверь", "die Tür", "f", "Андре́й закрыва́ет дверь.", "Andrej macht die Tür zu.", "дверь – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("stena", "стена́", "die Wand", "f", "Одна́ стена́ из кирпича́.", "Eine Wand ist aus Ziegeln.", "из кирпича́ – Genitiv, denn из (aus) verlangt ihn."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Потоло́к высо́кий и бе́лый.", "Die Decke ist hoch und weiß.", "высо́кий, бе́лый – männlich, denn потоло́к."),
    ("pol", "пол", "der Fußboden", "m", "На полу́ кра́ски.", "Auf dem Boden ist Farbe.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "männlich: бе́лый пли́нтус."),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Зимо́й батаре́я тёплая.", "Im Winter ist der Heizkörper warm.", "зимо́й – im Winter: Instrumental der Zeit, ohne Präposition."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у verlangt ihn: дверь → две́ри."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка на стене́.", "Die Steckdose ist an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("mama", "ма́ма", "die Mama", "f", "Ма́ма лю́бит рисова́ть.", "Mama malt gern.", "люби́ть + Verb im Infinitiv: etwas gern tun."),
    ("babushka", "ба́бушка", "die Oma", "f", "Ве́ра пи́шет портре́т ба́бушки.", "Wera malt ein Porträt der Oma.", "ба́бушки – Genitiv, denn wessen Porträt? Endung -а → -и (nach к)."),
]

VERA = dict(name="Ве́ра", stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66")
RAUM = dict(
    start=dict(x=3.1, z=-0.55, dreh=0.42, neig=-0.17),
    orte=[dict(ru="Вся мастерска́я", de="ganzes Atelier"), dict(ru="Мольбе́рт", de="Staffelei", x=2.45, z=-1.3, dreh=0.55, neig=-0.15),
          dict(ru="Окно́ и натюрмо́рт", de="Fenster und Stillleben", x=2.9, z=-2.0, dreh=-0.35, neig=-0.22),
          dict(ru="Кре́сло", de="Sessel", x=2.4, z=-1.25, dreh=-1.15, neig=-0.18),
          dict(ru="Ра́ковина и ки́сти", de="Becken und Pinsel", x=2.0, z=-1.2, dreh=1.5, neig=-0.3),
          dict(ru="Стелла́ж", de="Regal", x=3.2, z=-1.3, dreh=-1.9, neig=-0.22)],
    spiegel=[2.5, 1.5, -2.3],
    figuren=dict(
        mama=dict(VERA, x=0.72, z=-2.62, ry=0.7, schuerze="#4f7196"),
        babushka=dict(name="Ни́на Петро́вна", stimme="weiblich", frau=True, haar="#c9c4bc", oben="#8a6f9a", hose="#5a4a58", x=4.15, z=-2.15, ry=-pi / 2, sitzt=True, beine=True),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", x=2.9, z=-1.2, ry=-2.3, weg=True),
        kolya=dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, x=1.3, z=-1.35, ry=-2.6, weg=True)),
)

GESCHICHTEN = [
    dict(id="portret", ru="Портре́т ба́бушки", de="Das Porträt der Oma", zeichen="🖼️", thema="Ein Porträt, das jemand anderem ähnelt",
         szenen=[
             dict(ru="Ве́ра пи́шет портре́т ба́бушки.", de="Wera malt ein Porträt der Oma.", ort=1, licht="morgen"),
             dict(ru="Ба́бушка сиди́т в кре́сле и не дви́гается.", de="Oma sitzt im Sessel und bewegt sich nicht.", blick="babushka"),
             dict(ru="Мо́жно уже́ посмотре́ть?", de="Darf ich schon schauen?", wer="babushka"),
             dict(ru="Ещё нет! Сиди́ ти́хо.", de="Noch nicht! Sitz still.", wer="mama"),
             dict(ru="Ве́ра берёт си́нюю кра́ску для фо́на.", de="Wera nimmt blaue Farbe für den Hintergrund.", blick="tyubik"),
             dict(ru="Пото́м она́ смо́трит на кота́ и берёт ора́нжевую.", de="Dann schaut sie den Kater an und nimmt Orange.", blick="kot"),
             dict(ru="Ба́рсик сиди́т на подоко́ннике и пози́рует то́же.", de="Barsik sitzt auf der Fensterbank und steht auch Modell.", blick="kot"),
             dict(ru="Гото́во! Посмотри́!", de="Fertig! Schau!", wer="mama"),
             dict(ru="Ба́бушка встаёт и смо́трит на холст.", de="Oma steht auf und schaut auf die Leinwand.", ort=1, figuren=dict(babushka=dict(x=2.9, z=-1.8, ry=-2.2, sitzt=False, beine=False))),
             dict(ru="У меня́ усы́? И у́ши?", de="Ich habe einen Schnurrbart? Und Ohren?", wer="babushka"),
             dict(ru="Э́то не я, э́то Ба́рсик в очка́х!", de="Das bin nicht ich, das ist Barsik mit Brille!", wer="babushka"),
             dict(ru="Зна́чит, у нас есть портре́т Ба́рсика!", de="Dann haben wir ein Porträt von Barsik!", wer="mama"),
             dict(ru="Ба́бушка смеётся и ве́шает карти́ну на сте́ну.", de="Oma lacht und hängt das Bild an die Wand.", blick="kartina"),
         ],
         fragen=[
             ("Чей портре́т пи́шет Ве́ра?", "Wessen Porträt malt Wera?", ("Портре́т ба́бушки.", "Das Porträt der Oma."),
              [("Портре́т де́душки.", "Das Porträt des Opas.", "Den Opa gibt es in dieser Geschichte nicht. Wer sitzt im Sessel?"), ("Портре́т Ко́ли.", "Das Porträt von Kolja.", "Kolja ist nicht im Atelier. Wer sitzt im Sessel?")]),
             ("Где сиди́т Ба́рсик?", "Wo sitzt Barsik?", ("Он сиди́т на подоко́ннике.", "Er sitzt auf der Fensterbank."),
              [("Он сиди́т в кре́сле.", "Er sitzt im Sessel.", "Im Sessel sitzt jemand anderes."), ("Он сиди́т на столе́.", "Er sitzt auf dem Tisch.", "Auf dem Tisch stehen Vase und Äpfel. Schau zum Fenster.")]),
             ("Что у ба́бушки на карти́не?", "Was hat die Oma auf dem Bild?", ("Усы́ и у́ши.", "Einen Schnurrbart und Ohren."),
              [("Борода́.", "Einen Vollbart.", "борода́ ist ein Vollbart. Die Oma nennt etwas, das Katzen haben."), ("Шля́па.", "Einen Hut.", "Von einem Hut ist nicht die Rede.")]),
             ("Что де́лает ба́бушка в конце́?", "Was tut die Oma am Ende?", ("Она́ смеётся и ве́шает карти́ну.", "Sie lacht und hängt das Bild auf."),
              [("Она́ пла́чет.", "Sie weint.", "Die Oma nimmt es mit Humor."), ("Она́ сно́ва сади́тся в кре́сло.", "Sie setzt sich wieder in den Sessel.", "Am Ende geht es um das Bild und die Wand.")]),
         ], ordnen=[1, 3, 8, 9, 11]),
    dict(id="nikogda", ru="Карти́на, кото́рая не конча́ется", de="Das Bild, das nie fertig wird", zeichen="⏳", thema="Noch nicht fertig: ещё, уже́, никогда́",
         szenen=[
             dict(ru="Ве́ра пи́шет э́ту карти́ну уже́ три неде́ли.", de="Wera malt schon drei Wochen an diesem Bild.", ort=1, licht="morgen", figuren=dict(babushka=dict(weg=True))),
             dict(ru="Андре́й захо́дит в мастерску́ю с ча́шкой ко́фе.", de="Andrej kommt mit einer Tasse Kaffee ins Atelier.", blick="dver", figuren=dict(papa=dict(x=1.35, z=-0.95, ry=2.5, weg=False))),
             dict(ru="Кака́я краси́вая карти́на! Она́ гото́ва?", de="Was für ein schönes Bild! Ist es fertig?", wer="papa"),
             dict(ru="Почти́. Не хвата́ет одного́ я́блока.", de="Fast. Es fehlt noch ein Apfel.", wer="mama"),
             dict(ru="Ве́ра пи́шет кра́сное я́блоко.", de="Wera malt einen roten Apfel.", blick="yabloko"),
             dict(ru="Тепе́рь гото́во?", de="Ist es jetzt fertig?", wer="papa"),
             dict(ru="Нет. Я́блоку ну́жен листо́к.", de="Nein. Der Apfel braucht ein Blatt.", wer="mama"),
             dict(ru="Пото́м Ве́ра рису́ет на листке́ жука́.", de="Dann zeichnet Wera einen Käfer auf das Blatt.", ort=1),
             dict(ru="Ве́чером Андре́й сно́ва захо́дит.", de="Am Abend kommt Andrej wieder.", licht="abend", blick="dver"),
             dict(ru="Тут уже́ це́лый сад!", de="Da ist ja schon ein ganzer Garten!", wer="papa"),
             dict(ru="Да, но в саду́ нет ба́бочки.", de="Ja, aber im Garten fehlt ein Schmetterling.", wer="mama"),
             dict(ru="Андре́й тихо́нько закрыва́ет за собо́й дверь.", de="Andrej schließt leise die Tür hinter sich.", blick="dver", figuren=dict(papa=dict(weg=True))),
             dict(ru="Наве́рное, э́та карти́на никогда́ не бу́дет гото́ва.", de="Wahrscheinlich wird dieses Bild nie fertig.", ort=1),
         ],
         fragen=[
             ("Ско́лько вре́мени Ве́ра пи́шет карти́ну?", "Wie lange malt Wera an dem Bild?", ("Три неде́ли.", "Drei Wochen."),
              [("Три дня.", "Drei Tage.", "Es ist viel länger her. Denk an den ersten Satz."), ("Три ме́сяца.", "Drei Monate.", "Nicht ganz so lange. Denk an den ersten Satz.")]),
             ("Что прино́сит Андре́й?", "Was bringt Andrej mit?", ("Ча́шку ко́фе.", "Eine Tasse Kaffee."),
              [("Ча́шку ча́я.", "Eine Tasse Tee.", "Die Tasse stimmt, das Getränk nicht."), ("Кра́сное я́блоко.", "Einen roten Apfel.", "Den Apfel malt Wera, Andrej bringt etwas zum Trinken.")]),
             ("Чего́ не хвата́ет снача́ла?", "Was fehlt zuerst?", ("Одного́ я́блока.", "Ein Apfel."),
              [("Ба́бочки.", "Ein Schmetterling.", "Der Schmetterling fehlt erst am Abend."), ("Ва́зы.", "Eine Vase.", "Von einer Vase ist nicht die Rede.")]),
             ("Когда́ Андре́й захо́дит сно́ва?", "Wann kommt Andrej wieder?", ("Ве́чером.", "Am Abend."),
              [("У́тром.", "Am Morgen.", "Am Morgen kommt er das erste Mal."), ("Но́чью.", "In der Nacht.", "So spät ist es nicht.")]),
         ], ordnen=[2, 4, 5, 9, 11]),
    dict(id="kraski", ru="Ора́нжевый и́ли кори́чневый?", de="Orange oder braun?", zeichen="🎨", thema="Farben mischen",
         szenen=[
             dict(ru="Ко́ля хо́чет нарисова́ть большо́е со́лнце.", de="Kolja will eine große Sonne malen.", ort=1, figuren=dict(kolya=dict(x=1.3, z=-1.35, ry=-2.6, weg=False), babushka=dict(weg=True))),
             dict(ru="Ма́ма, где ора́нжевая кра́ска?", de="Mama, wo ist die orange Farbe?", wer="kolya"),
             dict(ru="Её нет. Смеша́й кра́сную и жёлтую.", de="Die gibt es nicht. Misch Rot und Gelb.", wer="mama"),
             dict(ru="Ко́ля берёт кра́сный и жёлтый тю́бик.", de="Kolja nimmt die rote und die gelbe Tube.", blick="tyubik"),
             dict(ru="На пали́тре получа́ется краси́вый ора́нжевый цвет.", de="Auf der Palette entsteht ein schönes Orange.", blick="palitra"),
             dict(ru="А мо́жно чуть-чу́ть си́ней?", de="Und darf ein bisschen Blau dazu?", wer="kolya"),
             dict(ru="Не на́до, Ко́ля!", de="Lieber nicht, Kolja!", wer="mama"),
             dict(ru="Но Ко́ля уже́ доба́вил си́нюю.", de="Aber Kolja hat schon Blau dazugegeben.", blick="tyubik"),
             dict(ru="И зелёную, и чёрную, и фиоле́товую.", de="Und Grün und Schwarz und Lila.", blick="palitra"),
             dict(ru="Тепе́рь на пали́тре то́лько кори́чневый цвет.", de="Jetzt ist auf der Palette nur noch Braun.", blick="palitra"),
             dict(ru="Ой! Где моё со́лнце?", de="Oh! Wo ist meine Sonne?", wer="kolya"),
             dict(ru="Не беда́! Нарису́ем бу́рого медве́дя.", de="Macht nichts! Dann malen wir einen Braunbären.", wer="mama"),
             dict(ru="Ко́ля дово́лен: медве́дь о́чень большо́й.", de="Kolja ist zufrieden: Der Bär ist sehr groß.", ort=1),
         ],
         fragen=[
             ("Что хо́чет нарисова́ть Ко́ля?", "Was will Kolja malen?", ("Он хо́чет нарисова́ть со́лнце.", "Er will eine Sonne malen."),
              [("Он хо́чет нарисова́ть медве́дя.", "Er will einen Bären malen.", "Der Bär kommt erst am Ende, als Ersatz."), ("Он хо́чет нарисова́ть кота́.", "Er will einen Kater malen.", "Vom Kater ist nicht die Rede.")]),
             ("Каки́е кра́ски даю́т ора́нжевый цвет?", "Welche Farben ergeben Orange?", ("Кра́сная и жёлтая.", "Rot und Gelb."),
              [("Кра́сная и си́няя.", "Rot und Blau.", "Rot mit Blau gibt Violett."), ("Жёлтая и си́няя.", "Gelb und Blau.", "Gelb mit Blau gibt Grün.")]),
             ("Како́й цвет получа́ется в конце́?", "Welche Farbe entsteht am Ende?", ("Кори́чневый.", "Braun."),
              [("Чёрный.", "Schwarz.", "Schwarz war nur eine der Farben, die Kolja dazugegeben hat."), ("Зелёный.", "Grün.", "Auch Grün war nur eine Zutat.")]),
             ("Кого́ они́ нарису́ют в конце́?", "Wen wollen sie am Ende malen?", ("Медве́дя.", "Einen Bären."),
              [("Ба́рсика.", "Barsik.", "Ein Kater ist es nicht. Denk an das Tier, das braun ist."), ("Ма́му.", "Die Mama.", "Die Mama malt mit, wird aber nicht gemalt.")]),
         ], ordnen=[1, 2, 4, 5, 10]),
]

AUFTRAG = dict(stufe="Im Atelier helfen", titel="По́мощь в мастерско́й", text="Wera malt und hat die Hände voll Farbe. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Пода́й, пожа́луйста, пали́тру!", de="Reich mir bitte die Palette!", ziel="palitra", hinweis="Ein flaches Holzbrett mit Farbtupfen auf dem Beistelltisch.", danach=("Спаси́бо! Тепе́рь есть кра́ски.", "Danke! Jetzt habe ich Farben."), falsch=dict(kraski="Das sind die кра́ски. Gesucht ist das Brett, auf dem man sie mischt.")),
    dict(ru="Мне нужны́ ки́сти.", de="Ich brauche die Pinsel.", ziel="kisti", hinweis="Sie stehen im Glas auf dem Beistelltisch.", danach=("Тепе́рь мо́жно писа́ть.", "Jetzt kann ich malen."), falsch=dict(banka="ба́нка ist das Glas. Gesucht ist, was darin steht.", karandash="каранда́ш ist der Bleistift. Ки́сти sind Pinsel.")),
    dict(ru="Наде́нь фа́ртук!", de="Zieh die Schürze an!", ziel="fartuk", hinweis="Sie hängt an der Ziegelwand.", danach=("Тепе́рь не страшна́ никака́я кля́кса.", "Jetzt macht kein Klecks etwas aus."), falsch=dict(polotentse="полоте́нце ist das Handtuch. Die Schürze ist blau und voller Flecken.")),
    dict(ru="Откро́й кран!", de="Dreh den Hahn auf!", ziel="kran", hinweis="Er ist über dem Waschbecken.", danach=("Вода́ течёт.", "Das Wasser läuft."), falsch=dict(rakovina="ра́ковина ist das Becken. Gesucht ist der Hahn darüber.")),
    dict(ru="Где мы́ло? Мои́ ру́ки в кра́ске!", de="Wo ist die Seife? Meine Hände sind voll Farbe!", ziel="mylo", hinweis="Sie liegt am Waschbecken.", danach=("Спаси́бо! Ру́ки чи́стые.", "Danke! Die Hände sind sauber."), falsch=dict(tyubik="Das ist eine Tube Farbe, damit werden die Hände noch bunter.")),
    dict(ru="Вы́три кисть тря́пкой.", de="Wisch den Pinsel mit dem Lappen ab.", ziel="tryapka", hinweis="Er hängt an der Staffelei.", danach=("Кисть чи́стая.", "Der Pinsel ist sauber."), falsch=dict(polotentse="Das Handtuch ist für die Hände. Der Lappen ist gelb und hängt an der Staffelei.")),
    dict(ru="Включи́ ра́дио!", de="Mach das Radio an!", ziel="radio", hinweis="Es steht am Fenster.", danach=("Кака́я хоро́шая му́зыка!", "Was für schöne Musik!"), falsch=dict(batareya="батаре́я ist der Heizkörper. Ра́дио macht Musik.")),
    dict(ru="Покажи́ мне си́нюю ва́зу!", de="Zeig mir die blaue Vase!", ziel="vaza", hinweis="Sie steht auf dem Tisch, mit Blumen.", danach=("Да, вот э́та!", "Ja, genau die!"), falsch=dict(kuvshin="кувши́н ist der Krug aus Ton. Die Vase ist blau.", tsvetok="Das sind die Blumen. Gesucht ist, worin sie stehen.")),
    dict(ru="Дай мне я́блоко!", de="Gib mir einen Apfel!", ziel="yabloko", hinweis="Auf dem Tisch liegen rote und grüne.", danach=("Спаси́бо! Я хочу́ есть.", "Danke! Ich habe Hunger."), falsch=dict(vaza="Die Vase kann man nicht essen. Я́блоко ist der Apfel.")),
    dict(ru="А где кувши́н?", de="Und wo ist der Krug?", ziel="kuvshin", hinweis="Er steht auf dem Tisch, neben den Äpfeln.", danach=("Вот он. В нём вода́.", "Da ist er. Darin ist Wasser."), falsch=dict(vaza="ва́за ist die Vase. Der Krug hat einen Henkel.", chaynik="ча́йник ist die Teekanne. Der Krug steht beim Stillleben.")),
    dict(ru="Посмотри́ на эски́зы!", de="Schau dir die Skizzen an!", ziel="eskiz", hinweis="Sie hängen an der Ziegelwand.", danach=("Нра́вится?", "Gefallen sie dir?"), falsch=dict(kartina="карти́на ist das fertige Bild mit Rahmen. Die Skizzen sind mit Bleistift auf Papier.")),
    dict(ru="Принеси́ ведро́!", de="Bring den Eimer!", ziel="vedro", hinweis="Er steht am Boden, mit hellblauer Farbe.", danach=("Спаси́бо. Он тяжёлый.", "Danke. Er ist schwer."), falsch=dict(banka="ба́нка ist das kleine Glas. Der Eimer steht am Boden.")),
    dict(ru="Откро́й альбо́м.", de="Schlag den Zeichenblock auf.", ziel="albom", hinweis="Er liegt auf dem Hocker.", danach=("Тут чи́стый лист.", "Hier ist ein leeres Blatt."), falsch=dict(knigi="кни́ги sind die Bücher. Der Block ist zum Zeichnen.")),
    dict(ru="Не буди́ Ба́рсика! А где он?", de="Weck Barsik nicht! Wo ist er denn?", ziel="kot", hinweis="Er sitzt am Fenster.", danach=("Тсс! Он дре́млет.", "Pst! Er döst."), falsch=dict(podokonnik="Das ist die Fensterbank. Darauf sitzt jemand.", kartina="Das Bild mit Barsik ist nur gemalt. Er selbst sitzt am Fenster.")),
    dict(ru="Посмотри́, что на холсте́!", de="Schau, was auf der Leinwand ist!", ziel="kholst", hinweis="Die Leinwand steht auf der Staffelei.", danach=("Ну как, похо́же?", "Na, ähnlich geworden?"), falsch=dict(molbert="мольбе́рт ist das Gestell. Die Leinwand ist das Bild darauf.")),
], auch_ziele=["rama", "stellazh"])

REGEL_FARBE = ("<p><b>Farben richten sich nach dem Wort</b> (Genus und Zahl). So heißt „rot“, „blau“, „hellblau“:</p>"
               "<table><tr><th></th><th>rot</th><th>blau</th><th>hellblau</th></tr><tr><td>der (m)</td><td><b>кра́сный</b></td><td><b>си́ний</b></td><td><b>голубо́й</b></td></tr>"
               "<tr><td>die (f)</td><td><b>кра́сная</b></td><td><b>си́няя</b></td><td><b>голуба́я</b></td></tr><tr><td>das (n)</td><td><b>кра́сное</b></td><td><b>си́нее</b></td><td><b>голубо́е</b></td></tr>"
               "<tr><td>Mehrzahl</td><td><b>кра́сные</b></td><td><b>си́ние</b></td><td><b>голубы́е</b></td></tr></table>"
               "<p><b>си́ний</b> ist ein „weiches“ Adjektiv: си́ний, си́няя, си́нее. Im Akkusativ (denn: was?) wird die weibliche Form zu <b>-ую/-юю</b>: кра́сную, си́нюю.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="farben", titel="Welche Form der Farbe?", zeichen="🎨", art="luecke", regel=REGEL_FARBE, runde=8, aufgaben=[
        _l("Э́то … я́блоко.", "Das ist ein roter Apfel.", "кра́сное", "я́блоко ist sächlich: Endung -ое.", ("кра́сный", "rot (männlich)", "Das ist die männliche Form. я́блоко endet auf -о, es ist sächlich."), ("кра́сная", "rot (weiblich)", "Das ist die weibliche Form. я́блоко ist sächlich."), blick="yabloko"),
        _l("Вот … ва́за.", "Da ist eine blaue Vase.", "си́няя", "ва́за ist weiblich. си́ний ist weich: weiblich -яя.", ("си́ний", "blau (männlich)", "Das ist männlich. ва́за endet auf -а, sie ist weiblich."), ("си́нее", "blau (sächlich)", "Das ist sächlich. ва́за ist weiblich."), blick="vaza"),
        _l("Где мой … фа́ртук?", "Wo ist meine blaue Schürze?", "си́ний", "фа́ртук ist männlich: си́ний.", ("си́няя", "blau (weiblich)", "фа́ртук endet auf einen Konsonanten, er ist männlich."), ("си́нее", "blau (sächlich)", "фа́ртук ist männlich."), blick="fartuk"),
        _l("Где … тю́бик?", "Wo ist die gelbe Tube?", "жёлтый", "тю́бик ist männlich: жёлтый.", ("жёлтая", "gelb (weiblich)", "Im Russischen ist тю́бик männlich, auch wenn „die Tube“ weiblich ist."), ("жёлтое", "gelb (sächlich)", "тю́бик ist männlich."), blick="tyubik"),
        _l("На пали́тре … кра́ска.", "Auf der Palette ist grüne Farbe.", "зелёная", "кра́ска ist weiblich: Endung -ая.", ("зелёный", "grün (männlich)", "кра́ска ist weiblich: -а am Ende."), ("зелёные", "grün (Mehrzahl)", "кра́ска steht hier in der Einzahl."), blick="palitra"),
        _l("Ве́ра берёт … кра́ску.", "Wera nimmt die rote Farbe.", "кра́сную", "Akkusativ, denn was nimmt sie? Weiblich: -ая → -ую.", ("кра́сная", "rot (weiblich, Nominativ)", "Nach „nimmt was?“ steht der Akkusativ: кра́сную кра́ску."), ("кра́сный", "rot (männlich)", "кра́ска ist weiblich."), blick="kraski"),
        _l("На столе́ стоя́т … цветы́.", "Auf dem Tisch stehen gelbe Blumen.", "жёлтые", "цветы́ ist Mehrzahl: Endung -ые.", ("жёлтый", "gelb (männlich)", "цветы́ sind mehrere Blumen."), ("жёлтое", "gelb (sächlich)", "цветы́ sind Mehrzahl."), blick="tsvetok"),
        _l("За окно́м … не́бо.", "Hinter dem Fenster ist ein hellblauer Himmel.", "голубо́е", "не́бо ist sächlich: голубо́е.", ("голубо́й", "hellblau (männlich)", "не́бо endet auf -о, es ist sächlich."), ("голуба́я", "hellblau (weiblich)", "не́бо ist sächlich."), blick="okno"),
        _l("Э́то … кре́сло.", "Das ist ein oranger Sessel.", "ора́нжевое", "кре́сло ist sächlich: ора́нжевое.", ("ора́нжевый", "orange (männlich)", "кре́сло endet auf -о, es ist sächlich."), ("ора́нжевая", "orange (weiblich)", "кре́сло ist sächlich."), blick="kreslo"),
        _l("Кра́сный и жёлтый – э́то … цвет.", "Rot und Gelb, das ist die Farbe Orange.", "ора́нжевый", "Rot mit Gelb gemischt gibt Orange. цвет ist männlich.", ("зелёный", "grün", "Grün mischt man aus Gelb und Blau."), ("фиоле́товый", "violett", "Violett mischt man aus Rot und Blau."), blick="palitra"),
    ]),
    dict(id="risuem", titel="Malen in Sätzen", zeichen="🧩", art="bauen", runde=7,
         regel="<p><b>рисова́ть</b> heißt zeichnen oder malen (auch mit Stift): я <b>рису́ю</b>, ты рису́ешь, она́ рису́ет.</p><p><b>писа́ть карти́ну</b> – ein Gemälde malen: я <b>пишу́</b>, она́ пи́шет. Womit? Instrumental: <b>кра́сками</b> (mit Farben), <b>карандашо́м</b> (mit dem Bleistift).</p>", aufgaben=[
        dict(ru="Ве́ра пи́шет портре́т кра́сками.", de="Wera malt ein Porträt mit Farben.", dazu=["пишу́"], namen=["Ве́ра"], auch=["Ве́ра кра́сками пи́шет портре́т.", "Ве́ра пи́шет кра́сками портре́т."], erkl="кра́сками – Instrumental Mehrzahl, denn womit? Endung -ами."),
        dict(ru="Ко́ля рису́ет со́лнце жёлтой кра́ской.", de="Kolja malt die Sonne mit gelber Farbe.", dazu=["жёлтый"], namen=["Ко́ля"], auch=["Ко́ля жёлтой кра́ской рису́ет со́лнце.", "Ко́ля рису́ет жёлтой кра́ской со́лнце."], erkl="жёлтой кра́ской – Instrumental, denn womit? Weiblich: -ой."),
        dict(ru="Я рису́ю ва́зу и я́блоко.", de="Ich male eine Vase und einen Apfel.", dazu=["рису́ет"], auch=["Я рису́ю я́блоко и ва́зу."], erkl="ва́зу – Akkusativ, denn was male ich? Weiblich: -а → -у. я́блоко: sächlich, unverändert."),
        dict(ru="Ве́ра пи́шет карти́ну ма́слом.", de="Wera malt ein Bild in Öl.", dazu=["ма́сло"], namen=["Ве́ра"], auch=["Ве́ра ма́слом пи́шет карти́ну.", "Ве́ра пи́шет ма́слом карти́ну."], erkl="ма́слом – Instrumental, denn womit? Wörtlich „mit Öl“."),
        dict(ru="Кра́сный и жёлтый даю́т ора́нжевый.", de="Rot und Gelb ergeben Orange.", dazu=["даёт"], auch=["Жёлтый и кра́сный даю́т ора́нжевый."], erkl="даю́т – Mehrzahl, denn zwei Farben ergeben zusammen eine."),
        dict(ru="Жёлтый и си́ний даю́т зелёный.", de="Gelb und Blau ergeben Grün.", dazu=["си́няя"], auch=["Си́ний и жёлтый даю́т зелёный."], erkl="Die Farbnamen stehen männlich, denn gemeint ist цвет (die Farbe)."),
        dict(ru="Сего́дня мы бу́дем рисова́ть кота́.", de="Heute werden wir den Kater zeichnen.", dazu=["рису́ем"], auch=["Мы сего́дня бу́дем рисова́ть кота́.", "Мы бу́дем сего́дня рисова́ть кота́.", "Мы бу́дем рисова́ть кота́ сего́дня."], erkl="бу́дем рисова́ть – Zukunft. кота́ – Akkusativ, denn wen? Lebewesen: wie im Genitiv."),
        dict(ru="Э́та си́няя ва́за о́чень краси́вая.", de="Diese blaue Vase ist sehr schön.", dazu=["си́ний"], auch=["О́чень краси́вая э́та си́няя ва́за."], erkl="си́няя, краси́вая – weiblich, denn ва́за."),
    ]),
    dict(id="paare", titel="Farben und Sachen", zeichen="🌈", art="paare", runde=3,
         regel="<p>Farben mischen: <b>кра́сный и жёлтый</b> – ора́нжевый, <b>жёлтый и си́ний</b> – зелёный. Im Russischen gibt es zwei Blau: <b>си́ний</b> (dunkel) und <b>голубо́й</b> (hell).</p><p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Was kommt beim Mischen heraus?", paare=[["кра́сный и жёлтый", "orange"], ["жёлтый и си́ний", "grün"], ["кра́сный и си́ний", "violett"], ["кра́сный и бе́лый", "rosa"], ["чёрный и бе́лый", "grau"]]),
        dict(titel="Farben", paare=[["си́ний", "dunkelblau"], ["голубо́й", "hellblau"], ["кра́сный", "rot"], ["жёлтый", "gelb"], ["кори́чневый", "braun"], ["фиоле́товый", "lila"]]),
        dict(titel="Im Atelier", paare=[["холст", "Leinwand"], ["ки́сти", "Pinsel"], ["пали́тра", "Palette"], ["мольбе́рт", "Staffelei"], ["фа́ртук", "Schürze"]]),
        dict(titel="Was tut man?", paare=[["рисова́ть", "zeichnen"], ["писа́ть карти́ну", "ein Gemälde malen"], ["сме́шивать", "mischen"], ["мыть ки́сти", "Pinsel waschen"], ["пози́ровать", "Modell sitzen"]]),
    ]),
]
