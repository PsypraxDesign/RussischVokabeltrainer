"""Jussupow-Palais, Winter 1916 (Rasputin): Wörter, Raum, fünf Lektionen, Aufträge, Übungen. Belegtes, Jussupows Erinnerungen und Legende
sind getrennt; nichts Grausames. Raum: werkzeuge/haus_blender/yusupov.py · Fakten: werkzeuge/petersburg/quellen.md
erzeugen: python -X utf8 werkzeuge/haus_inhalt.py yusupov"""
from math import pi

ZIMMER = dict(titel=("Юсу́повский дворе́ц", "Jussupow-Palais: Rasputin"), praep="в", hin=("Я иду́ в Юсу́повский дворе́ц.", "Ich gehe ins Jussupow-Palais."),
              laden="Kerzen werden angezündet …", farbe="#5b3b5e", nebenan=["nevskiy"],
              hinweis="Das Palais an der Moika im Dezember 1916: links der Salon, rechts hinter dem Bogen das Kellerzimmer. Die Lektionen trennen, was "
                      "belegt ist, was Fürst Jussupow in seinen Erinnerungen schreibt und was nur erzählt wird. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("portret", "портре́т", "das Porträt", "m", "Э́то портре́т Распу́тина.", "Das ist ein Porträt Rasputins.", "Распу́тина – Genitiv, denn wessen Porträt?"),
    ("svecha", "свеча́", "die Kerze", "f", "Свеча́ гори́т на ками́не.", "Die Kerze brennt auf dem Kamin.", "на ками́не – Präpositiv, denn wo?"),
    ("samovar", "самова́р", "der Samowar", "m", "Самова́р стои́т на столе́.", "Der Samowar steht auf dem Tisch.", "на столе́ – Präpositiv."),
    ("pirozhnoe", "пиро́жное", "das Törtchen, das Gebäck", "n", "На таре́лке лежа́т пиро́жные.", "Auf dem Teller liegen Törtchen.", "пиро́жное wird wie ein Adjektiv gebeugt."),
    ("butylka", "буты́лка", "die Flasche", "f", "Буты́лка стои́т у самова́ра.", "Die Flasche steht beim Samowar.", "у самова́ра – Genitiv nach у."),
    ("bokal", "бока́л", "das Weinglas", "m", "В бока́ле вино́.", "Im Glas ist Wein.", "в бока́ле – Präpositiv."),
    ("kamin", "ками́н", "der Kamin", "m", "В ками́не гори́т ого́нь.", "Im Kamin brennt Feuer.", "в ками́не – Präpositiv."),
    ("ogon", "ого́нь", "das Feuer", "m", "Ого́нь тёплый.", "Das Feuer ist warm.", "ого́нь ist männlich, obwohl es auf -ь endet."),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают три часа́.", "Die Uhr zeigt drei Uhr.", "часы́ gibt es nur in der Mehrzahl: пока́зывают."),
    ("shkura", "медве́жья шку́ра", "das Bärenfell", "f", "На полу́ лежи́т медве́жья шку́ра.", "Auf dem Boden liegt ein Bärenfell.", "на полу́ – auf dem Boden, mit betontem -у́."),
    ("raspyatie", "распя́тие", "das Kruzifix", "n", "Распя́тие стои́т на шка́фу.", "Das Kruzifix steht auf dem Schrank.", "на шка́фу – Präpositiv mit -у́."),
    ("shuba", "шу́ба", "der Pelzmantel", "f", "Шу́ба виси́т на ве́шалке.", "Der Pelzmantel hängt am Ständer.", "на ве́шалке – Präpositiv."),
    ("galosha", "гало́ша", "der Überschuh (Galosche)", "f", "Гало́шу нашли́ на льду.", "Den Überschuh fand man auf dem Eis.", "на льду – Präpositiv von лёд, mit betontem -у́."),
    ("protokol", "протоко́л", "das Protokoll", "m", "Протоко́л вскры́тия поте́рян.", "Das Obduktionsprotokoll ist verloren.", "вскры́тия – Genitiv, denn wessen Protokoll?"),
    ("pismo", "письмо́", "der Brief", "n", "Письмо́ лежи́т в витри́не.", "Der Brief liegt in der Vitrine.", "в витри́не – Präpositiv."),
    ("gazeta", "газе́та", "die Zeitung", "f", "Газе́та пи́шет о Распу́тине.", "Die Zeitung schreibt über Rasputin.", "о Распу́тине – о + Präpositiv."),
    ("royal", "роя́ль", "der Flügel (Klavier)", "m", "Роя́ль стои́т у окна́.", "Der Flügel steht am Fenster.", "роя́ль ist männlich: у окна́ – Genitiv nach у."),
    ("grammofon", "граммофо́н", "das Grammofon", "m", "Граммофо́н игра́ет му́зыку.", "Das Grammofon spielt Musik.", "му́зыку – Akkusativ, denn was spielt es?"),
]

U = [
    ("stol", "стол", "der Tisch", "m", "Стол накры́т.", "Der Tisch ist gedeckt.", "накры́т – Kurzform, männlich wie стол."),
    ("stolik", "сто́лик", "das Tischchen", "m", "На сто́лике лежи́т газе́та.", "Auf dem Tischchen liegt eine Zeitung.", "на сто́лике – Präpositiv."),
    ("stul", "стул", "der Stuhl", "m", "Стул стои́т у стола́.", "Der Stuhl steht am Tisch.", "у стола́ – Genitiv nach у."),
    ("divan", "дива́н", "das Sofa", "m", "Дива́н мя́гкий.", "Das Sofa ist weich.", "на дива́не – auf dem Sofa."),
    ("podushka", "поду́шка", "das Kissen", "f", "Поду́шка кра́сная.", "Das Kissen ist rot.", "на поду́шке – Präpositiv."),
    ("okno", "окно́", "das Fenster", "n", "За окно́м Мо́йка.", "Hinter dem Fenster ist die Moika.", "за окно́м – Instrumental, denn wo? за."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "На подоко́ннике нет цвето́в.", "Auf der Fensterbank sind keine Blumen.", "нет цвето́в – Genitiv Mehrzahl nach нет."),
    ("shtory", "што́ры", "die Vorhänge", "pl", "Што́ры откры́ты.", "Die Vorhänge sind offen.", "што́ры ist Mehrzahl: откры́ты."),
    ("karniz", "карни́з", "die Vorhangstange", "m", "Што́ры вися́т на карни́зе.", "Die Vorhänge hängen an der Stange.", "на карни́зе – Präpositiv."),
    ("zerkalo", "зе́ркало", "der Spiegel", "n", "Зе́ркало в золото́й ра́ме.", "Der Spiegel hat einen goldenen Rahmen.", "в ра́ме – Präpositiv."),
    ("lyustra", "лю́стра", "der Kronleuchter", "f", "Лю́стра виси́т на потолке́.", "Der Kronleuchter hängt an der Decke.", "на потолке́ – an der Decke."),
    ("kovyor", "ковёр", "der Teppich", "m", "Ковёр лежи́т на полу́.", "Der Teppich liegt auf dem Boden.", "Genitiv: ковра́ – das ё verschwindet."),
    ("tsvetok", "цвето́к", "die Pflanze, Blume", "m", "Цвето́к стои́т в углу́.", "Die Pflanze steht in der Ecke.", "в углу́ – Präpositiv mit -у́."),
    ("arka", "а́рка", "der Bogen", "f", "За а́ркой ко́мната.", "Hinter dem Bogen ist ein Zimmer.", "за а́ркой – Instrumental, denn wo? за."),
    ("klavishi", "кла́виши", "die Tasten", "pl", "Кла́виши бе́лые и чёрные.", "Die Tasten sind weiß und schwarz.", "Einzahl: кла́виша."),
    ("skatert", "ска́терть", "die Tischdecke", "f", "На столе́ бе́лая ска́терть.", "Auf dem Tisch ist eine weiße Decke.", "ска́терть ist weiblich: бе́лая."),
    ("tarelka", "таре́лка", "der Teller", "f", "Таре́лка пуста́я.", "Der Teller ist leer.", "на таре́лке – auf dem Teller."),
    ("shkaf", "шкаф", "der Schrank", "m", "Шкаф из чёрного де́рева.", "Der Schrank ist aus Ebenholz.", "из чёрного де́рева – Genitiv nach из."),
    ("vitrina", "витри́на", "die Vitrine", "f", "В витри́не протоко́л.", "In der Vitrine ist das Protokoll.", "в витри́не – Präpositiv."),
    ("lestnitsa", "ле́стница", "die Treppe", "f", "Ле́стница ведёт вверх.", "Die Treppe führt nach oben.", "по ле́стнице – die Treppe hinauf."),
    ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа гори́т.", "Die Lampe brennt.", "Die Lampe im Keller hängt über dem Tisch."),
    ("pol", "пол", "der Fußboden", "m", "Пол деревя́нный.", "Der Fußboden ist aus Holz.", "на полу́ – auf dem Boden."),
    ("stena", "стена́", "die Wand", "f", "На стене́ портре́т.", "An der Wand ist ein Porträt.", "на стене́ – Präpositiv."),
    ("potolok", "потоло́к", "die Decke (im Raum)", "m", "Потоло́к высо́кий.", "Die Decke ist hoch.", "на потолке́ – an der Decke."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "Mehrzahl: пли́нтусы."),
    ("dver", "дверь", "die Tür", "f", "Дверь закры́та.", "Die Tür ist zu.", "дверь ist weiblich: закры́та."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Schalter ist bei der Tür.", "у две́ри – Genitiv."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка внизу́.", "Die Steckdose ist unten.", "внизу́ – unten."),
    ("gid", "экскурсово́д", "die Museumsführerin", "m", "Экскурсово́д расска́зывает.", "Die Führerin erzählt.", "экскурсово́д ist grammatisch männlich, auch für eine Frau."),
    ("devochka", "де́вочка", "das Mädchen", "f", "Де́вочка слу́шает.", "Das Mädchen hört zu.", "де́вочка – weiblich."),
    ("muzhchina", "мужчи́на", "der Mann", "m", "Мужчи́на спра́шивает.", "Der Mann fragt.", "мужчи́на ist männlich, obwohl es auf -а endet."),
]

GID = dict(name="Ли́дия Па́вловна", stimme="weiblich", frau=True, haar="#8a8378", oben="#4a3b5e", hose="#2f2b38", wort="gid")
ANDREY = dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", wort="muzhchina")
MASHA = dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, wort="devochka")

RAUM = dict(
    helligkeit=1.5,     # Umgebungslicht für die Menschen im endgültig gebackenen Raum
    start=dict(x=4.9, z=-0.7, dreh=0.25, neig=0.0),
    orte=[dict(ru="Дворе́ц", de="Salon und Keller"),
          dict(ru="Сало́н", de="Salon mit Flügel und Fenster", x=3.0, z=-2.6, dreh=0.1, neig=0.0),
          dict(ru="Окно́ на Мо́йку", de="Fenster zur Moika", x=3.4, z=-4.4, dreh=0.0, neig=0.05),
          dict(ru="Подва́л", de="Kellerzimmer mit Tisch", x=6.4, z=-2.0, dreh=-1.0, neig=-0.12),
          dict(ru="Ками́н", de="Kamin und Uhr", x=8.4, z=-2.6, dreh=-pi / 2, neig=0.0),
          dict(ru="Витри́на", de="Protokoll und Brief", x=9.6, z=-4.6, dreh=0.0, neig=-0.35)],
    spiegel=[3.0, 2.0, -3.5],
    figuren=dict(
        gid=dict(GID, x=6.7, z=-4.7, ry=0.5),
        andrey=dict(ANDREY, x=3.9, z=-1.6, ry=1.6),
        masha=dict(MASHA, x=4.3, z=-2.5, ry=1.6)),
)

Q_BIO = ["ru.wikipedia.org: Распутин, Григорий Ефимович", "https://ru.wikipedia.org/wiki/Распутин,_Григорий_Ефимович"]
Q_MORD = ["ru.wikipedia.org: Убийство Григория Распутина", "https://ru.wikipedia.org/wiki/Убийство_Григория_Распутина"]
Q_SPBU = ["spbu.ru: 100 лет со дня убийства Распутина", "https://spbu.ru/news-events/universitet-v-smi/100-let-so-dnya-ubiystva-rasputina"]

GESCHICHTEN = [
    dict(id="kto", ru="Кто тако́й Распу́тин?", de="Wer war Rasputin?", zeichen="🧔", thema="Der Mann aus Sibirien", quellen=[Q_BIO],
         szenen=[
             dict(ru="Э́то портре́т Григо́рия Распу́тина.", de="Das ist ein Porträt Grigori Rasputins.", blick="portret", ort=1),
             dict(ru="Он роди́лся в ты́сяча восемьсо́т шестьдеся́т девя́том году́.", de="Er wurde 1869 geboren.", wer="gid", ort=1),
             dict(ru="Его́ дере́вня – Покро́вское в Сиби́ри.", de="Sein Dorf war Pokrowskoje in Sibirien.", wer="gid", ort=1),
             dict(ru="Пото́м он прие́хал в Петербу́рг.", de="Dann kam er nach Petersburg.", blick="okno", ort=2),
             dict(ru="В ты́сяча девятьсо́т пя́том году́ он познако́мился с царём.", de="1905 lernte er den Zaren kennen.", wer="gid", ort=1),
             dict(ru="Цари́ца ему́ ве́рила.", de="Die Zarin glaubte ihm.", wer="gid", ort=1),
             dict(ru="Мно́гие лю́ди его́ не люби́ли.", de="Viele Menschen mochten ihn nicht.", wer="andrey", ort=1),
             dict(ru="В ты́сяча девятьсо́т четы́рнадцатом году́ же́нщина ра́нила его́ ножо́м.", de="1914 verwundete ihn eine Frau mit einem Messer.", wer="gid", ort=1),
             dict(ru="Он вы́жил.", de="Er überlebte.", wer="gid", ort=1),
         ],
         fragen=[
             ("Отку́да Распу́тин?", "Woher kommt Rasputin?", ("Из Сиби́ри.", "Aus Sibirien."),
              [("Из Петербу́рга.", "Aus Petersburg.", "Dorthin zog er erst später."), ("Из Москвы́.", "Aus Moskau.", "Der dritte Satz nennt die Gegend.")]),
             ("С кем он познако́мился в пя́том году́?", "Wen lernte er 1905 kennen?", ("С царём.", "Den Zaren."),
              [("С матро́сом.", "Einen Matrosen.", "Im Satz steht с царём."), ("С врачо́м.", "Einen Arzt.", "Siehe den fünften Satz.")]),
             ("Кто ему́ ве́рил?", "Wer glaubte ihm?", ("Цари́ца.", "Die Zarin."),
              [("Мно́гие лю́ди.", "Viele Menschen.", "Die mochten ihn nicht."), ("Никто́.", "Niemand.", "Die Zarin glaubte ihm.")]),
             ("Что бы́ло в четы́рнадцатом году́?", "Was war 1914?", ("Его́ ра́нили.", "Man verwundete ihn."),
              [("Он у́мер.", "Er starb.", "Er überlebte."), ("Он стал царём.", "Er wurde Zar.", "Das stimmt nicht.")]),
         ], ordnen=[2, 3, 4, 5, 8]),
    dict(id="bolezn", ru="Больно́й насле́дник", de="Der kranke Thronfolger", zeichen="🩺", thema="Die Krankheit von Alexej", quellen=[Q_BIO, Q_SPBU],
         szenen=[
             dict(ru="Э́то насле́дник Алексе́й, сын царя́.", de="Das ist der Thronfolger Alexej, der Sohn des Zaren.", blick="portret", ort=1),
             dict(ru="У ма́льчика была́ гемофили́я.", de="Der Junge hatte Hämophilie.", wer="gid", ort=1),
             dict(ru="При э́той боле́зни кровь пло́хо свёртывается.", de="Bei dieser Krankheit gerinnt das Blut schlecht.", wer="gid", ort=1),
             dict(ru="Мать о́чень боя́лась за сы́на.", de="Die Mutter hatte große Angst um den Sohn.", wer="gid", ort=1),
             dict(ru="Она́ ду́мала, что Распу́тин мо́жет помо́чь.", de="Sie glaubte, Rasputin könne helfen.", wer="gid", ort=1),
             dict(ru="Поэ́тому он ча́сто быва́л у царско́й семьи́.", de="Deshalb war er oft bei der Zarenfamilie.", wer="andrey", ort=1),
             dict(ru="Как он помога́л, то́чно никто́ не зна́ет.", de="Wie er half, weiß niemand genau.", wer="gid", ort=1),
             dict(ru="Ста́ли говори́ть: «Распу́тин пра́вит страно́й».", de="Man begann zu sagen: „Rasputin regiert das Land.“", blick="gazeta", ort=1),
             dict(ru="Э́то вре́дило царю́.", de="Das schadete dem Zaren.", wer="gid", ort=1),
         ],
         fragen=[
             ("Что бы́ло у Алексе́я?", "Was hatte Alexej?", ("Гемофили́я.", "Hämophilie."),
              [("Грипп.", "Grippe.", "Es war eine Krankheit des Blutes."), ("Ничего́.", "Nichts.", "Der zweite Satz nennt die Krankheit.")]),
             ("За кого́ боя́лась мать?", "Um wen hatte die Mutter Angst?", ("За сы́на.", "Um den Sohn."),
              [("За Распу́тина.", "Um Rasputin.", "Sie hoffte auf seine Hilfe."), ("За царя́.", "Um den Zaren.", "Die Angst galt dem Kind.")]),
             ("Почему́ Распу́тин быва́л у семьи́?", "Warum war Rasputin bei der Familie?", ("Она́ ве́рила, что он помо́жет.", "Sie glaubte, er werde helfen."),
              [("Он был врачо́м.", "Er war Arzt.", "Er war kein Arzt."), ("Он был сы́ном.", "Er war der Sohn.", "Der Sohn war Alexej.")]),
             ("Что говори́ли лю́ди?", "Was sagten die Leute?", ("Он пра́вит страно́й.", "Er regiert das Land."),
              [("Он у́чит дете́й.", "Er unterrichtet Kinder.", "Siehe den achten Satz."), ("Он лю́бит мо́ре.", "Er liebt das Meer.", "Siehe den achten Satz.")]),
         ], ordnen=[1, 2, 5, 6, 8]),
    dict(id="noch", ru="Ночь на Мо́йке", de="Die Nacht an der Moika", zeichen="🌙", thema="Was in der Nacht zum 17. Dezember 1916 geschah", quellen=[Q_MORD, Q_SPBU],
         szenen=[
             dict(ru="Э́то была́ ночь на семна́дцатое декабря́ ты́сяча девятьсо́т шестна́дцатого го́да.", de="Es war die Nacht zum 17. Dezember 1916 (alter Kalender).", wer="gid", ort=3),
             dict(ru="Князь Фе́ликс Юсу́пов пригласи́л Распу́тина в свой дворе́ц.", de="Fürst Felix Jussupow lud Rasputin in sein Palais ein.", blick="portret", ort=1),
             dict(ru="В де́ле уча́ствовали Юсу́пов, Пуришке́вич, вели́кий князь Дми́трий, Сухо́тин и до́ктор Лазове́рт.", de="Beteiligt waren Jussupow, Purischkewitsch, Großfürst Dmitri, Suchotin und Doktor Lasowert.", wer="gid", ort=3),
             dict(ru="Его́ привели́ в подва́льную ко́мнату.", de="Man führte ihn in ein Kellerzimmer.", blick="stol", ort=3),
             dict(ru="Юсу́пов пи́шет, что там бы́ли пиро́жные с я́дом.", de="Jussupow schreibt, dort habe es vergiftete Törtchen gegeben.", blick="pirozhnoe", ort=3),
             dict(ru="Пото́м Распу́тина застрели́ли.", de="Dann wurde Rasputin erschossen.", wer="gid", ort=3),
             dict(ru="Те́ло увезли́ и бро́сили в ре́ку с моста́.", de="Die Leiche fuhr man weg und warf sie von einer Brücke in den Fluss.", blick="okno", ort=2),
             dict(ru="Э́то был Большо́й Петро́вский мост над Ма́лой Не́вкой.", de="Es war die Große Petrowski-Brücke über die Kleine Newka.", wer="gid", ort=2),
             dict(ru="Семна́дцатого декабря́ по ста́рому сти́лю – э́то тридца́тое по но́вому.", de="Der 17. Dezember nach altem Stil ist der 30. nach neuem.", wer="andrey", ort=3),
         ],
         fragen=[
             ("Кто пригласи́л Распу́тина?", "Wer lud Rasputin ein?", ("Юсу́пов.", "Jussupow."),
              [("Царь.", "Der Zar.", "Der zweite Satz nennt den Fürsten."), ("Экскурсово́д.", "Die Führerin.", "Die Führerin erzählt nur.")]),
             ("Где они́ бы́ли?", "Wo waren sie?", ("В подва́ле.", "Im Keller."),
              [("На ле́стнице.", "Auf der Treppe.", "Siehe den vierten Satz."), ("В метро́.", "In der Metro.", "1916 gab es in Petersburg keine Metro.")]),
             ("Отку́да мы зна́ем о пиро́жных?", "Woher wissen wir von den Törtchen?", ("Из воспомина́ний Юсу́пова.", "Aus Jussupows Erinnerungen."),
              [("Из протоко́ла вскры́тия.", "Aus dem Obduktionsprotokoll.", "Jussupow schreibt es; das Protokoll fand kein Gift."), ("Из телегра́ммы царя́.", "Aus einem Telegramm des Zaren.", "Davon ist nicht die Rede.")]),
             ("Куда́ бро́сили те́ло?", "Wohin warf man die Leiche?", ("В ре́ку.", "In den Fluss."),
              [("В ками́н.", "In den Kamin.", "Siehe den siebten Satz."), ("В подва́л.", "In den Keller.", "Sie wurde weggefahren.")]),
         ], ordnen=[2, 4, 5, 6, 7]),
    dict(id="legenda", ru="Леге́нда и факт", de="Legende und Befund", zeichen="🔍", thema="Was die Untersuchung wirklich ergab", quellen=[Q_MORD, Q_SPBU],
         szenen=[
             dict(ru="Об э́той но́чи мно́го расска́зывают.", de="Über diese Nacht wird viel erzählt.", wer="gid", ort=3),
             dict(ru="Говоря́т, что яд на него́ не поде́йствовал.", de="Man sagt, das Gift habe nicht gewirkt.", blick="bokal", ort=3),
             dict(ru="Говоря́т, что он утону́л в реке́.", de="Man sagt, er sei im Fluss ertrunken.", blick="galosha", ort=3),
             dict(ru="Э́то расска́зы уча́стников, а не докуме́нты.", de="Das sind Erzählungen der Beteiligten, keine Dokumente.", wer="gid", ort=5),
             dict(ru="Профе́ссор Косоро́тов сде́лал вскры́тие.", de="Professor Kossorotow führte die Obduktion durch.", blick="protokol", ort=5),
             dict(ru="Он сказа́л: сме́рть наступи́ла от поте́ри кро́ви по́сле вы́стрела.", de="Er sagte: Der Tod trat durch Blutverlust nach einem Schuss ein.", wer="gid", ort=5),
             dict(ru="Яд не подтверди́лся.", de="Gift ließ sich nicht nachweisen.", blick="protokol", ort=5),
             dict(ru="Призна́ков утопле́ния не нашли́.", de="Zeichen des Ertrinkens fand man nicht.", blick="protokol", ort=5),
             dict(ru="Сам протоко́л пото́м поте́ряли.", de="Das Protokoll selbst ging später verloren.", blick="protokol", ort=5),
         ],
         fragen=[
             ("Кто сде́лал вскры́тие?", "Wer führte die Obduktion durch?", ("Профе́ссор Косоро́тов.", "Professor Kossorotow."),
              [("До́ктор Лазове́рт.", "Doktor Lasowert.", "Er gehörte zu den Beteiligten."), ("Юсу́пов.", "Jussupow.", "Er war Fürst, kein Gerichtsmediziner.")]),
             ("От чего́ наступи́ла сме́рть?", "Woran trat der Tod ein?", ("От поте́ри кро́ви.", "Durch Blutverlust."),
              [("От я́да.", "Durch Gift.", "Gift ließ sich nicht nachweisen."), ("От воды́.", "Durch Wasser.", "Zeichen des Ertrinkens fehlten.")]),
             ("Что тако́е расска́зы уча́стников?", "Was sind Erzählungen der Beteiligten?", ("Не докуме́нты.", "Keine Dokumente."),
              [("Протоко́лы.", "Protokolle.", "Siehe den vierten Satz."), ("Фа́кты суда́.", "Gerichtliche Tatsachen.", "Ein Gericht hat das nicht entschieden.")]),
             ("Что пото́м случи́лось с протоко́лом?", "Was geschah später mit dem Protokoll?", ("Его́ поте́ряли.", "Es ging verloren."),
              [("Его́ напеча́тали.", "Man druckte es.", "Siehe den letzten Satz."), ("Его́ подари́ли музе́ю.", "Man schenkte es dem Museum.", "Siehe den letzten Satz.")]),
         ], ordnen=[1, 2, 5, 6, 9]),
    dict(id="potom", ru="Что бы́ло пото́м?", de="Was danach kam", zeichen="📜", thema="Folgen: Verbannung, Grab, Revolution", quellen=[Q_MORD],
         szenen=[
             dict(ru="Девятна́дцатого декабря́ те́ло нашли́ подо льдом.", de="Am 19. Dezember fand man die Leiche unter dem Eis.", blick="okno", ort=2),
             dict(ru="Гало́шу нашли́ на льду.", de="Einen Überschuh fand man auf dem Eis.", blick="galosha", ort=3),
             dict(ru="Вели́кого кня́зя Дми́трия отпра́вили в Пе́рсию.", de="Großfürst Dmitri schickte man nach Persien.", wer="gid", ort=3),
             dict(ru="Юсу́пова отпра́вили в дере́вню Раки́тное.", de="Jussupow schickte man auf das Gut Rakitnoje.", wer="gid", ort=3),
             dict(ru="Пуришке́вич оста́лся на свобо́де.", de="Purischkewitsch blieb in Freiheit.", wer="gid", ort=3),
             dict(ru="Распу́тина похорони́ли в Ца́рском Селе́.", de="Rasputin wurde in Zarskoje Selo beerdigt.", wer="andrey", ort=3),
             dict(ru="В ма́рте семна́дцатого го́да те́ло вы́копали и сожгли́.", de="Im März 1917 grub man die Leiche aus und verbrannte sie.", wer="gid", ort=4),
             dict(ru="В э́то вре́мя царя́ уже́ не́ было на тро́не.", de="Zu dieser Zeit saß der Zar nicht mehr auf dem Thron.", wer="gid", ort=4),
             dict(ru="Сего́дня в Юсу́повском дворце́ музе́й.", de="Heute ist im Jussupow-Palais ein Museum.", wer="masha", ort=0),
         ],
         fragen=[
             ("Где нашли́ те́ло?", "Wo fand man die Leiche?", ("Подо льдом.", "Unter dem Eis."),
              [("В ками́не.", "Im Kamin.", "Siehe den ersten Satz."), ("В саду́.", "Im Garten.", "Siehe den ersten Satz.")]),
             ("Куда́ отпра́вили Дми́трия?", "Wohin schickte man Dmitri?", ("В Пе́рсию.", "Nach Persien."),
              [("В Сиби́рь.", "Nach Sibirien.", "Siehe den dritten Satz."), ("В Раки́тное.", "Nach Rakitnoje.", "Dorthin kam Jussupow.")]),
             ("Кто оста́лся на свобо́де?", "Wer blieb in Freiheit?", ("Пуришке́вич.", "Purischkewitsch."),
              [("Юсу́пов.", "Jussupow.", "Er wurde aufs Gut geschickt."), ("Дми́трий.", "Dmitri.", "Er kam nach Persien.")]),
             ("Что сего́дня во дворце́?", "Was ist heute im Palais?", ("Музе́й.", "Ein Museum."),
              [("Вокза́л.", "Ein Bahnhof.", "Siehe den letzten Satz."), ("Шко́ла.", "Eine Schule.", "Siehe den letzten Satz.")]),
         ], ordnen=[1, 3, 6, 7, 9]),
]

# Kameras je Satz: (Standort, Platz der Führerin, Platz von Andrej), damit das Gemeinte und wer spricht zusammen im Bild sind
def _da(x, z, ry):
    return dict(x=x, z=z, ry=ry, weg=False)


_BLICK = dict(
    R=(dict(x=3.4, z=-3.6, dreh=pi / 2, neig=0.04), _da(0.8, -4.4, pi / 2), _da(0.9, -3.05, pi / 2)),          # Rasputins Porträt
    A=(dict(x=2.0, z=-3.8, dreh=0.15, neig=0.03), _da(2.2, -5.75, 0.0), None),                                 # Porträt Alexejs
    W=(dict(x=3.4, z=-3.4, dreh=0.0, neig=0.03), _da(4.8, -5.6, -0.4), None),                                  # Fenster zur Moika
    K=(dict(x=6.4, z=-2.0, dreh=-1.0, neig=-0.1), _da(8.9, -4.7, -0.8), _da(7.7, -4.7, -0.5)),                 # Kellerzimmer
    V=(dict(x=9.6, z=-3.9, dreh=0.05, neig=-0.22), _da(9.0, -6.2, 0.3), None),                                 # Vitrine
    G=(dict(x=6.9, z=-2.7, dreh=pi - 0.1, neig=-0.3), _da(7.5, -0.8, pi), None),                               # Galoschen und Pelz
    Z=(0, None, None),                                                                                         # das ganze Palais
)
_FOLGE = dict(kto="RRRRRRRRR", bolezn="AAAARRRRR", noch="KRKKKKWWK", legenda="KKKVVVVVV", potom="WGKKKRRKZ")

for _g in GESCHICHTEN:
    assert len(_FOLGE[_g["id"]]) == len(_g["szenen"]), _g["id"]
    for _s, _k in zip(_g["szenen"], _FOLGE[_g["id"]]):
        _ort, _gid, _andrey = _BLICK[_k]
        _s.pop("blick", None)
        _s["ort"] = _ort
        _fig = {n: f for n, f in (("gid", _gid), ("andrey", _andrey)) if f}
        _s["figuren"] = _fig or None


AUFTRAG = dict(stufe="Spurensuche", titel="Сле́ды той но́чи", text="Die Führerin schickt dich auf Spurensuche. Hör genau zu und tippe das Richtige an.", runde=8, aufgaben=[
    dict(ru="Найди́те портре́т Распу́тина.", de="Finden Sie das Porträt Rasputins.", ziel="portret", hinweis="An der linken Wand im Salon.", danach=("Вот он.", "Da ist er.")),
    dict(ru="Зажги́те свечу́.", de="Zünden Sie die Kerze an.", ziel="svecha", hinweis="свечу́ – Akkusativ, denn was zünden Sie an?", danach=("Стано́вится светле́е.", "Es wird heller.")),
    dict(ru="Нале́йте чай из самова́ра.", de="Schenken Sie Tee aus dem Samowar ein.", ziel="samovar", hinweis="из самова́ра – Genitiv nach из.", danach=("Осторо́жно, горячо́!", "Vorsicht, heiß!"), falsch=dict(butylka="Das ist die Weinflasche.")),
    dict(ru="Посмотри́те на пиро́жные.", de="Schauen Sie auf die Törtchen.", ziel="pirozhnoe", hinweis="Auf dem hohen Teller.", danach=("Их мо́жно есть то́лько гла́зами.", "Die darf man nur mit den Augen essen.")),
    dict(ru="Покажи́те ками́н.", de="Zeigen Sie den Kamin.", ziel="kamin", hinweis="An der rechten Wand.", danach=("Здесь тепло́.", "Hier ist es warm."), falsch=dict(shkaf="Das ist der Schrank.")),
    dict(ru="Ско́лько вре́мени? Посмотри́те на часы́.", de="Wie spät ist es? Schauen Sie auf die Uhr.", ziel="chasy", hinweis="Auf dem Kamin.", danach=("Три часа́ но́чи.", "Drei Uhr nachts.")),
    dict(ru="Найди́те гало́шу.", de="Finden Sie den Überschuh.", ziel="galosha", hinweis="Beim Pelzmantel.", danach=("Ва́жная ули́ка!", "Ein wichtiges Indiz!")),
    dict(ru="Прочита́йте протоко́л.", de="Lesen Sie das Protokoll.", ziel="protokol", hinweis="In der Vitrine.", danach=("Здесь фа́кты.", "Hier stehen die Tatsachen."), falsch=dict(pismo="Das ist der Brief.", gazeta="Das ist die Zeitung.")),
    dict(ru="Возьми́те газе́ту.", de="Nehmen Sie die Zeitung.", ziel="gazeta", hinweis="Auf dem Tischchen.", danach=("Ста́рая газе́та.", "Eine alte Zeitung.")),
    dict(ru="Откро́йте окно́ на Мо́йку.", de="Öffnen Sie das Fenster zur Moika.", ziel="okno", hinweis="на Мо́йку – Akkusativ, denn wohin?", danach=("Идёт снег.", "Es schneit.")),
    dict(ru="Ся́дьте на дива́н.", de="Setzen Sie sich auf das Sofa.", ziel="divan", hinweis="на дива́н – Akkusativ, denn wohin?", danach=("Отдохни́те.", "Ruhen Sie sich aus.")),
    dict(ru="Включи́те граммофо́н.", de="Schalten Sie das Grammofon ein.", ziel="grammofon", hinweis="Mit dem goldenen Trichter.", danach=("Игра́ет му́зыка.", "Musik spielt."), falsch=dict(royal="Das ist der Flügel, er braucht einen Spieler.")),
    dict(ru="Наде́ньте шу́бу.", de="Ziehen Sie den Pelzmantel an.", ziel="shuba", hinweis="Am Ständer neben der Tür.", danach=("Тепе́рь не хо́лодно.", "Jetzt ist es nicht kalt.")),
    dict(ru="Поигра́йте на роя́ле.", de="Spielen Sie auf dem Flügel.", ziel="royal", hinweis="на роя́ле – на + Präpositiv: ein Instrument spielen.", danach=("Краси́во!", "Schön!")),
], auch_ziele=["raspyatie", "shkura", "bokal", "lyustra", "zerkalo", "skatert", "vitrina", "shkaf", "lestnitsa", "pismo"])


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="istochnik", titel="Wer sagt das?", zeichen="🔍", art="luecke", runde=6,
         regel="<p><b>По докуме́нтам</b> (laut Akten) · <b>Юсу́пов пи́шет</b> (Jussupow schreibt) · <b>Говоря́т</b> (man sagt, unbelegt)</p>",
         aufgaben=[
             _l("Сме́рть от поте́ри кро́ви: …", "Tod durch Blutverlust: …", "по докуме́нтам", "Das stammt aus der Obduktion.", ("говоря́т", "man sagt", "Das ist der Befund der Obduktion."), ("Юсу́пов пи́шет", "Jussupow schreibt", "Die Erklärung kommt vom Arzt.")),
             _l("Пиро́жные с я́дом: …", "Vergiftete Törtchen: …", "Юсу́пов пи́шет", "Jussupow erzählt es in seinen Erinnerungen.", ("по докуме́нтам", "laut Akten", "Gift wurde nicht nachgewiesen."), ("так сказа́л врач", "so sagte der Arzt", "Der Arzt fand kein Gift.")),
             _l("Он утону́л: …", "Er ist ertrunken: …", "говоря́т", "Das wird erzählt, die Obduktion fand keine Zeichen.", ("по докуме́нтам", "laut Akten", "Die Obduktion fand keine Zeichen des Ertrinkens."), ("Косоро́тов пи́шет", "Kossorotow schreibt", "Er sagte das Gegenteil.")),
             _l("Гало́шу нашли́ на льду: …", "Ein Überschuh lag auf dem Eis: …", "по докуме́нтам", "Das ist ein Fundstück der Ermittlung.", ("говоря́т, что нет", "man sagt: nein", "Der Fund ist belegt."), ("ника́к нет", "keineswegs", "Das ist keine Antwort auf die Frage.")),
             _l("Яд не поде́йствовал: …", "Das Gift wirkte nicht: …", "говоря́т", "Das ist die berühmte Legende.", ("по докуме́нтам", "laut Akten", "Gift wurde gar nicht nachgewiesen."), ("врач ви́дел э́то", "der Arzt sah das", "Der Arzt war nicht dabei.")),
             _l("Дми́трия отпра́вили в Пе́рсию: …", "Dmitri kam nach Persien: …", "по докуме́нтам", "Die Verbannung ist belegt.", ("говоря́т", "man sagt", "Das ist kein Gerücht."), ("яд не поде́йствовал", "das Gift wirkte nicht", "Das passt nicht zur Frage.")),
         ]),
    dict(id="proshloe", titel="Er kam, sie kam", zeichen="🕰️", art="luecke", runde=7,
         regel="<p>In der Vergangenheit richtet sich das Verb nach dem Geschlecht: <b>он прие́хал</b>, <b>она́ прие́хала</b>, <b>оно́ бы́ло</b>, <b>они́ прие́хали</b>.</p>",
         aufgaben=[
             _l("Распу́тин … в Петербу́рг.", "Rasputin kam nach Petersburg.", "прие́хал", "он – männlich: -л.", ("прие́хала", "kam (weiblich)", "Распу́тин ist ein Mann."), ("прие́хали", "kamen", "Mehrzahl; hier eine Person.")),
             _l("Цари́ца ему́ … .", "Die Zarin glaubte ihm.", "ве́рила", "она́ – weiblich: -ла.", ("ве́рил", "glaubte (männlich)", "Цари́ца ist weiblich."), ("ве́рили", "glaubten", "Mehrzahl; hier eine Frau.")),
             _l("Сын … о́чень бо́лен.", "Der Sohn war sehr krank.", "был", "он ist männlich: был.", ("была́", "war (weiblich)", "Сын ist männlich."), ("бы́ло", "war (sächlich)", "Сын ist männlich.")),
             _l("Те́ло … подо льдом.", "Die Leiche war unter dem Eis.", "бы́ло", "те́ло ist sächlich: -ло.", ("был", "war (männlich)", "те́ло ist sächlich."), ("была́", "war (weiblich)", "те́ло ist sächlich.")),
             _l("Они́ … в подва́ле.", "Sie waren im Keller.", "бы́ли", "они́ – Mehrzahl: -ли.", ("был", "war", "Они́ ist Mehrzahl."), ("была́", "war (weiblich)", "Они́ ist Mehrzahl.")),
             _l("Ночь … холо́дная.", "Die Nacht war kalt.", "была́", "ночь ist weiblich: была́.", ("был", "war (männlich)", "ночь ist weiblich, obwohl sie auf -ь endet."), ("бы́ли", "waren", "Eine Nacht, keine Mehrzahl.")),
             _l("Андре́й … газе́ту.", "Andrei brachte eine Zeitung.", "принёс", "он – принёс, ohne -л.", ("принесла́", "brachte (weiblich)", "Андре́й ist ein Mann."), ("принесли́", "brachten", "Mehrzahl.")),
         ]),
    dict(id="govoryat", titel="Man sagt, dass …", zeichen="🗣️", art="bauen", runde=6,
         regel="<p><b>Говоря́т, что …</b> = man sagt, dass … (unbelegt). <b>По слова́м</b> + Genitiv = nach den Worten von …</p>",
         aufgaben=[
             dict(ru="Говоря́т, что яд не поде́йствовал.", de="Man sagt, das Gift habe nicht gewirkt.", dazu=["врач"], erkl="что leitet den Nebensatz ein: Komma davor."),
             dict(ru="Говоря́т, что он утону́л в реке́.", de="Man sagt, er sei im Fluss ertrunken.", dazu=["в реку́"], erkl="в реке́ – Präpositiv, denn wo?"),
             dict(ru="Юсу́пов пи́шет, что бы́ли пиро́жные.", de="Jussupow schreibt, es habe Törtchen gegeben.", dazu=["был"], erkl="пиро́жные – Mehrzahl: бы́ли."),
             dict(ru="По слова́м врача́, сме́рть наступи́ла от поте́ри кро́ви.", de="Nach den Worten des Arztes trat der Tod durch Blutverlust ein.", dazu=["врач"], erkl="по слова́м + Genitiv: врач → врача́."),
             dict(ru="Никто́ то́чно не зна́ет, как он помога́л.", de="Niemand weiß genau, wie er half.", dazu=["что"], erkl="никто́ … не: doppelte Verneinung ist richtig."),
             dict(ru="Мно́гие ду́мали, что он пра́вит страно́й.", de="Viele glaubten, er regiere das Land.", dazu=["страна́"], erkl="пра́вить + Instrumental: страно́й."),
         ]),
    dict(id="paare", titel="Paare: im Palais", zeichen="🔗", art="paare",
         regel="<p>Möbel, Geschirr, Personen: Tippe links ein russisches Wort und rechts das deutsche an.</p>", aufgaben=[
             dict(titel="Im Salon", paare=[["роя́ль", "Flügel"], ["дива́н", "Sofa"], ["поду́шка", "Kissen"], ["зе́ркало", "Spiegel"], ["граммофо́н", "Grammofon"]]),
             dict(titel="Am Tisch", paare=[["самова́р", "Samowar"], ["бока́л", "Weinglas"], ["пиро́жное", "Törtchen"], ["ска́терть", "Tischdecke"], ["свеча́", "Kerze"]]),
             dict(titel="Menschen", paare=[["царь", "Zar"], ["цари́ца", "Zarin"], ["насле́дник", "Thronfolger"], ["князь", "Fürst"], ["врач", "Arzt"]]),
         ]),
]
