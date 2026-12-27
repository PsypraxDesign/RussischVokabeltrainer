"""Basilius-Kathedrale von innen (Покро́вский собо́р): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen.
Grammatik: Instrumental mit und ohne Präposition, мо́жно / нельзя́ / ну́жно.
Raum: werkzeuge/haus_blender/khram_vnutri.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py khram_vnutri

Geprüfte Fakten (26.12.2026):
- Reihen der Ikonostase von unten: ме́стный, деи́сусный, пра́здничный, проро́ческий, праоте́ческий
  (azbyka.ru/otechnik/Spravochniki/slovar-ukazatel-imen-i-ponjatij-po-drevnerusskomu-iskusstvu/108; krugosvet.ru/enc/kultura_i_obrazovanie/religiya/IKONOSTAS.html).
- Kerzen für Verstorbene kommen auf den кану́н (mit Kruzifix, links), Kerzen „за здра́вие“ vor die Ikonen
  (iz.ru/1840480/2025-02-18/kak-pravilno-stavit-sveci-za-upokoi).
- Verhalten in der Kirche, Geschichte povedenie (27.12.2026):
  mag.russpass.ru/rubric/instrukcii/religioznyj-etiket – „Мужчины заходят в храм без головного убора, женщины
  обязательно покрывают голову“, „Фотографировать молящихся точно не стоит — а можно ли снимать интерьеры,
  стоит уточнить у смотрителей“, „Говорите тихо“; aif.ru/dontknows/1225471 – „При входе мужчины снимают
  головные уборы“, andere Betende nicht stören; azbyka.ru/pravila-blagochestiya und azbyka.ru/etiket-cerkovnyj –
  „Замужним женщинам полагается иметь на голове платок или головной убор.“
- NICHT belegt als Verbot: mit dem Rücken zur Ikonostase stehen, vor Betenden vorbeigehen. Deshalb sagt die
  Oma nur, wie sie selbst steht (лицом к иконостасу).
- Durch die Königstür gehen nur Geistliche (священнослужи́тели, also auch Diakone), nur im Gottesdienst (azbyka.ru/tsarskie_vrata)."""
from math import pi

ZIMMER = dict(titel=("В хра́ме", "In der Kathedrale"), praep="в", hin=("Я вхожу́ в храм.", "Ich gehe in die Kirche."),
              laden="Die Kerzen werden angezündet …", farbe="#a5452f", nebenan=["khram"],
              hinweis="Du bist in der zentralen Kirche der Basilius-Kathedrale. Tippe alles an: Jedes Ding hat einen Namen. Sprich leise.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("ikonostas", "иконоста́с", "die Ikonostase (Ikonenwand)", "m", "За иконоста́сом нахо́дится алта́рь.", "Hinter der Ikonostase ist der Altarraum.", "за иконоста́сом – Instrumental, denn за (hinter) bei „wo?“ verlangt ihn. Endung -ом."),
    ("tsarskie_vrata", "Ца́рские врата́", "die Königstür", "pl", "Пе́ред Ца́рскими врата́ми стои́т свяще́нник.", "Vor der Königstür steht der Priester.", "врата́ gibt es nur in der Mehrzahl. пе́ред Ца́рскими врата́ми – Instrumental, denn пе́ред (vor) bei „wo?“. Endung -ами."),
    ("spas", "Спаси́тель", "der Erlöser (Christus)", "m", "Спра́ва от врат – ико́на Спаси́теля.", "Rechts von der Tür ist die Ikone des Erlösers.", "ико́на Спаси́теля – Genitiv, denn wessen Bild? Endung -я."),
    ("bogomater", "Богоро́дица", "die Gottesmutter", "f", "Богоро́дица де́ржит на рука́х младе́нца.", "Die Gottesmutter hält das Kind auf dem Arm.", "младе́нца – Akkusativ, denn wen? Lebewesen: wie im Genitiv. на рука́х – Präpositiv Mehrzahl."),
    ("ikona", "ико́на", "die Ikone", "f", "Ба́бушка стои́т пе́ред ико́ной.", "Die Großmutter steht vor der Ikone.", "пе́ред ико́ной – Instrumental, denn пе́ред (vor) bei „wo?“. Endung -а → -ой."),
    ("svecha", "свеча́", "die Kerze", "f", "Ма́ша идёт со свечо́й.", "Mascha geht mit einer Kerze.", "со свечо́й – Instrumental, denn с (mit). Vor св sagt man со."),
    ("podsvechnik", "подсве́чник", "der Kerzenständer", "m", "Свеча́ стои́т в подсве́чнике.", "Die Kerze steht im Ständer.", "в подсве́чнике – Präpositiv, denn wo? Endung -е."),
    ("lampada", "лампа́да", "das Öllämpchen", "f", "Пе́ред ико́ной гори́т лампа́да.", "Vor der Ikone brennt ein Öllämpchen.", "пе́ред ико́ной – Instrumental, denn пе́ред. лампа́да ist Subjekt: Nominativ."),
    ("panikadilo", "паникади́ло", "der Kronleuchter (in der Kirche)", "n", "Паникади́ло виси́т под ку́полом.", "Der Kronleuchter hängt unter der Kuppel.", "под ку́полом – Instrumental, denn под (unter) bei „wo?“. Endung -ом."),
    ("analoy", "анало́й", "das Lesepult für die Ikone", "m", "Ико́на лежи́т на анало́е.", "Die Ikone liegt auf dem Pult.", "на анало́е – Präpositiv, denn wo? -й wird zu -е."),
    ("kanun", "кану́н", "der Totentisch (Tisch für Gedenkkerzen)", "m", "Ря́дом с кану́ном гори́т мно́го свече́й.", "Neben dem Gedenktisch brennen viele Kerzen.", "ря́дом с кану́ном – Instrumental, denn ря́дом с (neben). мно́го свече́й – Genitiv Mehrzahl nach мно́го."),
    ("kadilo", "кади́ло", "das Weihrauchfass", "n", "Свяще́нник кади́т кади́лом.", "Der Priester schwenkt das Weihrauchfass.", "кади́лом – Instrumental ohne Präposition: womit? (das Werkzeug). Endung -ом."),
    ("krest", "крест", "das Kreuz", "m", "Иконоста́с венча́ется кресто́м.", "Die Ikonostase ist oben mit einem Kreuz gekrönt.", "кресто́м – Instrumental ohne Präposition: womit? Betonung wandert auf die Endung."),
    ("kniga", "кни́га", "das Buch", "f", "Дья́кон чита́ет по кни́ге.", "Der Diakon liest aus dem Buch vor.", "по кни́ге – Dativ, denn по (nach, aus … lesen) verlangt ihn. Endung -а → -е."),
    ("platok", "плато́к", "das Kopftuch", "m", "Же́нщина покрыва́ет го́лову платко́м.", "Die Frau bedeckt den Kopf mit einem Tuch.", "платко́м – Instrumental ohne Präposition: womit? Das о fällt weg: плато́к → платко́м."),
    ("kupol", "ку́пол", "die Kuppel", "m", "Под ку́полом горя́т све́тлые о́кна.", "Unter der Kuppel leuchten helle Fenster.", "под ку́полом – Instrumental, denn под bei „wo?“."),
    ("svod", "свод", "das Gewölbe", "m", "Обхо́д с ни́зким сво́дом о́чень у́зкий.", "Der Umgang mit dem niedrigen Gewölbe ist sehr schmal.", "с ни́зким сво́дом – Instrumental, denn с (mit). Adjektiv: -им, Substantiv: -ом."),
    ("lestnitsa", "ле́стница", "die Treppe", "f", "По ле́стнице поднима́ются наве́рх.", "Über die Treppe geht man nach oben.", "по ле́стнице – Dativ, denn по (entlang, über). Endung -а → -е."),
]

U = [
    ("stena", "стена́", "die Wand", "f", "Сте́ны покры́ты ро́списью.", "Die Wände sind mit Malerei bedeckt.", "ро́списью – Instrumental ohne Präposition: womit? Weiblich auf -ь: -ью."),
    ("pol", "пол", "der Fußboden", "m", "На полу́ лежи́т ковёр.", "Auf dem Boden liegt ein Teppich.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("shatyor", "шатёр", "das Zeltdach", "m", "Над на́ми высо́кий шатёр.", "Über uns ist ein hohes Zeltdach.", "над на́ми – Instrumental, denn над (über). мы → на́ми."),
    ("kokoshnik", "коко́шник", "der Schmuckbogen", "m", "Коко́шник укра́шен бе́лым ка́мнем.", "Der Schmuckbogen ist mit weißem Stein verziert.", "бе́лым ка́мнем – Instrumental: womit? ка́мень → ка́мнем."),
    ("okno", "окно́", "das Fenster", "n", "Свет идёт из у́зкого окна́.", "Das Licht kommt aus dem schmalen Fenster.", "из окна́ – Genitiv, denn из (aus). Endung -а."),
    ("dver", "дверь", "die Tür", "f", "Ти́хо закро́йте дверь.", "Schließen Sie leise die Tür.", "дверь – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    ("portal", "порта́л", "das verzierte Portal", "m", "Над порта́лом виси́т крест.", "Über dem Portal hängt ein Kreuz.", "над порта́лом – Instrumental, denn над (über)."),
    ("arka", "а́рка", "der Bogen (Durchgang)", "f", "За а́ркой начина́ется обхо́д.", "Hinter dem Bogen beginnt der Umgang.", "за а́ркой – Instrumental, denn за (hinter) bei „wo?“. Endung -а → -ой."),
    ("soleya", "солея́", "die Stufe vor der Ikonostase", "f", "Свяще́нник стои́т на солее́.", "Der Priester steht auf der Stufe vor der Ikonenwand.", "на солее́ – Präpositiv, denn wo? Endung -я → -е."),
    ("amvon", "амво́н", "der Vorsprung vor der Königstür", "m", "Пе́ред амво́ном стоя́т лю́ди.", "Vor dem Ambon stehen die Leute.", "пе́ред амво́ном – Instrumental, denn пе́ред."),
    ("kovyor", "ковёр", "der Teppich", "m", "Ма́ша идёт по ковру́.", "Mascha geht über den Teppich.", "по ковру́ – Dativ, denn по. Das ё fällt weg: ковёр → ковру́."),
    ("deisus", "деи́сус", "die Deesis-Reihe (Fürbitte)", "m", "В деи́сусе все обраща́ются к Христу́.", "In der Deesis-Reihe wenden sich alle an Christus.", "в деи́сусе – Präpositiv, denn wo? к Христу́ – Dativ, denn к (zu)."),
    ("kiot", "кио́т", "der Ikonenkasten", "m", "Ико́на стои́т в кио́те.", "Die Ikone steht im Kasten.", "в кио́те – Präpositiv, denn wo?"),
    ("polotentse", "полоте́нце", "das gestickte Tuch", "n", "Ико́ну украша́ют полоте́нцем.", "Die Ikone schmückt man mit einem Tuch.", "полоте́нцем – Instrumental: womit? Endung -ем nach ц."),
    ("rospis", "ро́спись", "die Wandmalerei", "f", "На ро́списи цветы́ и ли́стья.", "Auf der Malerei sind Blumen und Blätter.", "на ро́списи – Präpositiv, denn wo? Weiblich auf -ь: -и."),
    ("skameyka", "скаме́йка", "die Bank", "f", "Ста́рый челове́к сиди́т на скаме́йке.", "Ein alter Mensch sitzt auf der Bank.", "на скаме́йке – Präpositiv, denn wo? In der Kirche steht man sonst."),
    ("stolik", "сто́лик", "der Verkaufstisch", "m", "Све́чи покупа́ют за э́тим сто́ликом.", "Die Kerzen kauft man an diesem Tisch.", "за сто́ликом – Instrumental, denn за (am, hinter) bei „wo?“."),
    ("monety", "моне́ты", "die Münzen", "pl", "Ба́бушка пла́тит моне́тами.", "Die Großmutter bezahlt mit Münzen.", "моне́тами – Instrumental Mehrzahl: womit? Endung -ами."),
    ("zapiska", "запи́ска", "der Gedenkzettel", "f", "На запи́ске пи́шут имена́.", "Auf den Zettel schreibt man Namen.", "на запи́ске – Präpositiv, denn wo? имена́ – Mehrzahl von и́мя."),
    ("yashchik", "я́щик", "der Spendenkasten", "m", "Моне́ту кладу́т в я́щик.", "Die Münze legt man in den Kasten.", "в я́щик – Akkusativ, denn wohin?"),
    ("tablichka", "табли́чка", "das Schild", "f", "На табли́чке напи́сано: «Све́чи».", "Auf dem Schild steht: „Kerzen“.", "на табли́чке – Präpositiv, denn wo? Endung -а → -е."),
    ("korzina", "корзи́на", "der Korb", "f", "Платки́ лежа́т в корзи́не.", "Die Tücher liegen im Korb.", "в корзи́не – Präpositiv, denn wo?"),
    ("tsep", "цепь", "die Kette", "f", "Паникади́ло виси́т на цепи́.", "Der Kronleuchter hängt an der Kette.", "на цепи́ – Präpositiv, denn wo? Weiblich auf -ь: -и́."),
    ("vaza", "ва́за", "die Vase", "f", "Цветы́ стоя́т в ва́зе пе́ред ико́ной.", "Die Blumen stehen in der Vase vor der Ikone.", "в ва́зе – Präpositiv; пе́ред ико́ной – Instrumental."),
    ("tsvety", "цветы́", "die Blumen", "pl", "Ико́ну украша́ют цвета́ми.", "Die Ikone schmückt man mit Blumen.", "цвета́ми – Instrumental Mehrzahl: womit? Einzahl: цвето́к."),
    ("perila", "пери́ла", "das Geländer", "pl", "Держи́тесь за пери́ла!", "Halten Sie sich am Geländer fest!", "пери́ла gibt es nur in der Mehrzahl. держа́ться за + Akkusativ: woran? за пери́ла."),
    ("sunduk", "сунду́к", "die Truhe", "m", "Ста́рый сунду́к стои́т под сво́дом.", "Die alte Truhe steht unter dem Gewölbe.", "под сво́дом – Instrumental, denn под bei „wo?“."),
    ("podstavka", "подста́вка", "der Ständer", "f", "Кни́га лежи́т на подста́вке.", "Das Buch liegt auf dem Ständer.", "на подста́вке – Präpositiv, denn wo? Endung -а → -е."),
    ("svyashchennik", "свяще́нник", "der Priester", "m", "Свяще́нника зову́т оте́ц Алексе́й.", "Der Priester heißt Vater Alexej.", "свяще́нника – Akkusativ, denn wen (nennt man so)? Lebewesen: wie im Genitiv."),
    ("ekskursovod", "экскурсово́д", "die Museumsführerin", "m", "Я разгова́риваю с экскурсово́дом.", "Ich spreche mit der Führerin.", "с экскурсово́дом – Instrumental, denn с. Das Wort ist grammatisch männlich, auch bei einer Frau."),
    ("babushka", "ба́бушка", "die Großmutter", "f", "Ма́ша пришла́ с ба́бушкой.", "Mascha ist mit der Großmutter gekommen.", "с ба́бушкой – Instrumental, denn с (mit)."),
    ("devochka", "де́вочка", "das Mädchen", "f", "Ба́бушка стои́т ря́дом с де́вочкой.", "Die Großmutter steht neben dem Mädchen.", "с де́вочкой – Instrumental, denn ря́дом с (neben)."),
]

PRIESTER = dict(name="Оте́ц Алексе́й", stimme="maennlich", haar="#4a3a2c", oben="#2a2a30", hose="#2a2a30", wort="svyashchennik")
GID = dict(name="Еле́на Серге́евна", stimme="weiblich", frau=True, haar="#7a4a2c", oben="#2f4a6b", hose="#2c3038", tuch="#c9b48c", wort="ekskursovod")
BABUSHKA = dict(name="Ни́на Петро́вна", stimme="weiblich", frau=True, haar="#c9c4bc", oben="#8a6f9a", hose="#5a4a58", tuch="#b0674a")
MASHA = dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, tuch="#e8e2d0", wort="devochka")

RAUM = dict(
    helligkeit=1.6,                                     # dunkler Raum: Umgebungslicht für die Menschen anheben (wie akvariumy)
    start=dict(x=7.1, z=-0.8, dreh=0.0, neig=0.1),
    grenzen=[0.4, -7.6, 11.1, -0.45],
    orte=[dict(ru="Вся це́рковь", de="ganze Kirche"),
          dict(ru="Иконоста́с", de="Ikonenwand", x=7.1, z=-3.6, dreh=0, neig=0.16),
          dict(ru="Шатёр", de="Zeltdach", x=7.1, z=-1.4, dreh=0, neig=0.95),
          dict(ru="Свечи́ и сто́лик", de="Kerzenverkauf", x=9.6, z=-3.0, dreh=pi, neig=-0.3),
          dict(ru="Кану́н", de="Gedenktisch", x=4.6, z=-5.6, dreh=1.0, neig=-0.25),
          dict(ru="Восто́чная стена́", de="rechte Wand", x=8.2, z=-4.4, dreh=-pi / 2, neig=-0.05),
          dict(ru="Обхо́д", de="Umgang", x=1.1, z=-1.6, dreh=0, neig=-0.05)],
    wegpunkte=[[2.4, -4.5], [1.1, -4.5]],
    spiegel=[7.1, 1.6, -4.5],
    figuren=dict(
        svyashchennik=dict(PRIESTER, x=9.7, z=-4.6, ry=-0.6),
        ekskursovod=dict(GID, x=3.3, z=-3.1, ry=1.0),
        babushka=dict(BABUSHKA, x=3.3, z=-2.1, ry=1.1),
        masha=dict(MASHA, x=3.4, z=-1.3, ry=1.2),
    ),
)

GESCHICHTEN = [
    dict(id="svecha", ru="Пе́рвая свеча́", de="Die erste Kerze", zeichen="🕯️", thema="Eine Kerze kaufen und aufstellen",
         szenen=[
             dict(ru="Ма́ша и ба́бушка вхо́дят в собо́р.", de="Mascha und Oma betreten die Kathedrale.", ort=dict(x=7.2, z=-3.9, dreh=pi, neig=-0.15), figuren=dict(masha=dict(x=6.9, z=-1.4, ry=pi), babushka=dict(x=7.6, z=-1.4, ry=pi))),
             dict(ru="Ба́бушка, мо́жно мне свечу́?", de="Oma, darf ich eine Kerze?", wer="masha", figuren=dict(masha=dict(x=7.0, z=-2.0, ry=0.8), babushka=dict(x=7.8, z=-2.0, ry=-0.8))),
             dict(ru="Мо́жно. Снача́ла ку́пим её.", de="Ja. Zuerst kaufen wir sie.", wer="babushka"),
             dict(ru="Они́ подхо́дят к сто́лику со свеча́ми.", de="Sie gehen zum Tisch mit den Kerzen.", ort=dict(x=7.7, z=-3.9, dreh=-2.4, neig=-0.22), figuren=dict(masha=dict(x=9.3, z=-2.1, ry=0.1), babushka=dict(x=10.2, z=-2.2, ry=-0.1))),
             dict(ru="Каку́ю свечу́ ты хо́чешь?", de="Welche Kerze möchtest du?", wer="babushka"),
             dict(ru="Са́мую дли́нную! Её Бог лу́чше уви́дит.", de="Die längste! Die sieht Gott besser.", wer="masha"),
             dict(ru="Гла́вное не длина́, а до́брое се́рдце.", de="Wichtig ist nicht die Länge, sondern ein gutes Herz.", wer="babushka"),
             dict(ru="Пото́м они́ иду́т к подсве́чнику у ико́ны.", de="Dann gehen sie zum Kerzenständer bei der Ikone.", ort=dict(x=7.5, z=-3.9, dreh=-0.55, neig=-0.2), figuren=dict(masha=dict(x=8.35, z=-6.7, ry=2.0), babushka=dict(x=10.15, z=-6.6, ry=-2.0), svyashchennik=dict(x=10.8, z=-3.9, ry=-0.8))),
             dict(ru="Зажги́ свою́ свечу́ от друго́й.", de="Zünde deine Kerze an einer anderen an.", wer="babushka"),
             dict(ru="Ма́ша осторо́жно ста́вит свечу́ в песо́к.", de="Mascha stellt die Kerze vorsichtig in den Sand.", ort=dict(x=7.9, z=-4.6, dreh=-0.45, neig=-0.25)),
             dict(ru="А там, у кану́на, за кого́ ста́вят?", de="Und dort am Gedenktisch, für wen stellt man sie?", ort=dict(x=4.4, z=-3.6, dreh=0.12, neig=-0.2), wer="masha", figuren=dict(masha=dict(x=4.3, z=-5.7, ry=0.3), babushka=dict(x=5.1, z=-5.6, ry=-0.3))),
             dict(ru="За тех, кого́ уже́ нет с на́ми.", de="Für die, die nicht mehr bei uns sind.", ort=dict(x=4.4, z=-3.6, dreh=0.12, neig=-0.2), wer="babushka"),
             dict(ru="Тогда́ моя́ свеча́ – за здоро́вье де́душки. Он жив и ждёт пирожки́!", de="Dann ist meine Kerze für Opas Gesundheit. Er lebt ja und wartet auf Piroggen!", wer="masha", figuren=dict(masha=dict(x=8.35, z=-6.7, ry=0.3), babushka=dict(x=10.15, z=-6.6, ry=-0.3))),
         ],
         fragen=[
             ("Что хо́чет Ма́ша?", "Was möchte Mascha?", ("Она́ хо́чет поста́вить свечу́.", "Sie möchte eine Kerze aufstellen."),
              [("Она́ хо́чет купи́ть ико́ну.", "Sie möchte eine Ikone kaufen.", "Am Tisch geht es um etwas, das brennt. Denk an die zweite Zeile."), ("Она́ хо́чет уйти́ домо́й.", "Sie möchte nach Hause gehen.", "Sie ist gerade erst gekommen und fragt etwas.")]),
             ("Каку́ю свечу́ выбира́ет Ма́ша?", "Welche Kerze wählt Mascha?", ("Са́мую дли́нную.", "Die längste."),
              [("Са́мую ма́ленькую.", "Die kleinste.", "Sie glaubt, man sieht sie dann gut – also groß oder klein?"), ("Кра́сную.", "Die rote.", "Von einer Farbe ist keine Rede.")]),
             ("Отку́да Ма́ша зажига́ет свечу́?", "Woran zündet Mascha die Kerze an?", ("От друго́й свечи́.", "An einer anderen Kerze."),
              [("От спи́чки.", "An einem Streichholz.", "Streichhölzer kommen nicht vor. Hör auf die Großmutter."), ("От лампа́ды.", "Am Öllämpchen.", "Die Großmutter sagt „von einer anderen …“ – eine Lampe meint sie nicht.")]),
             ("За кого́ ста́вят све́чи у кану́на?", "Für wen stellt man Kerzen am Gedenktisch auf?", ("За тех, кого́ уже́ нет.", "Für die Verstorbenen."),
              [("За живы́х и здоро́вых.", "Für die Lebenden und Gesunden.", "Dafür stehen die Kerzen bei den Ikonen. Am Gedenktisch ist es anders."), ("За дете́й.", "Für die Kinder.", "Die Großmutter spricht von Menschen, die nicht mehr da sind.")]),
         ], ordnen=[1, 4, 8, 10]),
    dict(id="povedenie", ru="Как вести́ себя́ в хра́ме", de="Wie man sich in der Kirche benimmt", zeichen="🤫", thema="Was man darf und muss: freundliche Regeln",
         szenen=[
             dict(ru="Пе́ред вхо́дом ба́бушка надева́ет плато́к.", de="Vor dem Eingang bindet die Oma ein Kopftuch um.", blick="babushka", figuren=dict(babushka=dict(x=6.3, z=-1.2, ry=pi / 2), masha=dict(x=5.9, z=-1.7, ry=pi / 2), ekskursovod=dict(x=5.0, z=-3.6, ry=0.8))),
             dict(ru="Ма́ша то́же берёт плато́к из корзи́ны.", de="Auch Mascha nimmt ein Tuch aus dem Korb.", ort=dict(x=6.7, z=-3.0, dreh=2.65, neig=-0.3), figuren=dict(masha=dict(x=5.5, z=-1.3, ry=0.2))),
             dict(ru="А де́душка то́же до́лжен носи́ть плато́к?", de="Muss Opa auch ein Kopftuch tragen?", wer="masha", figuren=dict(masha=dict(x=6.6, z=-2.3, ry=0.7), babushka=dict(x=7.4, z=-2.3, ry=-0.7))),
             dict(ru="Нет, мужчи́ны, наоборо́т, снима́ют ша́пку.", de="Nein, Männer nehmen im Gegenteil die Mütze ab.", wer="babushka"),
             dict(ru="В хра́ме говоря́т ти́хо и не бе́гают.", de="In der Kirche spricht man leise und rennt nicht.", wer="babushka"),
             dict(ru="А стоя́ть мо́жно как уго́дно?", de="Und darf man stehen, wie man will?", wer="masha"),
             dict(ru="Я всегда́ стою́ лицо́м к иконоста́су.", de="Ich stehe immer mit dem Gesicht zur Ikonenwand.", ort=dict(x=8.3, z=-0.8, dreh=0.34, neig=-0.05), wer="babushka", figuren=dict(babushka=dict(x=7.4, z=-2.5, ry=pi), masha=dict(x=6.6, z=-2.4, ry=pi))),
             dict(ru="И не отвлека́й тех, кто мо́лится.", de="Und lenk die nicht ab, die beten.", ort=dict(x=8.3, z=-0.8, dreh=0.34, neig=-0.05), wer="babushka", figuren=dict(ekskursovod=dict(x=5.9, z=-3.0, ry=0.8))),
             dict(ru="Люде́й, кото́рые мо́лятся, лу́чше не фотографи́ровать.", de="Menschen, die beten, fotografiert man besser nicht.", wer="ekskursovod"),
             dict(ru="Вдруг о́чень гро́мко звони́т телефо́н.", de="Plötzlich klingelt sehr laut ein Telefon.", ort=dict(x=7.0, z=-4.6, dreh=pi, neig=-0.15)),
             dict(ru="Ба́бушка, э́то твой!", de="Oma, das ist deins!", wer="masha"),
             dict(ru="Ой, прости́те! Бу́ду ти́ше воды́, ни́же травы́.", de="Oh, Verzeihung! Ich werde mucksmäuschenstill sein.", wer="babushka"),
         ],
         fragen=[
             ("Что надева́ет ба́бушка?", "Was bindet die Oma um?", ("Плато́к.", "Ein Kopftuch."),
              [("Ша́пку.", "Eine Mütze.", "Die Mütze nehmen Männer ab. Die Großmutter trägt etwas anderes."), ("Пальто́.", "Einen Mantel.", "Von einem Mantel ist nicht die Rede.")]),
             ("Что де́лают мужчи́ны в хра́ме?", "Was tun Männer in der Kirche?", ("Снима́ют ша́пку.", "Sie nehmen die Mütze ab."),
              [("Надева́ют плато́к.", "Sie binden ein Tuch um.", "Das tun Frauen. Bei Männern ist es „наоборо́т“ – umgekehrt."), ("Сидя́т на скаме́йке.", "Sie sitzen auf der Bank.", "Die Bank ist für Ältere. Die Großmutter spricht vom Kopf.")]),
             ("Как всегда́ стои́т ба́бушка?", "Wie steht die Großmutter immer?", ("Лицо́м к иконоста́су.", "Mit dem Gesicht zur Ikonenwand."),
              [("Спино́й к иконоста́су.", "Mit dem Rücken zur Ikonenwand.", "Gerade andersherum: Sie sagt „лицо́м“ – mit dem Gesicht."), ("Бо́ком к иконоста́су.", "Seitlich zur Ikonenwand.", "Sie sagt „лицо́м“ – mit dem Gesicht, nicht mit der Seite (бо́ком).")]),
             ("Чей телефо́н звони́т?", "Wessen Telefon klingelt?", ("Телефо́н ба́бушки.", "Das Telefon der Großmutter."),
              [("Телефо́н Ма́ши.", "Maschas Telefon.", "Mascha sagt „э́то твой“ – zu wem spricht sie?"), ("Телефо́н экскурсово́да.", "Das Telefon der Führerin.", "Die Führerin steht dabei, aber Mascha redet mit ihrer Oma.")]),
         ], ordnen=[1, 3, 7, 10, 12]),
    dict(id="ikonostas_lekcia", ru="Еле́на объясня́ет иконоста́с", de="Elena erklärt die Ikonostase", zeichen="🖼️", thema="Die Reihen der Ikonenwand und das „Fenster zum Himmel“",
         szenen=[
             dict(ru="Еле́на Серге́евна пока́зывает на иконоста́с.", de="Jelena Sergejewna zeigt auf die Ikonenwand.", ort=dict(x=6.6, z=-2.6, dreh=0.05, neig=0.08), figuren=dict(ekskursovod=dict(x=5.6, z=-5.6, ry=0.3), masha=dict(x=7.0, z=-4.6, ry=pi), babushka=dict(x=8.3, z=-4.4, ry=pi))),
             dict(ru="Посереди́не – Ца́рские врата́.", de="In der Mitte ist die Königstür.", ort=dict(x=7.0, z=-2.8, dreh=0.1, neig=0.02), wer="ekskursovod"),
             dict(ru="Спра́ва от них – Спаси́тель, сле́ва – Богоро́дица.", de="Rechts davon der Erlöser, links die Gottesmutter.", ort=dict(x=7.0, z=-2.8, dreh=0.1, neig=0.02), wer="ekskursovod"),
             dict(ru="Э́то ни́жний, ме́стный ряд.", de="Das ist die untere, die lokale Reihe.", ort=dict(x=7.0, z=-2.8, dreh=0.1, neig=0.0), wer="ekskursovod"),
             dict(ru="Вы́ше – деи́сус: все мо́лятся Христу́.", de="Darüber die Deesis: Alle beten zu Christus.", ort=dict(x=7.0, z=-2.6, dreh=0.08, neig=0.24), wer="ekskursovod"),
             dict(ru="Ещё вы́ше – пра́здники и проро́ки.", de="Noch höher sind die Feste und die Propheten.", ort=dict(x=7.0, z=-2.4, dreh=0.08, neig=0.36), wer="ekskursovod"),
             dict(ru="А кто хо́дит че́рез Ца́рские врата́?", de="Und wer geht durch die Königstür?", ort=dict(x=7.4, z=-2.4, dreh=0.05, neig=0.02), wer="masha"),
             dict(ru="Свяще́нники и диа́коны, и то́лько во вре́мя слу́жбы.", de="Priester und Diakone, und nur während des Gottesdienstes.", ort=dict(x=7.0, z=-2.8, dreh=0.1, neig=0.02), wer="ekskursovod"),
             dict(ru="Почему́ ико́ну называ́ют окно́м в Не́бо?", de="Warum nennt man die Ikone ein Fenster zum Himmel?", ort=dict(x=7.4, z=-2.4, dreh=0.05, neig=0.06), wer="masha"),
             dict(ru="Ве́рующий смо́трит не то́лько на кра́ски.", de="Wer glaubt, schaut nicht nur auf die Farben.", ort=dict(x=7.0, z=-2.8, dreh=0.1, neig=0.08), wer="ekskursovod"),
             dict(ru="Че́рез ико́ну он обраща́ется к тому́, кто на ней.", de="Durch die Ikone wendet er sich an den, der darauf ist.", ort=dict(x=7.0, z=-2.8, dreh=0.1, neig=0.08), wer="ekskursovod"),
             dict(ru="Ма́ша смо́трит на ико́ны, пото́м на о́кна.", de="Mascha schaut auf die Ikonen, dann auf die Fenster.", ort=dict(x=7.8, z=-1.6, dreh=0.15, neig=0.3)),
             dict(ru="Зна́чит, здесь о́чень мно́го о́кон!", de="Dann gibt es hier aber sehr viele Fenster!", ort=dict(x=7.8, z=-1.6, dreh=0.15, neig=0.3), wer="masha"),
         ],
         fragen=[
             ("Что нахо́дится посереди́не иконоста́са?", "Was ist in der Mitte der Ikonenwand?", ("Ца́рские врата́.", "Die Königstür."),
              [("Окно́.", "Ein Fenster.", "Mit dem Fenster ist später ein Bild gemeint. In der Mitte kann man hindurchgehen."), ("Паникади́ло.", "Der Kronleuchter.", "Der hängt an der Decke, nicht in der Wand.")]),
             ("Кто спра́ва от Ца́рских врат?", "Wer ist rechts von der Königstür?", ("Спаси́тель.", "Der Erlöser."),
              [("Богоро́дица.", "Die Gottesmutter.", "Sie ist auf der anderen Seite: сле́ва."), ("Проро́ки.", "Die Propheten.", "Die stehen viel höher.")]),
             ("Кто прохо́дит че́рез Ца́рские врата́?", "Wer geht durch die Königstür?", ("Свяще́нники и диа́коны.", "Priester und Diakone."),
              [("Все тури́сты.", "Alle Touristen.", "Die Tür ist nicht für alle. Hör noch einmal die Antwort der Führerin."), ("То́лько де́ти.", "Nur Kinder.", "Kinder sind nicht gemeint.")]),
             ("Как называ́ют ико́ну?", "Wie nennt man die Ikone?", ("Окно́м в Не́бо.", "Ein Fenster zum Himmel."),
              [("Зе́ркалом.", "Einen Spiegel.", "Mascha nennt ein Ding mit Glas, durch das man hinausschaut."), ("Две́рью в дом.", "Eine Tür ins Haus.", "Die Frage nennt ein anderes Bild.")]),
         ], ordnen=[2, 5, 7, 9, 13]),
]

AUFTRAG = dict(stufe="In der Kirche helfen", titel="Помо́щники в хра́ме", text="Hör zu und tippe das richtige Ding an. Geh dabei leise.", runde=8, aufgaben=[
    dict(ru="Покажи́, где Спаси́тель.", de="Zeig mir, wo der Erlöser ist.", ziel="spas", hinweis="Er ist rechts von der Königstür.", danach=("Да, э́то о́браз Спаси́теля.", "Ja, das ist das Bild des Erlösers."), falsch=dict(bogomater="Das ist die Gottesmutter mit dem Kind, links von der Tür.")),
    dict(ru="А где Богоро́дица?", de="Und wo ist die Gottesmutter?", ziel="bogomater", hinweis="Sie ist links von der Königstür und trägt das Kind.", danach=("Пра́вильно, она́ с младе́нцем.", "Richtig, sie hat das Kind bei sich."), falsch=dict(spas="Das ist der Erlöser. Die Gottesmutter ist auf der anderen Seite.")),
    dict(ru="Где продаю́т све́чи?", de="Wo werden Kerzen verkauft?", ziel="stolik", hinweis="Der Tisch mit dem Schild steht rechts vom Eingang.", danach=("Здесь мо́жно купи́ть свечу́.", "Hier kann man eine Kerze kaufen."), falsch=dict(podsvechnik="Am Ständer stellt man Kerzen auf, man kauft sie dort nicht.")),
    dict(ru="Возьми́ свечу́!", de="Nimm eine Kerze!", ziel="svecha", hinweis="Sie ist dünn und gelb.", danach=("Спаси́бо. Держи́ осторо́жно.", "Danke. Halte sie vorsichtig."), falsch=dict(kadilo="Das ist das Weihrauchfass, das benutzt nur der Priester.")),
    dict(ru="Положи́ моне́ту в я́щик.", de="Leg eine Münze in den Spendenkasten.", ziel="yashchik", hinweis="Der Kasten mit dem Schlitz steht auf dem Kerzentisch.", danach=("Да вознагради́т вас Бог.", "Vergelt's Gott."), falsch=dict(korzina="In den Korb kommen die Tücher, kein Geld.", sunduk="Die Truhe steht im Umgang. Der Kasten steht beim Verkauf.")),
    dict(ru="Напиши́ имена́ на запи́ске.", de="Schreib die Namen auf den Zettel.", ziel="zapiska", hinweis="Er liegt auf dem Kerzentisch.", danach=("Мы помо́лимся за них.", "Wir werden für sie beten."), falsch=dict(kniga="Das ist ein Kirchenbuch, darin schreibt man nicht.", tablichka="Das ist ein Schild.")),
    dict(ru="Возьми́ плато́к.", de="Nimm ein Kopftuch.", ziel="platok", hinweis="Die Tücher liegen im Korb neben der Tür.", danach=("Тебе́ идёт!", "Das steht dir!"), falsch=dict(polotentse="Das ist ein gesticktes Tuch zum Schmuck der Ikone, kein Kopftuch.", korzina="Fast! Das ist der Korb. Darin liegen die Tücher.")),
    dict(ru="Поста́вь свечу́ за упоко́й.", de="Stell die Kerze für die Verstorbenen auf.", ziel="kanun", hinweis="Der Tisch mit dem Kreuz steht links.", danach=("Здесь вспомина́ют уме́рших.", "Hier gedenkt man der Verstorbenen."), falsch=dict(podsvechnik="Bei den Ikonen stellt man Kerzen für die Gesundheit auf.")),
    dict(ru="Поста́вь свечу́ за здра́вие.", de="Stell die Kerze für die Gesundheit auf.", ziel="podsvechnik", hinweis="Der runde Ständer steht vor den Ikonen.", danach=("Дай Бог здоро́вья!", "Gott gebe Gesundheit!"), falsch=dict(kanun="Am кану́н gedenkt man der Verstorbenen.")),
    dict(ru="Покажи́ кни́гу дья́кона.", de="Zeig mir das Buch des Diakons.", ziel="kniga", hinweis="Es liegt aufgeschlagen auf einem Ständer.", danach=("По э́той кни́ге чита́ют.", "Aus diesem Buch wird vorgelesen."), falsch=dict(zapiska="Das ist nur ein Zettel.", analoy="Auf dem Pult in der Mitte liegt eine Ikone, kein Buch.")),
    dict(ru="Где мо́жно посиде́ть?", de="Wo kann man sich setzen?", ziel="skameyka", hinweis="Sie steht an der rechten Wand.", danach=("Отдохни́те, пожа́луйста.", "Ruhen Sie sich bitte aus."), falsch=dict(sunduk="Die Truhe ist kein Sitz. Gesucht ist die Bank.", soleya="Auf der Stufe vor der Ikonenwand setzt man sich nicht.")),
    dict(ru="Посмотри́ наве́рх, на паникади́ло.", de="Schau nach oben, auf den Kronleuchter.", ziel="panikadilo", hinweis="Er hängt an einer langen Kette.", danach=("Како́й краси́вый свет!", "Was für ein schönes Licht!"), falsch=dict(lampada="Das ist das kleine Öllämpchen. Gesucht ist der große Leuchter in der Mitte.")),
    dict(ru="Где табли́чка про телефо́н?", de="Wo ist das Schild zum Telefon?", ziel="tablichka", hinweis="Es hängt neben der Eingangstür.", danach=("Спаси́бо, что вы́ключили телефо́н.", "Danke, dass Sie das Telefon ausgeschaltet haben."), falsch=dict(dver="Das ist die Tür. Das Schild hängt daneben.")),
    dict(ru="Подойди́ к Ца́рским врата́м.", de="Geh zur Königstür.", ziel="tsarskie_vrata", hinweis="Sie ist in der Mitte der Ikonenwand. Nur anschauen!", danach=("Да́льше нельзя́: там алта́рь.", "Weiter darf man nicht: Dort ist der Altar."), falsch=dict(dver="Das ist die Eingangstür.")),
])

REGEL_INSTR = ("<p><b>Instrumental</b> – der Fall für <b>womit?</b> (кади́лом, моне́тами) und nach <b>пе́ред, за, под, над, ря́дом с, с</b>.</p>"
               "<table><tr><th>Grundform</th><th>Instrumental</th></tr><tr><td>ку́пол (m)</td><td><b>ку́полом</b></td></tr><tr><td>окно́ (n)</td><td><b>окно́м</b></td></tr>"
               "<tr><td>ико́на (f)</td><td><b>ико́ной</b></td></tr><tr><td>свеча́ (f)</td><td><b>свечо́й</b></td></tr><tr><td>врата́ (pl)</td><td><b>врата́ми</b></td></tr></table>"
               "<p>Vor zwei Konsonanten heißt „mit“ oft <b>со</b>: со свечо́й.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="instr", titel="Vor, hinter, unter, mit", zeichen="🕯️", art="luecke", regel=REGEL_INSTR, runde=8, aufgaben=[
        _l("Ба́бушка стои́т пе́ред ….", "Die Großmutter steht vor der Ikone.", "ико́ной", "пе́ред + Instrumental, denn wo? ико́на → ико́ной.", ("ико́на", "die Ikone", "Das ist die Grundform. Nach пе́ред braucht man den Instrumental."), ("ико́ну", "die Ikone (wen/was)", "Das ist Akkusativ. пе́ред bei „wo?“ verlangt den Instrumental."), blick="ikona"),
        _l("Алта́рь нахо́дится за ….", "Der Altarraum ist hinter der Ikonenwand.", "иконоста́сом", "за + Instrumental, denn wo? Endung -ом.", ("иконоста́с", "die Ikonenwand", "Das ist die Grundform. за bei „wo?“ verlangt den Instrumental."), ("иконоста́са", "der Ikonenwand (wessen)", "Das ist Genitiv. за verlangt hier den Instrumental."), blick="ikonostas"),
        _l("Паникади́ло виси́т под ….", "Der Kronleuchter hängt unter der Kuppel.", "ку́полом", "под + Instrumental, denn wo? ку́пол → ку́полом.", ("ку́пол", "die Kuppel", "Das ist die Grundform."), ("ку́поле", "in der Kuppel (wo)", "Das ist Präpositiv, nach в oder на. под verlangt den Instrumental."), blick="kupol"),
        _l("Ма́ша идёт со ….", "Mascha geht mit einer Kerze.", "свечо́й", "с (со) + Instrumental, denn womit? свеча́ → свечо́й.", ("свечу́", "die Kerze (wen/was)", "Das ist Akkusativ. Nach с (mit) steht der Instrumental."), ("свечи́", "der Kerze (wessen)", "Das ist Genitiv. Nach с (mit) steht der Instrumental."), blick="svecha"),
        _l("Свяще́нник стои́т пе́ред Ца́рскими ….", "Der Priester steht vor der Königstür.", "врата́ми", "пе́ред + Instrumental. врата́ ist Mehrzahl: -ами.", ("врата́", "die Tür (Mehrzahl)", "Das ist die Grundform. пе́ред verlangt den Instrumental."), ("врат", "der Tür (wessen)", "Das ist der Genitiv Mehrzahl, nach от. пе́ред braucht den Instrumental."), blick="tsarskie_vrata"),
        _l("Ря́дом с … гори́т мно́го свече́й.", "Neben dem Gedenktisch brennen viele Kerzen.", "кану́ном", "ря́дом с + Instrumental. кану́н → кану́ном.", ("кану́на", "des Gedenktisches", "Das ist Genitiv. ря́дом с verlangt den Instrumental."), ("кану́не", "am Gedenktisch (wo)", "Das ist Präpositiv, nach на. с verlangt den Instrumental."), blick="kanun"),
        _l("Свяще́нник кади́т ….", "Der Priester schwenkt das Weihrauchfass.", "кади́лом", "Ohne Präposition: womit? – Instrumental.", ("кади́ло", "das Weihrauchfass", "Das ist die Grundform. Gefragt ist „womit?“."), ("кади́ла", "des Weihrauchfasses", "Das ist Genitiv. Gefragt ist „womit?“."), blick="kadilo"),
        _l("Же́нщина покрыва́ет го́лову ….", "Die Frau bedeckt den Kopf mit einem Tuch.", "платко́м", "Womit? – Instrumental ohne Präposition. плато́к → платко́м.", ("плато́к", "das Kopftuch", "Das ist die Grundform. Womit bedeckt sie den Kopf?"), ("платка́", "des Kopftuchs", "Das ist Genitiv. Womit? braucht den Instrumental."), blick="platok"),
        _l("Ико́ну называ́ют ….", "Die Ikone nennt man ein Fenster.", "окно́м", "называ́ть + Instrumental: man nennt etwas „wie“? окно́ → окно́м.", ("окно́", "Fenster", "Nach называ́ть steht der Name im Instrumental."), ("окна́", "des Fensters", "Das ist Genitiv. Nach называ́ть steht der Instrumental."), blick="okno"),
    ]),
    dict(id="mozhno", titel="Darf man? Muss man?", zeichen="🤫", art="bauen", runde=7,
         regel="<p><b>мо́жно</b> – man darf, man kann; <b>нельзя́</b> – man darf nicht; <b>ну́жно</b> – man muss. Danach steht der <b>Infinitiv</b> (-ть): <b>Здесь ну́жно говори́ть ти́хо.</b></p>"
               "<p>Mit <b>мне, тебе́, вам</b> (Dativ: wem?) sagt man, für wen es gilt: <b>Мне мо́жно?</b></p>", aufgaben=[
        dict(ru="В хра́ме ну́жно говори́ть ти́хо.", de="In der Kirche muss man leise sprechen.", dazu=["говоря́т"], auch=["Ти́хо говори́ть ну́жно в хра́ме.", "Ну́жно говори́ть ти́хо в хра́ме.", "Говори́ть в хра́ме ну́жно ти́хо."], erkl="ну́жно + Infinitiv говори́ть. в хра́ме – Präpositiv, denn wo?"),
        dict(ru="Здесь нельзя́ бе́гать.", de="Hier darf man nicht rennen.", dazu=["бе́гают"], auch=["Бе́гать здесь нельзя́.", "Нельзя́ здесь бе́гать."], erkl="нельзя́ + Infinitiv бе́гать."),
        dict(ru="Мо́жно мне поста́вить свечу́?", de="Darf ich eine Kerze aufstellen?", dazu=["поста́вил"], auch=["Мне мо́жно поста́вить свечу́?"], erkl="мне – Dativ, denn wem? свечу́ – Akkusativ, denn was?"),
        dict(ru="Мужчи́нам ну́жно снять ша́пку.", de="Männer müssen die Mütze abnehmen.", dazu=["мужчи́ны"], auch=["Ну́жно мужчи́нам снять ша́пку."], erkl="мужчи́нам – Dativ Mehrzahl, denn wem? (wer muss)."),
        dict(ru="Я всегда́ стою́ лицо́м к иконоста́су.", de="Ich stehe immer mit dem Gesicht zur Ikonenwand.", dazu=["лицо́"], auch=["Я всегда́ стою́ к иконоста́су лицо́м.", "К иконоста́су я всегда́ стою́ лицо́м."], erkl="лицо́м – Instrumental: womit ist man ihr zugewandt? к иконоста́су – Dativ, denn к."),
        dict(ru="Телефо́н ну́жно вы́ключить.", de="Das Telefon muss man ausschalten.", dazu=["вы́ключил"], auch=["Ну́жно вы́ключить телефо́н.", "Вы́ключить телефо́н ну́жно."], erkl="вы́ключить – vollendeter Infinitiv: einmal, fertig."),
        dict(ru="Мо́жно здесь фотографи́ровать?", de="Darf man hier fotografieren?", dazu=["фо́то"], auch=["Здесь мо́жно фотографи́ровать?", "Фотографи́ровать здесь мо́жно?"], erkl="мо́жно + Infinitiv фотографи́ровать – so fragt man um Erlaubnis."),
    ]),
    dict(id="slova", titel="Kirchenwörter", zeichen="🧩", art="paare", regel="<p>Ordne die russischen Wörter den deutschen zu. Die Wörter findest du auch in der Kirche.</p>", aufgaben=[
        dict(paare=[["ико́на", "die Ikone"], ["свеча́", "die Kerze"], ["ку́пол", "die Kuppel"], ["крест", "das Kreuz"], ["плато́к", "das Kopftuch"]]),
        dict(paare=[["лампа́да", "das Öllämpchen"], ["кади́ло", "das Weihrauchfass"], ["паникади́ло", "der Kronleuchter"], ["подсве́чник", "der Kerzenständer"], ["анало́й", "das Lesepult"]]),
        dict(paare=[["свяще́нник", "der Priester"], ["алта́рь", "der Altarraum"], ["иконоста́с", "die Ikonenwand"], ["моли́тва", "das Gebet"], ["слу́жба", "der Gottesdienst"]]),
    ]),
]
