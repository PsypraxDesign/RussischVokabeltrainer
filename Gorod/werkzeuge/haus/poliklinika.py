"""Poliklinik (поликли́ника): Anmeldung, Wartezimmer, Sprechzimmer der Ärztin. Grammatik: у меня́ боли́т / боля́т, Dativ (мне пло́хо), Imperativ mit Sie.
Raum: werkzeuge/haus_blender/poliklinika.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py poliklinika"""
from math import pi

ZIMMER = dict(titel=("Поликли́ника", "Poliklinik"), praep="в", hin=("Я иду́ в поликли́нику.", "Ich gehe in die Poliklinik."),
              laden="Die Bahilen werden verteilt …", farbe="#4f8f96", nebenan=["zubnoy", "neotlozhka"],
              hinweis="Du bist in der Poliklinik: vorne Anmeldung und Wartezimmer, rechts hinter der Tür das Sprechzimmer. Tippe alles an, auch die Körperteile auf der Schautafel.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("registratura", "регистрату́ра", "die Anmeldung", "f", "Запиши́тесь в регистрату́ре.", "Melden Sie sich an der Anmeldung an.", "в регистрату́ре – Präpositiv, denn wo? Endung -а → -е. Запиши́тесь ist die Sie-Form: sich eintragen lassen."),
    ("polis", "по́лис", "die Versichertenkarte", "m", "Покажи́те, пожа́луйста, по́лис.", "Zeigen Sie bitte die Versichertenkarte.", "по́лис – Akkusativ, denn was zeigen? Männlich und unbelebt: wie im Nominativ. Вollständig heißt er по́лис ОМС."),
    ("talon", "тало́н", "der Terminzettel", "m", "Вот ваш тало́н на де́сять часо́в.", "Hier ist Ihr Terminzettel für zehn Uhr.", "на де́сять часо́в – Akkusativ, denn für wann? Nach де́сять steht der Genitiv Mehrzahl: часо́в."),
    ("medkarta", "медици́нская ка́рта", "die Patientenakte", "f", "Медици́нская ка́рта лежи́т на сто́йке.", "Die Patientenakte liegt auf dem Tresen.", "на сто́йке – Präpositiv, denn wo? Endung -а → -е."),
    ("vrach", "врач", "die Ärztin", "m", "Врач спра́шивает: «На что жа́луетесь?»", "Die Ärztin fragt: „Was fehlt Ihnen?“", "врач ist grammatisch männlich, auch für eine Frau. на что жа́луетесь – на + Akkusativ: worüber klagen Sie?"),
    ("kushetka", "куше́тка", "die Untersuchungsliege", "f", "Ложи́тесь на куше́тку.", "Legen Sie sich auf die Liege.", "на куше́тку – Akkusativ, denn wohin? Endung -а → -у."),
    ("gradusnik", "гра́дусник", "das Fieberthermometer", "m", "Возьми́те гра́дусник.", "Nehmen Sie das Fieberthermometer.", "гра́дусник – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ. Von гра́дус – Grad."),
    ("tonometr", "тоно́метр", "das Blutdruckmessgerät", "m", "Врач берёт тоно́метр.", "Die Ärztin nimmt das Blutdruckmessgerät.", "тоно́метр – Akkusativ, denn was nimmt sie? Männlich und unbelebt: wie im Nominativ."),
    ("fonendoskop", "фонендоско́п", "das Stethoskop", "m", "Врач слу́шает лёгкие фонендоско́пом.", "Die Ärztin hört die Lunge mit dem Stethoskop ab.", "фонендоско́пом – Instrumental, denn womit? Endung -ом."),
    ("retsept", "реце́пт", "das Rezept", "m", "С э́тим реце́птом иди́те в апте́ку.", "Gehen Sie mit diesem Rezept in die Apotheke.", "с э́тим реце́птом – Instrumental, denn с (mit) verlangt ihn. в апте́ку – Akkusativ, denn wohin?"),
    ("bahily", "бахи́лы", "die Überschuhe", "pl", "Наде́ньте бахи́лы, пожа́луйста.", "Ziehen Sie bitte Überschuhe an.", "бахи́лы – Akkusativ Mehrzahl, denn was anziehen? In russischen Kliniken trägt man sie über den Straßenschuhen."),
    ("golova", "голова́", "der Kopf", "f", "У меня́ боли́т голова́.", "Ich habe Kopfschmerzen.", "голова́ – Nominativ, denn was tut weh? Wörtlich: „Bei mir tut der Kopf weh“. у меня́ – Genitiv nach у."),
    ("gorlo", "го́рло", "der Hals (Rachen)", "n", "У меня́ боли́т го́рло.", "Ich habe Halsschmerzen.", "го́рло – Nominativ, denn was tut weh? Sächlich, боли́т in der Einzahl."),
    ("spina", "спина́", "der Rücken", "f", "У де́душки боли́т спина́.", "Opa hat Rückenschmerzen.", "У де́душки – Genitiv, denn у verlangt ihn. спина́ – Nominativ, denn was tut weh?"),
    ("zhivot", "живо́т", "der Bauch", "m", "У ребёнка боли́т живо́т.", "Das Kind hat Bauchschmerzen.", "у ребёнка – Genitiv, denn у verlangt ihn: ребёнок → ребёнка (das о fällt aus). живо́т – Nominativ."),
    ("serdtse", "се́рдце", "das Herz", "n", "Врач слу́шает се́рдце.", "Die Ärztin hört das Herz ab.", "се́рдце – Akkusativ, denn was hört sie ab? Sächlich: wie im Nominativ."),
    ("ruka", "рука́", "der Arm (auch: die Hand)", "f", "Дай мне ру́ку.", "Gib mir die Hand.", "ру́ку – Akkusativ, denn was? Endung -а → -у. Die Betonung springt nach vorn: ру́ку."),
    ("noga", "нога́", "das Bein (auch: der Fuß)", "f", "У меня́ боли́т нога́.", "Mein Bein tut weh.", "нога́ – Nominativ, denn was tut weh? Mehrzahl: но́ги – боля́т."),
]

U = [
    # Körper auf der Schautafel
    ("sheya", "ше́я", "der Nacken (auch: der Hals außen)", "f", "Ше́я и спина́ боля́т от компью́тера.", "Nacken und Rücken tun vom Computer weh.", "боля́т – Mehrzahl, denn zwei Dinge tun weh. от компью́тера – Genitiv, denn от (vom) verlangt ihn."),
    ("plecho", "плечо́", "die Schulter", "n", "У меня́ боли́т пра́вое плечо́.", "Meine rechte Schulter tut weh.", "пра́вое плечо́ – Nominativ, denn was tut weh? Sächlich: -ое."),
    ("grud", "грудь", "die Brust", "f", "Врач слу́шает грудь и спи́ну.", "Die Ärztin hört Brust und Rücken ab.", "грудь, спи́ну – Akkusativ, denn was? грудь bleibt unverändert, спина́ → спи́ну."),
    ("koleno", "коле́но", "das Knie", "n", "Я уда́рился коле́ном.", "Ich habe mir das Knie gestoßen.", "коле́ном – Instrumental, denn womit gestoßen? Endung -о → -ом. Mehrzahl: коле́ни."),
    ("stopa", "стопа́", "der Fuß (unten)", "f", "Стопа́ боли́т по́сле прогу́лки.", "Der Fuß tut nach dem Spaziergang weh.", "по́сле прогу́лки – Genitiv, denn по́сле verlangt ihn. стопа́ ist der Fuß selbst; im Alltag sagt man oft нога́."),
    ("glaz", "глаз", "das Auge", "m", "У меня́ кра́сный глаз.", "Ich habe ein rotes Auge.", "кра́сный глаз – Nominativ. Mehrzahl mit -а́: глаза́."),
    ("nos", "нос", "die Nase", "m", "У ребёнка зало́жен нос.", "Die Nase des Kindes ist verstopft.", "у ребёнка – Genitiv, denn у verlangt ihn. зало́жен – Kurzform: ist zu."),
    ("ukho", "у́хо", "das Ohr", "n", "Боли́т у́хо.", "Das Ohr tut weh.", "у́хо – Nominativ, denn was tut weh? Mehrzahl: у́ши."),
    ("rot", "рот", "der Mund", "m", "Откро́йте рот и скажи́те «а-а»!", "Machen Sie den Mund auf und sagen Sie „aah“!", "рот – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ. Im Genitiv fällt das о aus: рта."),
    ("lokot", "ло́коть", "der Ellbogen", "m", "Согни́те ру́ку в ло́кте.", "Beugen Sie den Arm im Ellbogen.", "в ло́кте – Präpositiv, denn wo? ло́коть ist männlich, das о fällt aus: ло́коть → ло́кте."),
    ("poyasnitsa", "поясни́ца", "das Kreuz (unterer Rücken)", "f", "Боли́т поясни́ца.", "Das Kreuz tut weh.", "поясни́ца – Nominativ, denn was tut weh?"),
    # Menschen und Möbel
    ("registratorsha", "регистра́тор", "die Frau an der Anmeldung", "m", "Регистра́тор даёт тало́н.", "Die Frau an der Anmeldung gibt den Terminzettel aus.", "тало́н – Akkusativ, denn was gibt sie? регистра́тор ist grammatisch männlich."),
    ("babushka", "ба́бушка", "die ältere Dame", "f", "Ба́бушка давно́ ждёт.", "Die ältere Dame wartet schon lange.", "давно́ – schon lange. Im Russischen steht dabei die Gegenwart."),
    ("skameyka", "скаме́йка", "die Bank", "f", "Сади́тесь на скаме́йку.", "Setzen Sie sich auf die Bank.", "на скаме́йку – Akkusativ, denn wohin? Endung -а → -у."),
    ("terminal", "термина́л", "der Automat für die Nummern", "m", "Возьми́те тало́н в термина́ле.", "Ziehen Sie den Terminzettel am Automaten.", "в термина́ле – Präpositiv, denn wo? Endung -е."),
    ("tablo", "табло́", "die Anzeigetafel", "n", "На табло́ мой но́мер.", "Auf der Anzeige steht meine Nummer.", "на табло́ – Präpositiv; табло́ wird nicht gebeugt."),
    ("kompyuter", "компью́тер", "der Computer", "m", "Врач пи́шет в компью́тере.", "Die Ärztin schreibt am Computer.", "в компью́тере – Präpositiv, denn wo? Endung -е."),
    ("ruchka", "ру́чка", "der Kugelschreiber", "f", "Напиши́те фами́лию ру́чкой.", "Schreiben Sie den Nachnamen mit dem Kugelschreiber.", "фами́лию – Akkusativ, denn was? ру́чкой – Instrumental, denn womit?"),
    ("pechat", "печа́ть", "der Stempel", "f", "Без печа́ти спра́вка не де́йствует.", "Ohne Stempel gilt die Bescheinigung nicht.", "без печа́ти – Genitiv, denn без (ohne) verlangt ihn. Weiblich auf -ь."),
    ("bolnichnyy", "больни́чный лист", "die Krankschreibung", "m", "Врач открыва́ет больни́чный.", "Die Ärztin stellt eine Krankschreibung aus.", "больни́чный – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ. Kurz sagt man nur больни́чный."),
    ("stellazh", "стелла́ж", "das Aktenregal", "m", "Ка́рты стоя́т на стеллаже́.", "Die Akten stehen im Regal.", "на стеллаже́ – Präpositiv, denn wo? Betonung auf der Endung: стелла́ж → на стеллаже́."),
    ("kuler", "ку́лер", "der Wasserspender", "m", "Воды́ мо́жно нали́ть из ку́лера.", "Wasser kann man sich am Wasserspender holen.", "воды́ – Genitiv, denn etwas Wasser. из ку́лера – Genitiv, denn из (aus) verlangt ihn."),
    ("stakanchik", "стака́нчик", "der Pappbecher", "m", "Стака́нчик пусто́й.", "Der Becher ist leer.", "Verkleinerung von стака́н. пусто́й – männliches Adjektiv."),
    ("plakat", "плака́т", "das Plakat", "m", "Плака́т про здоро́вье.", "Ein Plakat über Gesundheit.", "про + Akkusativ: über. здоро́вье ist sächlich und bleibt gleich."),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают де́сять.", "Die Uhr zeigt zehn.", "часы́ gibt es nur in der Mehrzahl, deshalb пока́зывают."),
    ("veshalka", "ве́шалка", "die Garderobe", "f", "Ку́ртка виси́т на ве́шалке.", "Die Jacke hängt an der Garderobe.", "на ве́шалке – Präpositiv, denn wo? Endung -а → -е."),
    ("kurtka", "ку́ртка", "die Jacke", "f", "Сними́те ку́ртку.", "Ziehen Sie die Jacke aus.", "ку́ртку – Akkusativ, denn was? Endung -а → -у."),
    ("urna", "у́рна", "der Mülleimer", "f", "Ста́рые бахи́лы – в у́рну.", "Die alten Überschuhe in den Eimer.", "в у́рну – Akkusativ, denn wohin? Endung -а → -у."),
    ("tsvetok", "цвето́к", "die Zimmerpflanze", "m", "Цвето́к стои́т в углу́.", "Die Pflanze steht in der Ecke.", "в углу́ – Präpositiv mit Sonderendung -у́: у́гол → в углу́."),
    ("ognetushitel", "огнетуши́тель", "der Feuerlöscher", "m", "Огнетуши́тель виси́т на стене́.", "Der Feuerlöscher hängt an der Wand.", "на стене́ – Präpositiv, denn wo?"),
    ("stol", "стол", "der Schreibtisch", "m", "Реце́пт лежи́т на столе́.", "Das Rezept liegt auf dem Tisch.", "на столе́ – Präpositiv, denn wo? Betonung auf der Endung."),
    ("stul", "стул", "der Stuhl", "m", "Сади́тесь на стул.", "Setzen Sie sich auf den Stuhl.", "на стул – Akkusativ, denn wohin? Männlich und unbelebt: wie im Nominativ."),
    ("vesy", "весы́", "die Waage", "pl", "Вста́ньте на весы́.", "Stellen Sie sich auf die Waage.", "на весы́ – Akkusativ, denn wohin? весы́ gibt es nur in der Mehrzahl."),
    ("rostomer", "ростоме́р", "die Messlatte für die Körpergröße", "m", "Вста́ньте под ростоме́р.", "Stellen Sie sich unter die Messlatte.", "под ростоме́р – Akkusativ, denn wohin? Von рост – Körpergröße."),
    ("shkaf", "шкаф", "der Medizinschrank", "m", "Лека́рства стоя́т в шкафу́.", "Die Medikamente stehen im Schrank.", "в шкафу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("lekarstvo", "лека́рство", "das Medikament", "n", "Принима́йте лека́рство по́сле еды́.", "Nehmen Sie das Medikament nach dem Essen.", "лека́рство – Akkusativ, denn was? по́сле еды́ – Genitiv, denn по́сле verlangt ihn."),
    ("rakovina", "ра́ковина", "das Waschbecken", "f", "Врач мо́ет ру́ки над ра́ковиной.", "Die Ärztin wäscht sich die Hände am Waschbecken.", "над ра́ковиной – Instrumental, denn над (über) verlangt ihn."),
    ("mylo", "мы́ло", "die Seife", "n", "Мы́ло стои́т у ра́ковины.", "Die Seife steht am Waschbecken.", "у ра́ковины – Genitiv, denn у (bei, an) verlangt ihn."),
    ("polotentse", "полоте́нце", "das Handtuch", "n", "Ру́ки вытира́ют полоте́нцем.", "Die Hände trocknet man mit dem Handtuch ab.", "полоте́нцем – Instrumental, denn womit?"),
    ("zerkalo", "зе́ркало", "der Spiegel", "n", "Зе́ркало виси́т над ра́ковиной.", "Der Spiegel hängt über dem Waschbecken.", "над ра́ковиной – Instrumental, denn над verlangt ihn."),
    ("shirma", "ши́рма", "der Sichtschutz", "f", "Разде́ньтесь за ши́рмой.", "Ziehen Sie sich hinter dem Sichtschutz aus.", "за ши́рмой – Instrumental, denn wo? за + Instrumental: hinter."),
    ("khalat", "хала́т", "der Arztkittel", "m", "Бе́лый хала́т виси́т у две́ри.", "Ein weißer Kittel hängt an der Tür.", "у две́ри – Genitiv, denn у verlangt ihn."),
    ("kalendar", "календа́рь", "der Kalender", "m", "Запиши́те да́ту в календа́рь.", "Tragen Sie das Datum in den Kalender ein.", "да́ту – Akkusativ, denn was? в календа́рь – Akkusativ, denn wohin?"),
    ("tablichka", "табли́чка", "das Türschild", "f", "На табли́чке фами́лия врача́.", "Auf dem Schild steht der Name der Ärztin.", "на табли́чке – Präpositiv, denn wo? врача́ – Genitiv, denn wessen Name?"),
    ("kartina", "карти́на", "das Bild", "f", "Карти́на с берёзами.", "Ein Bild mit Birken.", "с берёзами – Instrumental Mehrzahl, denn с (mit) verlangt ihn."),
    ("mishka", "ми́шка", "der Teddybär", "m", "Ми́шка ждёт врача́ вме́сте с ма́льчиком.", "Der Teddy wartet zusammen mit dem Jungen auf die Ärztin.", "врача́ – Akkusativ, denn auf wen wartet er? Bei Personen sieht er aus wie der Genitiv: -а́. ми́шка endet auf -а, ist aber männlich."),
    ("pol", "пол", "der Fußboden", "m", "Пол чи́стый: ходи́те в бахи́лах.", "Der Boden ist sauber: Gehen Sie in Überschuhen.", "в бахи́лах – Präpositiv Mehrzahl, denn worin?"),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "На потолке́ ла́мпы.", "An der Decke sind Lampen.", "на потолке́ – Präpositiv, denn wo? Das о fällt aus: потоло́к → потолке́."),
    ("stena", "стена́", "die Wand", "f", "Плака́т виси́т на стене́.", "Das Plakat hängt an der Wand.", "на стене́ – Präpositiv, denn wo? Endung -а → -е."),
    ("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "männlich: бе́лый пли́нтус."),
    ("okno", "окно́", "das Fenster", "n", "Откро́йте, пожа́луйста, окно́.", "Öffnen Sie bitte das Fenster.", "окно́ – Akkusativ, denn was? Sächlich: wie im Nominativ."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "На подоко́ннике стои́т цвето́к.", "Auf der Fensterbank steht eine Pflanze.", "на подоко́ннике – Präpositiv, denn wo?"),
    ("dver", "дверь", "die Tür", "f", "Закро́йте дверь.", "Schließen Sie die Tür.", "дверь – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("batareya", "батаре́я", "der Heizkörper", "f", "Зимо́й батаре́я горя́чая.", "Im Winter ist der Heizkörper heiß.", "зимо́й – Instrumental der Zeit: im Winter."),
    ("lyustra", "свети́льник", "die Deckenlampe", "m", "Свети́льник гори́т весь день.", "Die Lampe brennt den ganzen Tag.", "весь день – Akkusativ der Dauer: wie lange?"),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у verlangt ihn."),
    ("rozetka", "розе́тка", "die Steckdose", "f", "Розе́тка под столо́м.", "Die Steckdose ist unter dem Tisch.", "под столо́м – Instrumental, denn под (wo?) verlangt ihn."),
]

VRACH = dict(name="Ири́на Серге́евна", wort="vrach", stimme="weiblich", frau=True, haar="#5a3a2a", oben="#f4f4f0", hose="#3f5a6e", kragen="#4f8f96", schild=True)
RAUM = dict(
    start=dict(x=4.45, z=-0.9, dreh=0.62, neig=-0.1),
    wegpunkte=[[5.1, -1.7], [5.9, -1.7]],
    orte=[dict(ru="Вся поликли́ника", de="alles"),
          dict(ru="Регистрату́ра", de="Anmeldung", x=2.0, z=-2.45, dreh=0.1, neig=-0.1),
          dict(ru="Коридо́р", de="Wartezimmer", x=3.1, z=-2.0, dreh=1.7, neig=-0.15),
          dict(ru="Кабине́т врача́", de="Sprechzimmer", x=6.4, z=-1.6, dreh=-0.7, neig=-0.15),
          dict(ru="Те́ло челове́ка", de="Körpertafel", x=6.7, z=-3.5, dreh=0.02, neig=-0.1)],
    spiegel=[2.8, 1.5, -2.0],
    figuren=dict(
        registratorsha=dict(name="Оле́ся", stimme="weiblich", frau=True, haar="#8a5a30", oben="#4f8f96", hose="#3a4a55", schild=True, x=1.75, z=-4.85, ry=0.1),
        vrach=dict(VRACH, x=8.8, z=-4.0, ry=-pi / 2, sitzt=True, beine=True),
        babushka=dict(name="Зинаи́да Па́вловна", stimme="weiblich", frau=True, haar="#c9c4bc", oben="#8a6f9a", hose="#5a4a58", tuch="#b0674a", x=0.4, z=-2.0, ry=pi / 2, sitzt=True, beine=True),
        igor=dict(name="И́горь", stimme="maennlich", haar="#4a2c1a", oben="#c2704a", hose="#3a4a60", x=4.2, z=-1.2, ry=-2.2, weg=True)),
)

_STEHT = dict(x=2.0, z=-3.2, ry=pi, sitzt=False, beine=False, weg=False)
_BANK = dict(x=1.35, z=-0.33, ry=pi, sitzt=True, beine=True, weg=False)
_PSTUHL = dict(x=7.35, z=-3.75, ry=pi / 2, sitzt=True, beine=True, weg=False)
_LIEGE = dict(x=7.3, z=-0.55, ry=pi, sitzt=True, beine=True, weg=False)

GESCHICHTEN = [
    dict(id="ochered", ru="Кто после́дний?", de="Wer ist der Letzte?", zeichen="🪑", thema="Die Schlange vor dem Sprechzimmer",
         szenen=[
             dict(ru="И́горь прихо́дит в поликли́нику.", de="Igor kommt in die Poliklinik.", blick="dver", figuren=dict(igor=dict(x=4.2, z=-1.2, ry=-2.2, weg=False))),
             dict(ru="У него́ боли́т го́рло.", de="Er hat Halsschmerzen.", blick="gorlo"),
             dict(ru="В коридо́ре сиди́т ба́бушка.", de="Im Flur sitzt eine alte Dame.", blick="babushka", figuren=dict(igor=dict(x=1.7, z=-2.1, ry=-1.57, weg=False))),
             dict(ru="Кто после́дний к терапе́вту?", de="Wer ist der Letzte zum Hausarzt?", wer="igor"),
             dict(ru="Я после́дняя. Но за мной ещё де́душка.", de="Ich bin die Letzte. Aber hinter mir ist noch ein Opa.", wer="babushka"),
             dict(ru="А где де́душка?", de="Und wo ist der Opa?", wer="igor"),
             dict(ru="Он пошёл в апте́ку. Сейча́с придёт.", de="Er ist in die Apotheke gegangen. Er kommt gleich.", wer="babushka"),
             dict(ru="И ещё же́нщина с ребёнком. Она́ пьёт ко́фе.", de="Und noch eine Frau mit Kind. Sie trinkt Kaffee.", wer="babushka", blick="kuler"),
             dict(ru="Но у меня́ тало́н на де́сять часо́в!", de="Aber ich habe einen Termin um zehn Uhr!", wer="igor", blick="talon"),
             dict(ru="Ми́лый, у нас у всех тало́н на де́сять.", de="Mein Lieber, wir haben alle einen Termin um zehn.", wer="babushka"),
             dict(ru="И́горь сади́тся на скаме́йку и ждёт.", ort=dict(x=2.6, z=-2.0, auf=dict(x=1.35, y=0.95, z=-0.33)), de="Igor setzt sich auf die Bank und wartet.", figuren=dict(igor=dict(_BANK))),
             dict(ru="Че́рез час он спит. Зато́ го́рло уже́ не боли́т.", ort=dict(x=2.6, z=-2.0, auf=dict(x=1.35, y=0.95, z=-0.33)), de="Nach einer Stunde schläft er. Dafür tut der Hals nicht mehr weh."),
         ],
         fragen=[
             ("Что боли́т у И́горя?", "Was tut Igor weh?", ("У него́ боли́т го́рло.", "Er hat Halsschmerzen."),
              [("У него́ боли́т спина́.", "Er hat Rückenschmerzen.", "Vom Rücken ist keine Rede. Denk an den zweiten Satz."), ("У него́ боли́т нога́.", "Sein Bein tut weh.", "Er kommt auf seinen eigenen Beinen ganz gut. Es ist etwas anderes.")]),
             ("Кто после́дний, когда́ прихо́дит И́горь?", "Wer ist der Letzte, als Igor kommt?", ("Ба́бушка говори́т, что она́.", "Die alte Dame sagt, sie sei es."),
              [("Врач.", "Die Ärztin.", "Die Ärztin sitzt im Sprechzimmer und wartet in keiner Schlange."), ("Регистра́тор.", "Die Frau an der Anmeldung.", "Sie arbeitet an der Anmeldung und steht nicht an.")]),
             ("Куда́ пошёл де́душка?", "Wohin ist der Opa gegangen?", ("Он пошёл в апте́ку.", "Er ist in die Apotheke gegangen."),
              [("Он пошёл домо́й.", "Er ist nach Hause gegangen.", "Er will ja wiederkommen: Сейча́с придёт."), ("Он пошёл пить ко́фе.", "Er ist Kaffee trinken gegangen.", "Kaffee trinkt jemand anderes in der Schlange.")]),
             ("Что де́лает И́горь в конце́?", "Was macht Igor am Ende?", ("Он спит.", "Er schläft."),
              [("Он у врача́.", "Er ist bei der Ärztin.", "So weit kommt er nicht. Nach einer Stunde sitzt er noch auf der Bank."), ("Он ухо́дит.", "Er geht weg.", "Er bleibt auf der Bank und tut etwas sehr Ruhiges.")]),
         ], ordnen=[1, 4, 7, 9, 12]),
    dict(id="dyshite", ru="Дыши́те! Не дыши́те!", de="Atmen! Nicht atmen!", zeichen="🩺", thema="Die Untersuchung: Imperativ mit Sie",
         szenen=[
             dict(ru="И́горь захо́дит в кабине́т.", de="Igor kommt ins Sprechzimmer.", blick="vrach", figuren=dict(igor=dict(_PSTUHL))),
             dict(ru="Здра́вствуйте. На что жа́луетесь?", de="Guten Tag. Was fehlt Ihnen?", wer="vrach"),
             dict(ru="Я ка́шляю уже́ три дня.", de="Ich huste schon seit drei Tagen.", wer="igor"),
             dict(ru="Откро́йте рот и скажи́те «а-а».", de="Machen Sie den Mund auf und sagen Sie „aah“.", wer="vrach"),
             dict(ru="Го́рло кра́сное. Тепе́рь послу́шаем лёгкие.", de="Der Hals ist rot. Jetzt hören wir die Lunge ab.", wer="vrach", blick="fonendoskop"),
             dict(ru="Дыши́те глубоко́.", de="Atmen Sie tief.", wer="vrach"),
             dict(ru="Тепе́рь не дыши́те.", de="Jetzt nicht atmen.", wer="vrach"),
             dict(ru="Врач до́лго пи́шет в компью́тере.", de="Die Ärztin schreibt lange am Computer.", blick="kompyuter"),
             dict(ru="До́ктор... мо́жно уже́ дыша́ть?", de="Frau Doktor … darf ich schon atmen?", wer="igor"),
             dict(ru="Ой, коне́чно! Дыши́те, дыши́те!", de="Oh, natürlich! Atmen Sie, atmen Sie!", wer="vrach"),
             dict(ru="Ничего́ стра́шного: э́то просту́да.", de="Nichts Schlimmes: Es ist eine Erkältung.", wer="vrach"),
             dict(ru="Пе́йте тёплый чай и отдыха́йте три дня.", de="Trinken Sie warmen Tee und ruhen Sie sich drei Tage aus.", wer="vrach", blick="retsept"),
             dict(ru="Три дня без рабо́ты? Я уже́ здоро́в!", de="Drei Tage ohne Arbeit? Ich bin schon gesund!", wer="igor"),
         ],
         fragen=[
             ("Ско́лько дней И́горь ка́шляет?", "Seit wie vielen Tagen hustet Igor?", ("Он ка́шляет три дня.", "Er hustet seit drei Tagen."),
              [("Он ка́шляет оди́н день.", "Er hustet seit einem Tag.", "Es sind mehr Tage. Er sagt: уже́ … дня."), ("Он ка́шляет неде́лю.", "Er hustet seit einer Woche.", "So lange nicht. Hör noch einmal den dritten Satz.")]),
             ("Что говори́т врач по́сле «Дыши́те»?", "Was sagt die Ärztin nach „Atmen Sie“?", ("Тепе́рь не дыши́те.", "Jetzt nicht atmen."),
              [("Тепе́рь ка́шляйте.", "Jetzt husten Sie.", "Husten soll er nicht. Sie will gut hören."), ("Тепе́рь засни́те.", "Jetzt schlafen Sie ein.", "Geschlafen wird in der anderen Geschichte.")]),
             ("Почему́ И́горь спра́шивает, мо́жно ли дыша́ть?", "Warum fragt Igor, ob er atmen darf?", ("Врач забы́ла про него́.", "Die Ärztin hat ihn vergessen."),
              [("Он не уме́ет дыша́ть.", "Er kann nicht atmen.", "Er kann es schon, er hört nur brav auf die Ärztin."), ("Ему́ хо́чется спать.", "Er möchte schlafen.", "Ums Schlafen geht es nicht. Was tut die Ärztin am Computer?")]),
             ("Что у И́горя?", "Was hat Igor?", ("У него́ просту́да.", "Er hat eine Erkältung."),
              [("У него́ перело́м.", "Er hat einen Knochenbruch.", "Gebrochen ist nichts. Es geht um Hals und Husten."), ("У него́ аллерги́я.", "Er hat eine Allergie.", "Die Ärztin nennt etwas anderes, das viele im Winter haben.")]),
         ], ordnen=[2, 4, 6, 9, 11]),
    dict(id="temperatura", ru="Со́рок два гра́дуса", de="Zweiundvierzig Grad", zeichen="🌡️", thema="Krankschreibung mit einem Trick",
         szenen=[
             dict(ru="За́втра по телеви́зору футбо́л.", de="Morgen kommt Fußball im Fernsehen.", blick="kalendar", figuren=dict(igor=dict(_LIEGE))),
             dict(ru="И́горь хо́чет получи́ть больни́чный.", de="Igor will sich krankschreiben lassen.", blick="bolnichnyy"),
             dict(ru="До́ктор, мне о́чень пло́хо. Мне хо́лодно!", de="Frau Doktor, mir ist sehr schlecht. Mir ist kalt!", wer="igor"),
             dict(ru="Возьми́те гра́дусник и полежи́те.", de="Nehmen Sie das Thermometer und bleiben Sie kurz liegen.", wer="vrach", blick="gradusnik"),
             dict(ru="Врач выхо́дит на мину́ту.", de="Die Ärztin geht für eine Minute hinaus.", figuren=dict(vrach=dict(x=6.3, z=-1.7, ry=-pi / 2, sitzt=False, beine=False))),
             dict(ru="И́горь прикла́дывает гра́дусник к батаре́е.", ort=dict(x=6.8, z=-3.0, auf=dict(x=8.8, y=1.1, z=-2.0)), de="Igor hält das Thermometer an den Heizkörper.", figuren=dict(igor=dict(x=8.65, z=-2.1, ry=0.1, sitzt=False, beine=False, weg=False))),
             dict(ru="Врач возвраща́ется.", ort=dict(x=6.0, z=-3.9, auf=dict(x=7.3, y=1.0, z=-1.0)), de="Die Ärztin kommt zurück.", figuren=dict(igor=dict(_LIEGE), vrach=dict(x=6.3, z=-1.7, ry=0.6, sitzt=False, beine=False))),
             dict(ru="Со́рок два гра́дуса! Как вы себя́ чу́вствуете?", ort=dict(x=6.0, z=-3.9, auf=dict(x=7.3, y=1.0, z=-1.0)), de="Zweiundvierzig Grad! Wie fühlen Sie sich?", wer="vrach"),
             dict(ru="Пло́хо... но мо́жно смотре́ть телеви́зор.", de="Schlecht … aber fernsehen geht.", wer="igor"),
             dict(ru="Тако́й больно́й не улыба́ется.", ort=dict(x=6.0, z=-3.9, auf=dict(x=7.3, y=1.0, z=-1.0)), de="So ein Kranker lächelt nicht.", wer="vrach"),
             dict(ru="По-мо́ему, заболе́ла на́ша батаре́я.", de="Ich glaube, unsere Heizung ist krank.", wer="vrach", blick="batareya"),
             dict(ru="За́втра вы идёте на рабо́ту.", ort=dict(x=6.0, z=-3.9, auf=dict(x=7.3, y=1.0, z=-1.0)), de="Morgen gehen Sie zur Arbeit.", wer="vrach"),
         ],
         fragen=[
             ("Почему́ И́горь хо́чет больни́чный?", "Warum will Igor eine Krankschreibung?", ("За́втра футбо́л.", "Morgen ist Fußball."),
              [("У него́ боли́т зуб.", "Ein Zahn tut ihm weh.", "Zähne kommen nicht vor. Denk an den ersten Satz."), ("Он о́чень уста́л.", "Er ist sehr müde.", "Von Müdigkeit ist nicht die Rede. Morgen läuft etwas im Fernsehen.")]),
             ("Что де́лает И́горь, когда́ врач выхо́дит?", "Was tut Igor, während die Ärztin draußen ist?", ("Он гре́ет гра́дусник.", "Er wärmt das Thermometer."),
              [("Он ухо́дит домо́й.", "Er geht nach Hause.", "Er bleibt. Schau, was er zum Heizkörper trägt."), ("Он чита́ет плака́т.", "Er liest das Plakat.", "Er hat Wichtigeres vor: Er will Fieber bekommen.")]),
             ("Что пока́зывает гра́дусник?", "Was zeigt das Thermometer?", ("Со́рок два гра́дуса.", "Zweiundvierzig Grad."),
              [("Три́дцать семь гра́дусов.", "Siebenunddreißig Grad.", "So wenig nicht: Er hat es zu gut gemeint."), ("Два гра́дуса.", "Zwei Grad.", "Es ist nur die zweite Hälfte der Zahl.")]),
             ("Что реши́ла врач?", "Was hat die Ärztin beschlossen?", ("За́втра И́горь идёт на рабо́ту.", "Morgen geht Igor zur Arbeit."),
              [("И́горь до́ма три дня.", "Igor bleibt drei Tage zu Hause.", "Das hätte er gern. Die Ärztin hat den Trick durchschaut."), ("И́горь идёт в апте́ку.", "Igor geht in die Apotheke.", "Ein Rezept gibt es nicht: Er ist gesund.")]),
         ], ordnen=[2, 4, 6, 8, 11]),
]

AUFTRAG = dict(stufe="Wo tut es weh?", titel="Что у вас боли́т?", text="Hör zu und tippe das richtige Körperteil oder Ding an. Die Körperteile stehen auf der Tafel im Sprechzimmer.", runde=8, aufgaben=[
    dict(ru="У меня́ боли́т голова́.", de="Ich habe Kopfschmerzen.", ziel="golova", hinweis="голова́ ist oben auf der Figur.", danach=("Я изме́рю вам давле́ние.", "Ich messe Ihnen den Blutdruck.")),
    dict(ru="У меня́ боли́т го́рло.", de="Ich habe Halsschmerzen.", ziel="gorlo", hinweis="го́рло ist der Hals von vorn, innen tut es weh.", danach=("Пе́йте тёплый чай.", "Trinken Sie warmen Tee."), falsch=dict(sheya="ше́я ist der Nacken auf der Rückseite. го́рло ist vorn.", rot="рот ist der Mund. го́рло liegt darunter.")),
    dict(ru="У меня́ боли́т живо́т.", de="Ich habe Bauchschmerzen.", ziel="zhivot", hinweis="живо́т liegt unter der Brust.", danach=("Что вы е́ли?", "Was haben Sie gegessen?"), falsch=dict(grud="грудь ist die Brust, darunter liegt der Bauch.")),
    dict(ru="У меня́ боли́т спина́.", de="Ich habe Rückenschmerzen.", ziel="spina", hinweis="Den Rücken sieht man nur an der zweiten Figur, von hinten.", danach=("Вам ну́жно бо́льше ходи́ть.", "Sie sollten mehr spazieren gehen."), falsch=dict(poyasnitsa="поясни́ца ist der untere Rücken. спина́ ist der ganze Rücken, oben.")),
    dict(ru="Дед: «У меня́ боли́т се́рдце».", de="Opa: „Mein Herz tut weh.“", ziel="serdtse", hinweis="се́рдце ist rot, auf der Brust.", danach=("Сейча́с сде́лаем кардиогра́мму.", "Wir machen gleich ein EKG."), falsch=dict(grud="грудь ist die ganze Brust. Gesucht ist das Herz darauf.")),
    dict(ru="У меня́ боля́т но́ги.", de="Mir tun die Beine weh.", ziel="noga", hinweis="боля́т, denn но́ги sind zwei.", danach=("Отдыха́йте и не сто́йте так до́лго.", "Ruhen Sie sich aus und stehen Sie nicht so lange."), falsch=dict(koleno="коле́но ist nur das Knie. Gesucht ist das ganze Bein.", stopa="стопа́ ist nur der Fuß unten.")),
    dict(ru="У ребёнка боли́т у́хо.", de="Dem Kind tut das Ohr weh.", ziel="ukho", hinweis="у́хо ist seitlich am Kopf.", danach=("Не беспоко́йтесь, мы посмо́трим.", "Keine Sorge, wir schauen nach."), falsch=dict(golova="Das ist der ganze Kopf. у́хо ist klein, an der Seite.")),
    dict(ru="У меня́ боли́т коле́но.", de="Mein Knie tut weh.", ziel="koleno", hinweis="коле́но ist in der Mitte des Beins.", danach=("Согни́те но́гу, пожа́луйста.", "Beugen Sie bitte das Bein."), falsch=dict(noga="нога́ ist das ganze Bein. Gesucht ist die Mitte.", lokot="Der ло́коть ist der Ellbogen am Arm. Das коле́но ist das Knie am Bein.")),
    dict(ru="Покажи́те, пожа́луйста, по́лис.", de="Zeigen Sie bitte Ihre Versichertenkarte.", ziel="polis", hinweis="Die blau-weiße Karte liegt auf dem Tresen.", danach=("Всё в поря́дке.", "Alles in Ordnung."), falsch=dict(talon="тало́н ist der Terminzettel aus dem Automaten.", medkarta="ка́рта ist die dicke Akte. по́лис ist eine kleine Karte.")),
    dict(ru="Возьми́те тало́н.", de="Ziehen Sie eine Nummer.", ziel="talon", hinweis="Er kommt aus dem Automaten neben der Tür.", danach=("Ваш но́мер два́дцать три.", "Ihre Nummer ist dreiundzwanzig."), falsch=dict(terminal="термина́л ist der Automat. Du sollst den Zettel nehmen.")),
    dict(ru="Наде́ньте бахи́лы!", de="Ziehen Sie Überschuhe an!", ziel="bahily", hinweis="Sie liegen in der Kiste bei der Tür.", danach=("Тепе́рь мо́жно идти́.", "Jetzt dürfen Sie gehen.")),
    dict(ru="Разде́ньтесь до по́яса за ши́рмой.", de="Machen Sie den Oberkörper frei, hinter dem Sichtschutz.", ziel="shirma", hinweis="за ши́рмой – hinter dem Sichtschutz.", danach=("Я жду.", "Ich warte."), falsch=dict(dver="дверь ist die Tür.")),
    dict(ru="Ложи́тесь на куше́тку!", de="Legen Sie sich auf die Liege!", ziel="kushetka", hinweis="на куше́тку – Akkusativ, denn wohin?", danach=("Рассла́бьтесь.", "Entspannen Sie sich."), falsch=dict(stul="Auf dem Stuhl sitzt man. Du sollst dich hinlegen: ложи́тесь.")),
    dict(ru="Вста́ньте на весы́.", de="Stellen Sie sich auf die Waage.", ziel="vesy", hinweis="на весы́ – wohin? Sie steht am Boden.", danach=("Шестьдеся́т во́семь килогра́ммов.", "Achtundsechzig Kilogramm."), falsch=dict(rostomer="ростоме́р misst die Größe, die Waage das Gewicht.")),
], auch_ziele=["ruka"])


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


REGEL_BOLIT = ("<p><b>Was tut weh?</b> <b>У меня́ боли́т</b> + Nominativ (Einzahl) · <b>У меня́ боля́т</b> + Nominativ (Mehrzahl).</p>"
               "<p>Wörtlich: „Bei mir tut … weh“. Wer Schmerzen hat, steht nach <b>у</b> im Genitiv: у меня́, у тебя́, у него́, у неё, у ребёнка.</p>")
REGEL_DATIV = ("<p><b>Mir ist kalt</b> heißt auf Russisch: <b>мне хо́лодно</b> – die Person steht im <b>Dativ</b>, ohne „ist“.</p>"
               "<table><tr><th>wer?</th><th>Dativ</th></tr><tr><td>я</td><td><b>мне</b></td></tr><tr><td>ты</td><td><b>тебе́</b></td></tr><tr><td>он</td><td><b>ему́</b></td></tr><tr><td>она́</td><td><b>ей</b></td></tr><tr><td>вы</td><td><b>вам</b></td></tr></table>")
REGEL_IMP = ("<p><b>Höfliche Bitten</b> (Sie): die Form endet auf <b>-йте</b>, <b>-ите</b> oder <b>-ьте</b>: принима́<b>йте</b>, дыши́<b>те</b>, <b>наде́ньте</b>.</p>"
             "<p>Bei sich-Verben kommt <b>-сь</b> ans Ende: ложи́тесь, разде́ньтесь. Verbot: <b>не</b> + unvollendeter Aspekt (не дыши́те, не кури́те).</p>")

UEBUNGEN = [
    dict(id="bolit", titel="Mir tut etwas weh: у меня́ боли́т …", zeichen="🤕", art="luecke", regel=REGEL_BOLIT, runde=8, aufgaben=[
        _l("У меня́ … голова́.", "Ich habe Kopfschmerzen.", "боли́т", "голова́ ist Einzahl, deshalb боли́т.", ("боля́т", "tun weh", "боля́т ist Mehrzahl. голова́ ist nur eine."), ("боле́ю", "bin krank", "боле́ю heißt „ich bin krank“. Hier tut ein Körperteil weh."), blick="golova"),
        _l("У меня́ … но́ги.", "Mir tun die Beine weh.", "боля́т", "но́ги ist Mehrzahl, deshalb боля́т.", ("боли́т", "tut weh", "но́ги sind mehrere, also die Mehrzahlform."), ("боле́ют", "sind krank", "боле́ть (krank sein) ist ein anderes Verb als боли́ть (wehtun)."), blick="noga"),
        _l("У де́душки боли́т …", "Opa hat Rückenschmerzen.", "спина́", "Was tut weh, steht im Nominativ: спина́.", ("спи́ну", "den Rücken (Akkusativ)", "Nach боли́т steht der Nominativ, nicht der Akkusativ."), ("спины́", "des Rückens (Genitiv)", "Gefragt ist, was wehtut: Nominativ."), blick="spina"),
        _l("У … боли́т живо́т.", "Das Kind hat Bauchschmerzen.", "ребёнка", "у + Genitiv: ребёнок → ребёнка (das о fällt aus).", ("ребёнок", "das Kind (Nominativ)", "Nach у steht der Genitiv."), ("ребёнку", "dem Kind (Dativ)", "у verlangt den Genitiv, nicht den Dativ."), blick="zhivot"),
        _l("У … боли́т го́рло.", "Sie hat Halsschmerzen.", "неё", "у + Genitiv: она́ → неё.", ("она́", "sie", "Nach у steht nie der Nominativ."), ("ей", "ihr (Dativ)", "у verlangt den Genitiv: неё."), blick="gorlo"),
        _l("У меня́ боли́т пра́вое …", "Meine rechte Schulter tut weh.", "плечо́", "пра́вое ist sächlich, also ein sächliches Wort: плечо́.", ("рука́", "der Arm", "рука́ ist weiblich: пра́вая рука́."), ("нога́", "das Bein", "нога́ ist weiblich: пра́вая нога́."), blick="plecho"),
        _l("Вчера́ у меня́ … голова́.", "Gestern hatte ich Kopfschmerzen.", "боле́ла", "голова́ ist weiblich: Vergangenheit боле́ла.", ("боле́л", "tat weh (männlich)", "голова́ ist weiblich, deshalb -ла."), ("боле́ли", "taten weh", "Mehrzahl passt nicht: nur ein Kopf."), blick="golova"),
        _l("Что у вас …?", "Was tut Ihnen weh?", "боли́т", "Nach что steht das Verb in der Einzahl: что боли́т?", ("боля́т", "tun weh", "что verlangt die Einzahl."), ("боле́ть", "wehtun", "Hier braucht man die gebeugte Form, nicht die Grundform.")),
        _l("Уже́ три дня у меня́ боли́т …", "Seit drei Tagen tut mein Zahn weh.", "зуб", "зуб ist der Nominativ: was tut weh?", ("зу́ба", "des Zahns", "Nach боли́т steht der Nominativ."), ("зу́бы", "die Zähne", "Dann müsste das Verb боля́т heißen.")),
    ]),
    dict(id="dativ", titel="Mir ist schlecht: мне пло́хо", zeichen="🥶", art="luecke", regel=REGEL_DATIV, runde=7, aufgaben=[
        _l("… хо́лодно.", "Mir ist kalt.", "Мне", "я → Dativ мне. Das „ist“ fehlt im Russischen.", ("Я", "ich", "я хо́лодно geht nicht: Die Person steht im Dativ."), ("Меня́", "mich", "меня́ ist Akkusativ/Genitiv. Hier braucht man den Dativ.")),
        _l("Ба́бушке пло́хо: … жа́рко.", "Der Oma geht es schlecht: Ihr ist heiß.", "ей", "она́ → Dativ ей.", ("её", "sie (Akkusativ), ihr (besitzanzeigend)", "её ist Genitiv/Akkusativ. Gebraucht wird der Dativ ей."), ("она́", "sie", "Bei жа́рко steht die Person im Dativ."), blick="babushka"),
        _l("Ма́льчику пло́хо. … о́чень хо́лодно.", "Dem Jungen ist schlecht. Ihm ist sehr kalt.", "Ему́", "он → Dativ ему́.", ("Его́", "ihn, sein", "его́ ist Genitiv/Akkusativ."), ("Он", "er", "Die Person steht im Dativ.")),
        _l("Как … себя́ чу́вствуете?", "Wie fühlen Sie sich?", "вы", "Bei чу́вствовать себя́ ist die Person Nominativ: вы.", ("вам", "Ihnen", "Dativ passt nur zu пло́хо/хо́лодно, nicht zu чу́вствуете."), ("вас", "Sie (Akkusativ)", "Die handelnde Person steht im Nominativ.")),
        _l("Ско́лько … лет?", "Wie alt sind Sie?", "вам", "Alter: die Person im Dativ (вам).", ("вы", "Sie", "Beim Alter steht die Person im Dativ."), ("вас", "Sie (Akkusativ)", "Dativ вам, nicht вас.")),
        _l("… ну́жен больни́чный.", "Ich brauche eine Krankschreibung.", "Мне", "ну́жен: die Person im Dativ, das Benötigte im Nominativ.", ("Я", "ich", "Bei ну́жен steht die Person im Dativ."), ("Меня́", "mich", "Dativ мне."), blick="bolnichnyy"),
        _l("Ба́бушке ну́жно … воды́.", "Die Oma braucht etwas Wasser.", "вы́пить", "ну́жно + Infinitiv: etwas tun müssen.", ("пьёт", "trinkt", "Nach ну́жно steht die Grundform."), ("пил", "trank", "Nach ну́жно steht der Infinitiv."), blick="kuler"),
    ]),
    dict(id="imperativ", titel="Bitten an Sie: дыши́те, не дыши́те", zeichen="🗣️", art="luecke", regel=REGEL_IMP, runde=8, aufgaben=[
        _l("… глубоко́!", "Atmen Sie tief!", "Дыши́те", "Bitte an Sie: дыша́ть → дыши́те.", ("Дыша́ть", "atmen", "Die Grundform ist keine Bitte."), ("Ды́шите", "Sie atmen (Aussage)", "Als Bitte liegt die Betonung am Ende: дыши́те."), blick="grud"),
        _l("Тепе́рь не …!", "Jetzt nicht atmen!", "дыши́те", "Verbot: не + Imperativ unvollendet.", ("подыши́те", "atmen Sie kurz", "Das ist vollendet und nicht verboten."), ("вдохни́те", "atmen Sie ein", "Ein Verbot braucht den unvollendeten Aspekt.")),
        _l("… го́рло.", "Zeigen Sie den Hals.", "Покажи́те", "показа́ть (vollendet): покажи́те – einmal, mit Ergebnis.", ("Показа́ть", "zeigen", "Grundform, keine Bitte."), ("Пока́жете", "Sie werden zeigen", "Das ist die Zukunft, keine Bitte."), blick="gorlo"),
        _l("… на куше́тку.", "Legen Sie sich auf die Liege.", "Ложи́тесь", "Aus ложи́ться wird die Bitte ложи́тесь, mit -сь.", ("Положи́те", "legen Sie (etwas) hin", "положи́ть heißt etwas hinlegen. Wer sich selbst hinlegt, braucht das Verb mit -ся: ложи́тесь."), ("Лежи́те", "bleiben Sie liegen; Sie liegen", "лежа́ть heißt schon liegen (wo?). Sich hinlegen (wohin?) ist ложи́ться."), blick="kushetka"),
        _l("… табле́тку три ра́за в день.", "Nehmen Sie die Tablette dreimal am Tag.", "Принима́йте", "Regelmäßig: unvollendeter Aspekt принима́йте.", ("Прими́те", "nehmen Sie (einmal)", "Dreimal am Tag ist regelmäßig: unvollendet."), ("Принима́ть", "einnehmen", "Grundform, keine Bitte."), blick="lekarstvo"),
        _l("… по́лис, пожа́луйста.", "Zeigen Sie bitte die Versichertenkarte.", "Покажи́те", "Einmalig: vollendet покажи́те.", ("Пока́зывайте", "zeigen Sie (immer wieder)", "Einmal zeigen: vollendeter Aspekt."), ("Покажу́", "ich zeige", "Das sagst du über dich selbst."), blick="polis"),
        _l("… бахи́лы у две́ри.", "Ziehen Sie an der Tür die Überschuhe an.", "Наде́ньте", "Aus наде́ть wird die Bitte наде́ньте.", ("Оде́ньте", "kleiden Sie (jemanden) an", "оде́ть kleidet eine Person an, наде́ть zieht ein Ding an."), ("Надева́ть", "anziehen", "Grundform."), blick="bahily"),
        _l("Не … на у́лице без ша́пки.", "Gehen Sie draußen nicht ohne Mütze.", "ходи́те", "Verbot: не + unvollendet.", ("пойди́те", "gehen Sie los", "Im Verbot steht der unvollendete Aspekt."), ("идёте", "Sie gehen", "Das ist eine Aussage.")),
    ]),
    dict(id="paare", titel="Körper und Praxis", zeichen="🩻", art="paare", runde=4, regel="<p>Tippe links ein russisches und rechts das passende deutsche Wort an.</p>", aufgaben=[
        dict(titel="Kopf", paare=[["глаз", "Auge"], ["нос", "Nase"], ["у́хо", "Ohr"], ["рот", "Mund"], ["голова́", "Kopf"]]),
        dict(titel="Körper", paare=[["спина́", "Rücken"], ["живо́т", "Bauch"], ["грудь", "Brust"], ["плечо́", "Schulter"], ["коле́но", "Knie"]]),
        dict(titel="In der Praxis", paare=[["по́лис", "Versichertenkarte"], ["тало́н", "Terminzettel"], ["реце́пт", "Rezept"], ["куше́тка", "Liege"], ["бахи́лы", "Überschuhe"]]),
        dict(titel="Wann nimmt man Tabletten?", paare=[["до еды́", "vor dem Essen"], ["по́сле еды́", "nach dem Essen"], ["три ра́за в день", "dreimal am Tag"], ["на ночь", "zur Nacht"], ["у́тром", "morgens"]]),
    ]),
]
