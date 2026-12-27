"""Zahnarztpraxis (стоматоло́гия): Behandlungsraum. Grammatik: Aspekt im Imperativ (откро́йте / не закрыва́йте), Zeitangaben (два часа́ нельзя́ есть).
Raum: werkzeuge/haus_blender/zubnoy.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py zubnoy"""
from math import pi

ZIMMER = dict(titel=("Стоматоло́гия", "Zahnarzt"), praep="в", hin=("Я иду́ к зубно́му врачу́.", "Ich gehe zum Zahnarzt."),
              laden="Die Bohrer werden gezählt …", farbe="#5f8fb0", nebenan=["poliklinika"],
              hinweis="Du bist beim Zahnarzt. Keine Angst: Hier wird nur getippt. Auch das große Kiefermodell ist antippbar.")

W = [
    ("kreslo", "кре́сло", "der Behandlungsstuhl", "n", "Сади́тесь в кре́сло.", "Setzen Sie sich in den Stuhl.", "в кре́сло – Akkusativ, denn wohin? Sächlich: wie im Nominativ."),
    ("lampa", "ла́мпа", "die Behandlungslampe", "f", "Ла́мпа све́тит в рот.", "Die Lampe leuchtet in den Mund.", "в рот – Akkusativ, denn wohin? ла́мпа – Nominativ."),
    ("bormashina", "бормаши́на", "der Bohrer", "f", "Бормаши́на гро́мко жужжи́т.", "Der Bohrer summt laut.", "бормаши́на – Nominativ, denn wer summt? Von бор – Bohrer."),
    ("zerkaltse", "зе́ркальце", "der Mundspiegel", "n", "Врач берёт зе́ркальце.", "Der Arzt nimmt den kleinen Spiegel.", "зе́ркальце – Akkusativ, denn was? Verkleinerung von зе́ркало."),
    ("zond", "зонд", "die Zahnsonde", "m", "Зонд ну́жен, что́бы найти́ дыру́.", "Die Sonde braucht man, um das Loch zu finden.", "дыру́ – Akkusativ, denn was finden? дыра́ → дыру́."),
    ("shprits", "шприц", "die Spritze", "m", "Шприц — э́то не бо́льно.", "Die Spritze tut nicht weh.", "бо́льно – Adverb: es tut weh. шприц ist männlich."),
    ("snimok", "сни́мок", "das Röntgenbild", "m", "Врач смо́трит на сни́мок.", "Der Arzt schaut auf das Röntgenbild.", "на сни́мок – Akkusativ, denn wohin schaut er? смотре́ть на."),
    ("chelyust", "че́люсть", "der Kiefer (das Modell)", "f", "На столе́ че́люсть из пластма́ссы.", "Auf dem Tisch steht ein Kiefer aus Plastik.", "из пластма́ссы – Genitiv, denn из (aus) verlangt ihn."),
    ("zub", "зуб", "der Zahn", "m", "У меня́ боли́т зуб.", "Ich habe Zahnschmerzen.", "зуб – Nominativ, denn was tut weh? Mehrzahl: зу́бы."),
    ("desna", "десна́", "das Zahnfleisch", "f", "Десна́ кровото́чит.", "Das Zahnfleisch blutet.", "десна́ – Nominativ, denn was blutet? Mehrzahl: дёсны."),
    ("yazyk", "язы́к", "die Zunge", "m", "Покажи́те язы́к.", "Zeigen Sie die Zunge.", "язы́к – Akkusativ, denn was zeigen? Männlich und unbelebt: wie im Nominativ."),
    ("shchetka", "зубна́я щётка", "die Zahnbürste", "f", "Меня́йте щётку раз в три ме́сяца.", "Wechseln Sie die Bürste alle drei Monate.", "щётку – Akkusativ. раз в три ме́сяца: ме́сяц nach три im Genitiv Einzahl: ме́сяца."),
    ("pasta", "зубна́я па́ста", "die Zahnpasta", "f", "Зубна́я па́ста с фто́ром.", "Zahnpasta mit Fluorid.", "с фто́ром – Instrumental, denn с (mit) verlangt ihn."),
    ("nit", "зубна́я нить", "die Zahnseide", "f", "По́сле еды́ мо́жно взять нить.", "Nach dem Essen kann man Zahnseide nehmen.", "по́сле еды́ – Genitiv, denn по́сле verlangt ihn. нить – Akkusativ, weiblich auf -ь."),
    ("plomba", "пло́мба", "die Füllung", "f", "Врач поста́вил пло́мбу.", "Der Arzt hat eine Füllung gelegt.", "пло́мбу – Akkusativ, denn was gelegt? Endung -а → -у."),
    ("maska", "ма́ска", "der Mundschutz", "f", "Врач надева́ет ма́ску.", "Der Arzt setzt den Mundschutz auf.", "ма́ску – Akkusativ, denn was? Endung -а → -у."),
    ("perchatki", "перча́тки", "die Handschuhe", "pl", "Ассисте́нтка даёт перча́тки.", "Die Assistentin reicht die Handschuhe.", "перча́тки – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ."),
    ("stomatolog", "стомато́лог", "der Zahnarzt", "m", "Стомато́лог говори́т: «Откро́йте рот!»", "Der Zahnarzt sagt: „Machen Sie den Mund auf!“", "стомато́лог ist männlich, auch für eine Frau. Im Alltag sagt man oft зубно́й врач."),
]

U = [
    ("assistentka", "ассисте́нтка", "die Zahnarzthelferin", "f", "Ассисте́нтка помога́ет врачу́.", "Die Helferin hilft dem Arzt.", "врачу́ – Dativ, denn wem helfen? помога́ть verlangt den Dativ."),
    ("stolik", "сто́лик", "der Instrumententisch", "m", "Инструме́нты лежа́т на сто́лике.", "Die Instrumente liegen auf dem Tischchen.", "на сто́лике – Präpositiv, denn wo? Verkleinerung von стол."),
    ("plevatelnitsa", "плева́тельница", "das Spuckbecken", "f", "Сплю́ньте в плева́тельницу.", "Spucken Sie ins Becken.", "в плева́тельницу – Akkusativ, denn wohin? Endung -а → -у."),
    ("stakanchik", "стака́нчик", "der Spülbecher", "m", "Прополощи́те рот из стака́нчика.", "Spülen Sie den Mund mit dem Becher.", "из стака́нчика – Genitiv, denn из (aus) verlangt ihn."),
    ("salfetka", "салфе́тка", "das Latz-Tuch", "f", "Салфе́тка защища́ет оде́жду.", "Das Tuch schützt die Kleidung.", "оде́жду – Akkusativ, denn was schützt es? Endung -а → -у."),
    ("stul", "стул", "der Rollhocker", "m", "Врач сади́тся на стул.", "Der Arzt setzt sich auf den Hocker.", "на стул – Akkusativ, denn wohin?"),
    ("vata", "ва́тные ва́лики", "die Watterollen", "pl", "Ва́тные ва́лики лежа́т в ба́ночке.", "Die Watterollen liegen im Döschen.", "в ба́ночке – Präpositiv, denn wo? Endung -а → -е."),
    ("slyunootsos", "слюноотсо́с", "der Speichelsauger", "m", "Слюноотсо́с шуми́т.", "Der Speichelsauger macht Geräusche.", "слюноотсо́с – Nominativ, denn was lärmt?"),
    ("pedal", "педа́ль", "das Fußpedal", "f", "Врач нажима́ет на педа́ль.", "Der Arzt tritt aufs Pedal.", "на педа́ль – Akkusativ, denn wohin? Weiblich auf -ь."),
    ("shkaf", "шкаф", "der Schrank", "m", "Инструме́нты храня́тся в шкафу́.", "Die Instrumente werden im Schrank aufbewahrt.", "в шкафу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("rakovina", "ра́ковина", "das Waschbecken", "f", "Врач мо́ет ру́ки над ра́ковиной.", "Der Arzt wäscht die Hände am Waschbecken.", "над ра́ковиной – Instrumental, denn над (über) verlangt ihn."),
    ("mylo", "мы́ло", "die Seife", "n", "Мы́ло для рук.", "Handseife.", "для рук – Genitiv, denn для (für) verlangt ihn."),
    ("bumazhnye", "бума́жные полоте́нца", "die Papierhandtücher", "pl", "Бума́жные полоте́нца на стене́.", "Die Papierhandtücher an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("sterilizator", "стерилиза́тор", "der Sterilisator", "m", "Инструме́нты лежа́т в стерилиза́торе.", "Die Instrumente liegen im Sterilisator.", "в стерилиза́торе – Präpositiv, denn wo?"),
    ("korobka", "коро́бка", "die Schachtel", "f", "В коро́бке ма́ски и перча́тки.", "In der Schachtel sind Masken und Handschuhe.", "в коро́бке – Präpositiv, denn wo? Endung -а → -е."),
    ("kompyuter", "компью́тер", "der Computer", "m", "Сни́мок ви́дно на компью́тере.", "Das Bild sieht man am Computer.", "на компью́тере – Präpositiv, denn wo?"),
    ("stol", "стол", "der Schreibtisch", "m", "На столе́ компью́тер и че́люсть.", "Auf dem Tisch sind der Computer und der Kiefer.", "на столе́ – Präpositiv, denn wo? Betonung auf der Endung."),
    ("plakat", "плака́т", "das Plakat", "m", "Плака́т «Чи́стим зу́бы два ра́за в день».", "Plakat „Zähne zweimal am Tag putzen“.", "два ра́за в день – zweimal am Tag: в + Akkusativ."),
    ("emal", "эма́ль", "der Zahnschmelz", "f", "Эма́ль защища́ет зуб.", "Der Schmelz schützt den Zahn.", "зуб – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("koren", "ко́рень", "die Zahnwurzel", "m", "У зу́ба есть ко́рень.", "Der Zahn hat eine Wurzel.", "у зу́ба – Genitiv, denn у (bei) verlangt ihn. Mehrzahl: ко́рни."),
    ("nerv", "нерв", "der Nerv", "m", "Е́сли боли́т нерв, о́чень бо́льно.", "Wenn der Nerv wehtut, tut es sehr weh.", "нерв – Nominativ, denn was tut weh?"),
    ("diplom", "дипло́м", "das Diplom", "m", "Дипло́м виси́т на стене́.", "Das Diplom hängt an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают три.", "Die Uhr zeigt drei.", "часы́ gibt es nur in der Mehrzahl."),
    ("kalendar", "календа́рь", "der Kalender", "m", "Сле́дующий приём в календаре́.", "Der nächste Termin steht im Kalender.", "в календаре́ – Präpositiv, denn wo? Betonung auf der Endung."),
    ("tsvetok", "цвето́к", "die Zimmerpflanze", "m", "Цвето́к стои́т в углу́.", "Die Pflanze steht in der Ecke.", "в углу́ – Präpositiv mit -у́."),
    ("urna", "у́рна", "der Mülleimer", "f", "Ва́тку – в у́рну.", "Die Watte in den Eimer.", "в у́рну – Akkusativ, denn wohin? Endung -а → -у."),
    ("mishka", "ми́шка", "der Stoffbär", "m", "Ма́ленький пацие́нт обнима́ет ми́шку.", "Der kleine Patient drückt den Teddy.", "ми́шку – Akkusativ, denn wen? Lebewesen und auf -а: -у."),
    ("nakleyka", "накле́йка", "der Aufkleber", "f", "За сме́лость даю́т накле́йку.", "Für Tapferkeit gibt es einen Aufkleber.", "за сме́лость – Akkusativ, denn за что? накле́йку – Akkusativ."),
    ("taburetka", "табуре́тка", "der Hocker für Begleiter", "f", "Ма́ма ждёт на табуре́тке.", "Die Mama wartet auf dem Hocker.", "на табуре́тке – Präpositiv, denn wo? Endung -а → -е."),
    ("kurtka", "ку́ртка", "die Jacke", "f", "Ку́ртка виси́т на ве́шалке.", "Die Jacke hängt an der Garderobe.", "на ве́шалке – Präpositiv, denn wo?"),
    ("veshalka", "ве́шалка", "die Garderobe", "f", "Пове́сьте ку́ртку на ве́шалку.", "Hängen Sie die Jacke an die Garderobe.", "на ве́шалку – Akkusativ, denn wohin?"),
    ("pol", "пол", "der Fußboden", "m", "Пол сверка́ет.", "Der Boden glänzt.", "пол – Nominativ, männlich."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Пацие́нт смо́трит на потоло́к.", "Der Patient schaut an die Decke.", "на потоло́к – Akkusativ, denn wohin schaut er?"),
    ("stena", "стена́", "die Wand", "f", "На стене́ плака́т.", "An der Wand ist ein Plakat.", "на стене́ – Präpositiv, denn wo? Endung -а → -е."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "männlich: бе́лый пли́нтус."),
    ("okno", "окно́", "das Fenster", "n", "За окно́м де́ти игра́ют.", "Draußen vor dem Fenster spielen Kinder.", "за окно́м – Instrumental, denn за (hinter) bei „wo?“."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "На подоко́ннике цвето́к.", "Auf der Fensterbank ist eine Pflanze.", "на подоко́ннике – Präpositiv, denn wo?"),
    ("dver", "дверь", "die Tür", "f", "Не закрыва́йте дверь.", "Machen Sie die Tür nicht zu.", "дверь – Akkusativ, denn was? не + unvollendet: ein Verbot."),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Зимо́й батаре́я горя́чая.", "Im Winter ist der Heizkörper heiß.", "зимо́й – Instrumental der Zeit."),
    ("zhalyuzi", "жалюзи́", "die Jalousie", "pl", "Жалюзи́ на окне́ откры́ты.", "Die Jalousien am Fenster sind offen.", "жалюзи́ wird nicht gebeugt. на окне́ – Präpositiv, denn wo?"),
    ("lyustra", "свети́льник", "die Deckenlampe", "m", "Свети́льник гори́т весь день.", "Die Lampe brennt den ganzen Tag.", "весь день – Akkusativ der Dauer: wie lange?"),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у (bei) verlangt ihn."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Стерилиза́тор включён в розе́тку.", "Der Sterilisator steckt in der Steckdose.", "в розе́тку – Akkusativ, denn wohin eingesteckt?"),
]

ARZT = dict(name="Марк Оле́гович", wort="stomatolog", stimme="maennlich", haar="#3a2a20", oben="#4f9aa8", hose="#4f9aa8", kragen="#f4f4f0")
DASHA = dict(name="Да́ша", wort="assistentka", stimme="weiblich", frau=True, haar="#a8743e", oben="#7fc0b8", hose="#4a5a70", schild=True)
RAUM = dict(
    start=dict(x=4.7, z=-0.8, dreh=0.68, neig=-0.22),
    orte=[dict(ru="Весь кабине́т", de="ganzer Raum"),
          dict(ru="Кре́сло", de="Behandlungsstuhl", x=3.0, z=-1.2, dreh=0.25, neig=-0.3),
          dict(ru="Стол и че́люсть", de="Kiefermodell", x=4.5, z=-2.5, dreh=-1.35, neig=-0.4),
          dict(ru="Ра́ковина и шкаф", de="Waschbecken und Schrank", x=2.0, z=-3.3, dreh=0.25, neig=-0.15),
          dict(ru="Окно́", de="Fenster", x=2.0, z=-2.6, dreh=1.57, neig=-0.1)],
    spiegel=[3.2, 1.4, -2.0],
    figuren=dict(
        stomatolog=dict(ARZT, x=0.45, z=-1.4, ry=1.57),
        assistentka=dict(DASHA, x=6.05, z=-1.15, ry=-1.57),
        boris=dict(name="Бори́с", stimme="maennlich", haar="#2a1c14", oben="#c2704a", hose="#3a4a60", x=4.9, z=-1.1, ry=-2.2, weg=True),
        tima=dict(name="Ти́ма", stimme="weiblich", haar="#c9a14a", oben="#5f9a6a", hose="#4a6a94", gross=0.68, x=4.6, z=-1.0, ry=-2.0, weg=True),
        mama=dict(name="Ната́ша", stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66", x=5.4, z=-1.4, ry=-2.2, weg=True)),
)

# Lage auf dem Behandlungsstuhl (Sitzhöhe 0,5)
_LIEGT = dict(x=2.75, z=-2.55, ry=pi / 2, sitzt=True, beine=True, podest=0.06, weg=False)
_STEHT = dict(sitzt=False, beine=False, podest=0, weg=False)
_AM_KOPF = dict(x=1.55, z=-3.45, ry=0.45, sitzt=False, beine=False)
_BEI = dict(x=3.35, z=-3.55, ry=-0.4)        # Helferin bei der Behandlung (sonst steht sie aus dem Weg an der Wand)

GESCHICHTEN = [
    dict(id="strakh", ru="Бори́с бои́тся", de="Boris hat Angst", zeichen="😨", thema="Angst vor dem Zahnarzt",
         szenen=[
             dict(ru="У Бори́са уже́ неде́лю боли́т зуб.", ort=dict(x=3.3, z=-1.5, auf=dict(x=4.9, y=1.3, z=-1.1)), de="Seit einer Woche tut Boris ein Zahn weh.", figuren=dict(boris=dict(x=4.9, z=-1.1, ry=-2.2, weg=False), stomatolog=dict(_AM_KOPF), assistentka=dict(_BEI))),
             dict(ru="Он бои́тся бормаши́ны.", de="Er hat Angst vor dem Bohrer.", blick="bormashina"),
             dict(ru="Сади́тесь в кре́сло, пожа́луйста.", de="Setzen Sie sich bitte in den Stuhl.", wer="stomatolog", blick="kreslo"),
             dict(ru="Мо́жет быть, за́втра? У меня́ дела́.", de="Vielleicht morgen? Ich habe zu tun.", wer="boris"),
             dict(ru="За́втра бу́дет ещё бо́льше бо́льно.", de="Morgen tut es noch mehr weh.", wer="stomatolog"),
             dict(ru="Бори́с сади́тся. Он бе́лый, как стена́.", ort=dict(x=3.7, z=-1.1, auf=dict(x=2.7, y=1.0, z=-2.6)), de="Boris setzt sich. Er ist blass wie die Wand.", figuren=dict(boris=dict(_LIEGT))),
             dict(ru="Откро́йте рот! Ши́ре, ши́ре!", de="Machen Sie den Mund auf! Weiter, weiter!", wer="stomatolog", blick="zerkaltse"),
             dict(ru="Не бо́йтесь, я то́лько посмотрю́.", de="Keine Angst, ich schaue nur.", wer="stomatolog"),
             dict(ru="Э́то ма́ленькая дыра́. Три мину́ты.", de="Das ist ein kleines Loch. Drei Minuten.", wer="stomatolog", blick="snimok"),
             dict(ru="А уко́л бу́дет бо́льно?", de="Und tut die Spritze weh?", wer="boris", blick="shprits"),
             dict(ru="Нет, то́лько ма́ленький кома́р.", de="Nein, nur eine kleine Mücke.", wer="assistentka"),
             dict(ru="Че́рез три мину́ты всё гото́во.", de="Nach drei Minuten ist alles fertig.", blick="chasy"),
             dict(ru="Всё? А я це́лую неде́лю боя́лся!", de="Schon? Und ich habe eine ganze Woche Angst gehabt!", wer="boris"),
         ],
         fragen=[
             ("Чего́ бои́тся Бори́с?", "Wovor hat Boris Angst?", ("Он бои́тся бормаши́ны.", "Er hat Angst vor dem Bohrer."),
              [("Он бои́тся соба́к.", "Er hat Angst vor Hunden.", "Hunde kommen hier nicht vor. Denk an den zweiten Satz."), ("Он бои́тся темноты́.", "Er hat Angst im Dunkeln.", "Im Behandlungszimmer ist es sehr hell. Es ist etwas, das summt.")]),
             ("Как до́лго боли́т зуб?", "Wie lange tut der Zahn schon weh?", ("Уже́ неде́лю.", "Schon eine Woche."),
              [("Уже́ три мину́ты.", "Schon drei Minuten.", "Drei Minuten dauert die Behandlung."), ("Уже́ оди́н день.", "Schon einen Tag.", "Länger: Er hat lange gewartet.")]),
             ("Что говори́т ассисте́нтка про уко́л?", "Was sagt die Helferin über die Spritze?", ("Э́то как ма́ленький кома́р.", "Das ist wie eine kleine Mücke."),
              [("Уко́ла не бу́дет.", "Es gibt keine Spritze.", "Es gibt eine, sie beruhigt ihn nur."), ("Э́то о́чень бо́льно.", "Das tut sehr weh.", "So würde sie ihn nicht beruhigen.")]),
             ("Ско́лько вре́мени всё за́няло?", "Wie lange hat alles gedauert?", ("Три мину́ты.", "Drei Minuten."),
              [("Неде́лю.", "Eine Woche.", "Eine Woche hat nur die Angst gedauert."), ("Час.", "Eine Stunde.", "Viel kürzer: Schau auf die Uhr.")]),
         ], ordnen=[2, 3, 6, 9, 12]),
    dict(id="tima", ru="Ти́ма у стомато́лога", de="Tima beim Zahnarzt", zeichen="🧒", thema="Ein Kind beim Zahnarzt",
         szenen=[
             dict(ru="Ма́ма приво́дит Ти́му к врачу́.", ort=dict(x=2.9, z=-1.8, auf=dict(x=4.9, y=1.0, z=-1.2)), de="Die Mama bringt Tima zum Arzt.", figuren=dict(tima=dict(x=4.6, z=-1.0, ry=-2.0, weg=False), mama=dict(x=5.3, z=-1.5, ry=-2.0, weg=False), stomatolog=dict(_AM_KOPF), assistentka=dict(_BEI))),
             dict(ru="У Ти́мы нет дыр, э́то то́лько осмо́тр.", de="Tima hat keine Löcher, es ist nur die Kontrolle.", wer="mama"),
             dict(ru="Приве́т, Ти́ма! Сади́сь, бу́дем счита́ть зу́бы.", de="Hallo Tima! Setz dich, wir zählen Zähne.", wer="stomatolog", figuren=dict(tima=dict(x=2.7, z=-2.55, ry=pi / 2, sitzt=True, beine=True, podest=0.14, weg=False))),
             dict(ru="Откро́й рот, как бегемо́т.", de="Mach den Mund auf wie ein Nilpferd.", wer="stomatolog", blick="zerkaltse"),
             dict(ru="Оди́н, два, три... два́дцать зубо́в!", de="Eins, zwei, drei … zwanzig Zähne!", wer="stomatolog", blick="chelyust"),
             dict(ru="А у па́пы три́дцать два!", de="Und Papa hat zweiunddreißig!", wer="tima"),
             dict(ru="Твои́ зу́бы ещё расту́т.", de="Deine Zähne wachsen noch.", wer="stomatolog"),
             dict(ru="Ты чи́стишь их у́тром и ве́чером?", de="Putzt du sie morgens und abends?", wer="assistentka", blick="shchetka"),
             dict(ru="У́тром да. Ве́чером — иногда́.", de="Morgens ja. Abends – manchmal.", wer="tima"),
             dict(ru="Ма́ма де́лает о́чень серьёзное лицо́.", ort=dict(x=2.5, z=-0.7, auf=dict(x=4.0, y=1.45, z=-1.3)), de="Die Mama macht ein sehr ernstes Gesicht.", figuren=dict(mama=dict(x=4.0, z=-1.3, ry=-1.9, weg=False))),
             dict(ru="Тогда́ вот тебе́ накле́йка. За у́тро.", de="Dann hier ein Aufkleber für dich. Für den Morgen.", wer="assistentka"),
             dict(ru="Ве́чером бу́дет втора́я.", de="Abends gibt es den zweiten.", wer="mama"),
         ],
         fragen=[
             ("Заче́м прихо́дит Ти́ма?", "Wozu kommt Tima?", ("На осмо́тр.", "Zur Kontrolle."),
              [("У него́ боли́т зуб.", "Er hat Zahnschmerzen.", "Nichts tut weh. Die Mama nennt den Grund."), ("За накле́йкой.", "Wegen eines Aufklebers.", "Den bekommt er erst am Ende.")]),
             ("Ско́лько зубо́в у Ти́мы?", "Wie viele Zähne hat Tima?", ("Два́дцать.", "Zwanzig."),
              [("Три́дцать два.", "Zweiunddreißig.", "So viele hat der Papa."), ("Де́сять.", "Zehn.", "Der Arzt zählt weiter.")]),
             ("Когда́ Ти́ма чи́стит зу́бы?", "Wann putzt Tima die Zähne?", ("У́тром, а ве́чером иногда́.", "Morgens, abends manchmal."),
              [("То́лько ве́чером.", "Nur abends.", "Andersherum: Der Morgen klappt."), ("Никогда́.", "Nie.", "Morgens schon.")]),
             ("Что получа́ет Ти́ма?", "Was bekommt Tima?", ("Накле́йку.", "Einen Aufkleber."),
              [("Щётку.", "Eine Bürste.", "Die Bürste hat er schon zu Hause."), ("Конфе́ту.", "Ein Bonbon.", "Beim Zahnarzt wäre das sehr seltsam.")]),
         ], ordnen=[1, 3, 5, 9, 11]),
    dict(id="pirozhok", ru="Пирожо́к подождёт", de="Die Pirogge wartet", zeichen="🥟", thema="Nach der Füllung: zwei Stunden nichts essen",
         szenen=[
             dict(ru="Бори́с получи́л но́вую пло́мбу.", de="Boris hat eine neue Füllung bekommen.", blick="plomba", figuren=dict(boris=dict(_LIEGT), stomatolog=dict(_AM_KOPF), assistentka=dict(_BEI))),
             dict(ru="Два часа́ нельзя́ есть.", de="Zwei Stunden darf man nichts essen.", wer="stomatolog", blick="chasy"),
             dict(ru="Бори́с не слы́шит: у него́ онеме́ла щека́.", ort=dict(x=2.5, z=-0.8, auf=dict(x=4.1, y=1.3, z=-1.5)), de="Boris hört nicht: Seine Wange ist taub.", figuren=dict(boris=dict(x=4.1, z=-1.5, ry=-1.9, **_STEHT))),
             dict(ru="Он достаёт из су́мки пирожо́к.", ort=dict(x=2.5, z=-0.8, auf=dict(x=4.1, y=1.3, z=-1.5)), de="Er holt eine Pirogge aus der Tasche."),
             dict(ru="Нет! Два часа́!", de="Nein! Zwei Stunden!", wer="stomatolog"),
             dict(ru="Я то́лько поню́хаю.", de="Ich rieche nur daran.", wer="boris"),
             dict(ru="Дава́йте сюда́. Я посторожу́.", de="Geben Sie her. Ich passe darauf auf.", wer="assistentka", figuren=dict(assistentka=dict(x=3.7, z=-1.5, ry=1.3))),
             dict(ru="Да́ша кладёт пирожо́к на сто́лик.", figuren=dict(assistentka=dict(x=3.0, z=-3.85, ry=0.0)), ort=dict(x=3.4, z=-1.4, auf=dict(x=2.95, y=1.1, z=-3.5)), de="Dascha legt die Pirogge auf den Tisch."),
             dict(ru="Че́рез два часа́ Бори́с возвраща́ется.", de="Nach zwei Stunden kommt Boris zurück.", blick="dver", figuren=dict(boris=dict(x=5.0, z=-0.9, ry=-2.2, **_STEHT), assistentka=dict(_BEI))),
             dict(ru="Где мой пирожо́к?", de="Wo ist meine Pirogge?", wer="boris"),
             dict(ru="Он остыва́л, а мне бы́ло жа́лко его́.", de="Er wurde kalt, und er tat mir leid.", wer="assistentka"),
             dict(ru="Вы его́ съе́ли! Ну, прия́тного аппети́та.", de="Sie haben sie gegessen! Na, guten Appetit.", wer="boris"),
         ],
         fragen=[
             ("Ско́лько вре́мени нельзя́ есть?", "Wie lange darf man nicht essen?", ("Два часа́.", "Zwei Stunden."),
              [("Два дня.", "Zwei Tage.", "So streng ist es nicht."), ("Две мину́ты.", "Zwei Minuten.", "Etwas länger.")]),
             ("Что у Бори́са с щеко́й?", "Was ist mit Boris' Wange?", ("Она́ онеме́ла по́сле уко́ла.", "Sie ist nach der Spritze taub."),
              [("Она́ боли́т.", "Sie tut weh.", "Er spürt sie nicht, das ist etwas anderes als Schmerz."), ("Она́ кра́сная.", "Sie ist rot.", "Von der Farbe ist keine Rede.")]),
             ("Кто сторожи́т пирожо́к?", "Wer passt auf die Pirogge auf?", ("Да́ша.", "Dascha."),
              [("Врач.", "Der Arzt.", "Er hat nur gerufen: Nein!"), ("Ма́ма.", "Die Mama.", "Die Mama ist in dieser Geschichte nicht dabei.")]),
             ("Что случи́лось с пирожко́м?", "Was ist mit der Pirogge passiert?", ("Да́ша его́ съе́ла.", "Dascha hat sie gegessen."),
              [("Бори́с его́ съел.", "Boris hat sie gegessen.", "Er durfte nicht und hat sie abgegeben."), ("Он всё ещё на сто́лике.", "Sie liegt noch auf dem Tisch.", "Sie ist verschwunden.")]),
         ], ordnen=[2, 4, 7, 9, 12]),
]

AUFTRAG = dict(stufe="In der Praxis", titel="Помоги́ стомато́логу", text="Der Zahnarzt und Dascha bitten dich um etwas. Hör zu und tippe das Richtige an.", runde=8, aufgaben=[
    dict(ru="Да́ша, ла́мпу, пожа́луйста!", de="Dascha, die Lampe bitte!", ziel="lampa", hinweis="Sie hängt über dem Stuhl.", danach=("Спаси́бо, тепе́рь всё ви́дно.", "Danke, jetzt sieht man alles.")),
    dict(ru="Дай мне зе́ркальце.", de="Gib mir den Mundspiegel.", ziel="zerkaltse", hinweis="Er liegt auf dem Instrumententisch.", danach=("Посмо́трим.", "Schauen wir mal."), falsch=dict(zond="зонд ist die Sonde mit der Spitze, зе́ркальце hat eine runde Scheibe.")),
    dict(ru="Пода́йте зонд.", de="Reichen Sie die Sonde.", ziel="zond", hinweis="Sie hat eine gebogene Spitze.", danach=("Здесь ма́ленькая дыра́.", "Hier ist ein kleines Loch."), falsch=dict(zerkaltse="Das ist der Spiegel.", shprits="Das ist die Spritze.")),
    dict(ru="Где шприц?", de="Wo ist die Spritze?", ziel="shprits", hinweis="Sie liegt auf dem Tischchen.", danach=("Сде́лаем обезбо́ливание.", "Wir betäuben."), falsch=dict(zond="Das ist die Sonde, ohne Kolben.")),
    dict(ru="Включи́те бормаши́ну.", de="Schalten Sie den Bohrer ein.", ziel="bormashina", hinweis="Sie hängt am Tischchen am Schlauch.", danach=("Ж-ж-ж!", "Sss!"), falsch=dict(slyunootsos="слюноотсо́с saugt den Speichel.")),
    dict(ru="Прополощи́те рот. Вот стака́нчик.", de="Spülen Sie den Mund. Hier ist der Becher.", ziel="stakanchik", hinweis="Er steht beim Spuckbecken.", danach=("Хорошо́.", "Gut.")),
    dict(ru="Сплю́ньте, пожа́луйста.", de="Spucken Sie bitte aus.", ziel="plevatelnitsa", hinweis="Wohin? Ins Becken.", danach=("Спаси́бо.", "Danke."), falsch=dict(rakovina="ра́ковина ist das Waschbecken an der Wand, zu weit weg.", stakanchik="Aus dem Becher trinkt man, hinein spuckt man nicht.")),
    dict(ru="Посмотри́те на сни́мок.", de="Schauen Sie auf das Röntgenbild.", ziel="snimok", hinweis="Es leuchtet an der Wand.", danach=("Вот про́блема.", "Da ist das Problem.")),
    dict(ru="Наде́ньте перча́тки.", de="Ziehen Sie Handschuhe an.", ziel="perchatki", hinweis="Sie liegen auf dem Schrank.", danach=("Гото́во.", "Fertig."), falsch=dict(maska="Das ist der Mundschutz fürs Gesicht.")),
    dict(ru="Покажи́те, где десна́.", de="Zeigen Sie, wo das Zahnfleisch ist.", ziel="desna", hinweis="Es ist am Kiefermodell rosa.", danach=("Пра́вильно.", "Richtig."), falsch=dict(yazyk="язы́к ist die Zunge in der Mitte.", zub="зуб ist weiß.")),
    dict(ru="Чи́стите язы́к! Где он?", de="Putzen Sie die Zunge! Wo ist sie?", ziel="yazyk", hinweis="In der Mitte des Modells.", danach=("Молоде́ц!", "Prima!"), falsch=dict(desna="Das ist das Zahnfleisch um die Zähne.")),
    dict(ru="Возьми́те щётку и чи́стите зу́бы.", de="Nehmen Sie die Bürste und putzen Sie.", ziel="shchetka", hinweis="Sie steht im Becher auf dem Schreibtisch.", danach=("Два ра́за в день!", "Zweimal am Tag!"), falsch=dict(pasta="па́ста ist die Paste, щётка die Bürste.", nit="нить ist die Zahnseide.")),
    dict(ru="А ни́тку? Э́то зубна́я нить.", de="Und den Faden? Das ist Zahnseide.", ziel="nit", hinweis="Die kleine Dose auf dem Tisch.", danach=("Пра́вильно.", "Richtig."), falsch=dict(pasta="Das ist die Paste.")),
], auch_ziele=["zub", "plomba", "stol"])


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


REGEL_ASPEKT = ("<p><b>Bitte oder Verbot?</b> Einmal und mit Ergebnis: <b>vollendet</b> (откро́йте, сплю́ньте).</p>"
                "<p>Verbot mit <b>не</b>: meist <b>unvollendet</b> (не закрыва́йте, не е́шьте, не бо́йтесь).</p>"
                "<p>Regelmäßig (immer wieder): unvollendet (чи́стите зу́бы два ра́за в день).</p>")
REGEL_ZEIT = ("<p><b>Wie lange?</b> Akkusativ ohne Wort: <b>два часа́</b> нельзя́ есть. <b>Wann?</b> <b>че́рез</b> + Akkusativ (in …), <b>по́сле</b> + Genitiv (nach …), "
              "<b>в</b> + Akkusativ (um …).</p><p>Zahlen: 1 час · 2–4 часа́ · 5 часо́в. Häufigkeit: раз в год, два ра́за в день.</p>")

UEBUNGEN = [
    dict(id="aspekt", titel="Bitte und Verbot: откро́йте, не закрыва́йте", zeichen="🦷", art="luecke", regel=REGEL_ASPEKT, runde=8, aufgaben=[
        _l("… рот, пожа́луйста!", "Machen Sie bitte den Mund auf!", "Откро́йте", "Einmal, mit Ergebnis: vollendet откры́ть → откро́йте.", ("Открыва́йте", "öffnen Sie (immer wieder)", "Das wäre regelmäßig oder eine lange Aufforderung. Hier einmal."), ("Откры́ть", "öffnen", "Grundform, keine Bitte.")),
        _l("Не … рот!", "Machen Sie den Mund nicht zu!", "закрыва́йте", "Verbot: не + unvollendet.", ("закро́йте", "schließen Sie", "Im Verbot steht der unvollendete Aspekt."), ("закрыва́ть", "schließen", "Das ist die Grundform, keine Bitte.")),
        _l("… в плева́тельницу.", "Spucken Sie ins Becken.", "Сплю́ньте", "Einmal: сплю́нуть → сплю́ньте.", ("Плева́йте", "spucken Sie (dauernd)", "Einmal reicht: vollendet."), ("Плюнь", "spuck! (du)", "Der Arzt siezt den Erwachsenen."), blick="plevatelnitsa"),
        _l("Не … два часа́.", "Essen Sie zwei Stunden nichts.", "е́шьте", "Verbot: не + unvollendet есть → не е́шьте.", ("съе́шьте", "essen Sie auf", "Das ist vollendet und heißt aufessen."), ("есть", "essen", "Grundform, keine Bitte."), blick="chasy"),
        _l("Не …, э́то не бо́льно.", "Keine Angst, das tut nicht weh.", "бо́йтесь", "Verbot mit sich-Verb: не бо́йтесь.", ("боя́ться", "Angst haben", "Grundform, keine Bitte."), ("побо́йтесь", "bekommen Sie Angst", "Ein Verbot braucht den unvollendeten Aspekt.")),
        _l("… зу́бы два ра́за в день.", "Putzen Sie die Zähne zweimal am Tag.", "Чи́стите", "Regelmäßig: unvollendet чи́стить → чи́стите.", ("Почи́стите", "Sie werden putzen", "Das ist Zukunft/einmalig."), ("Чи́стить", "putzen", "Grundform."), blick="shchetka"),
        _l("… язы́к!", "Zeigen Sie die Zunge!", "Покажи́те", "Einmal: показа́ть → покажи́те.", ("Пока́зывайте", "zeigen Sie (immer)", "Einmal zeigen: vollendet."), ("Пока́жете", "Sie werden zeigen", "Zukunft, keine Bitte."), blick="yazyk"),
        _l("Не … руко́й!", "Fassen Sie nicht mit der Hand hin!", "тро́гайте", "Verbot: не тро́гайте (unvollendet).", ("тро́ньте", "fassen Sie an", "Im Verbot steht der unvollendete Aspekt."), ("тро́гаете", "Sie fassen an", "Das ist eine Aussage.")),
    ]),
    dict(id="vremya", titel="Zwei Stunden nichts essen", zeichen="⏳", art="luecke", regel=REGEL_ZEIT, runde=8, aufgaben=[
        _l("Два … нельзя́ есть.", "Zwei Stunden darf man nicht essen.", "часа́", "Nach два steht der Genitiv Einzahl: часа́.", ("час", "eine Stunde", "Nach два steht не час, sondern часа́."), ("часо́в", "Stunden (nach 5)", "часо́в kommt nach fünf und mehr."), blick="chasy"),
        _l("… три дня боли́т зуб.", "Seit drei Tagen tut der Zahn weh.", "Уже́", "уже́ + Zeitraum: seit … Die Gegenwart steht dabei.", ("Че́рез", "in (drei Tagen)", "че́рез schaut in die Zukunft."), ("По́сле", "nach", "по́сле braucht den Genitiv und ein Ereignis."), blick="zub"),
        _l("Приди́те … неде́лю.", "Kommen Sie in einer Woche.", "че́рез", "че́рез + Akkusativ: in einer Woche.", ("по́сле", "nach", "по́сле verlangt den Genitiv: по́сле неде́ли."), ("в", "in/um", "в неде́лю heißt „pro Woche“.")),
        _l("Приём … три часа́.", "Der Termin ist um drei Uhr.", "в", "в + Akkusativ: um wie viel Uhr?", ("о", "über", "о heißt „über“ und gibt keine Uhrzeit an. „Um … Uhr“ ist в."), ("че́рез", "in (Stunden)", "Das wäre „in drei Stunden“."), blick="chasy"),
        _l("Пло́мба … пять лет де́ржится.", "Die Füllung hält schon fünf Jahre.", "уже́", "уже́ + Zeitraum: seit fünf Jahren.", ("че́рез", "in", "че́рез ist Zukunft."), ("по́сле", "nach", "по́сле braucht ein Ereignis."), blick="plomba"),
        _l("Раз в … на осмо́тр.", "Einmal im Jahr zur Kontrolle.", "год", "раз в год: в + Akkusativ.", ("го́да", "Jahres", "Nach в steht hier der Akkusativ, nicht der Genitiv."), ("го́дом", "mit dem Jahr", "Der Instrumental passt nicht: раз в год, Akkusativ.")),
        _l("Чи́стите зу́бы … еды́.", "Putzen Sie die Zähne nach dem Essen.", "по́сле", "по́сле + Genitiv: nach dem Essen.", ("че́рез", "in", "че́рез verlangt den Akkusativ."), ("за", "hinter/für", "за еды́ passt nicht.")),
        _l("Мину́т … не пе́йте горя́чий чай.", "Etwa dreißig Minuten keinen heißen Tee.", "три́дцать", "мину́т три́дцать: Zahl nach dem Wort = ungefähr.", ("три́дцати", "dreißig (Genitiv)", "Hier steht die Grundform."), ("тридца́тая", "die dreißigste", "Das ist die Ordnungszahl.")),
    ]),
    dict(id="paare", titel="Zähne und Praxis", zeichen="🪥", art="paare", runde=4, regel="<p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Am Zahn", paare=[["эма́ль", "Zahnschmelz"], ["ко́рень", "Wurzel"], ["нерв", "Nerv"], ["десна́", "Zahnfleisch"], ["дыра́", "Loch"]]),
        dict(titel="Der Stuhl und die Instrumente", paare=[["кре́сло", "Stuhl"], ["бормаши́на", "Bohrer"], ["шприц", "Spritze"], ["зе́ркальце", "Mundspiegel"], ["ла́мпа", "Lampe"]]),
        dict(titel="Zu Hause", paare=[["щётка", "Bürste"], ["па́ста", "Paste"], ["нить", "Zahnseide"], ["пло́мба", "Füllung"], ["осмо́тр", "Kontrolle"]]),
        dict(titel="Körper und Gesicht", paare=[["рот", "Mund"], ["язы́к", "Zunge"], ["щека́", "Wange"], ["губа́", "Lippe"], ["зуб", "Zahn"]]),
    ]),
]
