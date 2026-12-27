"""Fitnessraum (спортза́л): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Grammatik: Imperativ und „у меня́ боли́т / боля́т“.
Raum: werkzeuge/haus_blender/sportzal.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py sportzal"""
from math import pi

ZIMMER = dict(titel=("Спортза́л", "Fitnessraum"), praep="в", hin=("Я иду́ в спортза́л.", "Ich gehe in den Fitnessraum."),
              laden="Die Matten werden ausgerollt …", farbe="#3f8a86", nebenan=["zimniy_sad", "masterskaya", "cherdak"],
              hinweis="Schau dich im Fitnessraum um. Tippe alles an – auch die Körperteile auf dem Plakat.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("dorozhka", "бегова́я доро́жка", "das Laufband", "f", "Па́па бежи́т по бегово́й доро́жке.", "Papa läuft auf dem Laufband.", "по доро́жке – Dativ, denn по (auf … entlang) verlangt ihn. Adjektiv -ая → -ой, Substantiv -а → -е."),
    ("ganteli", "ганте́ли", "die Hanteln", "pl", "Де́душка поднима́ет ганте́ли.", "Opa hebt die Hanteln.", "ганте́ли – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ. Einzahl: ганте́ль (weiblich)."),
    ("fitbol", "фитбо́л", "der Gymnastikball", "m", "Ма́ша сиди́т на фитбо́ле.", "Mascha sitzt auf dem Gymnastikball.", "на фитбо́ле – Präpositiv, denn wo? Endung -е."),
    ("kovrik", "ко́врик", "die Matte", "m", "Я ложу́сь на ко́врик.", "Ich lege mich auf die Matte.", "на ко́врик – Akkusativ, denn wohin? Männlich und unbelebt: wie im Nominativ."),
    ("velotrenazher", "велотренажёр", "der Heimtrainer", "m", "Ма́ма кру́тит педа́ли на велотренажёре.", "Mama tritt auf dem Heimtrainer in die Pedale.", "на велотренажёре – Präpositiv, denn wo? Endung -е. Wörtlich „Fahrrad-Trainer“."),
    ("shvedskaya_stenka", "шве́дская сте́нка", "die Sprossenwand", "f", "Ма́ша ле́зет по шве́дской сте́нке.", "Mascha klettert an der Sprossenwand hoch.", "по сте́нке – Dativ, denn по (an … entlang) verlangt ihn. шве́дская → шве́дской. Wörtlich „schwedische Wand“."),
    ("grusha", "боксёрская гру́ша", "der Boxsack", "f", "Андре́й бьёт по боксёрской гру́ше.", "Andrej schlägt auf den Boxsack.", "по гру́ше – Dativ, denn бить по = auf etwas schlagen. -а → -е. Wörtlich „Boxer-Birne“."),
    ("skakalka", "скака́лка", "das Springseil", "f", "Ма́ша пры́гает со скака́лкой.", "Mascha springt mit dem Springseil.", "со скака́лкой – Instrumental, denn с (mit) verlangt ihn: -а → -ой."),
    ("vesy", "весы́", "die Waage", "pl", "Ба́рсик сиди́т на веса́х.", "Barsik sitzt auf der Waage.", "весы́ gibt es nur in der Mehrzahl. на веса́х – Präpositiv Mehrzahl, denn wo?"),
    ("zerkalo", "зе́ркало", "der Spiegel", "n", "Де́ти смо́трят в зе́ркало.", "Die Kinder schauen in den Spiegel.", "в зе́ркало – Akkusativ, denn wohin schauen sie? Sächlich: wie im Nominativ."),
    ("polotentse", "полоте́нце", "das Handtuch", "n", "Па́па вытира́ет лицо́ полоте́нцем.", "Papa trocknet sich das Gesicht mit dem Handtuch ab.", "полоте́нцем – Instrumental, denn womit? Endung -е → -ем."),
    ("butylka", "буты́лка", "die Wasserflasche", "f", "В буты́лке холо́дная вода́.", "In der Flasche ist kaltes Wasser.", "в буты́лке – Präpositiv, denn wo? Endung -а → -е."),
    ("skameyka", "скаме́йка", "die Bank", "f", "Ма́ма сиди́т на скаме́йке.", "Mama sitzt auf der Bank.", "на скаме́йке – Präpositiv, denn wo? Endung -а → -е."),
    ("plakat", "плака́т", "das Plakat", "m", "На плака́те ча́сти те́ла.", "Auf dem Plakat sind die Körperteile.", "на плака́те – Präpositiv, denn wo? Endung -е. ча́сти те́ла: те́ла – Genitiv, denn wessen Teile?"),
    ("obruch", "о́бруч", "der Hula-Hoop-Reifen", "m", "Ма́ша кру́тит о́бруч.", "Mascha lässt den Reifen kreisen.", "о́бруч – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("myach", "мяч", "der Ball", "m", "Ко́ля броса́ет мяч.", "Kolja wirft den Ball.", "мяч – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
]

U = [
    ("shtanga", "шта́нга", "die Langhantel", "f", "Шта́нга о́чень тяжёлая.", "Die Langhantel ist sehr schwer.", "тяжёлая – weiblich, denn шта́нга ist weiblich: -ая."),
    ("girya", "ги́ря", "die Kugelhantel", "f", "Де́душка берёт ги́рю.", "Opa nimmt die Kugelhantel.", "ги́рю – Akkusativ, denn was? Endung -я → -ю."),
    ("turnik", "турни́к", "die Klimmzugstange", "m", "Па́па виси́т на турнике́.", "Papa hängt an der Klimmzugstange.", "на турнике́ – Präpositiv, denn wo? Die Betonung wandert auf -е́."),
    ("perchatki", "перча́тки", "die Boxhandschuhe", "pl", "Перча́тки вися́т на стене́.", "Die Handschuhe hängen an der Wand.", "на стене́ – Präpositiv, denn wo? Einzahl: перча́тка."),
    ("kolonka", "коло́нка", "der Lautsprecher", "f", "Из коло́нки игра́ет му́зыка.", "Aus dem Lautsprecher kommt Musik.", "из коло́нки – Genitiv, denn из (aus) verlangt ihn: -а → -и."),
    ("kubok", "ку́бок", "der Pokal", "m", "Э́тот ку́бок вы́играл де́душка.", "Diesen Pokal hat Opa gewonnen.", "ку́бок – Akkusativ, denn was wurde gewonnen? де́душка ist der Handelnde (Nominativ). Beim Beugen fällt das о aus: ку́бка."),
    ("medal", "меда́ль", "die Medaille", "f", "На по́лке лежи́т меда́ль.", "Auf dem Regal liegt eine Medaille.", "на по́лке – Präpositiv, denn wo? меда́ль endet auf -ь und ist weiblich."),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают четы́ре часа́.", "Die Uhr zeigt vier Uhr.", "часы́ gibt es als Uhr nur in der Mehrzahl. четы́ре часа́ – nach 2, 3, 4 steht der Genitiv Einzahl."),
    ("polka", "по́лка", "das Regal", "f", "По́лка виси́т на стене́.", "Das Regal hängt an der Wand.", "на стене́ – Präpositiv, denn wo? Endung -а → -е."),
    ("sekundomer", "секундоме́р", "die Stoppuhr", "m", "Ма́ма берёт секундоме́р.", "Mama nimmt die Stoppuhr.", "секундоме́р – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("krossovki", "кроссо́вки", "die Turnschuhe", "pl", "Я надева́ю кроссо́вки.", "Ich ziehe die Turnschuhe an.", "кроссо́вки – Akkusativ Mehrzahl, denn was? Einzahl: кроссо́вка."),
    ("sumka", "су́мка", "die Sporttasche", "f", "Су́мка стои́т под скаме́йкой.", "Die Tasche steht unter der Bank.", "под скаме́йкой – Instrumental, denn под bei „wo?“: -а → -ой."),
    ("knopka", "кно́пка", "der Knopf", "f", "Нажми́ кра́сную кно́пку!", "Drück den roten Knopf!", "кра́сную кно́пку – Akkusativ, denn was? -ая → -ую, -а → -у."),
    ("kot", "кот", "der Kater", "m", "Кот сиди́т на веса́х.", "Der Kater sitzt auf der Waage.", "кот – Nominativ, denn er ist es, der sitzt."),
    ("golova", "голова́", "der Kopf", "f", "У меня́ боли́т голова́.", "Mir tut der Kopf weh.", "голова́ – Nominativ: der Körperteil ist das Subjekt. у меня́ – Genitiv, denn у verlangt ihn."),
    ("sheya", "ше́я", "der Hals", "f", "У ма́мы боли́т ше́я.", "Mama tut der Hals weh.", "у ма́мы – Genitiv, denn у verlangt ihn: -а → -ы. Das ist der Hals von außen (Kehle: го́рло)."),
    ("plecho", "плечо́", "die Schulter", "n", "Пра́вое плечо́ боли́т.", "Die rechte Schulter tut weh.", "пра́вое – sächlich: -ое, denn плечо́ ist sächlich. Mehrzahl: пле́чи."),
    ("grud", "грудь", "die Brust", "f", "Грудь поднима́ется при вдо́хе.", "Die Brust hebt sich beim Einatmen.", "при вдо́хе – Präpositiv, denn при (bei) verlangt ihn. грудь ist weiblich."),
    ("zhivot", "живо́т", "der Bauch", "m", "У Ко́ли боли́т живо́т.", "Kolja tut der Bauch weh.", "у Ко́ли – Genitiv, denn у verlangt ihn: -я → -и."),
    ("ruka", "рука́", "der Arm / die Hand", "f", "Подними́ пра́вую ру́ку!", "Heb den rechten Arm!", "пра́вую ру́ку – Akkusativ, denn was? -ая → -ую, -а → -у. рука́ heißt Arm und Hand."),
    ("koleno", "коле́но", "das Knie", "n", "У де́душки боли́т коле́но.", "Opa tut das Knie weh.", "у де́душки – Genitiv, denn у verlangt ihn. Mehrzahl: коле́ни."),
    ("noga", "нога́", "das Bein / der Fuß", "f", "Я поднима́ю ле́вую но́гу.", "Ich hebe das linke Bein.", "ле́вую но́гу – Akkusativ, denn was? нога́ heißt Bein und Fuß. Die Betonung springt: но́гу."),
    ("spina", "спина́", "der Rücken", "f", "Держи́ спи́ну пря́мо!", "Halt den Rücken gerade!", "спи́ну – Akkusativ, denn was? -а → -у; die Betonung springt nach vorn."),
    ("dedushka", "де́душка", "der Opa", "m", "Де́душка занима́ется спо́ртом ка́ждый день.", "Opa treibt jeden Tag Sport.", "спо́ртом – Instrumental, denn занима́ться verlangt ihn. де́душка endet auf -а, ist aber männlich."),
    ("papa", "па́па", "der Papa", "m", "Па́па бежи́т по доро́жке.", "Papa läuft auf dem Band.", "по доро́жке – Dativ, denn по verlangt ihn. па́па endet auf -а, ist aber männlich."),
    ("masha", "Ма́ша", "Mascha (Tochter)", "f", "Ма́ше во́семь лет.", "Mascha ist acht Jahre alt.", "Ма́ше – Dativ, denn das Alter steht im Dativ. во́семь лет – nach 5 und mehr Genitiv Mehrzahl."),
    ("pol", "пол", "der Fußboden", "m", "Ко́врик лежи́т на полу́.", "Die Matte liegt auf dem Boden.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("stena", "стена́", "die Wand", "f", "На стене́ виси́т плака́т.", "An der Wand hängt ein Plakat.", "на стене́ – Präpositiv, denn wo? Endung -а → -е."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Гру́ша виси́т под потолко́м.", "Der Boxsack hängt unter der Decke.", "под потолко́м – Instrumental, denn под bei „wo?“. Das о fällt aus: потоло́к → потолко́м."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "бе́лый – männlich, denn пли́нтус ist männlich."),
    ("okno", "окно́", "das Fenster", "n", "Откро́й окно́!", "Mach das Fenster auf!", "окно́ – Akkusativ, denn was? Sächlich: wie im Nominativ."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Подоко́нник широ́кий.", "Die Fensterbank ist breit.", "широ́кий – männlich: -ий nach к."),
    ("dver", "дверь", "die Tür", "f", "Закро́й дверь!", "Mach die Tür zu!", "дверь – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Што́ры жёлтые.", "Die Vorhänge sind gelb.", "жёлтые – Mehrzahl, denn што́ры ist Mehrzahl."),
    ("karniz", "карни́з", "die Gardinenstange", "m", "Што́ры вися́т на карни́зе.", "Die Vorhänge hängen an der Stange.", "на карни́зе – Präpositiv, denn wo? Endung -е."),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Батаре́я под окно́м тёплая.", "Der Heizkörper unter dem Fenster ist warm.", "под окно́м – Instrumental, denn под bei „wo?“: окно́ → окно́м."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Schalter ist an der Tür.", "у две́ри – Genitiv, denn у (bei) verlangt ihn: дверь → две́ри."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Коло́нка включена́ в розе́тку.", "Der Lautsprecher steckt in der Steckdose.", "в розе́тку – Akkusativ, denn wohin (eingesteckt)? -а → -у."),
    ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпы вися́т под потолко́м.", "Die Lampen hängen unter der Decke.", "под потолко́м – Instrumental, denn под bei „wo?“."),
]

VERA = dict(name="Ве́ра", stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66")
RAUM = dict(
    start=dict(x=3.45, z=-0.9, dreh=0.68, neig=-0.2),
    orte=[dict(ru="Весь спортза́л", de="ganzer Raum"),
          dict(ru="Бегова́я доро́жка", de="Laufband", x=2.6, z=-1.2, dreh=0.9, neig=-0.25),
          dict(ru="Зе́ркало", de="Spiegelwand", x=2.9, z=-2.1, dreh=-pi / 2, neig=-0.2),
          dict(ru="Плака́т", de="Plakat", x=2.35, z=-2.55, dreh=0, neig=-0.1),
          dict(ru="Скаме́йка", de="Bank", x=2.55, z=-1.65, dreh=pi, neig=-0.4)],
    spiegel=[3.6, 1.45, -2.2],
    figuren=dict(
        dedushka=dict(name="Ива́н Ильи́ч", stimme="maennlich", haar="#d8d5ce", oben="#7a6a4a", hose="#4a4238", x=1.15, z=-0.36, ry=2.7, arme="vor"),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", x=1.3, z=-2.42, ry=-pi / 2, podest=0.16),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, x=0.42, z=-0.42, ry=2.4),
        mama=dict(VERA, x=1.4, z=-0.9, ry=pi - 0.5, weg=True),
        kolya=dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, x=3.0, z=-1.6, ry=0, weg=True)),
)

GESCHICHTEN = [
    dict(id="plany", ru="Больши́е пла́ны", de="Große Pläne", zeichen="🏃", thema="Gute Vorsätze: бежа́ть, у меня́ боля́т",
         szenen=[
             dict(ru="Па́па вхо́дит в спортза́л.", de="Papa kommt in den Fitnessraum.", blick="papa", licht="morgen", figuren=dict(papa=dict(x=1.2, z=-1.2, ry=1.2, podest=0), dedushka=dict(weg=True), masha=dict(weg=True))),
             dict(ru="С э́того дня я бе́гаю ка́ждое у́тро!", de="Ab heute laufe ich jeden Morgen!", wer="papa"),
             dict(ru="Но на веса́х уже́ сиди́т Ба́рсик.", de="Aber auf der Waage sitzt schon Barsik.", blick="kot"),
             dict(ru="Ба́рсик, уйди́, пожа́луйста!", de="Barsik, geh bitte weg!", wer="papa"),
             dict(ru="Па́па бежи́т по бегово́й доро́жке.", de="Papa läuft auf dem Laufband.", ort=dict(x=3.1, z=-1.3, auf=(1.3, 1.1, -2.42)), figuren=dict(papa=dict(x=1.3, z=-2.42, ry=-pi / 2, podest=0.16))),
             dict(ru="Че́рез пять мину́т он остана́вливается.", de="Nach fünf Minuten bleibt er stehen.", blick="papa"),
             dict(ru="Ой, как у меня́ боля́т но́ги!", de="Oh, wie mir die Beine wehtun!", wer="papa"),
             dict(ru="Ве́ра вхо́дит с ча́шкой ко́фе.", de="Wera kommt mit einer Tasse Kaffee herein.", figuren=dict(mama=dict(x=2.2, z=-1.3, ry=-1.9, weg=False))),
             dict(ru="Ты бе́гал всего́ пять мину́т!", de="Du bist nur fünf Minuten gelaufen!", wer="mama"),
             dict(ru="Зато́ о́чень бы́стро!", de="Dafür sehr schnell!", wer="papa"),
             dict(ru="Па́па сади́тся на фитбо́л и отдыха́ет.", de="Papa setzt sich auf den Gymnastikball und ruht sich aus.", ort=dict(x=2.5, z=-1.0, auf=(3.6, 0.8, -2.95)), figuren=dict(papa=dict(x=3.62, z=-2.95, ry=-0.55, sitzt=True, beine=True, podest=0.14))),
             dict(ru="Ба́рсик зева́ет. Он занима́ется спо́ртом то́лько во сне.", de="Barsik gähnt. Er treibt nur im Schlaf Sport.", blick="kot"),
         ],
         fragen=[
             ("Кто сиди́т на веса́х?", "Wer sitzt auf der Waage?", ("На веса́х сиди́т Ба́рсик.", "Auf der Waage sitzt Barsik."),
              [("На веса́х сиди́т па́па.", "Auf der Waage sitzt Papa.", "Papa will auf die Waage, aber dort ist schon jemand."), ("На веса́х сиди́т Ве́ра.", "Auf der Waage sitzt Wera.", "Wera kommt erst später mit Kaffee.")]),
             ("Ско́лько мину́т бе́гал па́па?", "Wie viele Minuten ist Papa gelaufen?", ("Он бе́гал пять мину́т.", "Er ist fünf Minuten gelaufen."),
              [("Он бе́гал пятна́дцать мину́т.", "Er ist fünfzehn Minuten gelaufen.", "пятна́дцать klingt ähnlich, ist aber 15. Wera nennt eine kleinere Zahl."), ("Он бе́гал пятьдеся́т мину́т.", "Er ist fünfzig Minuten gelaufen.", "пятьдеся́т ist 50. Dann hätte Wera nicht gelacht.")]),
             ("Что боли́т у па́пы?", "Was tut Papa weh?", ("У него́ боля́т но́ги.", "Ihm tun die Beine weh."),
              [("У него́ боли́т голова́.", "Ihm tut der Kopf weh.", "Er hat gerade gelaufen. Womit läuft man?"), ("У него́ боли́т спина́.", "Ihm tut der Rücken weh.", "Der Rücken kommt in dieser Geschichte nicht vor.")]),
             ("Где отдыха́ет па́па?", "Wo ruht sich Papa aus?", ("Он отдыха́ет на фитбо́ле.", "Er ruht sich auf dem Gymnastikball aus."),
              [("Он отдыха́ет на крова́ти.", "Er ruht sich auf dem Bett aus.", "Im Fitnessraum steht kein Bett. Er setzt sich auf etwas Rundes."), ("Он отдыха́ет на ко́врике.", "Er ruht sich auf der Matte aus.", "Er setzt sich, er legt sich nicht. Worauf?")]),
         ], ordnen=[1, 3, 5, 7, 11]),
    dict(id="dedushka", ru="Де́душка — чемпио́н", de="Opa ist Meister", zeichen="🏋️", thema="Опа turnt besser als alle: Imperative, боли́т",
         szenen=[
             dict(ru="Де́душка де́лает заря́дку.", de="Opa macht Morgengymnastik.", blick="dedushka", licht="morgen", figuren=dict(dedushka=dict(x=2.7, z=-1.75, ry=0.2, arme="vor"), papa=dict(weg=True), masha=dict(x=1.4, z=-1.3, ry=2.0))),
             dict(ru="Ма́ша смо́трит на него́ и смеётся.", de="Mascha schaut ihm zu und lacht.", blick="masha"),
             dict(ru="Де́душка, в твои́ го́ды э́то тру́дно!", de="Opa, in deinem Alter ist das schwer!", wer="masha"),
             dict(ru="Тру́дно? Смотри́ внима́тельно!", de="Schwer? Schau genau hin!", wer="dedushka"),
             dict(ru="Он поднима́ет тяжёлые ганте́ли.", de="Er hebt schwere Hanteln.", blick="ganteli", figuren=dict(dedushka=dict(x=3.9, z=-2.2, ry=pi / 2, arme="vor"))),
             dict(ru="Пото́м кру́тит о́бруч.", de="Dann lässt er den Reifen kreisen.", blick="obruch", figuren=dict(dedushka=dict(x=3.5, z=-3.55, ry=0, arme="unten"))),
             dict(ru="Ого́! Вот э́то да!", de="Wow! Nicht zu fassen!", wer="masha"),
             dict(ru="Тепе́рь твоя́ о́чередь, Ма́ша!", de="Jetzt bist du dran, Mascha!", wer="dedushka", figuren=dict(masha=dict(x=2.6, z=-3.2, ry=1.3), dedushka=dict(x=3.5, z=-2.4, ry=-2.4, arme="unten"))),
             dict(ru="Ма́ша берёт о́бруч, и о́бруч сра́зу па́дает.", de="Mascha nimmt den Reifen, und er fällt sofort hin.", blick="obruch", figuren=dict(masha=dict(x=3.45, z=-3.55, ry=0))),
             dict(ru="Ой, у меня́ боли́т спина́!", de="Oh, mir tut der Rücken weh!", wer="masha"),
             dict(ru="Ничего́, трениру́йся ка́ждый день!", de="Macht nichts, trainiere jeden Tag!", wer="dedushka"),
             dict(ru="А ско́лько лет трениру́ешься ты?", de="Und wie viele Jahre trainierst du schon?", wer="masha"),
             dict(ru="Шестьдеся́т. Так что начни́ сего́дня!", de="Sechzig. Also fang heute an!", wer="dedushka"),
         ],
         fragen=[
             ("Что де́лает де́душка в нача́ле?", "Was macht Opa am Anfang?", ("Он де́лает заря́дку.", "Er macht Morgengymnastik."),
              [("Он спит на скаме́йке.", "Er schläft auf der Bank.", "Opa ist sehr wach. Denk an den ersten Satz."), ("Он чита́ет газе́ту.", "Er liest die Zeitung.", "Eine Zeitung kommt nicht vor. Er bewegt sich.")]),
             ("Что кру́тит де́душка?", "Was lässt Opa kreisen?", ("Он кру́тит о́бруч.", "Er lässt den Reifen kreisen."),
              [("Он кру́тит мяч.", "Er dreht den Ball.", "Ein Ball wird geworfen. Gesucht ist der runde Reifen."), ("Он кру́тит ги́рю.", "Er dreht die Kugelhantel.", "Die ги́ря ist schwer und wird gehoben, nicht gedreht.")]),
             ("Что боли́т у Ма́ши?", "Was tut Mascha weh?", ("У неё боли́т спина́.", "Ihr tut der Rücken weh."),
              [("У неё боли́т нога́.", "Ihr tut das Bein weh.", "Mascha nennt einen Körperteil, den man beim Reifen besonders braucht – nicht das Bein."), ("У неё боли́т голова́.", "Ihr tut der Kopf weh.", "Schau im Satz mit «Ой» nach.")]),
             ("Ско́лько лет трениру́ется де́душка?", "Seit wie vielen Jahren trainiert Opa?", ("Шестьдеся́т лет.", "Sechzig Jahre."),
              [("Шестна́дцать лет.", "Sechzehn Jahre.", "шестна́дцать ist 16. Opa nennt eine viel größere Zahl."), ("Шесть лет.", "Sechs Jahre.", "шесть ist 6. Er trainiert viel länger.")]),
         ], ordnen=[1, 4, 6, 9, 13]),
    dict(id="sorevnovanie", ru="Соревнова́ние", de="Der Wettkampf", zeichen="🥇", thema="Wettstreit zwischen Kindern: раз, быстре́е всех",
         szenen=[
             dict(ru="Ко́ля и Ма́ша реша́ют соревнова́ться.", de="Kolja und Mascha beschließen, um die Wette zu springen.", ort=dict(x=2.7, z=-3.4, auf=(2.8, 0.9, -1.2)), licht=None, figuren=dict(kolya=dict(x=3.2, z=-1.3, ry=-0.9, weg=False), masha=dict(x=2.3, z=-1.45, ry=1.2), dedushka=dict(weg=True), papa=dict(weg=True))),
             dict(ru="Кто бо́льше раз пры́гнет че́рез скака́лку?", de="Wer springt öfter über das Seil?", wer="masha"),
             dict(ru="Я! Коне́чно, я!", de="Ich! Natürlich ich!", wer="kolya"),
             dict(ru="Ма́ма берёт секундоме́р.", de="Mama nimmt die Stoppuhr.", figuren=dict(mama=dict(x=2.2, z=-2.5, ry=0.4, weg=False))),
             dict(ru="Ма́ша пры́гает два́дцать раз.", de="Mascha springt zwanzigmal.", blick="masha"),
             dict(ru="Тепе́рь ты, Ко́ля!", de="Jetzt du, Kolja!", wer="mama"),
             dict(ru="Ко́ля пры́гает оди́н раз и сади́тся.", de="Kolja springt einmal und setzt sich hin.", ort=dict(x=2.1, z=-0.85, auf=(2.9, 0.6, -1.7)), figuren=dict(kolya=dict(x=3.0, z=-1.6, ry=-0.9, sitzt=True, beine=True, podest=-0.42, weg=False))),
             dict(ru="У меня́ боли́т коле́но!", de="Mir tut das Knie weh!", wer="kolya"),
             dict(ru="Где боли́т? Покажи́!", de="Wo tut es weh? Zeig her!", wer="mama", figuren=dict(mama=dict(x=2.55, z=-1.6, ry=1.6, weg=False), masha=dict(x=1.6, z=-1.45, ry=1.4))),
             dict(ru="Ко́ля пока́зывает на живо́т.", de="Kolja zeigt auf den Bauch.", ort=dict(x=2.1, z=-0.85, auf=(2.9, 0.6, -1.7))),
             dict(ru="Я про́сто хочу́ есть!", de="Ich habe einfach Hunger!", wer="kolya"),
             dict(ru="Тогда́ пойдёмте есть пиро́г!", de="Dann lasst uns Kuchen essen gehen!", wer="mama"),
             dict(ru="И вот тут Ко́ля бежи́т быстре́е всех!", de="Und jetzt rennt Kolja schneller als alle!", blick="dver", figuren=dict(kolya=dict(x=1.0, z=-0.9, ry=0, weg=False), masha=dict(x=1.6, z=-1.7, ry=-0.3), mama=dict(x=2.3, z=-1.9, ry=-0.6, weg=False))),
         ],
         fragen=[
             ("Кто суди́т соревнова́ние?", "Wer ist Schiedsrichter?", ("Ма́ма.", "Mama."),
              [("Де́душка.", "Opa.", "Opa ist in dieser Geschichte nicht da. Wer holt die Stoppuhr?"), ("Па́па.", "Papa.", "Papa kommt nicht vor. Wer nimmt den секундоме́р?")]),
             ("Ско́лько раз пры́гает Ма́ша?", "Wie oft springt Mascha?", ("Два́дцать раз.", "Zwanzigmal."),
              [("Оди́н раз.", "Einmal.", "Einmal springt jemand anderes – ihr Bruder."), ("Двена́дцать раз.", "Zwölfmal.", "двена́дцать ist 12. Mascha schafft mehr.")]),
             ("На что пока́зывает Ко́ля?", "Worauf zeigt Kolja?", ("Он пока́зывает на живо́т.", "Er zeigt auf den Bauch."),
              [("Он пока́зывает на коле́но.", "Er zeigt auf das Knie.", "Über das Knie klagt er erst – gezeigt wird dann etwas anderes."), ("Он пока́зывает на ку́хню.", "Er zeigt auf die Küche.", "Die Küche kommt erst am Ende.")]),
             ("Чего́ хо́чет Ко́ля?", "Was will Kolja?", ("Он хо́чет есть.", "Er will essen."),
              [("Он хо́чет спать.", "Er will schlafen.", "Er sagt selbst, was er will – es hat mit dem Bauch zu tun."), ("Он хо́чет пить.", "Er will trinken.", "пить ist trinken. Er sagt etwas anderes.")]),
         ], ordnen=[1, 4, 5, 8, 13]),
]

AUFTRAG = dict(stufe="Sportstunde mit Opa", titel="Заря́дка с де́душкой", text="Opa gibt die Kommandos. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Возьми́ ганте́ли!", de="Nimm die Hanteln!", ziel="ganteli", hinweis="Sie liegen auf dem Ständer vor dem Spiegel.", danach=("Молоде́ц! Де́сять раз!", "Prima! Zehnmal!"), falsch=dict(shtanga="Das ist die шта́нга – die große Langhantel. ганте́ли sind die kleinen.")),
    dict(ru="Встань на весы́!", de="Stell dich auf die Waage!", ziel="vesy", hinweis="Die weiße Platte auf dem Boden.", danach=("Ого́, ты растёшь!", "Oh, du wächst!"), falsch=dict(kot="Das ist der Kater, der schon auf der Waage sitzt. Tippe die Waage darunter an.")),
    dict(ru="Ляг на ко́врик!", de="Leg dich auf die Matte!", ziel="kovrik", hinweis="Sie ist lila und liegt in der Mitte.", danach=("Тепе́рь отдыха́й.", "Jetzt ruh dich aus."), falsch=dict(pol="Das ist der Boden – пол. Gesucht ist die weiche Matte.")),
    dict(ru="Сядь на фитбо́л!", de="Setz dich auf den Gymnastikball!", ziel="fitbol", hinweis="Der große türkise Ball.", danach=("Держи́ спи́ну пря́мо!", "Halt den Rücken gerade!"), falsch=dict(myach="Das ist мяч – der kleine Ball. фитбо́л ist der große zum Sitzen.")),
    dict(ru="Побе́гай на бегово́й доро́жке!", de="Lauf ein bisschen auf dem Laufband!", ziel="dorozhka", hinweis="Am Fenster.", danach=("Хва́тит, ты уже́ уста́л!", "Es reicht, du bist schon müde!"), falsch=dict(velotrenazher="Das ist der Heimtrainer. доро́жка ist das lange Band zum Laufen.")),
    dict(ru="Покрути́ педа́ли на велотренажёре!", de="Tritt auf dem Heimtrainer in die Pedale!", ziel="velotrenazher", hinweis="Er steht neben der Bank.", danach=("Бы́стрее, бы́стрее!", "Schneller, schneller!"), falsch=dict(dorozhka="Auf der доро́жка läuft man. Gesucht ist das Rad.")),
    dict(ru="Уда́рь по боксёрской гру́ше!", de="Schlag auf den Boxsack!", ziel="grusha", hinweis="Er hängt rot an der Decke.", danach=("Ух! Вот э́то уда́р!", "Uff! Was für ein Schlag!"), falsch=dict(perchatki="Die Handschuhe ziehst du an. Schlage auf den großen Sack.")),
    dict(ru="Посмотри́ на себя́ в зе́ркало!", de="Schau dich im Spiegel an!", ziel="zerkalo", hinweis="Die große Spiegelwand.", danach=("Како́й ты си́льный!", "Wie stark du bist!"), falsch=dict(okno="Das ist окно́ – das Fenster.")),
    dict(ru="Пры́гай со скака́лкой!", de="Spring mit dem Springseil!", ziel="skakalka", hinweis="Es hängt rot an der Wand neben der Bank.", danach=("Раз, два, три!", "Eins, zwei, drei!"), falsch=dict(obruch="Das ist о́бруч – der Reifen. скака́лка ist das Seil.")),
    dict(ru="Покрути́ о́бруч!", de="Lass den Reifen kreisen!", ziel="obruch", hinweis="Er hängt an der grünen Wand.", danach=("Как у циркача́!", "Wie beim Zirkus!"), falsch=dict(skakalka="Das ist das Springseil. о́бруч ist der Ring.")),
    dict(ru="Зале́зь на шве́дскую сте́нку!", de="Klettere auf die Sprossenwand!", ziel="shvedskaya_stenka", hinweis="Sie steht an der grünen Wand links.", danach=("Осторо́жно, не упади́!", "Vorsicht, fall nicht runter!"), falsch=dict(turnik="Das ist der турни́к – die Stange oben. сте́нка sind die vielen Sprossen.")),
    dict(ru="Покажи́ на плака́те коле́но!", de="Zeig auf dem Plakat das Knie!", ziel="koleno", hinweis="Ein Gelenk zwischen Oberschenkel und Unterschenkel.", danach=("Ве́рно!", "Richtig!"), falsch=dict(noga="Das ist das Bein – нога́. Gesucht ist das Gelenk in der Mitte.")),
    dict(ru="Покажи́ на плака́те спи́ну!", de="Zeig auf dem Plakat den Rücken!", ziel="spina", hinweis="Man sieht ihn auf der Figur von hinten.", danach=("Пра́вильно!", "Stimmt!"), falsch=dict(grud="Das ist die грудь – die Brust vorn. спина́ ist hinten.")),
    dict(ru="Включи́ му́зыку!", de="Schalte Musik ein!", ziel="kolonka", hinweis="Der Lautsprecher steht auf dem Regal.", danach=("С му́зыкой веселе́е!", "Mit Musik ist es lustiger!"), falsch=dict(chasy="Das ist die Uhr. Musik kommt aus der коло́нка.")),
])

REGEL_IMP = ("<p><b>Befehle (Imperativ)</b>: an eine Person (ты) <b>-и</b>, <b>-й</b> oder <b>-ь</b>; an mehrere oder höflich (вы) noch <b>-те</b> dazu.</p>"
             "<table><tr><th>ты</th><th>вы</th><th></th></tr><tr><td><b>подними́</b></td><td><b>подними́те</b></td><td>heb, hebt</td></tr><tr><td><b>пры́гай</b></td><td><b>пры́гайте</b></td><td>spring, springt</td></tr>"
             "<tr><td><b>сядь</b></td><td><b>ся́дьте</b></td><td>setz dich, setzt euch</td></tr></table>"
             "<p><b>Wehtun</b>: у + Genitiv + <b>боли́т</b> (ein Körperteil) oder <b>боля́т</b> (mehrere): <b>У меня́ боли́т голова́.</b> · <b>У меня́ боля́т но́ги.</b></p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="imp", titel="Befehle und Wehwehchen", zeichen="💪", art="luecke", regel=REGEL_IMP, runde=10, aufgaben=[
        _l("Ма́ша, … ру́ки!", "Mascha, heb die Arme!", "подними́", "Du-Befehl an eine Person → -и́.", ("подними́те", "hebt, heben Sie", "Das -те ist für mehrere oder für „Sie“. Mascha ist eine Person."), ("поднима́ешь", "du hebst", "Das ist eine Feststellung, kein Befehl."), blick="ruka"),
        _l("Ребя́та, … вме́сте!", "Kinder, springt zusammen!", "пры́гайте", "Mehrere werden angesprochen → -йте.", ("пры́гай", "spring (du)", "Das gilt nur für eine Person. ребя́та sind mehrere."), ("пры́гают", "sie springen", "Das ist eine Feststellung über andere, kein Befehl."), blick="skakalka"),
        _l("Ни́на Петро́вна, …, пожа́луйста!", "Nina Petrowna, setzen Sie sich bitte!", "ся́дьте", "Vorname + Vatersname = höfliches вы → -те.", ("сядь", "setz dich", "Das ist die Du-Form. Mit Vornamen und Vatersnamen siezt man."), ("ся́дете", "Sie werden sich setzen", "Das ist Zukunft, kein Befehl. Der Befehl endet auf -ьте."), blick="skameyka"),
        _l("Па́па, … спи́ну пря́мо!", "Papa, halt den Rücken gerade!", "держи́", "Du-Befehl von держа́ть → -и́.", ("держи́те", "haltet, halten Sie", "Zum Papa sagt man ты."), ("де́ржишь", "du hältst", "Das ist eine Feststellung, kein Befehl."), blick="spina"),
        _l("Ко́ля, … на ко́врик!", "Kolja, leg dich auf die Matte!", "ляг", "Kurzer Befehl von лечь: ляг.", ("ля́гте", "legt euch", "Das -те ist für mehrere. Kolja ist einer."), ("ложи́шься", "du legst dich", "Das ist eine Feststellung, kein Befehl."), blick="kovrik"),
        _l("У меня́ … голова́.", "Mir tut der Kopf weh.", "боли́т", "Ein Körperteil: голова́ → боли́т.", ("боля́т", "tun weh (mehrere)", "боля́т steht bei mehreren Teilen, голова́ ist einer."), ("боле́ю", "ich bin krank", "боле́ю heißt „ich bin krank“, nicht „tut weh“."), blick="golova"),
        _l("У па́пы … но́ги.", "Papa tun die Beine weh.", "боля́т", "но́ги ist Mehrzahl → боля́т.", ("боли́т", "tut weh (ein Teil)", "но́ги sind zwei. Dann steht die Mehrzahl."), ("боле́ют", "sie sind krank", "боле́ют sagt man von Personen, die krank sind."), blick="noga"),
        _l("У де́душки … коле́ни.", "Opa tun die Knie weh.", "боля́т", "коле́ни ist Mehrzahl → боля́т.", ("боли́т", "tut weh (ein Teil)", "Zwei Knie sind Mehrzahl."), ("боле́ет", "er ist krank", "боле́ет heißt „ist krank“."), blick="koleno"),
        _l("У … боли́т плечо́.", "Mir tut die Schulter weh.", "меня́", "Wer Schmerzen hat: у + Genitiv. я → меня́.", ("я", "ich", "Nach у steht nicht der Nominativ."), ("мне", "mir", "мне ist Dativ. Nach у braucht man den Genitiv."), blick="plecho"),
        _l("У Ма́ши боли́т …", "Mascha tut der Rücken weh.", "спина́", "Der Körperteil ist Subjekt → Nominativ: спина́.", ("спи́ну", "den Rücken", "спи́ну ist Akkusativ. Das, was wehtut, steht im Nominativ."), ("спине́", "am Rücken", "Das ist Präpositiv/Dativ. Hier brauchen wir den Nominativ."), blick="spina"),
    ]),
    dict(id="zal", titel="Sätze im Sportraum", zeichen="🧩", art="bauen", runde=8,
         regel="<p>Lege den Satz aus den Wörtern. Bei Befehlen steht das Verb meist vorn: <b>Подними́те ру́ки!</b></p><p>Wer Schmerzen hat: <b>у + Genitiv</b> (у меня́), was wehtut: Nominativ.</p>", aufgaben=[
        dict(ru="Де́душка ка́ждое у́тро де́лает заря́дку.", de="Opa macht jeden Morgen Gymnastik.", dazu=["де́лают"], namen=["Де́душка"], auch=["Ка́ждое у́тро де́душка де́лает заря́дку.", "Де́душка де́лает заря́дку ка́ждое у́тро."], erkl="заря́дку – Akkusativ, denn was macht er? Endung -а → -у."),
        dict(ru="Ма́ша поднима́ет пра́вую ру́ку.", de="Mascha hebt den rechten Arm.", dazu=["пра́вая"], namen=["Ма́ша"], auch=["Пра́вую ру́ку поднима́ет Ма́ша."], erkl="пра́вую ру́ку – Akkusativ, denn was hebt sie?"),
        dict(ru="У меня́ боля́т но́ги.", de="Mir tun die Beine weh.", dazu=["боли́т"], auch=["Но́ги у меня́ боля́т.", "У меня́ но́ги боля́т."], erkl="но́ги sind mehrere → боля́т."),
        dict(ru="Кот сиди́т на веса́х.", de="Der Kater sitzt auf der Waage.", dazu=["весы́"], auch=["На веса́х сиди́т кот."], erkl="на веса́х – Präpositiv Mehrzahl, denn wo?"),
        dict(ru="Па́па бежи́т по бегово́й доро́жке.", de="Papa läuft auf dem Laufband.", dazu=["бегова́я"], namen=["Па́па"], auch=["По бегово́й доро́жке бежи́т па́па."], erkl="по доро́жке – Dativ, denn по verlangt ihn."),
        dict(ru="Сядь на мяч и отдыха́й!", de="Setz dich auf den Ball und ruh dich aus!", dazu=["сиди́т"], erkl="сядь = setz dich (Befehl von сесть); сиди́т wäre nur eine Feststellung (er sitzt). на мяч – Akkusativ, denn wohin?"),
        dict(ru="Мы занима́емся спо́ртом в спортза́ле.", de="Wir treiben Sport im Fitnessraum.", dazu=["спорт"], auch=["В спортза́ле мы занима́емся спо́ртом."], erkl="спо́ртом – Instrumental, denn занима́ться verlangt ihn. в спортза́ле – Präpositiv, denn wo?"),
    ]),
    dict(id="paare", titel="Körper und Kommandos", zeichen="🧍", art="paare", runde=3,
         regel="<p>Merke die Körperteile mit ihrem Geschlecht: <b>голова́</b> (f), <b>живо́т</b> (m), <b>плечо́</b> (n).</p><p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Der Körper", paare=[["голова́", "der Kopf"], ["ше́я", "der Hals"], ["плечо́", "die Schulter"], ["живо́т", "der Bauch"], ["спина́", "der Rücken"], ["коле́но", "das Knie"]]),
        dict(titel="Kommandos", paare=[["беги́", "lauf"], ["пры́гай", "spring"], ["ляг", "leg dich hin"], ["сядь", "setz dich"], ["дыши́", "atme"]]),
        dict(titel="Im Sportraum", paare=[["ганте́ли", "die Hanteln"], ["скака́лка", "das Springseil"], ["о́бруч", "der Reifen"], ["весы́", "die Waage"], ["гру́ша", "der Boxsack"]]),
        dict(titel="Gegenteile", paare=[["тяжёлый", "schwer"], ["лёгкий", "leicht"], ["бы́стрый", "schnell"], ["ме́дленный", "langsam"], ["си́льный", "stark"]]),
    ]),
]
