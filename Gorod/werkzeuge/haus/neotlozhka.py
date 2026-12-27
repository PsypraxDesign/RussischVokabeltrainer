"""Notaufnahme (приёмный поко́й) mit Gipsplatz und Rettungswagen vor dem Fenster. Grammatik: Verletzungen (Akkusativ), wohin/wo, Imperativ, der Notruf.
Raum: werkzeuge/haus_blender/neotlozhka.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py neotlozhka
Sprachkurs, kein medizinischer Rat. Alle Personen und Adressen sind erfunden."""
from math import pi

ZIMMER = dict(titel=("Приёмный поко́й", "Die Notaufnahme"), praep="в", hin=("Я е́ду в приёмный поко́й.", "Ich fahre in die Notaufnahme."),
              laden="Die Trage wird bereitgestellt …", farbe="#3f8f7d", nebenan=["poliklinika"],
              hinweis="Du bist in der Notaufnahme. Draußen steht der Rettungswagen. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("kushetka", "куше́тка", "die Behandlungsliege", "f", "Пацие́нт сиди́т на куше́тке.", "Der Patient sitzt auf der Liege.", "на куше́тке – Präpositiv, denn wo? Endung -а → -е."),
    ("shirma", "ши́рма", "der Wandschirm", "f", "За ши́рмой ти́хо.", "Hinter dem Wandschirm ist es still.", "за ши́рмой – Instrumental, denn за (hinter) bei „wo?“. Endung -а → -ой."),
    ("rentgen", "рентге́н", "das Röntgenbild", "m", "Врач смо́трит на рентге́н.", "Der Arzt schaut auf das Röntgenbild.", "на рентге́н – Akkusativ, denn wohin schaut er? Männlich unbelebt: unverändert."),
    ("gips", "гипс", "der Gips", "m", "Де́душке накла́дывают гипс.", "Dem Großvater wird ein Gips angelegt.", "де́душке – Dativ, denn wem? гипс – Akkusativ, denn was?"),
    ("bint", "бинт", "der Verband", "m", "Медсестра́ берёт чи́стый бинт.", "Die Schwester nimmt einen sauberen Verband.", "чи́стый бинт – Akkusativ, denn was? Männlich unbelebt: wie im Nominativ."),
    ("kostyli", "костыли́", "die Krücken", "pl", "Он хо́дит на костыля́х.", "Er geht an Krücken.", "на костыля́х – Präpositiv Mehrzahl: ходи́ть на костыля́х ist eine feste Wendung. Einzahl: косты́ль."),
    ("kolyaska", "кре́сло-коля́ска", "der Rollstuhl", "n", "Ма́льчика везу́т в кре́сле-коля́ске.", "Den Jungen fährt man im Rollstuhl.", "в кре́сле-коля́ске – Präpositiv, denn worin? Beide Teile ändern sich."),
    ("nosilki", "носи́лки", "die Trage", "pl", "Пострада́вшего несу́т на носи́лках.", "Den Verletzten trägt man auf einer Trage.", "носи́лки gibt es nur in der Mehrzahl: на носи́лках."),
    ("skoraya", "ско́рая по́мощь", "der Rettungswagen", "f", "Ско́рая по́мощь уже́ прие́хала.", "Der Rettungswagen ist schon da.", "ско́рая – Adjektiv, weiblich, weil по́мощь weiblich ist. Man sagt kurz ско́рая."),
    ("telefon", "телефо́н", "das Telefon", "m", "Вы́зовите врача́ по телефо́ну.", "Rufen Sie den Arzt per Telefon.", "по телефо́ну – Dativ, denn по (per) verlangt ihn."),
    ("kapelnitsa", "ка́пельница", "der Tropf", "f", "Медсестра́ ста́вит ка́пельницу.", "Die Schwester legt einen Tropf an.", "ка́пельницу – Akkusativ, denn was? Endung -а → -у."),
    ("monitor", "монито́р", "der Monitor", "m", "Монито́р пока́зывает пульс.", "Der Monitor zeigt den Puls.", "пульс – Akkusativ, denn was zeigt er? Unbelebt: unverändert."),
    ("aptechka", "апте́чка", "der Verbandskasten", "f", "Бинт лежи́т в апте́чке.", "Der Verband liegt im Verbandskasten.", "в апте́чке – Präpositiv, denn wo? Endung -а → -е."),
    ("tonometr", "тоно́метр", "das Blutdruckmessgerät", "m", "Тоно́метр измеря́ет давле́ние.", "Das Gerät misst den Blutdruck.", "давле́ние – Akkusativ, denn was misst es? Sächlich: wie im Nominativ."),
    ("gradusnik", "гра́дусник", "das Thermometer", "m", "Поста́вьте гра́дусник под мы́шку.", "Stecken Sie das Thermometer unter die Achsel.", "под мы́шку – Akkusativ, denn wohin? под мы́шкой wäre „wo?“."),
    ("paket_lda", "паке́т со льдом", "der Eisbeutel", "m", "Приложи́те паке́т со льдом.", "Legen Sie einen Eisbeutel auf.", "со льдом – Instrumental, denn с (mit). лёд → льдом, das ё fällt aus; vor zwei Konsonanten с → со."),
    ("plastyr", "пла́стырь", "das Pflaster", "m", "Накле́йте пла́стырь.", "Kleben Sie ein Pflaster auf.", "пла́стырь – Akkusativ, denn was? Männlich unbelebt: unverändert."),
    ("tabletki", "табле́тки", "die Tabletten", "pl", "Табле́тки даёт то́лько врач.", "Tabletten gibt nur der Arzt.", "табле́тки – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ."),
]

U = [
    ("podushka", "поду́шка", "das Kissen", "f", "Голова́ лежи́т на поду́шке.", "Der Kopf liegt auf dem Kissen.", "на поду́шке – Präpositiv, denn wo? Endung -а → -е."),
    ("stolik", "сто́лик", "der Instrumentenwagen", "m", "На сто́лике лежи́т термо́метр.", "Auf dem Wagen liegt ein Thermometer.", "на сто́лике – Präpositiv, denn wo? Endung -е."),
    ("stetoskop", "стетоско́п", "das Stethoskop", "m", "Врач слу́шает стетоско́пом.", "Der Arzt hört mit dem Stethoskop ab.", "стетоско́пом – Instrumental, denn womit? Ohne Präposition."),
    ("tumbochka", "ту́мбочка", "der Schrankwagen", "f", "Монито́р стои́т на ту́мбочке.", "Der Monitor steht auf dem Schränkchen.", "на ту́мбочке – Präpositiv, denn wo?"),
    ("stol", "стол", "der Tisch", "m", "Медсестра́ сиди́т за столо́м.", "Die Schwester sitzt am Tisch.", "за столо́м – Instrumental, denn за (an) bei „wo?“."),
    ("stul", "стул", "der Stuhl", "m", "Лю́ди ждут на сту́льях.", "Die Leute warten auf den Stühlen.", "на сту́льях – Präpositiv Mehrzahl: стул → сту́лья."),
    ("kompyuter", "компью́тер", "der Computer", "m", "Медсестра́ смо́трит в компью́тер.", "Die Schwester schaut in den Computer.", "в компью́тер – Akkusativ, denn wohin?"),
    ("karta_bolezni", "ка́рта пацие́нта", "die Patientenakte", "f", "Врач открыва́ет ка́рту пацие́нта.", "Der Arzt schlägt die Patientenakte auf.", "ка́рту – Akkusativ, denn was? пацие́нта – Genitiv, denn wessen Akte?"),
    ("rakovina", "ра́ковина", "das Waschbecken", "f", "Ру́ки мо́ют в ра́ковине.", "Die Hände wäscht man im Waschbecken.", "в ра́ковине – Präpositiv, denn wo? Endung -а → -е."),
    ("mylo", "дозато́р мы́ла", "der Seifenspender", "m", "Из дозато́ра течёт мы́ло.", "Aus dem Spender kommt Seife.", "мы́ла – Genitiv, denn Spender wovon? из дозато́ра – Genitiv, denn из verlangt ihn."),
    ("polotentse", "бума́жные полоте́нца", "die Papierhandtücher", "pl", "Возьми́те бума́жное полоте́нце.", "Nehmen Sie ein Papierhandtuch.", "полоте́нце – Akkusativ, denn was? Sächlich: unverändert."),
    ("plakat", "плака́т", "das Plakat", "m", "На плака́те номера́ ско́рой.", "Auf dem Plakat stehen die Nummern des Notdienstes.", "на плака́те – Präpositiv, denn wo? ско́рой – Genitiv, denn wessen Nummern?"),
    ("plakat_ruki", "плака́т о чистоте́", "das Hygiene-Plakat", "m", "Плака́т про́сит: «Мо́йте ру́ки!»", "Das Plakat bittet: „Waschen Sie die Hände!“", "о чистоте́ – Präpositiv, denn о (über): чистота́ → чистоте́."),
    ("urna", "у́рна", "der Mülleimer", "f", "Вы́бросьте бинт в у́рну.", "Werfen Sie den Verband in den Mülleimer.", "в у́рну – Akkusativ, denn wohin?"),
    ("tsvetok", "де́рево в ка́дке", "der Kübelbaum", "n", "Ря́дом с две́рью стои́т де́рево.", "Neben der Tür steht ein Baum im Kübel.", "в ка́дке – Präpositiv, denn wo? ря́дом с – neben, danach Instrumental."),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают три.", "Die Uhr zeigt drei.", "часы́ gibt es als Uhr nur in der Mehrzahl."),
    ("kalendar", "календа́рь", "der Kalender", "m", "На календаре́ дека́брь.", "Auf dem Kalender ist Dezember.", "на календаре́ – Präpositiv, denn wo?"),
    ("tablichka", "табли́чка", "das Schild", "f", "На табли́чке напи́сано: «Травмпу́нкт».", "Auf dem Schild steht: „Unfallambulanz“.", "на табли́чке – Präpositiv, denn wo?"),
    ("vesy", "весы́", "die Waage", "pl", "Ребёнка ста́вят на весы́.", "Man stellt das Kind auf die Waage.", "на весы́ – Akkusativ, denn wohin? весы́ gibt es nur in der Mehrzahl."),
    ("halat", "хала́т", "der Kittel", "m", "Бе́лый хала́т виси́т на стене́.", "Der weiße Kittel hängt an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("perchatki", "перча́тки", "die Handschuhe", "pl", "Врач надева́ет перча́тки.", "Der Arzt zieht die Handschuhe an.", "перча́тки – Akkusativ Mehrzahl, denn was? Unbelebt."),
    ("maska", "ма́ска", "die Mundschutzmaske", "f", "Наде́ньте ма́ску.", "Setzen Sie die Maske auf.", "ма́ску – Akkusativ, denn was? Endung -а → -у."),
    ("okno", "окно́", "das Fenster", "n", "За окно́м ско́рая по́мощь.", "Vor dem Fenster steht der Rettungswagen.", "за окно́м – Instrumental, denn за (hinter) bei „wo?“."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Подоко́нник бе́лый и широ́кий.", "Die Fensterbank ist weiß und breit.", "männlich: бе́лый, широ́кий."),
    ("dver", "дверь", "die Tür", "f", "Закро́йте дверь, пожа́луйста.", "Machen Sie bitte die Tür zu.", "дверь – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Батаре́я под подоко́нником тёплая.", "Der Heizkörper ist warm.", "под подоко́нником – Instrumental, denn под bei „wo?“."),
    ("lyustra", "свети́льник", "die Deckenleuchte", "m", "Свети́льник гори́т я́рко.", "Die Leuchte brennt hell.", "я́рко – Adverb: wie?"),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Schalter ist an der Tür.", "у две́ри – Genitiv, denn у verlangt ihn."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Монито́р включён в розе́тку.", "Der Monitor ist eingesteckt.", "в розе́тку – Akkusativ, denn wohin?"),
    ("stena", "стена́", "die Wand", "f", "На стене́ часы́.", "An der Wand ist eine Uhr.", "на стене́ – Präpositiv, denn wo? Endung -а́ → -е́."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "На потолке́ свети́льники.", "An der Decke sind Leuchten.", "на потолке́ – Präpositiv, denn wo? Das о fällt aus."),
    ("pol", "пол", "der Fußboden", "m", "Пол чи́стый и ско́льзкий.", "Der Boden ist sauber und rutschig.", "männlich: чи́стый, ско́льзкий."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "männlich: бе́лый пли́нтус."),
    ("vrach", "врач", "die Ärztin", "m", "Врач спра́шивает: «Где боли́т?»", "Die Ärztin fragt: „Wo tut es weh?“", "врач ist auch für Frauen männlich: врач сказа́ла (Verb weiblich)."),
    ("medsestra", "медсестра́", "die Krankenschwester", "f", "Медсестра́ запо́лняет ка́рту.", "Die Schwester füllt die Akte aus.", "ка́рту – Akkusativ, denn was?"),
    ("dedushka", "де́душка", "der Großvater", "m", "Де́душка упа́л на лёд.", "Großvater ist auf das Eis gestürzt.", "на лёд – Akkusativ, denn wohin fiel er? де́душка endet auf -а, ist aber männlich."),
    ("devushka", "де́вушка", "die junge Frau", "f", "У де́вушки боли́т рука́.", "Die junge Frau hat Schmerzen im Arm.", "у де́вушки – Genitiv, denn у verlangt ihn. рука́ – Nominativ, denn sie tut weh."),
]

VRACH = dict(name="Мари́на Ви́кторовна", stimme="weiblich", frau=True, haar="#4a2c1c", oben="#f2f4f2", hose="#3f5f5a")

RAUM = dict(
    start=dict(x=3.8, z=-1.3, dreh=0.0, neig=-0.12),
    orte=[dict(ru="Весь поко́й", de="ganzer Raum"),
          dict(ru="Куше́тка", de="Behandlungsliege", x=2.6, z=-2.8, dreh=pi / 2, neig=-0.25),
          dict(ru="Окно́ и ско́рая", de="Fenster mit Rettungswagen", x=3.8, z=-3.4, dreh=0, neig=0.0),
          dict(ru="Гипс и рентге́н", de="Gipsplatz und Röntgenbild", x=4.7, z=-3.2, dreh=-pi / 2, neig=-0.2),
          dict(ru="Регистрату́ра", de="Anmeldung und Tür", x=4.8, z=-2.4, dreh=-2.5, neig=-0.25),
          dict(ru="Ра́ковина", de="Waschbecken", x=2.0, z=-1.0, dreh=pi / 2, neig=-0.2)],
    spiegel=[3.7, 1.5, -2.5],
    figuren=dict(
        vrach=dict(VRACH, x=1.17, z=-3.05, ry=-pi / 2),
        dedushka=dict(name="Ива́н Ильи́ч", stimme="maennlich", haar="#d8d5ce", oben="#7a6a4a", hose="#4a4238", x=0.56, z=-2.85, ry=pi / 2, sitzt=True, beine=True, podest=0.15),
        medsestra=dict(name="Оле́ся", stimme="weiblich", frau=True, haar="#b88a4a", oben="#7fb0a6", hose="#4a5f68", x=6.4, z=-0.3, ry=pi),
        devushka=dict(name="Ли́за", stimme="weiblich", frau=True, haar="#8a4a2a", oben="#c9566a", hose="#46506a", x=4.66, z=-0.34, ry=pi),
        andrey=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", x=3.0, z=-2.6, ry=-1.5, weg=True),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, x=3.0, z=-2.2, ry=-1.5, weg=True),
        mama=dict(name="Ве́ра", stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66", x=3.4, z=-2.0, ry=-1.5, weg=True),
        kolya=dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, x=3.0, z=-2.0, ry=-1.5, weg=True)),
)

Q_MCHS = ["mos.ru: как вызвать скорую или неотложную помощь", "https://www.mos.ru/otvet-zdorovie/kak-vyzvat-na-dom-vracha-skoruyu-ili-neotlozhnuyu-pomosch/"]

AM_LAGER = dict(x=2.2, z=-2.9, ry=-pi / 2)

def _ort(x, z, ax, ay, az):
    return dict(x=x, z=z, auf=dict(x=ax, y=ay, z=az))


AM_BODEN = dict(x=3.1, z=-2.45, ry=0, sitzt=True, beine=False, podest=-0.34)     # auf dem Eis gelandet
MITTE = _ort(3.2, -0.95, 3.2, 1.0, -2.45)
TIEF = _ort(3.1, -0.95, 3.1, 0.45, -2.45)               # Blick hinunter zu dem, der am Boden sitzt            # freie Raummitte, Blick nach Norden
ARZT_UND_OPA = _ort(2.55, -2.75, 0.9, 1.1, -3.2)     # an der Liege: beide Gesichter
BEI_MASCHA = _ort(2.9, -0.95, 2.9, 1.0, -2.35)
BEHANDLUNG = _ort(2.65, -0.9, 2.6, 1.22, -2.4)

GESCHICHTEN = [
    dict(id="led", ru="Лёд на Кра́сной пло́щади", de="Glatteis auf dem Roten Platz", zeichen="🧊", thema="Sturz, Rettungswagen, Röntgen, Gips", 
         szenen=[
             dict(ru="Ива́н Ильи́ч гуля́ет по Кра́сной пло́щади.", de="Iwan Iljitsch geht auf dem Roten Platz spazieren.", blick="okno", figuren=dict(dedushka=dict(weg=True))),
             dict(ru="Он хо́чет сфотографи́ровать собо́р.", de="Er möchte die Kathedrale fotografieren.", blick="okno"),
             dict(ru="Но на земле́ ско́льзкий лёд!", de="Aber auf dem Boden ist glattes Eis!", blick="paket_lda", figuren=dict(dedushka=dict(x=3.2, z=-2.45, ry=0, sitzt=False, beine=False, podest=0), vrach=dict(weg=True)), ort=MITTE),
             dict(ru="Ой! Де́душка упа́л на лёд.", de="Oh! Großvater ist auf das Eis gestürzt.", blick="pol", figuren=dict(dedushka=AM_BODEN), ort=TIEF),
             dict(ru="Я не могу́ встать, боли́т рука́!", de="Ich kann nicht aufstehen, der Arm tut weh!", wer="dedushka", figuren=dict(dedushka=AM_BODEN), ort=TIEF),
             dict(ru="Прохо́жий звони́т в ско́рую по́мощь.", de="Ein Passant ruft den Rettungsdienst.", blick="telefon", figuren=dict(andrey=dict(x=3.75, z=-2.35, ry=-0.3, arme="vor", weg=False)), ort=MITTE),
             dict(ru="Маши́на приезжа́ет че́рез де́сять мину́т.", de="Der Wagen kommt nach zehn Minuten.", blick="skoraya", figuren=dict(andrey=dict(weg=True), dedushka=dict(weg=True))),
             dict(ru="В приёмном поко́е врач смо́трит ру́ку.", de="In der Notaufnahme sieht die Ärztin den Arm an.", blick="vrach", figuren=dict(dedushka=dict(), vrach=dict())),
             dict(ru="Сде́лаем рентге́н. Не дви́гайтесь!", de="Wir machen ein Röntgenbild. Nicht bewegen!", wer="vrach", blick="rentgen"),
             dict(ru="Вот перело́м. Ну́жен гипс.", de="Da ist der Bruch. Es braucht einen Gips.", wer="vrach", blick="rentgen"),
             dict(ru="А фотогра́фию собо́ра я сде́лал?", de="Und habe ich das Foto von der Kathedrale gemacht?", wer="dedushka", blick="gips", figuren=dict(vrach=dict(x=1.4, z=-3.6, ry=0.1)), ort=ARZT_UND_OPA),
             dict(ru="Нет. Зато́ у вас есть фо́то ва́шей руки́!", de="Nein. Dafür haben Sie ein Foto von Ihrem Arm!", wer="vrach", blick="rentgen", ort=ARZT_UND_OPA),
             dict(ru="Де́душка смеётся: ру́ка краси́вее собо́ра.", de="Großvater lacht: Der Arm sei schöner als die Kathedrale.", blick="dedushka"),
         ],
         fragen=[
             ("Где упа́л де́душка?", "Wo ist der Großvater gestürzt?", ("На льду на пло́щади.", "Auf dem Eis auf dem Platz."),
              [("До́ма на ле́стнице.", "Zu Hause auf der Treppe.", "Er war unterwegs zum Fotografieren."), ("В метро́.", "In der Metro.", "Er war draußen auf einem großen Platz.")]),
             ("Что у него́ боли́т?", "Was tut ihm weh?", ("Рука́.", "Der Arm."),
              [("Голова́.", "Der Kopf.", "Er sagt, was er nicht kann und warum."), ("Нога́.", "Das Bein.", "Es ist der andere Körperteil.")]),
             ("Что де́лает врач?", "Was macht die Ärztin?", ("Рентге́н.", "Ein Röntgenbild."),
              [("Уко́л.", "Eine Spritze.", "Davon ist hier keine Rede."), ("Опера́цию.", "Eine Operation.", "Der Bruch wird anders versorgt.")]),
             ("Что врач говори́т в шу́тку?", "Was sagt die Ärztin im Scherz?", ("У него́ есть фо́то его́ руки́.", "Er hat ein Foto von seinem Arm."),
              [("Собо́р упа́л.", "Die Kathedrale ist eingestürzt.", "So etwas passiert hier nicht."), ("Де́душка без очко́в.", "Großvater hat keine Brille.", "Von einer Brille ist keine Rede.")]),
         ], ordnen=[1, 4, 6, 9, 10]),
    dict(id="pchela", ru="Пчела́ и мали́на", de="Die Biene und die Himbeeren", zeichen="🐝", thema="Bienenstich und Allergie", quellen=[Q_MCHS],
         szenen=[
             dict(ru="Ле́том Ма́ша е́ла мали́ну в саду́.", de="Im Sommer aß Mascha Himbeeren im Garten.", blick="okno", figuren=dict(masha=dict(x=2.9, z=-2.35, ry=0, weg=False), dedushka=dict(weg=True), devushka=dict(weg=True), vrach=dict(weg=True))),
             dict(ru="Ей на ру́ку се́ла пчела́.", de="Eine Biene setzte sich auf ihre Hand.", blick="plastyr", figuren=dict(masha=dict(x=2.9, z=-2.35, ry=0, arme="vor", weg=False)), ort=BEI_MASCHA),
             dict(ru="Ай! Она́ меня́ ужа́лила!", de="Aua! Sie hat mich gestochen!", wer="masha", ort=BEI_MASCHA),
             dict(ru="Ру́ка бы́стро распуха́ет.", de="Die Hand schwillt schnell an.", blick="paket_lda", ort=BEI_MASCHA),
             dict(ru="Ма́ма звони́т в ско́рую: сто три.", de="Mama ruft den Notruf an: hundertdrei.", blick="telefon", figuren=dict(mama=dict(x=3.65, z=-2.35, ry=-0.2, arme="vor", weg=False)), ort=_ort(3.25, -0.9, 3.25, 1.1, -2.35)),
             dict(ru="Медсестра́ спра́шивает: у Ма́ши есть аллерги́я?", de="Die Schwester fragt: Hat Mascha eine Allergie?", blick="medsestra", figuren=dict(mama=dict(x=3.65, z=-2.35, ry=-0.2, weg=False)), ort=_ort(5.45, -1.8, 6.38, 1.0, -0.3)),
             dict(ru="Да, на пчёл и на клубни́ку.", de="Ja, gegen Bienen und gegen Erdbeeren.", wer="mama"),
             dict(ru="Врач де́лает Ма́ше уко́л.", de="Die Ärztin gibt Mascha eine Spritze.", blick="stolik", figuren=dict(vrach=dict(x=2.2, z=-2.7, ry=0.6, arme="vor"), masha=dict(x=2.9, z=-2.35, ry=-0.4, arme="vor", weg=False)), ort=BEHANDLUNG),
             dict(ru="Приложи́те лёд и жди́те полчаса́.", de="Legen Sie Eis auf und warten Sie eine halbe Stunde.", wer="vrach", blick="paket_lda", ort=BEHANDLUNG),
             dict(ru="Че́рез полчаса́ рука́ уже́ не боли́т.", de="Nach einer halben Stunde tut die Hand nicht mehr weh.", blick="kushetka", figuren=dict(vrach=dict(x=2.2, z=-2.7, ry=0.6), masha=dict(x=2.9, z=-2.35, ry=0, weg=False)), ort=BEHANDLUNG),
             dict(ru="Ма́ша спра́шивает: «А где пчела́?»", de="Mascha fragt: „Und wo ist die Biene?“", ort=BEHANDLUNG),
             dict(ru="Пчела́ до́ма. Она́ то́же отдыха́ет.", de="Die Biene ist zu Hause. Sie ruht sich auch aus.", wer="mama"),
             dict(ru="Ма́ша смеётся и ест пече́нье.", de="Mascha lacht und isst einen Keks.", ort=BEHANDLUNG),
         ],
         fragen=[
             ("Кто ужа́лил Ма́шу?", "Wer hat Mascha gestochen?", ("Пчела́.", "Eine Biene."),
              [("Кома́р.", "Eine Mücke.", "Es war ein Insekt, das Honig macht."), ("Кот.", "Der Kater.", "Katzen stechen nicht.")]),
             ("Куда́ звони́т ма́ма?", "Wo ruft die Mama an?", ("В ско́рую, сто три.", "Beim Rettungsdienst, 103."),
              [("В поли́цию.", "Bei der Polizei.", "Es geht um die Gesundheit."), ("В шко́лу.", "In der Schule.", "Die Schule hat damit nichts zu tun.")]),
             ("На что у Ма́ши аллерги́я?", "Wogegen ist Mascha allergisch?", ("На пчёл и клубни́ку.", "Gegen Bienen und Erdbeeren."),
              [("На мали́ну.", "Gegen Himbeeren.", "Himbeeren isst sie gerade. Die Mutter nennt anderes."), ("На молоко́.", "Gegen Milch.", "Milch wird nicht erwähnt.")]),
             ("Что прикла́дывают к руке́?", "Was legt man auf die Hand?", ("Лёд.", "Eis."),
              [("Гипс.", "Gips.", "Ein Gips braucht man bei einem Bruch."), ("Мы́ло.", "Seife.", "Seife steht nicht in der Geschichte.")]),
         ], ordnen=[2, 4, 6, 8, 10]),
    dict(id="zvonok", ru="Как пра́вильно звони́ть", de="Richtig den Notruf anrufen", zeichen="📞", thema="Der Notruf: кто, что, где", quellen=[Q_MCHS],
         szenen=[
             dict(ru="Ко́ля ви́дит: кот на де́реве не мо́жет слезть!", de="Kolja sieht: Der Kater auf dem Baum kann nicht herunter!", blick="okno", figuren=dict(kolya=dict(x=2.9, z=-2.25, ry=0, weg=False), dedushka=dict(weg=True), devushka=dict(weg=True), vrach=dict(weg=True))),
             dict(ru="Ко́ля берёт телефо́н и набира́ет сто двена́дцать.", de="Kolja nimmt das Telefon und wählt hundertzwölf.", blick="telefon", figuren=dict(kolya=dict(x=2.9, z=-2.25, ry=0, arme="vor", weg=False)), ort=_ort(2.9, -0.95, 2.9, 0.9, -2.25)),
             dict(ru="Слу́жба спасе́ния, слу́шаю вас.", de="Rettungsdienst, ich höre.", wer="medsestra"),
             dict(ru="Алло́! Меня́ зову́т Ко́ля, мне пять лет.", de="Hallo! Ich heiße Kolja, ich bin fünf.", wer="kolya"),
             dict(ru="Что случи́лось, Ко́ля?", de="Was ist passiert, Kolja?", wer="medsestra"),
             dict(ru="Наш кот на де́реве. Он пла́чет.", de="Unser Kater ist auf dem Baum. Er weint.", wer="kolya"),
             dict(ru="Где э́то? Назови́те а́дрес.", de="Wo ist das? Nennen Sie die Adresse.", wer="medsestra"),
             dict(ru="У́лица Берёзовая, дом де́сять, во дворе́.", de="Birkenstraße, Haus zehn, im Hof.", wer="kolya", blick="tablichka"),
             dict(ru="Кто-нибу́дь ещё есть ря́дом?", de="Ist noch jemand in der Nähe?", wer="medsestra"),
             dict(ru="Ма́ма! Иди́ сюда́, они́ спра́шивают!", de="Mama! Komm her, die fragen!", wer="kolya", figuren=dict(mama=dict(x=3.65, z=-2.3, ry=-0.2, weg=False))),
             dict(ru="Ма́ма берёт тру́бку и смеётся.", de="Mama nimmt den Hörer und lacht.", blick="telefon", figuren=dict(mama=dict(x=3.55, z=-2.3, ry=-0.2, arme="vor", weg=False)), ort=_ort(3.25, -0.9, 3.25, 1.22, -2.3)),
             dict(ru="Кот уже́ до́ма. Извини́те, пожа́луйста!", de="Der Kater ist schon zu Hause. Entschuldigen Sie bitte!", wer="mama"),
             dict(ru="Ничего́. Э́то хоро́ший звоно́к: кто, что, где.", de="Macht nichts. Das war ein guter Anruf: wer, was, wo.", wer="medsestra"),
         ],
         fragen=[
             ("Како́й но́мер набира́ет Ко́ля?", "Welche Nummer wählt Kolja?", ("Сто двена́дцать.", "Hundertzwölf."),
              [("Сто два.", "Hundertzwei.", "Kolja hat eine längere Zahl gewählt."), ("Сто три.", "Hundertdrei.", "Die Nummer in dieser Geschichte ist eine andere.")]),
             ("Где кот?", "Wo ist der Kater?", ("На де́реве.", "Auf dem Baum."),
              [("Под куше́ткой.", "Unter der Liege.", "Es geht um etwas Hohes."), ("В коридо́ре.", "Im Flur.", "Er ist draußen und hoch oben.")]),
             ("Что спра́шивают снача́ла?", "Was fragt man zuerst?", ("Что случи́лось.", "Was passiert ist."),
              [("Ско́лько лет коту́.", "Wie alt der Kater ist.", "Um das Alter geht es nicht."), ("Где ключи́.", "Wo die Schlüssel sind.", "Schlüssel sind hier nicht gefragt.")]),
             ("Что случи́лось в конце́?", "Was ist am Ende?", ("Кот уже́ до́ма.", "Der Kater ist schon zu Hause."),
              [("Кот в больни́це.", "Der Kater ist im Krankenhaus.", "Ihm ist nichts passiert."), ("Ско́рая прие́хала.", "Der Wagen ist gekommen.", "Es brauchte ihn gar nicht.")]),
         ], ordnen=[2, 3, 5, 7, 12]),
]

AUFTRAG = dict(stufe="Notruf und Hilfe", titel="По́мощь в приёмном поко́е", text="Die Ärztin braucht dich. Hör genau zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Позвони́те по телефо́ну: сто двена́дцать!", de="Rufen Sie an: hundertzwölf!", ziel="telefon", hinweis="Das rote Telefon auf dem Tisch.", danach=("Алло́, слу́жба спасе́ния!", "Hallo, Rettungsdienst!"), falsch=dict(monitor="Das ist der Monitor. Man kann nicht damit telefonieren.")),
    dict(ru="Посмотри́те на плака́т: како́й но́мер ско́рой?", de="Schauen Sie auf das Plakat: Welche Nummer hat der Rettungsdienst?", ziel="plakat", hinweis="An der Wand bei den Stühlen.", danach=("Сто три и сто двена́дцать.", "Hundertdrei und hundertzwölf."), falsch=dict(plakat_ruki="Das ist das Plakat über das Händewaschen.")),
    dict(ru="Встре́тьте маши́ну ско́рой по́мощи.", de="Empfangen Sie den Rettungswagen.", ziel="skoraya", hinweis="Draußen vor dem Fenster.", danach=("Они́ уже́ здесь!", "Sie sind schon da!"), falsch=dict(nosilki="Die Trage ist im Raum, der Wagen ist draußen.")),
    dict(ru="Принеси́те носи́лки!", de="Bringen Sie die Trage!", ziel="nosilki", hinweis="Sie steht am Fenster und hat Räder.", danach=("Спаси́бо, клади́те его́.", "Danke, legen Sie ihn hin."), falsch=dict(kolyaska="Das ist der Rollstuhl. Die Trage ist zum Liegen.")),
    dict(ru="Ся́дьте на куше́тку.", de="Setzen Sie sich auf die Liege.", ziel="kushetka", hinweis="на куше́тку – Akkusativ, denn wohin?", danach=("Хорошо́. Покажи́те ру́ку.", "Gut. Zeigen Sie die Hand."), falsch=dict(nosilki="Die Trage ist zum Tragen. Gesucht ist die Liege.")),
    dict(ru="Приложи́те лёд.", de="Legen Sie das Eis auf.", ziel="paket_lda", hinweis="Ein blauer Beutel auf dem Wagen.", danach=("Тепе́рь не так боли́т.", "Jetzt tut es nicht mehr so weh."), falsch=dict(tonometr="Das ist das Blutdruckmessgerät.")),
    dict(ru="Накле́йте пла́стырь.", de="Kleben Sie das Pflaster auf.", ziel="plastyr", hinweis="Die gelbe Schachtel auf dem Wagen.", danach=("Гото́во!", "Fertig!"), falsch=dict(bint="Das ist der Verband, nicht das Pflaster.")),
    dict(ru="Изме́рьте давле́ние.", de="Messen Sie den Blutdruck.", ziel="tonometr", hinweis="Das Gerät mit der Manschette.", danach=("Сто два́дцать на во́семьдесят.", "Hundertzwanzig zu achtzig."), falsch=dict(gradusnik="Damit misst man die Temperatur.")),
    dict(ru="Да́йте мне гра́дусник.", de="Geben Sie mir das Thermometer.", ziel="gradusnik", hinweis="Ein weißer Stab auf dem Wagen.", danach=("Три́дцать шесть и шесть.", "36,6."), falsch=dict(stetoskop="Das ist das Stethoskop.")),
    dict(ru="Принеси́те бинт.", de="Bringen Sie den Verband.", ziel="bint", hinweis="Die weißen Rollen am Gipsplatz.", danach=("Спаси́бо.", "Danke."), falsch=dict(gips="Das ist der Gipseimer. Der Verband sind die kleinen Rollen.")),
    dict(ru="Посмотри́те на рентге́н.", de="Schauen Sie auf das Röntgenbild.", ziel="rentgen", hinweis="Leuchtkasten an der Wand.", danach=("Ви́дите перело́м?", "Sehen Sie den Bruch?"), falsch=dict(monitor="Das ist der Monitor mit dem Puls.")),
    dict(ru="Возьми́те костыли́.", de="Nehmen Sie die Krücken.", ziel="kostyli", hinweis="Sie lehnen an der Wand.", danach=("Ходи́те осторо́жно!", "Gehen Sie vorsichtig!"), falsch=dict(kolyaska="Das ist der Rollstuhl.")),
    dict(ru="Помо́йте ру́ки.", de="Waschen Sie die Hände.", ziel="rakovina", hinweis="Tippe das Waschbecken an.", danach=("Тепе́рь ру́ки чи́стые.", "Jetzt sind die Hände sauber."), falsch=dict(mylo="Das ist der Seifenspender. Waschen kann man sich am Becken.")),
    dict(ru="Наде́ньте перча́тки.", de="Ziehen Sie die Handschuhe an.", ziel="perchatki", hinweis="Die blaue Schachtel am Gipsplatz.", danach=("Отли́чно.", "Ausgezeichnet."), falsch=dict(maska="Das ist die Maske für den Mund.")),
], auch_ziele=["plakat_ruki", "kolyaska", "gips", "stetoskop", "monitor", "mylo", "maska"])


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="travmy", titel="Was ist verletzt?", zeichen="🩹", art="luecke", runde=8,
         regel="<p><b>Er hat sich … gebrochen</b>: <b>Он слома́л ру́ку.</b> Das Körperteil steht im <b>Akkusativ</b>: рука́ → ру́ку, нога́ → но́гу, нос → нос.</p><p>„Mir tut … weh“: <b>у меня́ боли́т</b> + <b>Nominativ</b>.</p>", aufgaben=[
        _l("Де́душка слома́л …. (рука́)", "Großvater hat sich den Arm gebrochen.", "ру́ку", "Akkusativ, denn was? Endung -а́ → -у.", ("рука́", "der Arm", "Das ist der Nominativ."), ("руки́", "des Arms, Arme", "Genitiv oder Mehrzahl, gefragt ist der Akkusativ Einzahl."), blick="gips"),
        _l("Ма́льчик слома́л …. (нога́)", "Der Junge hat sich das Bein gebrochen.", "но́гу", "Akkusativ: -а́ → -у, die Betonung wandert.", ("нога́", "das Bein", "Nach слома́л steht der Akkusativ."), ("ноге́", "dem Bein, auf dem Bein", "Das ist Dativ/Präpositiv."), blick="rentgen"),
        _l("Ма́ша уда́рила …. (коле́но)", "Mascha hat sich das Knie angeschlagen.", "коле́но", "Sächlich: Akkusativ wie Nominativ.", ("коле́ну", "dem Knie", "Das ist der Dativ."), ("коле́на", "des Knies", "Das ist der Genitiv."), blick="plastyr"),
        _l("Ко́ля поре́зал …. (па́лец)", "Kolja hat sich in den Finger geschnitten.", "па́лец", "Männlich unbelebt: Akkusativ wie Nominativ.", ("па́льца", "des Fingers", "Genitiv passt hier nicht."), ("па́льцу", "dem Finger", "Das ist der Dativ."), blick="bint"),
        _l("У меня́ боли́т …. (спина́)", "Mir tut der Rücken weh.", "спина́", "Was tut weh? Das Körperteil ist Subjekt: Nominativ.", ("спи́ну", "den Rücken", "боли́т braucht den Nominativ, nicht den Akkusativ."), ("спине́", "am Rücken", "Das ist Präpositiv."), blick="kushetka"),
        _l("У де́душки боля́т …. (нога́)", "Großvater tun die Beine weh.", "но́ги", "боля́т ist Mehrzahl: Nominativ Mehrzahl но́ги.", ("нога́", "das Bein", "Zu боля́т gehört die Mehrzahl."), ("но́гу", "das Bein (Akk.)", "Kein Akkusativ nach боли́т."), blick="kostyli"),
        _l("Он уши́б …. (голова́)", "Er hat sich den Kopf gestoßen.", "го́лову", "Weiblich: Akkusativ -у, Betonung auf го́-.", ("голова́", "der Kopf", "Nach уши́б steht der Akkusativ."), ("голово́й", "mit dem Kopf", "Instrumental heißt „womit?“."), blick="paket_lda"),
    ]),
    dict(id="kuda", titel="Wohin und wo?", zeichen="🧭", art="luecke", runde=7,
         regel="<p><b>Wohin?</b> <b>на</b> / <b>в</b> + <b>Akkusativ</b>: упа́л на лёд.</p><p><b>Wo?</b> <b>на</b> / <b>в</b> + <b>Präpositiv</b>: лежи́т на льду.</p><p>Manche Wörter haben im Präpositiv die Endung <b>-у</b>: на льду, в саду́, на полу́.</p>", aufgaben=[
        _l("Де́душка упа́л на …. (лёд)", "Großvater ist aufs Eis gefallen.", "лёд", "Wohin? Akkusativ: männlich unbelebt wie der Nominativ.", ("льду", "auf dem Eis", "Das ist „wo?“. Er ist erst hingefallen."), ("льдо́м", "mit Eis", "Instrumental passt nicht zu на."), blick="pol"),
        _l("Он лежи́т на …. (лёд)", "Er liegt auf dem Eis.", "льду", "Wo? Präpositiv auf -у: на льду.", ("лёд", "das Eis", "на лёд wäre „wohin?“."), ("льдом", "mit Eis", "на verlangt hier keinen Instrumental."), blick="pol"),
        _l("Медсестра́ кладёт бинт в …. (апте́чка)", "Die Schwester legt den Verband in den Verbandskasten.", "апте́чку", "Wohin? Akkusativ: -а → -у.", ("апте́чке", "im Kasten", "Das ist „wo?“."), ("апте́чки", "des Kastens", "Genitiv passt nicht zu в „wohin“."), blick="aptechka"),
        _l("Бинт лежи́т в …. (апте́чка)", "Der Verband liegt im Verbandskasten.", "апте́чке", "Wo? Präpositiv: -а → -е.", ("апте́чку", "in den Kasten", "Das wäre „wohin?“."), ("апте́чка", "der Kasten", "Nach в steht kein Nominativ."), blick="aptechka"),
        _l("Пацие́нт ся́дет на …. (стул)", "Der Patient setzt sich auf den Stuhl.", "стул", "Wohin? Akkusativ: unbelebt wie Nominativ.", ("сту́ле", "auf dem Stuhl", "Das ist „wo?“."), ("сту́ла", "des Stuhls", "на verlangt hier keinen Genitiv."), blick="stul"),
        _l("Ско́рая стои́т под …. (окно́)", "Der Rettungswagen steht unter dem Fenster.", "окно́м", "под bei „wo?“: Instrumental, -о → -ом.", ("окно́", "das Fenster", "под окно́ wäre „wohin?“."), ("окне́", "am Fenster", "под verlangt den Instrumental."), blick="okno"),
        _l("Боль в …. (рука́)", "Schmerz im Arm.", "руке́", "в + Präpositiv, denn wo? Endung -а́ → -е́.", ("ру́ку", "in den Arm", "Das wäre „wohin?“."), ("руки́", "des Arms", "Genitiv nach в passt nicht."), blick="vrach"),
    ]),
    dict(id="imperativ", titel="Anweisungen (Sie-Form)", zeichen="🗣️", art="bauen", runde=8,
         regel="<p>Die höfliche Anweisung endet auf <b>-те</b>: дыши́ → <b>дыши́те</b>, сядь → <b>ся́дьте</b>, откро́й → <b>откро́йте</b>.</p><p>Verneinung: <b>не дыши́те</b>.</p>", aufgaben=[
        dict(ru="Ся́дьте на куше́тку.", de="Setzen Sie sich auf die Liege.", dazu=["сядь"], erkl="Ся́дьте – Sie-Form. на куше́тку – wohin? Akkusativ."),
        dict(ru="Откро́йте рот.", de="Öffnen Sie den Mund.", dazu=["откро́й"], erkl="Откро́йте – höflich; откро́й wäre „du“."),
        dict(ru="Дыши́те глубоко́.", de="Atmen Sie tief ein.", dazu=["ды́шит"], auch=["Глубоко́ дыши́те."], erkl="Дыши́те – Anweisung in der Sie-Form."),
        dict(ru="Не дви́гайте руко́й.", de="Bewegen Sie den Arm nicht.", dazu=["ру́ку"], auch=["Руко́й не дви́гайте."], erkl="дви́гать steht mit dem Instrumental: руко́й (womit?)."),
        dict(ru="Подожди́те в коридо́ре.", de="Warten Sie im Flur.", dazu=["коридо́р"], auch=["В коридо́ре подожди́те."], erkl="в коридо́ре – Präpositiv, denn wo?"),
        dict(ru="Расскажи́те, что случи́лось.", de="Erzählen Sie, was passiert ist.", dazu=["расскажи́"], erkl="Расскажи́те ist die Sie-Form (erzählen Sie), расскажи́ die du-Form (erzähl)."),
        dict(ru="Ляг на куше́тку, Ма́ша.", de="Leg dich auf die Liege, Mascha.", dazu=["ля́гте"], namen=["Ма́ша"], auch=["Ма́ша, ляг на куше́тку."], erkl="Kinder spricht man mit du an: ляг, ohne -те."),
        dict(ru="Не бо́йтесь, всё хорошо́.", de="Haben Sie keine Angst, alles ist gut.", dazu=["бо́йся"], auch=["Всё хорошо́, не бо́йтесь."], erkl="бо́йтесь ist die Sie-Form (haben Sie Angst), боя́ться die Grundform (sich fürchten)."),
    ]),
    dict(id="notruf", titel="Der Notruf", zeichen="🚨", art="paare", runde=3,
         regel="<p>Beim Notruf sagt man <b>кто</b> (wer), <b>что</b> (was) und <b>где</b> (wo). Man legt erst auf, wenn die Zentrale es sagt.</p><p>Ordne Frage und Antwort zu.</p>", aufgaben=[
        dict(titel="Die Fragen der Zentrale", paare=[["Что случи́лось?", "Was ist passiert?"], ["Где вы?", "Wo sind Sie?"], ["Как вас зову́т?", "Wie heißen Sie?"], ["Ско́лько лет пострада́вшему?", "Wie alt ist der Verletzte?"], ["Он в созна́нии?", "Ist er bei Bewusstsein?"]]),
        dict(titel="Die Antworten", paare=[["Челове́к упа́л на лёд.", "Jemand ist aufs Eis gestürzt."], ["Кра́сная пло́щадь, у музе́я.", "Roter Platz, beim Museum."], ["Меня́ зову́т Андре́й.", "Ich heiße Andrej."], ["Ему́ со́рок лет.", "Er ist vierzig Jahre alt."], ["Да, он говори́т.", "Ja, er spricht."]]),
        dict(titel="Wichtige Wörter", paare=[["пострада́вший", "der Verletzte"], ["а́дрес", "die Adresse"], ["по́мощь", "die Hilfe"], ["слу́жба спасе́ния", "der Rettungsdienst"], ["ждать", "warten"]]),
    ]),
]
