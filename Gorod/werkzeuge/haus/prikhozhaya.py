"""Flur (прихо́жая): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Grammatik: надева́ть/снима́ть und Gehen mit Vorsilben при-, у-, вы-, в-, за-.
Raum: werkzeuge/haus_blender/prikhozhaya.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py prikhozhaya"""
from math import pi

ZIMMER = dict(titel=("Прихо́жая", "Flur"), praep="в", hin=("Я иду́ в прихо́жую.", "Ich gehe in den Flur."),
              laden="Die Schuhe werden geputzt …", farbe="#8a9a72", nebenan=["stolovaya", "kukhnya", "gostinaya"],
              hinweis="Schau dich im Flur um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("dver", "дверь", "die Tür", "f", "Дверь в ко́мнату откры́та.", "Die Tür zum Zimmer ist offen.", "в ко́мнату – Akkusativ, denn wohin führt sie? Endung -а → -у. дверь ist weiblich: откры́та."),
    ("vkhodnaya_dver", "входна́я дверь", "die Haustür", "f", "Закро́й, пожа́луйста, входну́ю дверь.", "Mach bitte die Haustür zu.", "входну́ю дверь – Akkusativ, denn was? Weibliches Adjektiv: -ая → -ую, дверь bleibt. входно́й kommt von вход – Eingang."),
    ("lestnitsa", "ле́стница", "die Treppe", "f", "Спа́льня наверху́, нале́во по ле́стнице.", "Das Schlafzimmer ist oben, die Treppe hinauf links.", "по ле́стнице – Dativ, denn по (entlang, über) verlangt ihn. Endung -а → -е."),
    ("veshalka", "ве́шалка", "die Garderobe", "f", "Пове́сь ку́ртку на ве́шалку.", "Häng die Jacke an die Garderobe.", "на ве́шалку – Akkusativ, denn wohin? Endung -а → -у."),
    ("zontik", "зо́нтик", "der Regenschirm", "m", "Возьми́ зо́нтик, на у́лице дождь.", "Nimm den Schirm mit, draußen regnet es.", "зо́нтик – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ. Auch: зонт."),
    ("palto", "пальто́", "der Mantel", "n", "Па́па снима́ет пальто́.", "Papa zieht den Mantel aus.", "пальто́ – Akkusativ, denn was? Das Wort ändert sich nie. Es ist sächlich: моё пальто́."),
    ("kurtka", "ку́ртка", "die Jacke", "f", "Ма́ша надева́ет ку́ртку.", "Mascha zieht die Jacke an.", "ку́ртку – Akkusativ, denn was? Endung -а → -у. надева́ть – etwas anziehen."),
    ("shapka", "ша́пка", "die Mütze", "f", "Зимо́й я всегда́ ношу́ ша́пку.", "Im Winter trage ich immer eine Mütze.", "ша́пку – Akkusativ, denn was? Endung -а → -у. зимо́й – Instrumental der Zeit."),
    ("sharf", "шарф", "der Schal", "m", "Наде́нь тёплый шарф!", "Zieh einen warmen Schal an!", "тёплый шарф – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ. наде́нь – Befehlsform von наде́ть."),
    ("perchatki", "перча́тки", "die Handschuhe", "pl", "Где мои́ перча́тки?", "Wo sind meine Handschuhe?", "перча́тки – Mehrzahl. Einer davon: перча́тка."),
    ("botinki", "боти́нки", "die Schuhe (feste)", "pl", "Сними́ боти́нки, пожа́луйста.", "Zieh bitte die Schuhe aus.", "боти́нки – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ."),
    ("sapogi", "сапоги́", "die Stiefel", "pl", "В дождь Ко́ля надева́ет сапоги́.", "Bei Regen zieht Kolja die Stiefel an.", "сапоги́ – Akkusativ Mehrzahl, denn was? в дождь – bei Regen (Akkusativ)."),
    ("zerkalo", "зе́ркало", "der Spiegel", "n", "Пе́ред вы́ходом я смотрю́сь в зе́ркало.", "Bevor ich gehe, schaue ich in den Spiegel.", "пе́ред вы́ходом – Instrumental, denn пе́ред verlangt ihn. в зе́ркало – Akkusativ, denn wohin schaue ich?"),
    ("klyuchi", "ключи́", "die Schlüssel", "pl", "Ключи́ лежа́т в ми́ске на комо́де.", "Die Schlüssel liegen in der Schale auf der Kommode.", "в ми́ске, на комо́де – Präpositiv, denn wo? Einzahl: ключ."),
    ("sumka", "су́мка", "die Tasche", "f", "В су́мке лежи́т кошелёк.", "In der Tasche liegt der Geldbeutel.", "в су́мке – Präpositiv, denn wo? Endung -а → -е."),
    ("kovrik", "ко́врик", "die Fußmatte", "m", "Вы́три но́ги о ко́врик!", "Tritt dir die Füße auf der Matte ab!", "о ко́врик – Akkusativ, denn о bedeutet hier „an etwas reiben“. но́ги – Füße (Beine)."),
    ("pismo", "письмо́", "der Brief", "n", "Почтальо́н принёс письмо́.", "Der Briefträger hat einen Brief gebracht.", "письмо́ – Akkusativ, denn was? Sächlich: wie im Nominativ."),
    ("domofon", "домофо́н", "die Gegensprechanlage", "m", "Кто́-то звони́т в домофо́н.", "Jemand klingelt an der Gegensprechanlage.", "в домофо́н – Akkusativ: звони́ть в + Akkusativ heißt „an etwas klingeln“."),
]

U = [
    ("stena", "стена́", "die Wand", "f", "На стене́ вися́т фотогра́фии.", "An der Wand hängen Fotos.", "на стене́ – Präpositiv, denn wo? Endung -а́ → -е́."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Под потолко́м виси́т ла́мпа.", "Unter der Decke hängt eine Lampe.", "под потолко́м – Instrumental, denn под bei „wo?“. Das о fällt aus: потоло́к → потолко́м."),
    ("pol", "пол", "der Fußboden", "m", "На полу́ лежи́т мяч.", "Auf dem Boden liegt ein Ball.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "пли́нтус ist männlich: бе́лый."),
    ("okno", "окно́", "das Fenster", "n", "Ба́бушка смо́трит в окно́.", "Oma schaut aus dem Fenster.", "в окно́ – Akkusativ, denn wohin? Auf Russisch schaut man „ins Fenster“."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Кот лю́бит сиде́ть на подоко́ннике.", "Der Kater sitzt gern auf der Fensterbank.", "на подоко́ннике – Präpositiv, denn wo? Endung -е."),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Ве́чером мы закрыва́ем што́ры.", "Abends ziehen wir die Vorhänge zu.", "што́ры – Akkusativ Mehrzahl, denn was? ве́чером – abends."),
    ("karniz", "карни́з", "die Gardinenstange", "m", "Што́ры вися́т на карни́зе.", "Die Vorhänge hängen an der Stange.", "на карни́зе – Präpositiv, denn wo?"),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Перча́тки су́шатся на батаре́е.", "Die Handschuhe trocknen auf dem Heizkörper.", "на батаре́е – Präpositiv, denn wo? Endung -я → -е."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель ря́дом с две́рью.", "Der Lichtschalter ist neben der Tür.", "ря́дом с две́рью – Instrumental, denn ря́дом с verlangt ihn."),
    ("svetilnik", "свети́льник", "die Deckenlampe", "m", "В прихо́жей гори́т свети́льник.", "Im Flur brennt die Deckenlampe.", "в прихо́жей – Präpositiv, denn wo? прихо́жая wird wie ein Adjektiv gebeugt. свети́льник ist männlich."),
    ("stupenka", "ступе́нька", "die Stufe", "f", "На тре́тьей ступе́ньке сиди́т кот.", "Auf der dritten Stufe sitzt der Kater.", "на тре́тьей ступе́ньке – Präpositiv, denn wo?"),
    ("perila", "пери́ла", "das Geländer", "pl", "Держи́сь за пери́ла!", "Halt dich am Geländer fest!", "за пери́ла – Akkusativ, denn держа́ться за verlangt ihn. пери́ла gibt es nur in der Mehrzahl."),
    ("banketka", "банке́тка", "die Sitzbank", "f", "Я сижу́ на банке́тке и надева́ю боти́нки.", "Ich sitze auf der Bank und ziehe die Schuhe an.", "на банке́тке – Präpositiv, denn wo? Endung -а → -е."),
    ("tapochki", "та́почки", "die Hausschuhe", "pl", "До́ма все хо́дят в та́почках.", "Zu Hause gehen alle in Hausschuhen.", "в та́почках – Präpositiv Mehrzahl, denn in was? Endung -ах."),
    ("korobka", "коро́бка", "die Schachtel", "f", "Коро́бка стои́т на по́лке.", "Die Schachtel steht auf der Ablage.", "на по́лке – Präpositiv, denn wo? Endung -а → -е."),
    ("komod", "комо́д", "die Kommode", "m", "Письмо́ лежи́т на комо́де.", "Der Brief liegt auf der Kommode.", "на комо́де – Präpositiv, denn wo? Endung -е."),
    ("yashchik", "я́щик", "die Schublade", "m", "Перча́тки лежа́т в я́щике.", "Die Handschuhe liegen in der Schublade.", "в я́щике – Präpositiv, denn wo? Endung -е."),
    ("vaza", "ва́за", "die Vase", "f", "Цветы́ стоя́т в ва́зе.", "Die Blumen stehen in der Vase.", "в ва́зе – Präpositiv, denn wo? Endung -а → -е."),
    ("tsvetok", "цветы́", "die Blumen", "pl", "Ма́ма лю́бит жёлтые цветы́.", "Mama mag gelbe Blumen.", "жёлтые цветы́ – Akkusativ Mehrzahl, denn was? Einzahl: цвето́к."),
    ("klyuchnitsa", "ключни́ца", "das Schlüsselbrett", "f", "Ключи́ вися́т в ключни́це.", "Die Schlüssel hängen am Schlüsselbrett.", "в ключни́це – Präpositiv, denn wo? Endung -а → -е."),
    ("podstavka", "подста́вка для зонто́в", "der Schirmständer", "f", "Зо́нтики стоя́т в подста́вке.", "Die Schirme stehen im Ständer.", "для зонто́в – Genitiv, denn для (für) verlangt ihn. в подста́вке – Präpositiv."),
    ("dorozhka", "доро́жка", "der Läufer (Teppich)", "f", "Доро́жка лежи́т посреди́ прихо́жей.", "Der Läufer liegt mitten im Flur.", "посреди́ прихо́жей – Genitiv, denn посреди́ (mitten in) verlangt ihn."),
    ("chasy", "часы́", "die Uhr", "pl", "Ста́рые часы́ бьют шесть раз.", "Die alte Uhr schlägt sechsmal.", "часы́ gibt es als Uhr nur in der Mehrzahl: ста́рые часы́ бьют."),
    ("rastenie", "расте́ние", "die Zimmerpflanze", "n", "Расте́ние стои́т у две́ри.", "Die Pflanze steht bei der Tür.", "у две́ри – Genitiv, denn у (bei) verlangt ihn: дверь → две́ри."),
    ("fotografiya", "фотогра́фия", "das Foto", "f", "На фотогра́фии вся семья́.", "Auf dem Foto ist die ganze Familie.", "на фотогра́фии – Präpositiv, denn wo? Wörter auf -ия bekommen -ии."),
    ("risunok", "рису́нок", "die Kinderzeichnung", "m", "Ко́ля показа́л свой рису́нок.", "Kolja hat seine Zeichnung gezeigt.", "свой рису́нок – Akkusativ, denn was? свой = sein eigen."),
    ("kartina", "карти́на", "das Bild", "f", "На карти́не на́ша да́ча.", "Auf dem Bild ist unsere Datscha.", "на карти́не – Präpositiv, denn wo? Endung -а → -е."),
    ("samokat", "самока́т", "der Roller", "m", "Ко́ля е́здит на самока́те.", "Kolja fährt Roller.", "на самока́те – Präpositiv, denn womit man fährt, steht mit на."),
    ("myach", "мяч", "der Ball", "m", "Мяч кати́тся по полу́.", "Der Ball rollt über den Boden.", "по полу́ – Dativ, denn по (über … hin) verlangt ihn: пол → полу́."),
    ("kot", "кот", "der Kater", "m", "Кота́ зову́т Ба́рсик.", "Der Kater heißt Barsik.", "кота́ – Akkusativ, denn wen (nennt man so)? Lebewesen: wie im Genitiv."),
    ("mama", "ма́ма", "die Mama", "f", "Ма́му зову́т Ве́ра.", "Die Mama heißt Wera.", "ма́му – Akkusativ, denn wen (nennt man so)? Endung -а → -у."),
    ("kolya", "ма́льчик", "der Junge", "m", "Э́того ма́льчика зову́т Ко́ля.", "Dieser Junge heißt Kolja.", "ма́льчика – Akkusativ, denn wen? Lebewesen männlich: wie im Genitiv."),
]

VERA = dict(name="Ве́ра", stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66")
RAUM = dict(
    helligkeit=1.5,
    start=dict(x=2.3, z=-0.6, dreh=0.6, neig=-0.2),
    orte=[dict(ru="Вся прихо́жая", de="ganzer Flur"), dict(ru="Входна́я дверь", de="Haustür", x=2.0, z=-2.0, dreh=pi, neig=-0.1),
          dict(ru="Ве́шалка", de="Garderobe", x=1.8, z=-1.9, dreh=pi / 2, neig=-0.12), dict(ru="Зе́ркало и комо́д", de="Spiegel und Kommode", x=1.6, z=-3.2, dreh=pi / 2, neig=-0.2),
          dict(ru="Ле́стница", de="Treppe", x=1.1, z=-1.6, dreh=-pi / 2, neig=0.0)],
    spiegel=[2.0, 1.4, -2.2],
    grenzen=[0.6, -4.05, 2.7, -0.3],
    figuren=dict(
        mama=dict(VERA, x=2.45, z=-3.6, ry=-0.6),
        kolya=dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, x=0.28, z=-1.45, ry=pi / 2, sitzt=True, beine=True),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", x=1.8, z=-2.5, ry=0, weg=True),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, x=1.2, z=-2.2, ry=0, weg=True),
        babushka=dict(name="Ни́на Петро́вна", stimme="weiblich", frau=True, haar="#c9c4bc", oben="#8a6f9a", hose="#5a4a58", x=2.0, z=-1.0, ry=pi, weg=True)),
)

GESCHICHTEN = [
    dict(id="babushka", ru="Ба́бушка прие́хала!", de="Oma ist da!", zeichen="👵", thema="Ankommen und begrüßen: входи́ть, приезжа́ть",
         szenen=[
             dict(ru="Ве́чером в прихо́жей ти́хо.", de="Am Abend ist es still im Flur.", licht="abend", blick="chasy", figuren=dict(mama=dict(x=2.45, z=-3.6, ry=-0.6), kolya=dict(weg=True))),
             dict(ru="Вдруг звони́т домофо́н.", de="Plötzlich klingelt die Gegensprechanlage.", blick="domofon"),
             dict(ru="Кто там?", de="Wer ist da?", wer="mama", figuren=dict(mama=dict(x=2.5, z=-0.85, ry=0.1))),
             dict(ru="Э́то я, ба́бушка! Открыва́йте!", de="Ich bin's, Oma! Macht auf!", blick="domofon"),
             dict(ru="Ма́ма открыва́ет входну́ю дверь.", de="Mama öffnet die Haustür.", blick="vkhodnaya_dver", figuren=dict(mama=dict(x=1.15, z=-0.9, ry=1.0))),
             dict(ru="Ба́бушка вхо́дит в прихо́жую.", de="Oma kommt in den Flur herein.", blick="vkhodnaya_dver", figuren=dict(babushka=dict(x=2.0, z=-0.6, ry=pi + 0.2, weg=False))),
             dict(ru="Ко́ля, смотри́, кто прие́хал!", de="Kolja, schau, wer gekommen ist!", wer="mama", figuren=dict(mama=dict(x=1.15, z=-0.9, ry=pi * 0.85))),
             dict(ru="Ко́ля бежи́т в прихо́жую и обнима́ет ба́бушку.", de="Kolja rennt in den Flur und umarmt Oma.", blick="veshalka", figuren=dict(babushka=dict(x=0.95, z=-1.75, ry=pi / 2, weg=False), kolya=dict(x=1.05, z=-2.12, ry=pi / 3, sitzt=False, podest=0.32, weg=False), mama=dict(x=2.55, z=-0.9, ry=pi + 0.6))),
             dict(ru="Ба́бушка снима́ет пальто́ и ша́пку.", de="Oma zieht Mantel und Mütze aus.", blick="veshalka", figuren=dict(babushka=dict(x=0.8, z=-1.75, ry=pi / 2, weg=False))),
             dict(ru="Ба́бушка, а где пиро́г?", de="Oma, und wo ist der Kuchen?", wer="kolya", figuren=dict(kolya=dict(x=1.7, z=-2.2, ry=-1.3, sitzt=False, podest=0, weg=False))),
             dict(ru="Ой! Пиро́г я забы́ла до́ма.", de="Oh! Den Kuchen habe ich zu Hause vergessen.", wer="babushka"),
             dict(ru="Тогда́ приезжа́й ещё раз, с пирого́м!", de="Dann komm noch mal, mit dem Kuchen!", wer="kolya"),
         ],
         fragen=[
             ("Кто прие́хал?", "Wer ist gekommen?", ("Прие́хала ба́бушка.", "Oma ist gekommen."),
              [("Прие́хал де́душка.", "Opa ist gekommen.", "Die Stimme an der Anlage sagt selbst, wer da ist."), ("Пришёл почтальо́н.", "Der Briefträger ist gekommen.", "Der Briefträger bringt in dieser Geschichte nichts. Hör auf die Stimme an der Anlage.")]),
             ("Кто открыва́ет входну́ю дверь?", "Wer öffnet die Haustür?", ("Дверь открыва́ет ма́ма.", "Mama öffnet die Tür."),
              [("Дверь открыва́ет Ко́ля.", "Kolja öffnet die Tür.", "Kolja kommt erst später in den Flur. Lies den Satz mit открыва́ет."), ("Дверь открыва́ет ба́бушка.", "Oma öffnet die Tür.", "Oma steht noch draußen und ruft, man soll ihr aufmachen.")]),
             ("Что снима́ет ба́бушка?", "Was zieht Oma aus?", ("Она́ снима́ет пальто́ и ша́пку.", "Sie zieht Mantel und Mütze aus."),
              [("Она́ снима́ет ку́ртку и шарф.", "Sie zieht Jacke und Schal aus.", "Die Jacke und der Schal gehören anderen. Hör noch einmal auf den Satz mit снима́ет."), ("Она́ снима́ет боти́нки.", "Sie zieht die Schuhe aus.", "Von Schuhen ist nicht die Rede.")]),
             ("Где пиро́г?", "Wo ist der Kuchen?", ("Он у ба́бушки до́ма.", "Er ist bei Oma zu Hause."),
              [("Он в су́мке.", "Er ist in der Tasche.", "Oma sagt, sie hat ihn vergessen. Wo?"), ("Он на ку́хне.", "Er ist in der Küche.", "Er ist gar nicht im Haus. Denk an Omas Antwort.")]),
         ], ordnen=[2, 5, 6, 9, 11]),
    dict(id="klyuchi", ru="Где ключи́?", de="Wo sind die Schlüssel?", zeichen="🔑", thema="Weggehen und suchen: ухо́дит, в, на + Fall",
         szenen=[
             dict(ru="У́тро. Андре́й ухо́дит на рабо́ту.", de="Morgen. Andrej geht zur Arbeit.", licht="morgen", blick="vkhodnaya_dver", figuren=dict(papa=dict(x=1.45, z=-0.7, ry=pi - 0.3, weg=False), mama=dict(x=2.45, z=-3.6, ry=-0.6), kolya=dict(weg=True))),
             dict(ru="Он надева́ет ку́ртку и боти́нки.", de="Er zieht Jacke und Schuhe an.", blick="veshalka", figuren=dict(papa=dict(x=0.95, z=-1.95, ry=-pi / 2, weg=False))),
             dict(ru="Ве́ра, где мои́ ключи́?", de="Wera, wo sind meine Schlüssel?", wer="papa"),
             dict(ru="Посмотри́ на комо́де.", de="Schau auf der Kommode nach.", wer="mama", blick="komod", figuren=dict(papa=dict(x=1.1, z=-2.9, ry=-pi / 2, weg=False))),
             dict(ru="На комо́де то́лько письмо́ и цветы́.", de="Auf der Kommode sind nur ein Brief und Blumen.", blick="pismo"),
             dict(ru="А в су́мке ты смотре́л?", de="Und hast du in der Tasche nachgesehen?", wer="mama", blick="sumka"),
             dict(ru="В су́мке их то́же нет.", de="In der Tasche sind sie auch nicht.", wer="papa", figuren=dict(papa=dict(x=1.0, z=-1.35, ry=-pi / 2, weg=False))),
             dict(ru="Андре́й смо́трит под банке́тку.", de="Andrej schaut unter die Bank.", blick="banketka", figuren=dict(papa=dict(x=0.9, z=-1.7, ry=-pi / 2, sitzt=True, beine=False, podest=-0.35, weg=False))),
             dict(ru="Па́па, ты и́щешь э́то?", de="Papa, suchst du das hier?", wer="masha", figuren=dict(masha=dict(x=2.3, z=-1.6, ry=-1.2, weg=False), papa=dict(x=1.2, z=-1.7, ry=1.4, sitzt=False, podest=0, weg=False))),
             dict(ru="Где ты их взяла́?", de="Wo hast du sie her?", wer="papa"),
             dict(ru="Они́ висе́ли в ключни́це.", de="Sie hingen am Schlüsselbrett.", wer="masha", blick="klyuchnitsa"),
             dict(ru="Стра́нно… Кто их туда́ пове́сил?", de="Seltsam … Wer hat sie dahin gehängt?", wer="papa"),
             dict(ru="Ты сам, па́па!", de="Du selbst, Papa!", wer="masha"),
         ],
         fragen=[
             ("Что и́щет Андре́й?", "Was sucht Andrej?", ("Он и́щет ключи́.", "Er sucht die Schlüssel."),
              [("Он и́щет письмо́.", "Er sucht den Brief.", "Den Brief findet er zufällig. Was hat er gefragt?"), ("Он и́щет су́мку.", "Er sucht die Tasche.", "Die Tasche durchsucht er. Gesucht ist etwas anderes.")]),
             ("Что лежи́т на комо́де?", "Was liegt auf der Kommode?", ("Там письмо́ и цветы́.", "Dort sind ein Brief und Blumen."),
              [("Там ключи́ и перча́тки.", "Dort sind Schlüssel und Handschuhe.", "Gerade die Schlüssel sind nicht da."), ("Там су́мка и ша́пка.", "Dort sind Tasche und Mütze.", "Die Tasche hängt an der Garderobe. Hör den Satz mit на комо́де.")]),
             ("Где бы́ли ключи́?", "Wo waren die Schlüssel?", ("Они́ бы́ли в ключни́це.", "Sie waren am Schlüsselbrett."),
              [("Они́ бы́ли под банке́ткой.", "Sie waren unter der Bank.", "Dort hat Andrej gesucht, aber nichts gefunden."), ("Они́ бы́ли в су́мке.", "Sie waren in der Tasche.", "Andrej sagt, dort sind sie nicht.")]),
             ("Кто пове́сил туда́ ключи́?", "Wer hat die Schlüssel dahin gehängt?", ("Андре́й сам.", "Andrej selbst."),
              [("Ма́ша.", "Mascha.", "Mascha hat sie gefunden, aber nicht hingehängt."), ("Ве́ра.", "Wera.", "Wera fragt nur nach der Tasche. Hör auf den letzten Satz.")]),
         ], ordnen=[1, 2, 5, 7, 9]),
    dict(id="dozhd", ru="Ко́ля идёт гуля́ть", de="Kolja geht raus", zeichen="🌧️", thema="Anziehen und hinausgehen: надева́ть, выходи́ть, заходи́ть",
         szenen=[
             dict(ru="За окно́м идёт дождь.", de="Draußen vor dem Fenster regnet es.", blick="okno", figuren=dict(kolya=dict(x=1.7, z=-2.0, ry=pi, sitzt=False, weg=False), mama=dict(x=2.45, z=-3.6, ry=-0.6))),
             dict(ru="Ко́ля хо́чет вы́йти во двор.", de="Kolja möchte in den Hof hinaus.", blick="vkhodnaya_dver"),
             dict(ru="Ма́ма, я ухожу́!", de="Mama, ich gehe!", wer="kolya"),
             dict(ru="Стой! Ты в та́почках!", de="Halt! Du hast Hausschuhe an!", wer="mama"),
             dict(ru="Ко́ля надева́ет жёлтые сапоги́.", de="Kolja zieht die gelben Stiefel an.", blick="sapogi", figuren=dict(kolya=dict(x=0.28, z=-1.8, ry=pi / 2, sitzt=True, beine=True, weg=False))),
             dict(ru="Пото́м он берёт кра́сный зо́нтик.", de="Dann nimmt er den roten Schirm.", blick="zontik", figuren=dict(kolya=dict(x=1.35, z=-0.8, ry=-pi / 2, sitzt=False, weg=False))),
             dict(ru="А ку́ртку?", de="Und die Jacke?", wer="mama"),
             dict(ru="Мне не хо́лодно.", de="Mir ist nicht kalt.", wer="kolya"),
             dict(ru="Наде́нь ку́ртку и шарф, пожа́луйста.", de="Zieh bitte Jacke und Schal an.", wer="mama"),
             dict(ru="Ко́ля выхо́дит из до́ма.", de="Kolja geht aus dem Haus.", blick="vkhodnaya_dver", figuren=dict(kolya=dict(weg=True))),
             dict(ru="Че́рез мину́ту он захо́дит обра́тно.", de="Nach einer Minute kommt er wieder herein.", blick="zontik", figuren=dict(kolya=dict(x=1.45, z=-0.8, ry=pi, sitzt=False, weg=False))),
             dict(ru="Ма́ма, а дождь уже́ ко́нчился!", de="Mama, der Regen hat schon aufgehört!", wer="kolya"),
             dict(ru="Зато́ тепе́рь ты о́чень краси́во оде́т.", de="Dafür bist du jetzt sehr hübsch angezogen.", wer="mama"),
         ],
         fragen=[
             ("Кака́я пого́да?", "Wie ist das Wetter?", ("Идёт дождь.", "Es regnet."),
              [("Идёт снег.", "Es schneit.", "Schnee kommt nicht vor. Hör den ersten Satz."), ("Све́тит со́лнце.", "Die Sonne scheint.", "Dafür bräuchte Kolja keinen Schirm.")]),
             ("Что надева́ет Ко́ля на но́ги?", "Was zieht Kolja an den Füßen an?", ("Он надева́ет сапоги́.", "Er zieht Stiefel an."),
              [("Он надева́ет боти́нки.", "Er zieht Schuhe an.", "Es regnet, da braucht man etwas Höheres."), ("Он остаётся в та́почках.", "Er bleibt in Hausschuhen.", "Das verbietet Mama. Was zieht er dann an?")]),
             ("Како́й зо́нтик берёт Ко́ля?", "Welchen Schirm nimmt Kolja?", ("Он берёт кра́сный зо́нтик.", "Er nimmt den roten Schirm."),
              [("Он берёт си́ний зо́нтик.", "Er nimmt den blauen Schirm.", "Der blaue bleibt im Ständer. Welche Farbe wird genannt?"), ("Он не берёт зо́нтик.", "Er nimmt keinen Schirm.", "Doch, im Satz mit берёт nimmt er einen.")]),
             ("Почему́ Ко́ля захо́дит обра́тно?", "Warum kommt Kolja wieder herein?", ("Дождь уже́ ко́нчился.", "Der Regen hat schon aufgehört."),
              [("Ему́ хо́лодно.", "Ihm ist kalt.", "Er sagt vorher, dass ihm nicht kalt ist."), ("Он забы́л зо́нтик.", "Er hat den Schirm vergessen.", "Den Schirm hatte er dabei. Was ruft er Mama zu?")]),
         ], ordnen=[3, 5, 6, 10, 11]),
]

AUFTRAG = dict(stufe="Hilf im Flur", titel="По́мощь в прихо́жей", text="Wera bittet dich um Hilfe. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Закро́й, пожа́луйста, входну́ю дверь!", de="Mach bitte die Haustür zu!", ziel="vkhodnaya_dver", hinweis="Sie ist aus dunklem Holz und hat ein kleines Fenster oben.", danach=("Спаси́бо! Тепе́рь не ду́ет.", "Danke! Jetzt zieht es nicht mehr."), falsch=dict(dver="Das ist eine Zimmertür. Die Haustür führt nach draußen: входна́я.")),
    dict(ru="Пове́сь плащ на ве́шалку.", de="Häng den Regenmantel an die Garderobe.", ziel="veshalka", hinweis="на ве́шалку – Akkusativ, denn wohin?", danach=("Тепе́рь плащ виси́т на ве́шалке.", "Jetzt hängt der Mantel an der Garderobe."), falsch=dict(klyuchnitsa="Am Schlüsselbrett hängen nur Schlüssel.")),
    dict(ru="Возьми́ зо́нтик, идёт дождь.", de="Nimm den Schirm, es regnet.", ziel="zontik", hinweis="Er steckt im Ständer neben der Haustür.", danach=("Молоде́ц! Не промо́кнешь.", "Gut gemacht! Du wirst nicht nass."), falsch=dict(podstavka="Das ist der Schirmständer. Nimm den Schirm selbst.")),
    dict(ru="Наде́нь ша́пку, там хо́лодно.", de="Setz die Mütze auf, draußen ist es kalt.", ziel="shapka", hinweis="Sie liegt oben auf der Ablage.", danach=("Тепе́рь у́ши в тепле́.", "Jetzt sind die Ohren warm."), falsch=dict(sharf="шарф ist der Schal. Die Mütze setzt man auf den Kopf.")),
    dict(ru="Ко́ля, наде́нь сапоги́!", de="Kolja, zieh die Stiefel an!", ziel="sapogi", hinweis="Die hohen gelben unter der Bank.", danach=("Тепе́рь мо́жно гуля́ть по лу́жам.", "Jetzt kann man durch die Pfützen laufen."), falsch=dict(botinki="боти́нки sind die niedrigen Schuhe. Bei Regen braucht man Stiefel.", tapochki="та́почки sind Hausschuhe, die bleiben drin.")),
    dict(ru="Где ключи́? Дай мне, пожа́луйста, ключи́.", de="Wo sind die Schlüssel? Gib mir bitte die Schlüssel.", ziel="klyuchi", hinweis="Sie hängen am Brett oder liegen in der Schale.", danach=("Спаси́бо, что нашли́!", "Danke, dass du sie gefunden hast!"), falsch=dict(klyuchnitsa="Das ist das Brett. Die Schlüssel hängen daran.")),
    dict(ru="Посмотри́сь в зе́ркало!", de="Schau dich im Spiegel an!", ziel="zerkalo", hinweis="Über der Kommode.", danach=("Отли́чно вы́глядишь!", "Du siehst prima aus!"), falsch=dict(okno="Das ist das Fenster. Du sollst dich selbst sehen.")),
    dict(ru="Вы́три но́ги о ко́врик!", de="Tritt dir die Füße auf der Matte ab!", ziel="kovrik", hinweis="Er liegt gleich hinter der Haustür.", danach=("Вот тепе́рь чи́сто.", "So, jetzt ist es sauber."), falsch=dict(dorozhka="Das ist der Läufer. Die Matte liegt an der Haustür.")),
    dict(ru="Звоня́т! Отве́ть по домофо́ну.", de="Es klingelt! Antworte über die Gegensprechanlage.", ziel="domofon", hinweis="Ein weißer Kasten mit Hörer neben der Haustür.", danach=("Алло́! Кто там?", "Hallo! Wer ist da?"), falsch=dict(vyklyuchatel="Das ist der Lichtschalter. Gesucht ist der Kasten mit dem Hörer.")),
    dict(ru="Принеси́ мне письмо́, пожа́луйста.", de="Bring mir bitte den Brief.", ziel="pismo", hinweis="Er liegt auf der Kommode.", danach=("О, э́то от ба́бушки!", "Oh, der ist von Oma!"), falsch=dict(fotografiya="Das ist ein Foto, kein Brief.")),
    dict(ru="Сади́сь на банке́тку и сними́ боти́нки.", de="Setz dich auf die Bank und zieh die Schuhe aus.", ziel="banketka", hinweis="на банке́тку – Akkusativ, denn wohin?", danach=("Так удо́бнее!", "So ist es bequemer!"), falsch=dict(stupenka="Die Stufe ist zum Steigen, setz dich auf die Bank.")),
    dict(ru="Держи́сь за пери́ла!", de="Halt dich am Geländer fest!", ziel="perila", hinweis="Es ist an der Treppe.", danach=("Осторо́жно на ле́стнице!", "Vorsicht auf der Treppe!"), falsch=dict(lestnitsa="ле́стница ist die ganze Treppe. Zum Festhalten ist das Geländer.")),
    dict(ru="Включи́, пожа́луйста, свет.", de="Schalte bitte das Licht ein.", ziel="vyklyuchatel", hinweis="Neben der Haustür.", danach=("Тепе́рь всё ви́дно.", "Jetzt sieht man alles."), falsch=dict(svetilnik="Das ist die Lampe an der Decke. Einschalten tut man sie am Schalter.", domofon="Das ist die Gegensprechanlage.")),
    dict(ru="Где твой самока́т? Убери́ его́!", de="Wo ist dein Roller? Räum ihn weg!", ziel="samokat", hinweis="Er lehnt an der Treppe.", danach=("Хорошо́, ма́ма!", "Gut, Mama!"), falsch=dict(myach="мяч ist der Ball. Der Roller hat zwei Räder.")),
    dict(ru="Где Ба́рсик? Не наступи́ на кота́!", de="Wo ist Barsik? Tritt nicht auf den Kater!", ziel="kot", hinweis="Er sitzt auf einer Stufe.", danach=("Мя́у!", "Miau!"), falsch=dict(stupenka="Fast: Auf der Stufe sitzt jemand. Tippe ihn an.")),
    dict(ru="Подними́сь наве́рх по ле́стнице.", de="Geh die Treppe hinauf.", ziel="lestnitsa", hinweis="Sie führt nach oben.", danach=("Наверху́ спа́льни.", "Oben sind die Schlafzimmer."), falsch=dict(perila="пери́ла ist nur das Geländer. Gesucht ist die ganze Treppe.")),
])

REGEL_NADET = ("<p><b>надева́ть</b> (anziehen) und <b>снима́ть</b> (ausziehen) stehen mit dem <b>Akkusativ</b>: was ziehe ich an?</p>"
               "<table><tr><th>Nominativ</th><th>Akkusativ</th></tr><tr><td>ку́ртка</td><td><b>ку́ртку</b></td></tr><tr><td>ша́пка</td><td><b>ша́пку</b></td></tr>"
               "<tr><td>шарф</td><td><b>шарф</b></td></tr><tr><td>пальто́</td><td><b>пальто́</b></td></tr><tr><td>боти́нки</td><td><b>боти́нки</b></td></tr></table>"
               "<p><b>Vorsilben beim Gehen:</b> <b>при-</b> ankommen (прихо́дит), <b>у-</b> weggehen (ухо́дит), <b>в-</b> hinein (вхо́дит), <b>вы-</b> hinaus (выхо́дит), <b>за-</b> kurz vorbeikommen (захо́дит).</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="nadet", titel="An, aus, rein, raus", zeichen="🚪", art="luecke", regel=REGEL_NADET, runde=8, aufgaben=[
        _l("На у́лице хо́лодно. Наде́нь …!", "Draußen ist es kalt. Setz die Mütze auf!", "ша́пку", "наде́нь что? – Akkusativ, denn was? Endung -а → -у.", ("ша́пка", "die Mütze (Grundform)", "Das ist der Nominativ. Nach наде́нь steht der Akkusativ."), ("ша́пке", "(auf) der Mütze", "Endung -е ist der Präpositiv oder Dativ. Hier fragt man: was?"), blick="shapka"),
        _l("До́ма Ко́ля снима́ет ….", "Zu Hause zieht Kolja die Jacke aus.", "ку́ртку", "снима́ть что? – Akkusativ. Endung -а → -у.", ("ку́ртка", "die Jacke (Grundform)", "Nominativ: Er zieht die Jacke aus, sie ist nicht die, die handelt."), ("ку́ртки", "der Jacke", "Das ist der Genitiv. Gefragt ist: was zieht er aus?"), blick="kurtka"),
        _l("Ба́бушка … пальто́ и ве́шает его́ на ве́шалку.", "Oma zieht den Mantel aus und hängt ihn an die Garderobe.", "снима́ет", "Ausziehen heißt снима́ть; danach wird der Mantel aufgehängt.", ("надева́ет", "zieht an", "Wer den Mantel aufhängt, hat ihn vorher ausgezogen."), ("снима́ют", "ziehen aus (sie)", "Das ist Mehrzahl. ба́бушка ist eine Person."), blick="palto"),
        _l("Ко́ля … сапоги́ и идёт гуля́ть.", "Kolja zieht die Stiefel an und geht raus.", "надева́ет", "Vor dem Hinausgehen zieht man an: надева́ть. он → -ет.", ("снима́ет", "zieht aus", "Dann ginge er ohne Stiefel hinaus."), ("надева́ю", "ziehe an (ich)", "Das ist die Form für я."), blick="sapogi"),
        _l("В во́семь часо́в па́па … из до́ма.", "Um acht Uhr geht Papa aus dem Haus.", "выхо́дит", "из до́ма – heraus aus dem Haus: вы-. из + Genitiv.", ("вхо́дит", "geht hinein", "вхо́дить braucht в (hinein). Hier steht из до́ма."), ("захо́дит", "kommt vorbei", "за- heißt kurz hineingehen, mit в oder к. Hier steht aber из.")),
        _l("Ба́бушка … к нам в го́сти.", "Oma kommt zu uns zu Besuch.", "прихо́дит", "при- bedeutet ankommen: Oma kommt zu uns.", ("ухо́дит", "geht weg", "у- heißt weggehen. Zu Besuch kommt man an."), ("выхо́дит", "geht hinaus", "вы- heißt hinaus aus einem Raum."), blick="vkhodnaya_dver"),
        _l("До свида́ния! Я уже́ ….", "Auf Wiedersehen! Ich gehe schon.", "ухожу́", "Beim Abschied geht man weg: у-. я → -у.", ("прихожу́", "komme an", "Beim Abschied kommt man nicht an."), ("ухо́дит", "geht weg (er, sie)", "Das ist die Form für он, она́. Bei я heißt es ухожу́.")),
        _l("По доро́ге домо́й мы … в магази́н.", "Auf dem Heimweg gehen wir kurz ins Geschäft.", "захо́дим", "за- heißt: kurz vorbeigehen, auf dem Weg. мы → -им.", ("захо́дите", "kommt vorbei (ihr)", "Das ist die Form für вы."), ("захо́дят", "kommen vorbei (sie)", "Das ist die Form für они́.")),
        _l("Почтальо́н прино́сит письмо́ и бы́стро ….", "Der Briefträger bringt den Brief und geht schnell weg.", "ухо́дит", "Er ist fertig und geht wieder: у-. он → -ит.", ("вхо́дит", "geht hinein", "Er hat den Brief schon gebracht, jetzt geht er wieder."), ("ухожу́", "gehe weg (ich)", "Das ist die Form für я.")),
        _l("Я снима́ю боти́нки и надева́ю ….", "Ich ziehe die Schuhe aus und die Hausschuhe an.", "та́почки", "надева́ть что? – Akkusativ Mehrzahl, unbelebt: wie im Nominativ.", ("та́почек", "der Hausschuhe", "Das ist der Genitiv Mehrzahl. Hier fragt man: was?"), ("та́почками", "mit den Hausschuhen", "Instrumental steht nicht nach надева́ю."), blick="tapochki"),
    ]),
    dict(id="saetze", titel="Kommen und gehen", zeichen="🧩", art="bauen", runde=7,
         regel="<p>Lege den Satz aus den Wörtern. Im Flur begrüßt und verabschiedet man sich: <b>Проходи́те!</b> (Kommen Sie herein!), <b>До свида́ния!</b></p>", aufgaben=[
        dict(ru="Па́па прихо́дит домо́й в шесть часо́в.", de="Papa kommt um sechs Uhr nach Hause.", dazu=["ухо́дит"], auch=["Па́па в шесть часо́в прихо́дит домо́й.", "В шесть часо́в па́па прихо́дит домо́й."], erkl="прихо́дит – при- heißt ankommen. домо́й – nach Hause (wohin?)."),
        dict(ru="Проходи́те, пожа́луйста, в гости́ную!", de="Kommen Sie bitte weiter ins Wohnzimmer!", dazu=["гости́ной"], auch=["Пожа́луйста, проходи́те в гости́ную!"], erkl="в гости́ную – Akkusativ, denn wohin?"),
        dict(ru="Мы ухо́дим без зо́нтика.", de="Wir gehen ohne Schirm los.", dazu=["зо́нтик"], auch=["Без зо́нтика мы ухо́дим."], erkl="без зо́нтика – Genitiv, denn без (ohne) verlangt ihn."),
        dict(ru="Ко́ля выхо́дит из до́ма.", de="Kolja geht aus dem Haus.", dazu=["в"], namen=["Ко́ля"], auch=["Из до́ма выхо́дит Ко́ля."], erkl="из до́ма – Genitiv, denn из (aus) verlangt ihn."),
        dict(ru="Ба́бушка, приходи́ к нам ещё!", de="Oma, komm wieder zu uns!", dazu=["нас"], auch=["Приходи́ к нам ещё, ба́бушка!"], erkl="к нам – Dativ, denn zu wem? к verlangt den Dativ."),
        dict(ru="Я надева́ю ша́пку и шарф.", de="Ich ziehe Mütze und Schal an.", dazu=["ша́пка"], auch=["Я надева́ю шарф и ша́пку."], erkl="ша́пку – Akkusativ, denn was? шарф bleibt gleich."),
        dict(ru="Сними́ боти́нки, пожа́луйста.", de="Zieh bitte die Schuhe aus.", dazu=["наде́нь"], auch=["Пожа́луйста, сними́ боти́нки."], erkl="сними́ – Befehlsform von снять (ausziehen). боти́нки – Akkusativ Mehrzahl."),
        dict(ru="До свида́ния, до за́втра!", de="Auf Wiedersehen, bis morgen!", dazu=["приве́т"], auch=["До за́втра, до свида́ния!"], erkl="до + Genitiv: свида́ние → свида́ния, за́втра bleibt."),
    ]),
    dict(id="paare", titel="Hallo und tschüss", zeichen="👋", art="paare", runde=3,
         regel="<p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Begrüßen und verabschieden", paare=[["Здра́вствуйте!", "Guten Tag!"], ["Приве́т!", "Hallo!"], ["До свида́ния!", "Auf Wiedersehen!"], ["Пока́!", "Tschüss!"], ["Проходи́те!", "Kommen Sie herein!"]]),
        dict(titel="Gehen mit Vorsilbe", paare=[["приходи́ть", "ankommen"], ["уходи́ть", "weggehen"], ["входи́ть", "hineingehen"], ["выходи́ть", "hinausgehen"], ["заходи́ть", "kurz vorbeikommen"]]),
        dict(titel="An und aus", paare=[["надева́ть", "anziehen"], ["снима́ть", "ausziehen"], ["ве́шать", "aufhängen"], ["брать", "nehmen"], ["открыва́ть", "öffnen"]]),
        dict(titel="Was man an die Füße zieht", paare=[["боти́нки", "Schuhe"], ["сапоги́", "Stiefel"], ["та́почки", "Hausschuhe"], ["перча́тки", "Handschuhe"]]),
    ]),
]
