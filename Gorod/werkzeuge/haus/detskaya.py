"""Kinderzimmer (де́тская) von Ма́ша (8) und Ко́ля (5): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen.
Grammatik: игра́ть в + Akkusativ, игра́ть с + Instrumental, belebter Akkusativ (ви́жу ми́шку, слона́).
Raum: werkzeuge/haus_blender/detskaya.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py detskaya"""
from math import pi

ZIMMER = dict(titel=("Де́тская", "Kinderzimmer"), praep="в", hin=("Я иду́ в де́тскую.", "Ich gehe ins Kinderzimmer."),
              laden="Die Spielsachen werden ausgekippt …", farbe="#5f8fc0", nebenan=["spalnya", "vannaya", "kabinet"],
              hinweis="Schau dich bei Mascha und Kolja um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("myach", "мяч", "der Ball", "m", "Де́ти игра́ют в мяч.", "Die Kinder spielen Ball.", "в мяч – Akkusativ, denn игра́ть в nennt das Spiel. Männlich und unbelebt: wie im Nominativ."),
    ("kukla", "ку́кла", "die Puppe", "f", "Ма́ша игра́ет с ку́клой.", "Mascha spielt mit der Puppe.", "с ку́клой – Instrumental, denn игра́ть с: womit spielt sie? Endung -а → -ой."),
    ("mishka", "ми́шка", "der Teddybär", "m", "Ко́ля обнима́ет ми́шку.", "Kolja umarmt den Teddy.", "ми́шку – Akkusativ, denn wen? ми́шка ist männlich, endet aber auf -а und beugt sich wie ein weibliches Wort: -а → -у."),
    ("knigi", "кни́ги", "die Bücher", "pl", "Кни́ги стоя́т на по́лке.", "Die Bücher stehen im Regal.", "кни́ги – Mehrzahl von кни́га. на по́лке – Präpositiv, denn wo? Endung -а → -е."),
    ("kubiki", "ку́бики", "die Bauklötze", "pl", "Ма́ша стро́ит ба́шню из ку́биков.", "Mascha baut einen Turm aus Bauklötzen.", "из ку́биков – Genitiv Mehrzahl, denn из (aus) verlangt ihn. Endung -ов. ба́шню – Akkusativ, denn was baut sie?"),
    ("poezd", "по́езд", "der (Spielzeug-)Zug", "m", "Ко́ля игра́ет с по́ездом.", "Kolja spielt mit dem Zug.", "с по́ездом – Instrumental, denn игра́ть с: womit? Endung -ом."),
    ("domik", "ку́кольный до́мик", "das Puppenhaus", "m", "Ку́кла живёт в ку́кольном до́мике.", "Die Puppe wohnt im Puppenhaus.", "в ку́кольном до́мике – Präpositiv, denn wo? Adjektiv -ом, Hauptwort -е."),
    ("krovat", "крова́ть", "das Bett", "f", "Ко́ля спит на ни́жней крова́ти.", "Kolja schläft im unteren Bett.", "на крова́ти – Präpositiv, denn wo? Weiblich auf -ь: Endung -и. Hier ein Etagenbett: ни́жняя (untere) und ве́рхняя (obere) крова́ть."),
    ("stol", "стол", "der Tisch", "m", "На столе́ лежа́т карандаши́.", "Auf dem Tisch liegen Buntstifte.", "на столе́ – Präpositiv, denn wo? Endung -е́ mit Betonung am Ende."),
    ("karandashi", "карандаши́", "die Buntstifte", "pl", "Ма́ша рису́ет карандаша́ми.", "Mascha zeichnet mit Buntstiften.", "карандаша́ми – Instrumental Mehrzahl, denn womit? Endung -ами. Einzahl: каранда́ш."),
    ("risunok", "рису́нок", "die Zeichnung", "m", "Ма́ша пока́зывает ма́ме рису́нок.", "Mascha zeigt Mama die Zeichnung.", "ма́ме – Dativ, denn wem? рису́нок – Akkusativ, denn was? Unbelebt: wie im Nominativ. Beim Beugen fällt das о weg: рису́нка."),
    ("loshadka", "лоша́дка", "das Schaukelpferd", "f", "Ко́ля кача́ется на лоша́дке.", "Kolja schaukelt auf dem Pferdchen.", "на лоша́дке – Präpositiv, denn wo? Endung -а → -е. лоша́дка ist die Verkleinerung von ло́шадь (Pferd)."),
    ("slon", "слон", "der Elefant", "m", "Ма́ша лю́бит своего́ слона́.", "Mascha liebt ihren Elefanten.", "слона́ – Akkusativ, denn wen? Belebt und männlich: wie im Genitiv, Endung -а́. Auch ein Stofftier zählt hier als belebt."),
    ("mashinka", "маши́нка", "das Spielzeugauto", "f", "Ко́ля игра́ет в маши́нки.", "Kolja spielt mit Autos.", "игра́ть в маши́нки – Akkusativ Mehrzahl: so heißt das Spiel „Autos spielen“. Ein bestimmtes Auto in der Hand: игра́ть с маши́нкой."),
    ("zmey", "возду́шный змей", "der Drachen (zum Fliegenlassen)", "m", "Ле́том мы запуска́ем возду́шного зме́я.", "Im Sommer lassen wir den Drachen steigen.", "зме́я – Akkusativ, denn was? змей (eigentlich „Schlange, Drache“) gilt als belebt: wie im Genitiv, Endung -я. ле́том – im Sommer: Instrumental der Zeit."),
    ("baraban", "бараба́н", "die Trommel", "m", "Ко́ля гро́мко игра́ет на бараба́не.", "Kolja trommelt laut.", "игра́ть на + Präpositiv: ein Instrument spielen. на бараба́не – Endung -е. (Spiele dagegen: игра́ть в + Akkusativ.)"),
    ("globus", "гло́бус", "der Globus", "m", "Ма́ша и́щет на гло́бусе Москву́.", "Mascha sucht auf dem Globus Moskau.", "на гло́бусе – Präpositiv, denn wo? Endung -е. Москву́ – Akkusativ, denn was sucht sie?"),
]

U = [
    ("odeyalo", "одея́ло", "die Bettdecke", "n", "Ко́ля пря́чется под одея́лом.", "Kolja versteckt sich unter der Decke.", "под одея́лом – Instrumental, denn под (unter) bei „wo?“ verlangt ihn. Endung -о → -ом."),
    ("podushka", "поду́шка", "das Kissen", "f", "Поду́шка бе́лая и мя́гкая.", "Das Kissen ist weiß und weich.", "бе́лая, мя́гкая – weibliche Adjektive auf -ая, denn поду́шка ist weiblich."),
    ("lesenka", "ле́сенка", "die kleine Leiter", "f", "Ма́ша ле́зет наве́рх по ле́сенке.", "Mascha klettert die Leiter hinauf.", "по ле́сенке – по + Dativ: die Leiter entlang. Endung -а → -е. Verkleinerung von ле́стница."),
    ("stulchik", "сту́льчик", "das Stühlchen", "m", "Ко́ля сиди́т на сту́льчике.", "Kolja sitzt auf dem Stühlchen.", "на сту́льчике – Präpositiv, denn wo? Endung -е. -чик macht klein: стул → сту́льчик."),
    ("bumaga", "бума́га", "das Papier", "f", "Ма́ша рису́ет на бума́ге.", "Mascha zeichnet auf Papier.", "на бума́ге – Präpositiv, denn wo? Endung -а → -е."),
    ("kraski", "кра́ски", "die Farben (der Malkasten)", "pl", "Ко́ля рису́ет кра́сками.", "Kolja malt mit Wasserfarben.", "кра́сками – Instrumental Mehrzahl, denn womit? Endung -ами. Einzahl: кра́ска."),
    ("polka", "по́лка", "das Regalbrett, das Regal", "f", "Игру́шки лежа́т на по́лке.", "Die Spielsachen liegen im Regal.", "на по́лке – Präpositiv, denn wo? Endung -а → -е."),
    ("samolyot", "самолёт", "das (Spielzeug-)Flugzeug", "m", "Ко́ля игра́ет с самолётом.", "Kolja spielt mit dem Flugzeug.", "с самолётом – Instrumental, denn игра́ть с: womit? Endung -ом."),
    ("robot", "ро́бот", "der Roboter", "m", "У Ко́ли есть ро́бот.", "Kolja hat einen Roboter.", "у Ко́ли – Genitiv, denn „haben“ heißt у + Genitiv. ро́бот есть – Nominativ."),
    ("puf", "пуф", "der Sitzsack, das Sitzkissen", "m", "Ма́ша чита́ет, сидя́ на пу́фе.", "Mascha liest auf dem Sitzkissen.", "на пу́фе – Präpositiv, denn wo? Endung -е. сидя́ – „im Sitzen“."),
    ("flazhki", "флажки́", "die Wimpel(kette)", "pl", "На стене́ вися́т флажки́.", "An der Wand hängen Wimpel.", "на стене́ – Präpositiv, denn wo? флажки́ ist die Mehrzahl von флажо́к (Fähnchen)."),
    ("kartina", "карти́на", "das Bild", "f", "На карти́не вся семья́.", "Auf dem Bild ist die ganze Familie.", "на карти́не – Präpositiv, denn wo? Endung -а → -е."),
    ("azbuka", "а́збука", "die ABC-Tafel", "f", "Ко́ля у́чит бу́квы по а́збуке.", "Kolja lernt die Buchstaben mit der ABC-Tafel.", "по а́збуке – по + Dativ: anhand der Tafel. Endung -а → -е. бу́квы – Akkusativ Mehrzahl, denn was?"),
    ("rostomer", "ростоме́р", "die Messlatte (für die Körpergröße)", "m", "Ма́ма измеря́ет Ко́лю ростоме́ром.", "Mama misst Kolja mit der Messlatte.", "Ко́лю – Akkusativ, denn wen? ростоме́ром – Instrumental, denn womit? Endung -ом."),
    ("sunduk", "сунду́к", "die Spielzeugtruhe", "m", "Убери́ игру́шки в сунду́к!", "Räum die Spielsachen in die Truhe!", "в сунду́к – Akkusativ, denn wohin? Männlich und unbelebt: wie im Nominativ."),
    ("nochnik", "ночни́к", "das Nachtlicht", "m", "Ночни́к гори́т всю ночь.", "Das Nachtlicht brennt die ganze Nacht.", "всю ночь – Akkusativ, denn wie lange? Von ночь – Nacht: ночни́к."),
    ("noski", "носки́", "die Socken", "pl", "Носки́ опя́ть лежа́т на полу́.", "Die Socken liegen schon wieder auf dem Boden.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́. Einzahl: носо́к."),
    ("tapochki", "та́почки", "die Hausschuhe", "pl", "Ма́ша и́щет свои́ та́почки.", "Mascha sucht ihre Hausschuhe.", "свои́ та́почки – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ."),
    ("kovyor", "ковёр", "der Spielteppich", "m", "Де́ти игра́ют на ковре́.", "Die Kinder spielen auf dem Teppich.", "на ковре́ – Präpositiv, denn wo? Beim Beugen wird aus ковёр ковр-: ковре́."),
    ("lyustra", "лю́стра", "die Deckenlampe", "f", "Лю́стра виси́т над ковро́м.", "Die Lampe hängt über dem Teppich.", "над ковро́м – Instrumental, denn над (über) verlangt ihn. Endung -о́м."),
    ("oboi", "обо́и", "die Tapete", "pl", "На обо́ях ма́ленькие звёзды.", "Auf der Tapete sind kleine Sterne.", "на обо́ях – Präpositiv Mehrzahl, denn wo? обо́и gibt es nur in der Mehrzahl."),
    ("pol", "пол", "der Fußboden", "m", "Ку́бики лежа́т на полу́.", "Die Bauklötze liegen auf dem Boden.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Ла́мпа виси́т под потолко́м.", "Die Lampe hängt unter der Decke.", "под потолко́м – Instrumental, denn под bei „wo?“. Das о fällt aus: потоло́к → потолко́м."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "männlich: бе́лый пли́нтус."),
    ("okno", "окно́", "das Fenster", "n", "Ко́ля смо́трит в окно́.", "Kolja schaut aus dem Fenster.", "смотре́ть в окно́ – wörtlich „ins Fenster schauen“: Akkusativ, denn wohin?"),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Ко́шка лю́бит сиде́ть на подоко́ннике.", "Die Katze sitzt gern auf der Fensterbank.", "на подоко́ннике – Präpositiv, denn wo? Endung -е."),
    ("dver", "дверь", "die Tür", "f", "Закро́й, пожа́луйста, дверь.", "Mach bitte die Tür zu.", "дверь – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Носки́ со́хнут на батаре́е.", "Die Socken trocknen auf der Heizung.", "на батаре́е – Präpositiv, denn wo? Endung -я → -е."),
    ("karniz", "карни́з", "die Gardinenstange", "m", "Што́ры вися́т на карни́зе.", "Die Vorhänge hängen an der Stange.", "на карни́зе – Präpositiv, denn wo? Endung -е."),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Ма́ма задёргивает што́ры.", "Mama zieht die Vorhänge zu.", "што́ры – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у (bei, an) verlangt ihn: дверь → две́ри."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Не тро́гай розе́тку!", "Fass die Steckdose nicht an!", "розе́тку – Akkusativ, denn was? Endung -а → -у."),
    ("devochka", "де́вочка", "das Mädchen", "f", "Де́вочку зову́т Ма́ша.", "Das Mädchen heißt Mascha.", "де́вочку – Akkusativ, denn wen (nennt man so)? Endung -а → -у."),
    ("malchik", "ма́льчик", "der Junge", "m", "Ма́льчика зову́т Ко́ля.", "Der Junge heißt Kolja.", "ма́льчика – Akkusativ, denn wen (nennt man so)? Lebewesen und männlich: wie im Genitiv, Endung -а."),
]

MASHA = dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78)
KOLYA = dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68)
RAUM = dict(
    helligkeit=1.25, start=dict(x=1.0, z=-0.55, dreh=-0.55, neig=-0.28),
    orte=[dict(ru="Вся де́тская", de="ganzes Zimmer"),
          dict(ru="Крова́ти", de="Etagenbett", x=2.3, z=-2.3, dreh=1.1, neig=-0.1),
          dict(ru="Стол у окна́", de="Maltisch", x=2.6, z=-2.3, dreh=0, neig=-0.35),
          dict(ru="Ку́кольный до́мик", de="Puppenhaus", x=2.8, z=-2.3, dreh=-0.62, neig=-0.22),
          dict(ru="Игру́шки", de="Regal und Schaukelpferd", x=2.3, z=-1.8, dreh=-pi / 2 - 0.1, neig=-0.2),
          dict(ru="Желе́зная доро́га", de="Eisenbahn", x=2.3, z=-0.55, dreh=0, neig=-0.55),
          dict(ru="Сунду́к и карти́нки", de="Truhe und Bilder", x=2.7, z=-2.3, dreh=pi, neig=-0.15)],
    spiegel=[2.4, 1.4, -1.8],
    figuren=dict(
        masha=dict(MASHA, wort="devochka", x=2.28, z=-3.43, ry=pi, sitzt=True, beine=True, podest=-0.04),
        kolya=dict(KOLYA, wort="malchik", x=0.55, z=-2.05, ry=pi / 2, sitzt=True, beine=True, podest=0.05),
        mama=dict(name="Ве́ра", stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66", x=1.3, z=-1.1, ry=pi * 0.8, weg=True),
        babushka=dict(name="Ни́на Петро́вна", stimme="weiblich", frau=True, haar="#c9c4bc", oben="#8a6f9a", hose="#5a4a58", x=1.02, z=-3.4, ry=pi / 2, sitzt=True, beine=True, weg=True)),
)

_OMA_BLICK = [2.75, -2.0, 1.1, 0.85, -3.25]      # fester Blick auf Oma am unteren Bett (module/detskaya/raum3d.js)

GESCHICHTEN = [
    dict(id="pryatki", ru="Пря́тки", de="Verstecken", zeichen="🙈", thema="Suchen: под, за, на + Fall",
         szenen=[
             dict(ru="Ма́ша и Ко́ля игра́ют в пря́тки.", de="Mascha und Kolja spielen Verstecken.", blick="devochka", figuren=dict(masha=dict(sitzt=False, podest=0, x=1.7, z=-2.9, ry=0.7), kolya=dict(sitzt=False, podest=0, x=2.5, z=-2.0, ry=-2.4))),
             dict(ru="Ма́ша стои́т у окна́ и счита́ет.", de="Mascha steht am Fenster und zählt.", blick="okno", figuren=dict(masha=dict(sitzt=False, podest=0, x=2.55, z=-3.3, ry=pi), kolya=dict(weg=True))),
             dict(ru="Раз, два, три… Я иду́ иска́ть!", de="Eins, zwei, drei … Ich komme!", wer="masha", figuren=dict(masha=dict(sitzt=False, podest=0, x=2.55, z=-3.25, ry=0))),
             dict(ru="Где Ко́ля? Под крова́тью?", de="Wo ist Kolja? Unter dem Bett?", wer="masha", figuren=dict(masha=dict(sitzt=False, podest=0, x=1.75, z=-2.8, ry=0.35))),
             dict(ru="Нет, под крова́тью то́лько носки́.", de="Nein, unter dem Bett sind nur Socken.", blick="noski"),
             dict(ru="Мо́жет быть, он за ку́кольным до́миком?", de="Vielleicht ist er hinter dem Puppenhaus?", wer="masha", figuren=dict(masha=dict(sitzt=False, podest=0, x=3.2, z=-2.9, ry=0.15))),
             dict(ru="Нет, там сиди́т то́лько ку́кла.", de="Nein, dort sitzt nur die Puppe.", blick="kukla"),
             dict(ru="Вдруг Ма́ша слы́шит: кто́-то храпи́т.", de="Plötzlich hört Mascha: Jemand schnarcht.", blick="devochka", figuren=dict(masha=dict(sitzt=False, podest=0, x=2.4, z=-2.5, ry=-1.9))),
             dict(ru="Э́то Ко́ля. Он спит с ми́шкой!", de="Es ist Kolja. Er schläft mit dem Teddy!", blick="mishka", figuren=dict(kolya=dict(weg=False, x=0.62, z=-3.2, ry=pi / 2, sitzt=True, beine=True, podest=1.12), masha=dict(sitzt=False, podest=0, x=1.6, z=-2.6, ry=-pi / 2 - 0.3))),
             dict(ru="Ко́ля, просыпа́йся! Ты проигра́л!", de="Kolja, wach auf! Du hast verloren!", wer="masha", figuren=dict(kolya=dict(sitzt=False, podest=0, x=1.4, z=-3.2, ry=pi / 2 - 0.2, weg=False))),
             dict(ru="Нет, я вы́играл! Ты до́лго меня́ иска́ла.", de="Nein, ich habe gewonnen! Du hast mich lange gesucht.", wer="kolya", figuren=dict(masha=dict(sitzt=False, podest=0, x=2.0, z=-2.55, ry=-pi / 2 - 0.3))),
         ],
         fragen=[
             ("Во что игра́ют де́ти?", "Was spielen die Kinder?", ("Они́ игра́ют в пря́тки.", "Sie spielen Verstecken."),
              [("Они́ игра́ют в мяч.", "Sie spielen Ball.", "Ein Ball liegt im Zimmer, aber am Anfang zählt jemand und sucht danach."), ("Они́ игра́ют в ша́хматы.", "Sie spielen Schach.", "Beim Schach muss niemand zählen und niemanden suchen.")]),
             ("Что лежи́т под крова́тью?", "Was liegt unter dem Bett?", ("Там носки́.", "Dort sind Socken."),
              [("Там Ко́ля.", "Dort ist Kolja.", "Mascha vermutet ihn dort, findet aber etwas anderes."), ("Там ку́кла.", "Dort ist die Puppe.", "Die Puppe sitzt an einem anderen Ort.")]),
             ("С кем спит Ко́ля?", "Mit wem schläft Kolja?", ("Он спит с ми́шкой.", "Er schläft mit dem Teddy."),
              [("Он спит с ку́клой.", "Er schläft mit der Puppe.", "Die Puppe sitzt beim Puppenhaus."), ("Он спит с кото́м.", "Er schläft mit dem Kater.", "Vom Kater ist hier nicht die Rede. Denk an Koljas Stofftier.")]),
             ("Кто, по слова́м Ко́ли, вы́играл?", "Wer hat laut Kolja gewonnen?", ("Вы́играл Ко́ля.", "Kolja hat gewonnen."),
              [("Вы́играла Ма́ша.", "Mascha hat gewonnen.", "Das glaubt Mascha. Gefragt ist, was Kolja sagt."), ("Никто́ не вы́играл.", "Niemand hat gewonnen.", "Kolja widerspricht Mascha sehr deutlich und nennt einen Sieger.")]),
         ], ordnen=[2, 4, 6, 9, 11]),
    dict(id="bashnya", ru="Ба́шня и по́езд", de="Der Turm und der Zug", zeichen="🚂", thema="Streiten und sich versöhnen",
         szenen=[
             dict(ru="Ма́ша стро́ит из ку́биков высо́кую ба́шню.", de="Mascha baut aus Bauklötzen einen hohen Turm.", blick="kubiki", figuren=dict(masha=dict(sitzt=False, podest=0, x=3.6, z=-2.0, ry=0), kolya=dict(sitzt=False, podest=0, x=1.6, z=-2.6, ry=0.8))),
             dict(ru="Ко́ля игра́ет с по́ездом.", de="Kolja spielt mit dem Zug.", figuren=dict(kolya=dict(kamera=[3.3, -0.9, 1.8, 0.7, -2.4], sitzt=False, podest=0, x=1.6, z=-2.4, ry=0.5))),
             dict(ru="Вдруг по́езд въезжа́ет пря́мо в ба́шню.", de="Plötzlich fährt der Zug mitten in den Turm.", blick="kubiki"),
             dict(ru="Все ку́бики лежа́т на полу́!", de="Alle Klötze liegen auf dem Boden!", figuren=dict(kolya=dict(kamera=[3.3, -0.9, 2.0, 0.6, -2.4], sitzt=False, podest=0, x=1.6, z=-2.4, ry=0.5))),
             dict(ru="Ты слома́л мою́ ба́шню!", de="Du hast meinen Turm kaputt gemacht!", wer="masha", figuren=dict(masha=dict(sitzt=False, podest=0, x=3.2, z=-2.3, ry=-1.4), kolya=dict(sitzt=False, podest=0, x=2.0, z=-2.3, ry=1.4))),
             dict(ru="Я не наро́чно!", de="Das war keine Absicht!", wer="kolya"),
             dict(ru="Я с тобо́й бо́льше не игра́ю!", de="Mit dir spiele ich nicht mehr!", wer="masha"),
             dict(ru="Ко́ле о́чень гру́стно.", de="Kolja ist sehr traurig.", blick="malchik", figuren=dict(masha=dict(sitzt=False, podest=0, x=3.0, z=-3.0, ry=0))),
             dict(ru="Пото́м он берёт ку́бики и стро́ит вокза́л.", de="Dann nimmt er die Klötze und baut einen Bahnhof.", blick="kubiki", figuren=dict(kolya=dict(sitzt=False, podest=0, x=2.9, z=-1.9, ry=0.9))),
             dict(ru="Смотри́, Ма́ша! Э́то вокза́л для тебя́.", de="Schau, Mascha! Das ist ein Bahnhof für dich.", wer="kolya", figuren=dict(kolya=dict(sitzt=False, podest=0, x=2.8, z=-2.0, ry=-0.3), masha=dict(sitzt=False, podest=0, x=2.7, z=-2.9, ry=0.1))),
             dict(ru="А кто в нём живёт?", de="Und wer wohnt darin?", wer="masha"),
             dict(ru="Ми́шка. Он тепе́рь нача́льник вокза́ла.", de="Der Teddy. Er ist jetzt der Bahnhofsvorsteher.", wer="kolya", blick="mishka"),
             dict(ru="Ма́ша смеётся, и они́ игра́ют вме́сте.", de="Mascha lacht, und sie spielen zusammen.", figuren=dict(masha=dict(sitzt=False, podest=0, x=1.7, z=-2.6, ry=0.8), kolya=dict(kamera=[1.6, -0.8, 2.35, 0.8, -2.6], sitzt=False, podest=0, x=3.0, z=-2.6, ry=-0.8))),
         ],
         fragen=[
             ("Из чего́ Ма́ша стро́ит ба́шню?", "Woraus baut Mascha den Turm?", ("Из ку́биков.", "Aus Bauklötzen."),
              [("Из книг.", "Aus Büchern.", "Die Bücher stehen im Regal. Der erste Satz nennt das Material."), ("Из поду́шек.", "Aus Kissen.", "Kissen liegen auf den Betten, damit baut hier niemand.")]),
             ("Кто слома́л ба́шню?", "Wer hat den Turm kaputt gemacht?", ("Ко́ля по́ездом.", "Kolja mit dem Zug."),
              [("Ма́ша мячо́м.", "Mascha mit dem Ball.", "Mascha hat den Turm gebaut. Schau, womit ihr Bruder spielt."), ("Кот.", "Der Kater.", "Der Kater kommt in der Geschichte nicht vor.")]),
             ("Что стро́ит Ко́ля пото́м?", "Was baut Kolja danach?", ("Он стро́ит вокза́л.", "Er baut einen Bahnhof."),
              [("Он стро́ит ку́кольный до́мик.", "Er baut ein Puppenhaus.", "Das Puppenhaus steht schon in der Ecke. Kolja denkt an seinen Zug."), ("Он стро́ит мост.", "Er baut eine Brücke.", "Passt zur Eisenbahn, aber im Text steht ein anderes Gebäude.")]),
             ("Кто нача́льник вокза́ла?", "Wer ist der Bahnhofsvorsteher?", ("Нача́льник – ми́шка.", "Der Vorsteher ist der Teddy."),
              [("Нача́льник – Ко́ля.", "Der Vorsteher ist Kolja.", "Kolja hat gebaut, gibt die Stelle aber jemand anderem."), ("Нача́льник – Ма́ша.", "Der Vorsteher ist Mascha.", "Für Mascha ist der Bahnhof, aber die Arbeit macht ein Stofftier.")]),
         ], ordnen=[1, 3, 7, 9, 13]),
    dict(id="skazka", ru="Ска́зка на́ ночь", de="Die Gutenachtgeschichte", zeichen="🌙", thema="Vorlesen und einschlafen",
         szenen=[
             dict(ru="Ве́чер. Ба́бушка чита́ет де́тям ска́зку.", de="Abend. Oma liest den Kindern ein Märchen vor.", licht="abend", figuren=dict(babushka=dict(weg=False, kamera=_OMA_BLICK), masha=dict(sitzt=False, podest=0, x=2.0, z=-3.3, ry=-pi / 2), kolya=dict(sitzt=False, podest=0, x=1.85, z=-2.55, ry=-2.1))),
             dict(ru="«Жил-был ма́ленький медве́дь…»", de="„Es war einmal ein kleiner Bär …“", wer="babushka"),
             dict(ru="А пото́м?", de="Und dann?", wer="kolya"),
             dict(ru="Пото́м он пошёл в лес.", de="Dann ging er in den Wald.", wer="babushka"),
             dict(ru="А пото́м? А пото́м?", de="Und dann? Und dann?", wer="kolya"),
             dict(ru="Пото́м он нашёл… большо́й… горшо́к…", de="Dann fand er … einen großen … Topf …", wer="babushka"),
             dict(ru="Ба́бушка закрыва́ет глаза́ и засыпа́ет.", de="Oma schließt die Augen und schläft ein.", figuren=dict(babushka=dict(weg=False, kamera=_OMA_BLICK))),
             dict(ru="Ба́бушка, а что бы́ло пото́м?", de="Oma, und was war dann?", wer="kolya"),
             dict(ru="Тсс! Ба́бушка уже́ спит.", de="Pst! Oma schläft schon.", wer="masha"),
             dict(ru="Тогда́ я сам расскажу́ ска́зку.", de="Dann erzähle ich das Märchen selbst.", wer="kolya"),
             dict(ru="Медве́дь лёг в крова́ть и усну́л.", de="Der Bär legte sich ins Bett und schlief ein.", wer="kolya", licht="nacht"),
             dict(ru="Ко́ля укрыва́ет ба́бушку свои́м одея́лом.", de="Kolja deckt Oma mit seiner Decke zu.", figuren=dict(babushka=dict(weg=False, kamera=_OMA_BLICK), masha=dict(sitzt=False, podest=0, x=2.2, z=-3.5, ry=-pi / 2), kolya=dict(sitzt=False, podest=0, x=1.45, z=-2.95, ry=-2.3))),
             dict(ru="Споко́йной но́чи, ба́бушка!", de="Gute Nacht, Oma!", wer="kolya"),
         ],
         fragen=[
             ("Кто чита́ет ска́зку?", "Wer liest das Märchen vor?", ("Ска́зку чита́ет ба́бушка.", "Die Oma liest das Märchen vor."),
              [("Ска́зку чита́ет ма́ма.", "Die Mama liest das Märchen vor.", "Die Mama ist heute Abend nicht dabei. Schau in den ersten Satz."), ("Ска́зку чита́ет Ма́ша.", "Mascha liest das Märchen vor.", "Mascha ist eines der Kinder, die zuhören.")]),
             ("О ком э́та ска́зка?", "Von wem handelt das Märchen?", ("О медве́де.", "Von einem Bären."),
              [("О слоне́.", "Von einem Elefanten.", "Der Elefant sitzt im Zimmer, aber das Märchen beginnt mit einem anderen Tier."), ("О коте́.", "Von einem Kater.", "Hör auf den zweiten Satz: Wer ist klein und geht in den Wald?")]),
             ("Кто засыпа́ет пе́рвым?", "Wer schläft als Erster ein?", ("Пе́рвой засыпа́ет ба́бушка.", "Als Erste schläft die Oma ein."),
              [("Пе́рвым засыпа́ет Ко́ля.", "Als Erster schläft Kolja ein.", "Kolja fragt immer weiter. Er ist noch ganz wach."), ("Пе́рвой засыпа́ет Ма́ша.", "Als Erste schläft Mascha ein.", "Mascha sagt später „Pst!“, sie ist also wach.")]),
             ("Что де́лает Ко́ля в конце́?", "Was macht Kolja am Ende?", ("Он укрыва́ет ба́бушку.", "Er deckt die Oma zu."),
              [("Он бу́дит ба́бушку.", "Er weckt die Oma.", "Mascha sagt „Pst!“, und Kolja ist lieb zu Oma."), ("Он ухо́дит на ку́хню.", "Er geht in die Küche.", "Kolja bleibt im Zimmer und nimmt seine Decke.")]),
         ], ordnen=[2, 6, 7, 10, 12]),
]

AUFTRAG = dict(stufe="Mit Mascha und Kolja spielen", titel="Поигра́й с на́ми!", text="Die Kinder wollen spielen. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Брось мне мяч!", de="Wirf mir den Ball zu!", ziel="myach", hinweis="Er ist bunt und liegt auf dem Teppich.", danach=("Ура́! Я пойма́ла!", "Hurra! Ich habe ihn gefangen!"), falsch=dict(globus="Das ist der Globus – den wirft man besser nicht.")),
    dict(ru="Принеси́ мне ми́шку, пожа́луйста.", de="Bring mir bitte den Teddy.", ziel="mishka", hinweis="Er sitzt auf dem oberen Bett.", danach=("Спаси́бо! Мой ми́шка!", "Danke! Mein Teddy!"), falsch=dict(slon="Das ist der слон, der Elefant. Der ми́шка ist braun.")),
    dict(ru="Покажи́, где моя́ ку́кла.", de="Zeig, wo meine Puppe ist.", ziel="kukla", hinweis="Sie sitzt vor dem Puppenhaus.", danach=("Вот она́, моя́ хоро́шая!", "Da ist sie, meine Liebe!"), falsch=dict(domik="Fast: das ist das Puppenhaus. Die Puppe sitzt davor.")),
    dict(ru="Дава́й стро́ить ба́шню из ку́биков!", de="Lass uns einen Turm aus Klötzen bauen!", ziel="kubiki", hinweis="Sie liegen auf dem Teppich.", danach=("Кака́я высо́кая ба́шня!", "Was für ein hoher Turm!"), falsch=dict(domik="Das ist schon fertig gebaut. Gesucht sind die Bauklötze.")),
    dict(ru="Включи́ по́езд!", de="Schalte den Zug ein!", ziel="poezd", hinweis="Die Eisenbahn fährt auf dem Teppich im Kreis.", danach=("Ту-ту́! По́ехали!", "Tut-tut! Los geht's!"), falsch=dict(mashinka="маши́нка ist das Auto. Ein по́езд fährt auf Schienen.")),
    dict(ru="Поста́вь кни́гу на по́лку.", de="Stell das Buch ins Regal.", ziel="polka", hinweis="на по́лку – Akkusativ, denn wohin? Tippe das Regal an.", danach=("Тепе́рь поря́док!", "Jetzt ist Ordnung!"), falsch=dict(stol="на стол hieße: auf den Tisch. Die Bücher gehören ins Regal.")),
    dict(ru="Возьми́ карандаши́ и рису́й.", de="Nimm die Buntstifte und zeichne.", ziel="karandashi", hinweis="Sie stehen im Becher auf dem Tisch.", danach=("Како́й краси́вый дом!", "Was für ein schönes Haus!"), falsch=dict(kraski="кра́ски ist der Malkasten. карандаши́ sind die Stifte.")),
    dict(ru="Убери́ игру́шки в сунду́к!", de="Räum die Spielsachen in die Truhe!", ziel="sunduk", hinweis="в сунду́к – Akkusativ, denn wohin? Die blaue Truhe an der Wand.", danach=("Молоде́ц!", "Gut gemacht!"), falsch=dict(polka="Das ist das Regal. сунду́к ist eine Truhe mit Deckel.")),
    dict(ru="Включи́ ночни́к, мне стра́шно.", de="Mach das Nachtlicht an, ich habe Angst.", ziel="nochnik", hinweis="Es sieht aus wie ein Pilz und steht auf der Truhe.", danach=("Тепе́рь не стра́шно.", "Jetzt habe ich keine Angst mehr."), falsch=dict(lyustra="лю́стра ist die große Lampe an der Decke. ночни́к ist klein.")),
    dict(ru="А где мой слон?", de="Und wo ist mein Elefant?", ziel="slon", hinweis="Er ist grau und sitzt auf dem Boden vor dem Regal.", danach=("Приве́т, слон!", "Hallo, Elefant!"), falsch=dict(mishka="Das ist der ми́шка, der Teddy. слон hat einen Rüssel.")),
    dict(ru="Покача́йся на лоша́дке!", de="Schaukle auf dem Pferdchen!", ziel="loshadka", hinweis="Sie steht in der Ecke an der Südwand.", danach=("Но-о! Быстре́е!", "Hü! Schneller!"), falsch=dict(slon="Auf dem Elefanten schaukelt man nicht. лоша́дка ist ein Pferd.")),
    dict(ru="Постучи́ в бараба́н!", de="Schlag die Trommel!", ziel="baraban", hinweis="Sie steht auf der Truhe.", danach=("Бам-бам! Как гро́мко!", "Bum, bum! Wie laut!"), falsch=dict(sunduk="Das ist die Truhe. Die Trommel steht obendrauf.")),
    dict(ru="Где Росси́я? Покажи́ на гло́бусе!", de="Wo ist Russland? Zeig es auf dem Globus!", ziel="globus", hinweis="Er steht oben auf dem Regal.", danach=("Вот она́, больша́я!", "Da ist es, so groß!"), falsch=dict(myach="Das ist der Ball. Auf dem гло́бус sind Länder gemalt.")),
    dict(ru="Ой, носки́ на полу́! Где они́?", de="Oje, Socken auf dem Boden! Wo sind sie?", ziel="noski", hinweis="Sie liegen neben dem Etagenbett.", danach=("Спаси́бо! Ма́ма бу́дет ра́да.", "Danke! Mama wird sich freuen."), falsch=dict(tapochki="та́почки sind die Hausschuhe. Die Socken sind rot und blau.")),
    dict(ru="Посмотри́ на мой рису́нок!", de="Schau dir meine Zeichnung an!", ziel="risunok", hinweis="Er liegt auf dem Maltisch.", danach=("Э́то Ба́рсик!", "Das ist Barsik!"), falsch=dict(kartina="Das Bild an der Wand hängt schon lange. Gesucht ist die neue Zeichnung auf dem Tisch.")),
], auch_ziele=[])

REGEL_IGRAT = ("<p><b>Spielen</b> geht im Russischen auf zwei Arten:</p>"
               "<table><tr><th>Frage</th><th>Form</th><th>Beispiel</th></tr>"
               "<tr><td>Welches Spiel?</td><td>игра́ть <b>в</b> + Akkusativ</td><td>в мяч, в ку́клы, в пря́тки</td></tr>"
               "<tr><td>Womit, mit wem?</td><td>игра́ть <b>с</b> + Instrumental</td><td>с ми́шкой, с по́ездом, с Ко́лей</td></tr></table>"
               "<p><b>Belebt:</b> Bei Lebewesen (auch Stofftieren) ist der Akkusativ wie der Genitiv: ви́жу <b>слона́</b>, <b>ми́шку</b>.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="igrat", titel="игра́ть в … oder с …?", zeichen="⚽", art="luecke", regel=REGEL_IGRAT, runde=8, aufgaben=[
        _l("Де́ти игра́ют в ….", "Die Kinder spielen Ball.", "мяч", "Akkusativ, denn игра́ть в nennt das Spiel. мяч ist männlich und unbelebt: wie im Nominativ.", ("мячо́м", "mit dem Ball", "Das ist der Instrumental. Nach в beim Spielen steht der Akkusativ."), ("мяче́", "im Ball", "Das wäre der Präpositiv (wo?). Hier geht es um das Spiel."), blick="myach"),
        _l("Ма́ша игра́ет с ….", "Mascha spielt mit der Puppe.", "ку́клой", "Instrumental, denn с (womit?). Endung -а → -ой.", ("ку́клу", "die Puppe (Akkusativ)", "Nach с beim Spielen steht der Instrumental, nicht der Akkusativ."), ("ку́клы", "der Puppe", "Das ist der Genitiv. с + womit? verlangt den Instrumental."), blick="kukla"),
        _l("Ко́ля игра́ет с ….", "Kolja spielt mit dem Zug.", "по́ездом", "Instrumental, denn womit? Endung -ом.", ("по́езда", "des Zuges", "Das ist der Genitiv. Nach с (mit) steht der Instrumental."), ("по́езд", "der Zug", "Nach с muss die Endung -ом dazu."), blick="poezd"),
        _l("Ма́ма игра́ет с ….", "Mama spielt mit Kolja.", "Ко́лей", "Instrumental, denn mit wem? Namen auf -я bekommen -ей.", ("Ко́лю", "Kolja (Akkusativ)", "Das hieße „wen?“. Mit wem? verlangt den Instrumental."), ("Ко́ля", "Kolja", "Nach с muss die Endung gebeugt werden.")),
        _l("Я ви́жу ….", "Ich sehe den Elefanten.", "слона́", "Akkusativ, denn was bzw. wen sehe ich? Stofftiere gelten als belebt: wie im Genitiv, Endung -а́.", ("слон", "der Elefant", "Bei Lebewesen (auch Stofftieren) ändert sich das Wort im Akkusativ."), ("слоно́м", "mit dem Elefanten", "Das ist der Instrumental. ви́деть verlangt den Akkusativ."), blick="slon"),
        _l("Ко́ля обнима́ет ….", "Kolja umarmt den Teddy.", "ми́шку", "Akkusativ, denn wen? ми́шка endet auf -а: Endung -у.", ("ми́шка", "der Teddy", "Das ist der Nominativ. обнима́ть braucht den Akkusativ."), ("ми́шкой", "mit dem Teddy", "Instrumental: womit? Hier fragt man wen?"), blick="mishka"),
        _l("Ма́ша рису́ет … на бума́ге.", "Mascha zeichnet ein Haus auf das Papier.", "дом", "Akkusativ, denn was zeichnet sie? Männlich und unbelebt: wie im Nominativ.", ("до́ма", "zu Hause", "до́ма heißt „zu Hause“ oder „des Hauses“. Gefragt ist was?"), ("до́мом", "mit dem Haus", "Instrumental: womit? Hier ist es was?")),
        _l("Де́ти игра́ют в ….", "Die Kinder spielen Verstecken.", "пря́тки", "Akkusativ (das Spiel). пря́тки ist Mehrzahl: wie im Nominativ.", ("пря́тками", "mit dem Verstecken", "Instrumental. Das Spiel selbst steht im Akkusativ."), ("пря́ток", "des Versteckens", "Genitiv passt nach игра́ть в nicht.")),
        _l("Дава́й поигра́ем в ….", "Lass uns mit Autos spielen.", "маши́нки", "Akkusativ Mehrzahl: das Spiel heißt „Autos spielen“.", ("маши́нками", "mit den Autos", "Mit с ginge das: поигра́ем с маши́нками. Nach в steht der Akkusativ."), ("маши́нок", "der Autos", "Das ist der Genitiv Mehrzahl."), blick="mashinka"),
        _l("Ко́ля корми́т …. ", "Kolja füttert das Pferdchen.", "лоша́дку", "Akkusativ, denn wen? Endung -а → -у.", ("лоша́дка", "das Pferdchen", "Das ist der Nominativ: Wer? Hier fragt man wen?"), ("лоша́дке", "dem Pferdchen", "Dativ: wem? Das Verb корми́ть verlangt den Akkusativ."), blick="loshadka"),
    ]),
    dict(id="igraem", titel="Sätze vom Spielen", zeichen="🧸", art="bauen", runde=7,
         regel="<p>Lege den Satz aus den Wörtern. Achte auf die kleinen Wörter <b>в</b> und <b>с</b>: <b>в</b> + Spiel, <b>с</b> + Spielzeug oder Person.</p>", aufgaben=[
        dict(ru="Ма́ша игра́ет с ку́клой.", de="Mascha spielt mit der Puppe.", dazu=["ку́клу"], namen=["Ма́ша"], auch=["С ку́клой игра́ет Ма́ша."], erkl="с ку́клой – Instrumental, denn womit? Endung -а → -ой."),
        dict(ru="Мы игра́ем в мяч во дворе́.", de="Wir spielen Ball im Hof.", dazu=["мячо́м"], auch=["Во дворе́ мы игра́ем в мяч."], erkl="в мяч – Akkusativ (das Spiel). во дворе́ – Präpositiv, denn wo?"),
        dict(ru="Ко́ля ви́дит слона́.", de="Kolja sieht den Elefanten.", dazu=["слон"], namen=["Ко́ля"], auch=["Слона́ ви́дит Ко́ля."], erkl="слона́ – Akkusativ, denn wen? Belebt: wie im Genitiv."),
        dict(ru="Ба́бушка чита́ет де́тям ска́зку.", de="Oma liest den Kindern ein Märchen vor.", dazu=["ска́зка"], auch=["Ба́бушка чита́ет ска́зку де́тям.", "Де́тям ба́бушка чита́ет ска́зку."], erkl="де́тям – Dativ, denn wem? ска́зку – Akkusativ, denn was?"),
        dict(ru="Я с тобо́й бо́льше не игра́ю!", de="Ich spiele nicht mehr mit dir!", dazu=["ты"], auch=["Я бо́льше с тобо́й не игра́ю!", "Бо́льше я с тобо́й не игра́ю!"], erkl="с тобо́й – Instrumental von ты, denn mit wem?"),
        dict(ru="Дава́й игра́ть вме́сте.", de="Lass uns zusammen spielen.", dazu=["игра́ем"], auch=["Дава́й вме́сте игра́ть."], erkl="дава́й + Infinitiv: „lass uns …“."),
        dict(ru="Ку́кла живёт в ку́кольном до́мике.", de="Die Puppe wohnt im Puppenhaus.", dazu=["до́мик"], auch=["В ку́кольном до́мике живёт ку́кла."], erkl="в до́мике – Präpositiv, denn wo? Endung -е."),
        dict(ru="Кни́ги стоя́т на по́лке.", de="Die Bücher stehen im Regal.", dazu=["по́лку"], auch=["На по́лке стоя́т кни́ги."], erkl="на по́лке – Präpositiv, denn wo? на по́лку wäre wohin?"),
    ]),
    dict(id="paare", titel="Spielzeug und Freunde", zeichen="🤝", art="paare", runde=3,
         regel="<p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Spielzeug", paare=[["мяч", "der Ball"], ["ку́кла", "die Puppe"], ["ку́бики", "die Bauklötze"], ["по́езд", "der Zug"], ["ми́шка", "der Teddy"]]),
        dict(titel="Was Kinder tun", paare=[["пря́таться", "sich verstecken"], ["рисова́ть", "zeichnen"], ["стро́ить", "bauen"], ["игра́ть", "spielen"], ["слома́ть", "kaputt machen"]]),
        dict(titel="Streit und Frieden", paare=[["ссо́риться", "sich streiten"], ["мири́ться", "sich vertragen"], ["прости́!", "entschuldige!"], ["друг", "der Freund"], ["вме́сте", "zusammen"]]),
        dict(titel="Zum Schlafengehen", paare=[["ска́зка", "das Märchen"], ["Споко́йной но́чи!", "Gute Nacht!"], ["одея́ло", "die Bettdecke"], ["ночни́к", "das Nachtlicht"], ["засну́ть", "einschlafen"]]),
    ]),
]
