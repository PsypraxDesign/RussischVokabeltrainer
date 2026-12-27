"""Esszimmer (столо́вая): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Grammatik: с + Instrumental, без + Genitiv; Trinksprüche.
Raum: werkzeuge/haus_blender/stolovaya.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py stolovaya"""
from math import pi

ZIMMER = dict(titel=("Столо́вая", "Esszimmer"), praep="в", hin=("Я иду́ в столо́вую.", "Ich gehe ins Esszimmer."),
              laden="Der Tisch wird gedeckt …", farbe="#b8705a", nebenan=["kukhnya", "gostinaya", "prikhozhaya"],
              hinweis="Schau dich im Esszimmer um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("stol_obedenny", "обе́денный стол", "der Esstisch", "m", "Вся семья́ сиди́т за обе́денным столо́м.", "Die ganze Familie sitzt am Esstisch.", "за обе́денным столо́м – Instrumental, denn за bei „wo?“ (am Tisch) verlangt ihn. стол → столо́м."),
    ("stulya", "сту́лья", "die Stühle", "pl", "Вокру́г стола́ стоя́т сту́лья.", "Um den Tisch stehen Stühle.", "вокру́г стола́ – Genitiv, denn вокру́г (um … herum) verlangt ihn. Einzahl: стул, Mehrzahl mit -ья."),
    ("lyustra", "лю́стра", "der Kronleuchter", "f", "Над столо́м виси́т лю́стра.", "Über dem Tisch hängt der Kronleuchter.", "над столо́м – Instrumental, denn над (über) bei „wo?“."),
    ("servant", "серва́нт", "das Büfett", "m", "Посу́да стои́т в серва́нте.", "Das Geschirr steht im Büfett.", "в серва́нте – Präpositiv, denn wo? Endung -е."),
    ("frukty", "фру́кты", "das Obst", "pl", "Фру́кты лежа́т в ва́зе.", "Das Obst liegt in der Schale.", "в ва́зе – Präpositiv, denn wo? фру́кты ist meist Mehrzahl."),
    ("samovar", "самова́р", "der Samowar", "m", "Мы пьём чай из самова́ра.", "Wir trinken Tee aus dem Samowar.", "из самова́ра – Genitiv, denn из (aus) verlangt ihn. Endung -а."),
    ("tort", "торт", "die Torte", "m", "Ма́ма ре́жет торт.", "Mama schneidet die Torte an.", "торт – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("svecha", "свеча́", "die Kerze", "f", "Ба́бушка зажига́ет свечу́.", "Oma zündet die Kerze an.", "свечу́ – Akkusativ, denn was? Endung -а́ → -у́."),
    ("tarelka", "таре́лка", "der Teller", "f", "На таре́лке лежи́т кусо́к то́рта.", "Auf dem Teller liegt ein Stück Torte.", "на таре́лке – Präpositiv, denn wo? кусо́к то́рта – Genitiv, denn ein Stück wovon?"),
    ("vilka", "ви́лка", "die Gabel", "f", "Ви́лка лежи́т сле́ва от таре́лки.", "Die Gabel liegt links vom Teller.", "сле́ва от таре́лки – Genitiv, denn от (von) verlangt ihn. Endung -а → -и."),
    ("nozh", "нож", "das Messer", "m", "Я ре́жу мя́со ножо́м.", "Ich schneide das Fleisch mit dem Messer.", "ножо́м – Instrumental, denn womit? Nach ж unter Betonung -о́м."),
    ("lozhka", "ло́жка", "der Löffel", "f", "Суп едя́т ло́жкой.", "Suppe isst man mit dem Löffel.", "ло́жкой – Instrumental, denn womit? Endung -а → -ой."),
    ("bokal", "бока́л", "das Weinglas", "m", "Де́душка поднима́ет бока́л.", "Opa hebt sein Glas.", "бока́л – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("chashka", "ча́шка", "die Tasse", "f", "Вот ча́шка ча́ю.", "Hier ist eine Tasse Tee.", "ча́ю (auch ча́я) – Genitiv, denn eine Tasse wovon?"),
    ("salfetka", "салфе́тка", "die Serviette", "f", "Вы́три рот салфе́ткой.", "Wisch dir den Mund mit der Serviette ab.", "салфе́ткой – Instrumental, denn womit? Endung -а → -ой."),
    ("skatert", "ска́терть", "die Tischdecke", "f", "Ма́ма сте́лет ска́терть.", "Mama legt die Tischdecke auf.", "ска́терть – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("limon", "лимо́н", "die Zitrone", "m", "Я люблю́ чай с лимо́ном.", "Ich mag Tee mit Zitrone.", "с лимо́ном – Instrumental, denn с (mit) verlangt ihn. Endung -ом."),
    ("sakharnitsa", "са́харница", "die Zuckerdose", "f", "В са́харнице ещё есть са́хар.", "In der Zuckerdose ist noch Zucker.", "в са́харнице – Präpositiv, denn wo? Endung -а → -е."),
]

U = [
    ("stena", "стена́", "die Wand", "f", "На стене́ виси́т карти́на.", "An der Wand hängt ein Bild.", "на стене́ – Präpositiv, denn wo? Endung -а́ → -е́."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Лю́стра виси́т под потолко́м.", "Der Kronleuchter hängt unter der Decke.", "под потолко́м – Instrumental, denn под bei „wo?“."),
    ("pol", "пол", "der Fußboden", "m", "На полу́ лежи́т ковёр.", "Auf dem Boden liegt ein Teppich.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "пли́нтус ist männlich: бе́лый."),
    ("okno", "окно́", "das Fenster", "n", "Откро́й окно́, тут жа́рко.", "Mach das Fenster auf, es ist heiß hier.", "окно́ – Akkusativ, denn was? Sächlich: wie im Nominativ."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Цветы́ стоя́т на подоко́ннике.", "Die Blumen stehen auf der Fensterbank.", "на подоко́ннике – Präpositiv, denn wo?"),
    ("dver", "дверь", "die Tür", "f", "Закро́й дверь на ку́хню.", "Mach die Tür zur Küche zu.", "на ку́хню – Akkusativ, denn wohin führt sie? ку́хня steht mit на."),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Ве́чером мы закрыва́ем што́ры.", "Abends ziehen wir die Vorhänge zu.", "што́ры – Akkusativ Mehrzahl, denn was?"),
    ("karniz", "карни́з", "die Gardinenstange", "m", "Што́ры вися́т на карни́зе.", "Die Vorhänge hängen an der Stange.", "на карни́зе – Präpositiv, denn wo?"),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Зимо́й батаре́я горя́чая.", "Im Winter ist der Heizkörper heiß.", "зимо́й – Instrumental der Zeit, ohne Präposition."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у (bei) verlangt ihn."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка под карти́ной.", "Die Steckdose ist unter dem Bild.", "под карти́ной – Instrumental, denn под bei „wo?“."),
    ("kovyor", "ковёр", "der Teppich", "m", "Ковёр лежи́т под столо́м.", "Der Teppich liegt unter dem Tisch.", "под столо́м – Instrumental, denn под bei „wo?“."),
    ("kartina", "карти́на", "das Bild", "f", "На карти́не цветы́ и фру́кты.", "Auf dem Bild sind Blumen und Obst.", "на карти́не – Präpositiv, denn wo?"),
    ("portret", "портре́т", "das Porträt", "m", "На портре́те де́душка и ба́бушка.", "Auf dem Porträt sind Opa und Oma.", "на портре́те – Präpositiv, denn wo? Endung -е."),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают два часа́.", "Die Uhr zeigt zwei Uhr.", "часы́ – nur Mehrzahl. два часа́ – nach два steht der Genitiv Einzahl."),
    ("farfor", "декорати́вные таре́лки", "die Wandteller", "pl", "Декорати́вные таре́лки вися́т на стене́.", "Die Wandteller hängen an der Wand.", "на стене́ – Präpositiv, denn wo? декорати́вные ist Mehrzahl."),
    ("tsvetok", "цвето́к", "die Topfblume", "m", "Цвето́к лю́бит со́лнце.", "Die Blume mag die Sonne.", "со́лнце – Akkusativ, denn was? Sächlich: wie im Nominativ."),
    ("posuda", "посу́да", "das Geschirr", "f", "Ба́бушкина посу́да о́чень краси́вая.", "Omas Geschirr ist sehr schön.", "посу́да steht nur in der Einzahl."),
    ("stolik", "сто́лик", "das Beistelltischchen", "m", "Самова́р стои́т на сто́лике.", "Der Samowar steht auf dem Beistelltisch.", "на сто́лике – Präpositiv, denn wo? Verkleinerung von стол."),
    ("chaynik", "зава́рочный ча́йник", "die Teekanne", "m", "В ча́йнике кре́пкий чай.", "In der Kanne ist starker Tee.", "в ча́йнике – Präpositiv, denn wo? Die Kanne steht oben auf dem Samowar."),
    ("varenye", "варе́нье", "die Konfitüre", "n", "Чай с варе́ньем – э́то вку́сно.", "Tee mit Konfitüre ist lecker.", "с варе́ньем – Instrumental, denn с verlangt ihn: -ье → -ьем."),
    ("khleb", "хлеб", "das Brot", "m", "Переда́йте, пожа́луйста, хлеб.", "Reichen Sie mir bitte das Brot.", "хлеб – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("salat", "сала́т", "der Salat", "m", "Сала́т из помидо́ров и огурцо́в.", "Salat aus Tomaten und Gurken.", "из помидо́ров – Genitiv Mehrzahl, denn из verlangt ihn."),
    ("grafin", "графи́н", "der Krug mit Kompott", "m", "В графи́не компо́т.", "Im Krug ist Kompott.", "в графи́не – Präpositiv, denn wo?"),
    ("mama", "ма́ма", "die Mama", "f", "Ма́му зову́т Ве́ра.", "Die Mama heißt Wera.", "ма́му – Akkusativ, denn wen (nennt man so)?"),
    ("babushka", "ба́бушка", "die Oma", "f", "Ба́бушку зову́т Ни́на Петро́вна.", "Die Oma heißt Nina Petrowna.", "ба́бушку – Akkusativ, denn wen? Endung -а → -у."),
    ("dedushka", "де́душка", "der Opa", "m", "Де́душку зову́т Ива́н Ильи́ч.", "Der Opa heißt Iwan Iljitsch.", "де́душка endet auf -а, ist aber männlich: де́душка сказа́л."),
    ("kolya", "ма́льчик", "der Junge", "m", "Э́того ма́льчика зову́т Ко́ля.", "Dieser Junge heißt Kolja.", "ма́льчика – Akkusativ, denn wen? Lebewesen männlich: wie im Genitiv."),
]

VERA = dict(name="Ве́ра", stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66")
RAUM = dict(
    start=dict(x=0.8, z=-0.7, dreh=-0.75, neig=-0.3),
    orte=[dict(ru="Вся столо́вая", de="ganzes Zimmer"), dict(ru="Стол", de="Tisch", x=2.6, z=-0.7, dreh=0, neig=-0.4),
          dict(ru="Серва́нт", de="Büfett", x=1.5, z=-3.5, dreh=0, neig=-0.1), dict(ru="Самова́р", de="Samowar", x=3.6, z=-3.5, dreh=-0.8, neig=-0.2),
          dict(ru="Окно́", de="Fenster", x=3.2, z=-1.0, dreh=-1.2, neig=-0.1)],
    helligkeit=1.7, spiegel=[2.6, 1.4, -2.35],
    figuren=dict(
        babushka=dict(name="Ни́на Петро́вна", stimme="weiblich", frau=True, haar="#c9c4bc", oben="#8a6f9a", hose="#5a4a58", x=0.1, z=-0.75, ry=pi / 2),
        dedushka=dict(name="Ива́н Ильи́ч", stimme="maennlich", haar="#d8d5ce", oben="#7a6a4a", hose="#4a4238", x=1.3, z=-0.1, ry=pi),
        kolya=dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, x=0.1, z=-1.25, ry=pi / 2),
        mama=dict(VERA, x=0.75, z=-0.1, ry=pi),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", x=1.0, z=-3.6, ry=0.7, weg=True),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, x=4.2, z=-1.9, ry=-pi / 2, weg=True)),
)
KOLYA_SITZT = dict(x=3.1, z=-1.5, ry=pi, sitzt=True, beine=True, podest=0.08)
BABU_SITZT = dict(x=2.15, z=-3.2, ry=0, sitzt=True, beine=True)
DEDU_SITZT = dict(x=1.27, z=-2.35, ry=pi / 2, sitzt=True, beine=True)

GESCHICHTEN = [
    dict(id="yubiley", ru="Ба́бушкин юбиле́й", de="Omas Geburtstag", zeichen="🎂", thema="Feiern: за здоро́вье, ско́лько свече́й",
         szenen=[
             dict(ru="Сего́дня у ба́бушки юбиле́й.", de="Heute hat Oma ihren runden Geburtstag.", licht="abend", blick="portret", figuren=dict(mama=dict(x=3.3, z=-3.85, ry=-0.4), babushka=dict(weg=True), dedushka=DEDU_SITZT, kolya=KOLYA_SITZT)),
             dict(ru="Ма́ма ста́вит на стол большо́й торт.", de="Mama stellt eine große Torte auf den Tisch.", blick="tort", figuren=dict(mama=dict(x=1.0, z=-3.3, ry=1.2))),
             dict(ru="Ма́ша, где све́чи?", de="Mascha, wo sind die Kerzen?", wer="mama", figuren=dict(masha=dict(x=4.2, z=-2.0, ry=-pi / 2, weg=False))),
             dict(ru="Вот они́! Ско́лько ну́жно?", de="Hier sind sie! Wie viele brauchen wir?", wer="masha"),
             dict(ru="Се́мьдесят!", de="Siebzig!", wer="kolya", ort=dict(x=4.35, z=-3.3, dreh=2.5, neig=-0.18)),
             dict(ru="Тогда́ то́рта не бу́дет ви́дно.", de="Dann sieht man die Torte nicht mehr.", wer="masha", blick="tort"),
             dict(ru="Поста́вим то́лько две свечи́.", de="Stellen wir nur zwei Kerzen auf.", wer="mama", blick="svecha"),
             dict(ru="Ба́бушка вхо́дит и сади́тся за стол.", de="Oma kommt herein und setzt sich an den Tisch.", blick="babushka", figuren=dict(babushka=dict(BABU_SITZT, weg=False))),
             dict(ru="Ма́ма, за твоё здоро́вье!", de="Mama, auf deine Gesundheit!", wer="mama"),
             dict(ru="Ба́бушка задува́ет све́чи.", de="Oma bläst die Kerzen aus.", blick="babushka"),
             dict(ru="А жела́ние?", de="Und der Wunsch?", wer="kolya"),
             dict(ru="Оно́ уже́ сбыло́сь: вы все здесь.", de="Er ist schon in Erfüllung gegangen: Ihr seid alle hier.", wer="babushka", figuren=dict(babushka=BABU_SITZT)),
         ],
         fragen=[
             ("Что за пра́здник сего́дня?", "Was wird heute gefeiert?", ("У ба́бушки юбиле́й.", "Oma hat einen runden Geburtstag."),
              [("Сего́дня Но́вый год.", "Heute ist Neujahr.", "Von Neujahr steht nichts in der Geschichte. Hör den ersten Satz."), ("У де́душки юбиле́й.", "Opa hat einen runden Geburtstag.", "Wem gehören die Kerzen und der Wunsch?")]),
             ("Ско́лько свече́й поста́вят?", "Wie viele Kerzen werden aufgestellt?", ("Две свечи́.", "Zwei Kerzen."),
              [("Се́мьдесят свече́й.", "Siebzig Kerzen.", "Das war Koljas Vorschlag, aber Mama sagt etwas anderes."), ("Одну́ свечу́.", "Eine Kerze.", "Mama nennt eine andere Zahl.")]),
             ("Что де́лает ба́бушка со свеча́ми?", "Was macht Oma mit den Kerzen?", ("Она́ задува́ет све́чи.", "Sie bläst die Kerzen aus."),
              [("Она́ зажига́ет све́чи.", "Sie zündet die Kerzen an.", "Bei einer Torte macht das Geburtstagskind das Gegenteil."), ("Она́ пря́чет све́чи.", "Sie versteckt die Kerzen.", "Davon ist nicht die Rede.")]),
             ("Како́е жела́ние сбыло́сь?", "Welcher Wunsch ist in Erfüllung gegangen?", ("Все здесь.", "Alle sind hier."),
              [("Торт о́чень вку́сный.", "Die Torte ist sehr lecker.", "Die Torte hat noch niemand probiert. Was sagt Oma am Schluss?"), ("Ей подари́ли самова́р.", "Sie hat einen Samowar bekommen.", "Ein Geschenk wird nicht genannt.")]),
         ], ordnen=[2, 4, 7, 8, 10]),
    dict(id="chay", ru="Чай без са́хара", de="Tee ohne Zucker", zeichen="🫖", thema="Tee trinken: с лимо́ном, без са́хара",
         szenen=[
             dict(ru="Ве́чером все пьют чай.", de="Am Abend trinken alle Tee.", licht="abend", blick="babushka", figuren=dict(mama=dict(x=3.6, z=-3.7, ry=-1.0), babushka=BABU_SITZT, dedushka=DEDU_SITZT, kolya=KOLYA_SITZT)),
             dict(ru="Самова́р ещё горя́чий.", de="Der Samowar ist noch heiß.", blick="samovar"),
             dict(ru="Па́па, тебе́ с са́харом?", de="Papa, für dich mit Zucker?", wer="mama", blick="sakharnitsa"),
             dict(ru="Нет-нет, я на дие́те. Без са́хара!", de="Nein, nein, ich mache Diät. Ohne Zucker!", wer="dedushka"),
             dict(ru="А с лимо́ном?", de="Und mit Zitrone?", wer="mama", blick="limon"),
             dict(ru="С лимо́ном, пожа́луйста.", de="Mit Zitrone, bitte.", wer="dedushka"),
             dict(ru="Ма́ма ста́вит пе́ред ним ча́шку ча́ю.", de="Mama stellt ihm eine Tasse Tee hin.", figuren=dict(mama=dict(x=0.8, z=-3.2, ry=0.8))),
             dict(ru="Де́душка ти́хо берёт ло́жку варе́нья.", de="Opa nimmt heimlich einen Löffel Konfitüre.", blick="varenye", figuren=dict(dedushka=dict(x=3.7, z=-3.8, ry=0.9, sitzt=False, weg=False), mama=dict(x=0.8, z=-3.2, ry=0.8))),
             dict(ru="Пото́м ещё одну́ ло́жку.", de="Dann noch einen Löffel.", blick="varenye"),
             dict(ru="Де́душка! А дие́та?", de="Opa! Und die Diät?", wer="kolya", figuren=dict(kolya=KOLYA_SITZT, dedushka=DEDU_SITZT)),
             dict(ru="Варе́нье – э́то не са́хар. Э́то фру́кты!", de="Konfitüre ist kein Zucker. Das ist Obst!", wer="dedushka"),
             dict(ru="Ох, хи́трый же ты!", de="Ach, bist du gerissen!", wer="babushka"),
         ],
         fragen=[
             ("Како́й чай хо́чет де́душка?", "Wie möchte Opa seinen Tee?", ("С лимо́ном и без са́хара.", "Mit Zitrone und ohne Zucker."),
              [("С са́харом и без лимо́на.", "Mit Zucker und ohne Zitrone.", "Er sagt, er macht Diät. Was lässt er weg?"), ("С молоко́м и с са́харом.", "Mit Milch und Zucker.", "Milch kommt nicht vor. Hör Mamas Fragen.")]),
             ("Почему́ де́душка не берёт са́хар?", "Warum nimmt Opa keinen Zucker?", ("Он на дие́те.", "Er macht Diät."),
              [("Са́хара нет.", "Es gibt keinen Zucker.", "Die Zuckerdose steht auf dem Tisch. Was sagt Opa?"), ("Он не лю́бит сла́дкое.", "Er mag nichts Süßes.", "Die Konfitüre zeigt etwas anderes.")]),
             ("Что берёт де́душка ти́хо?", "Was nimmt Opa heimlich?", ("Он берёт варе́нье.", "Er nimmt Konfitüre."),
              [("Он берёт торт.", "Er nimmt Torte.", "Von Torte ist nicht die Rede. Schau auf den Satz mit ти́хо."), ("Он берёт са́хар.", "Er nimmt Zucker.", "Den Zucker lässt er stehen. Er nimmt etwas anderes.")]),
             ("Что говори́т де́душка о варе́нье?", "Was sagt Opa über die Konfitüre?", ("Э́то фру́кты.", "Das ist Obst."),
              [("Э́то лека́рство.", "Das ist Medizin.", "Er begründet es anders. Was steht im Satz?"), ("Э́то не вку́сно.", "Das ist nicht lecker.", "Er nimmt sogar noch einen Löffel.")]),
         ], ordnen=[3, 6, 8, 10, 11]),
    dict(id="vilka", ru="Ко́ля накрыва́ет на стол", de="Kolja deckt den Tisch", zeichen="🍴", thema="Besteck: сле́ва, спра́ва",
         szenen=[
             dict(ru="Ко́ля впервы́е накрыва́ет на стол.", de="Kolja deckt zum ersten Mal den Tisch.", blick="stol_obedenny", figuren=dict(kolya=dict(x=1.0, z=-3.3, ry=1.0, sitzt=False), mama=dict(x=3.3, z=-3.85, ry=-0.4), dedushka=dict(weg=True), babushka=dict(weg=True))),
             dict(ru="Он ста́вит таре́лки на ска́терть.", de="Er stellt die Teller auf die Tischdecke.", blick="tarelka"),
             dict(ru="Ря́дом кладёт салфе́тки и ло́жки.", de="Daneben legt er Servietten und Löffel.", blick="salfetka"),
             dict(ru="Ма́ма, где лежи́т ви́лка?", de="Mama, wo liegt die Gabel?", wer="kolya"),
             dict(ru="Ви́лка сле́ва, а нож спра́ва.", de="Die Gabel links und das Messer rechts.", wer="mama", blick="vilka", ort=dict(x=2.1, z=-0.95, dreh=0, neig=-0.7, zeige=[1.88, 0.77, -2.13, 1.98, 0.8, -1.87])),
             dict(ru="Ко́ля до́лго ду́мает.", de="Kolja denkt lange nach.", blick="kolya"),
             dict(ru="А где у меня́ сле́ва?", de="Und wo ist bei mir links?", wer="kolya"),
             dict(ru="Там, где бьётся се́рдце.", de="Da, wo das Herz schlägt.", wer="mama"),
             dict(ru="Пото́м все садя́тся за стол.", de="Dann setzen sich alle an den Tisch.", blick="babushka", figuren=dict(dedushka=DEDU_SITZT, babushka=dict(BABU_SITZT), kolya=KOLYA_SITZT)),
             dict(ru="Пе́ред ка́ждым лежи́т то́лько ло́жка.", de="Vor jedem liegt nur ein Löffel.", blick="lozhka"),
             dict(ru="А чем мне есть котле́ту?", de="Und womit soll ich die Frikadelle essen?", wer="dedushka"),
             dict(ru="Ло́жкой! Э́то но́вая мо́да.", de="Mit dem Löffel! Das ist die neue Mode.", wer="kolya"),
         ],
         fragen=[
             ("Что де́лает Ко́ля?", "Was macht Kolja?", ("Он накрыва́ет на стол.", "Er deckt den Tisch."),
              [("Он мо́ет посу́ду.", "Er spült Geschirr.", "Nichts wird gespült. Hör den ersten Satz."), ("Он ест котле́ту.", "Er isst eine Frikadelle.", "Die Frikadelle essen will jemand anderes.")]),
             ("Где должна́ быть ви́лка?", "Wo soll die Gabel liegen?", ("Ви́лка сле́ва.", "Die Gabel links."),
              [("Ви́лка спра́ва.", "Die Gabel rechts.", "Rechts liegt etwas anderes. Hör Mamas Satz genau."), ("Ви́лка на таре́лке.", "Die Gabel auf dem Teller.", "Mama nennt eine Seite.")]),
             ("Что лежи́т пе́ред ка́ждым?", "Was liegt vor jedem?", ("Пе́ред ка́ждым лежи́т то́лько ло́жка.", "Vor jedem liegt nur ein Löffel."),
              [("Пе́ред ка́ждым лежи́т то́лько ви́лка.", "Vor jedem liegt nur eine Gabel.", "Die Frage nach der Gabel kam, aber hingelegt hat er etwas anderes."), ("Пе́ред ка́ждым лежи́т нож.", "Vor jedem liegt ein Messer.", "Lies den Satz mit то́лько.")]),
             ("Чем де́душка бу́дет есть котле́ту?", "Womit wird Opa die Frikadelle essen?", ("Ло́жкой.", "Mit dem Löffel."),
              [("Ви́лкой.", "Mit der Gabel.", "Die gibt es am Tisch nicht. Was antwortet Kolja?"), ("Рука́ми.", "Mit den Händen.", "Kolja nennt ein Besteckteil.")]),
         ], ordnen=[1, 2, 5, 9, 11]),
]

AUFTRAG = dict(stufe="Zu Tisch!", titel="За столо́м", text="Die Familie isst. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Переда́й мне, пожа́луйста, хлеб.", de="Reich mir bitte das Brot.", ziel="khleb", hinweis="Es liegt im Korb auf dem Tisch.", danach=("Спаси́бо большо́е!", "Vielen Dank!"), falsch=dict(tort="Das ist die Torte. Brot liegt im Korb.")),
    dict(ru="Нали́й чай из самова́ра.", de="Schenk Tee aus dem Samowar ein.", ziel="samovar", hinweis="Er steht in der Ecke auf dem Tischchen.", danach=("Как па́хнет ча́ем!", "Wie es nach Tee duftet!"), falsch=dict(chaynik="Das ist die Teekanne oben drauf. Gefragt ist der ganze Samowar.", grafin="Im Krug ist Kompott, kein Tee.")),
    dict(ru="Отре́жь мне кусо́к то́рта.", de="Schneid mir ein Stück Torte ab.", ziel="tort", hinweis="Sie steht in der Mitte des Tisches.", danach=("Како́й краси́вый кусо́к!", "Was für ein schönes Stück!"), falsch=dict(khleb="Das ist das Brot.")),
    dict(ru="Зажги́ свечу́.", de="Zünde eine Kerze an.", ziel="svecha", hinweis="Auf dem Tisch stehen zwei.", danach=("Тепе́рь ую́тно.", "Jetzt ist es gemütlich."), falsch=dict(lyustra="лю́стра ist der Kronleuchter an der Decke. Gesucht ist die Kerze.")),
    dict(ru="Возьми́ ви́лку.", de="Nimm die Gabel.", ziel="vilka", hinweis="Sie liegt links neben dem Teller.", danach=("А тепе́рь мо́жно есть.", "Und jetzt kann man essen."), falsch=dict(nozh="нож ist das Messer. Die Gabel hat Zinken.", lozhka="ло́жка ist der Löffel.")),
    dict(ru="Дай мне, пожа́луйста, нож.", de="Gib mir bitte das Messer.", ziel="nozh", hinweis="Es liegt rechts neben dem Teller.", danach=("Осторо́жно, о́стрый!", "Vorsicht, scharf!"), falsch=dict(vilka="ви́лка ist die Gabel.")),
    dict(ru="Положи́ са́хар в чай. Где са́харница?", de="Tu Zucker in den Tee. Wo ist die Zuckerdose?", ziel="sakharnitsa", hinweis="Ein weißer Topf mit zwei Henkeln.", danach=("Две ло́жки, пожа́луйста.", "Zwei Löffel, bitte."), falsch=dict(varenye="Das ist die Konfitüre.")),
    dict(ru="Поре́жь лимо́н.", de="Schneid die Zitrone auf.", ziel="limon", hinweis="Sie liegt auf einem Tellerchen.", danach=("Чай с лимо́ном – кла́ссика!", "Tee mit Zitrone – ein Klassiker!"), falsch=dict(frukty="Das sind die anderen Früchte in der Schale.")),
    dict(ru="Возьми́ я́блоко из фрукто́вой ва́зы.", de="Nimm einen Apfel aus der Obstschale.", ziel="frukty", hinweis="Die blaue Schale auf dem Tisch.", danach=("Прия́тного аппети́та!", "Guten Appetit!"), falsch=dict(salat="Das ist der Salat.")),
    dict(ru="Вы́три рот салфе́ткой.", de="Wisch dir den Mund mit der Serviette ab.", ziel="salfetka", hinweis="Sie liegt links neben dem Teller.", danach=("Вот тепе́рь хорошо́.", "So ist es gut."), falsch=dict(skatert="Bloß nicht mit der Tischdecke!")),
    dict(ru="Расстели́ ска́терть.", de="Leg die Tischdecke auf.", ziel="skatert", hinweis="Sie liegt auf dem Tisch.", danach=("Как наря́дно!", "Wie festlich!"), falsch=dict(salfetka="Die Serviette ist klein. Gesucht ist die große Decke.")),
    dict(ru="Доста́нь ча́шки из серва́нта.", de="Hol Tassen aus dem Büfett.", ziel="servant", hinweis="Der große Schrank mit den Tellern.", danach=("Э́то ба́бушкин серви́з.", "Das ist Omas Service."), falsch=dict(posuda="Das ist das Geschirr. Gefragt ist der Schrank, aus dem man es holt.")),
    dict(ru="Подними́ бока́л! За здоро́вье!", de="Heb das Glas! Auf die Gesundheit!", ziel="bokal", hinweis="Ein Glas mit langem Stiel.", danach=("Ура́!", "Hurra!"), falsch=dict(chashka="ча́шка ist die Tasse.")),
    dict(ru="Сади́сь на стул.", de="Setz dich auf den Stuhl.", ziel="stulya", hinweis="Ein freier Stuhl am Tisch.", danach=("Вот так, хорошо́!", "So, gut!"), falsch=dict(kovyor="Auf dem Teppich sitzt man nicht beim Essen.")),
    dict(ru="Откро́й окно́, пожа́луйста, тут жа́рко.", de="Mach bitte das Fenster auf, es ist heiß hier.", ziel="okno", hinweis="Es ist an der rechten Wand.", danach=("Све́жий во́здух!", "Frische Luft!"), falsch=dict(shtory="Das sind die Vorhänge. Öffne das Fenster selbst.")),
    dict(ru="Ско́лько вре́мени? Посмотри́ на часы́.", de="Wie spät ist es? Schau auf die Uhr.", ziel="chasy", hinweis="Sie hängt an der linken Wand.", danach=("Уже́ два часа́.", "Es ist schon zwei Uhr."), falsch=dict(farfor="Das sind die Wandteller.")),
])

REGEL_S = ("<p><b>с</b> (mit) + <b>Instrumental</b>: чай <b>с</b> лимо́н<b>ом</b>. <b>без</b> (ohne) + <b>Genitiv</b>: чай <b>без</b> са́хар<b>а</b>.</p>"
           "<table><tr><th>Grundform</th><th>с …</th><th>без …</th></tr><tr><td>лимо́н</td><td>с лимо́ном</td><td>без лимо́на</td></tr><tr><td>молоко́</td><td>с молоко́м</td><td>без молока́</td></tr>"
           "<tr><td>соль</td><td>с со́лью</td><td>без со́ли</td></tr><tr><td>варе́нье</td><td>с варе́ньем</td><td>без варе́нья</td></tr><tr><td>я́блоки</td><td>с я́блоками</td><td>без я́блок</td></tr></table>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="sbez", titel="Mit oder ohne", zeichen="☕", art="luecke", regel=REGEL_S, runde=8, aufgaben=[
        _l("Я пью чай с ….", "Ich trinke Tee mit Zitrone.", "лимо́ном", "с + Instrumental: лимо́н → лимо́ном.", ("лимо́на", "der Zitrone", "Das ist der Genitiv, der steht nach без. Nach с: Instrumental."), ("лимо́н", "die Zitrone", "Nominativ. Nach с muss der Instrumental stehen."), blick="limon"),
        _l("Де́душка пьёт чай без ….", "Opa trinkt Tee ohne Zucker.", "са́хара", "без + Genitiv: са́хар → са́хара.", ("са́харом", "mit dem Zucker", "Das ist der Instrumental, der steht nach с."), ("са́хар", "der Zucker", "Nach без steht der Genitiv."), blick="sakharnitsa"),
        _l("Мы пьём чай с ….", "Wir trinken Tee mit Konfitüre.", "варе́ньем", "с + Instrumental: варе́нье → варе́ньем.", ("варе́нья", "der Konfitüre", "Genitiv steht nach без."), ("варе́нье", "die Konfitüre", "Nach с steht der Instrumental."), blick="varenye"),
        _l("Ба́бушка пьёт ко́фе с ….", "Oma trinkt Kaffee mit Milch.", "молоко́м", "с + Instrumental: молоко́ → молоко́м.", ("молока́", "der Milch", "Genitiv steht nach без."), ("молоко́", "die Milch", "Nach с steht der Instrumental.")),
        _l("Суп без … невку́сный.", "Suppe ohne Salz schmeckt nicht.", "со́ли", "без + Genitiv: соль ist weiblich → со́ли.", ("со́лью", "mit Salz", "Das ist der Instrumental, der steht nach с."), ("соль", "das Salz", "Nach без steht der Genitiv.")),
        _l("Бутербро́д с ….", "Ein belegtes Brot mit Käse.", "сы́ром", "с + Instrumental: сыр → сы́ром.", ("сы́ра", "des Käses", "Genitiv steht nach без."), ("сыр", "der Käse", "Nach с steht der Instrumental.")),
        _l("Пиро́г с ….", "Ein Kuchen mit Äpfeln.", "я́блоками", "с + Instrumental Mehrzahl: я́блоки → я́блоками.", ("я́блок", "der Äpfel (ohne)", "Genitiv Mehrzahl steht nach без."), ("я́блоки", "die Äpfel", "Nach с steht der Instrumental: -ами.")),
        _l("Мне, пожа́луйста, сала́т без ….", "Für mich bitte Salat ohne Zwiebel.", "лу́ка", "без + Genitiv: лук → лу́ка.", ("лу́ком", "mit Zwiebel", "Das ist der Instrumental, der steht nach с."), ("лук", "die Zwiebel", "Nach без steht der Genitiv.")),
        _l("Торт без … для де́душки.", "Eine Torte ohne Nüsse für Opa.", "оре́хов", "без + Genitiv Mehrzahl: оре́х → оре́хов.", ("оре́хами", "mit Nüssen", "Das ist der Instrumental, der steht nach с."), ("оре́хи", "die Nüsse", "Nach без steht der Genitiv: -ов."), blick="tort"),
        _l("Ко́ля ест ка́шу … варе́нья.", "Kolja isst den Brei ohne Konfitüre.", "без", "Das Wort danach steht im Genitiv (варе́нья): без + Genitiv.", ("с", "mit", "с verlangt den Instrumental: с варе́ньем."), ("из", "aus", "из heißt „aus“. Hier ist gemeint: ohne.")),
    ]),
    dict(id="stol", titel="Am Tisch", zeichen="🧩", art="bauen", runde=7,
         regel="<p>Lege den Satz aus den Wörtern. Bei Tisch sagt man: <b>Прия́тного аппети́та!</b> (Guten Appetit!), <b>За ва́ше здоро́вье!</b> (Auf Ihr Wohl!)</p>", aufgaben=[
        dict(ru="За ва́ше здоро́вье, дороги́е го́сти!", de="Auf Ihr Wohl, liebe Gäste!", dazu=["здоро́вья"], auch=["Дороги́е го́сти, за ва́ше здоро́вье!"], erkl="за ва́ше здоро́вье – Akkusativ, denn за (auf etwas trinken) verlangt ihn."),
        dict(ru="Мне чай с лимо́ном, пожа́луйста.", de="Für mich bitte Tee mit Zitrone.", dazu=["лимо́на"], auch=["Пожа́луйста, мне чай с лимо́ном."], erkl="с лимо́ном – Instrumental, denn с verlangt ihn. мне – Dativ, denn wem?"),
        dict(ru="Мы пьём чай без са́хара.", de="Wir trinken Tee ohne Zucker.", dazu=["са́харом"], auch=["Чай мы пьём без са́хара."], erkl="без са́хара – Genitiv, denn без verlangt ihn."),
        dict(ru="Переда́йте, пожа́луйста, соль.", de="Reichen Sie mir bitte das Salz.", dazu=["со́ли"], auch=["Пожа́луйста, переда́йте соль."], erkl="соль – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
        dict(ru="Прия́тного аппети́та!", de="Guten Appetit!", dazu=["аппети́т"], erkl="Genitiv, weil man „(ich wünsche) guten Appetit“ sagt."),
        dict(ru="Спаси́бо, всё о́чень вку́сно!", de="Danke, alles ist sehr lecker!", dazu=["вку́сный"], auch=["Всё о́чень вку́сно, спаси́бо!"], erkl="вку́сно – Kurzform, sie passt zu всё (sächlich)."),
        dict(ru="Дава́йте вы́пьем за ба́бушку!", de="Lasst uns auf Oma anstoßen!", dazu=["ба́бушка"], erkl="за ба́бушку – Akkusativ, denn за (auf jemanden trinken) verlangt ihn."),
        dict(ru="Угоща́йтесь, пожа́луйста!", de="Bitte greifen Sie zu!", dazu=["угоща́ю"], auch=["Пожа́луйста, угоща́йтесь!"], erkl="угоща́йтесь – Befehlsform: „bedienen Sie sich“."),
    ]),
    dict(id="paare", titel="Mit, ohne, für wen?", zeichen="🥂", art="paare", runde=3,
         regel="<p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Zu Tisch", paare=[["прия́тного аппети́та", "guten Appetit"], ["за здоро́вье", "auf die Gesundheit"], ["угоща́йтесь", "greifen Sie zu"], ["на здоро́вье", "gern geschehen (beim Essen)"], ["ещё ча́ю?", "noch Tee?"]]),
        dict(titel="Besteck und Geschirr", paare=[["ви́лка", "Gabel"], ["нож", "Messer"], ["ло́жка", "Löffel"], ["таре́лка", "Teller"], ["ча́шка", "Tasse"]]),
        dict(titel="Mit oder ohne", paare=[["с лимо́ном", "mit Zitrone"], ["без са́хара", "ohne Zucker"], ["с молоко́м", "mit Milch"], ["без со́ли", "ohne Salz"], ["с мёдом", "mit Honig"]]),
        dict(titel="Die Familie", paare=[["ба́бушка", "Oma"], ["де́душка", "Opa"], ["го́сти", "Gäste"], ["юбиле́й", "runder Geburtstag"]]),
    ]),
]
