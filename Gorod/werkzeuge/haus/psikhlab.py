"""Psychologisches Labor (лаборато́рия): Wörter, Drumherum, Raum, Aufträge; die Lektionen (A1–A6, B, D, G, H, S2, S8, S11) stehen in
haus/lektionen/psy_<nr>.py, die Mitmach-Versuche unten (VERSUCHE, gezeichnet von static/bausteine/versuch.js).
Raum: werkzeuge/haus_blender/psikhlab.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py psikhlab"""
import importlib.util
import os
from math import pi

ZIMMER = dict(titel=("Лаборато́рия", "Psychologisches Labor"), praep="в", hin=("Я иду́ в лаборато́рию.", "Ich gehe ins Labor."),
              laden="Das Metronom wird aufgezogen …", farbe="#4f8a78", nebenan=["psikhfak", "psikhkab"],
              hinweis="Du stehst im psychologischen Labor. Tippe alles an: Jedes Ding hat einen Namen. In den Übungen bist du selbst einmal Versuchsperson.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("metronom", "метроно́м", "das Metronom", "m", "Метроно́м стучи́т ро́вно.", "Das Metronom tickt gleichmäßig.", "метроно́м – Nominativ, denn wer tickt? ро́вно – Adverb: wie tickt es?"),
    ("lampochka", "ла́мпочка", "das Lämpchen", "f", "Ла́мпочка загора́ется.", "Das Lämpchen geht an.", "ла́мпочка – Nominativ, denn was geht an? Verkleinerung von ла́мпа."),
    ("sobaka", "соба́ка", "der Hund (hier: das Modell)", "f", "У Па́влова бы́ли соба́ки.", "Pawlow hatte Hunde.", "у Па́влова – Genitiv, denn bei wem? соба́ки – Mehrzahl von соба́ка."),
    ("probirka", "проби́рка", "das Reagenzglas, Messröhrchen", "f", "В проби́рке слюна́.", "Im Messröhrchen ist Speichel.", "в проби́рке – Präpositiv, denn wo? Endung -а → -е."),
    ("kartochki", "ка́рточки", "die Kärtchen", "pl", "На ка́рточках сло́ги.", "Auf den Kärtchen stehen Silben.", "на ка́рточках – Präpositiv Mehrzahl, denn wo? Endung -ах."),
    ("sekundomer", "секундоме́р", "die Stoppuhr", "m", "Я включа́ю секундоме́р.", "Ich schalte die Stoppuhr ein.", "секундоме́р – Akkusativ, denn was schalte ich ein? Männlich und unbelebt: wie im Nominativ."),
    ("golovolomka", "головоло́мка", "das Puzzle, Knobelspiel", "f", "Я не зако́нчил головоло́мку.", "Ich habe das Puzzle nicht fertig gemacht.", "головоло́мку – Akkusativ, denn was? Endung -а → -у."),
    ("kubik", "ку́бик", "der Würfel", "m", "Брось ку́бик ещё раз.", "Wirf den Würfel noch einmal.", "ку́бик – Akkusativ, denn was? Unbelebt: wie im Nominativ."),
    ("svecha", "свеча́", "die Kerze", "f", "Как укрепи́ть свечу́ на стене́?", "Wie befestigt man die Kerze an der Wand?", "свечу́ – Akkusativ, denn was befestigen? Endung -а́ → -у́. на стене́ – Präpositiv, denn wo?"),
    ("korobka", "коро́бка", "die Schachtel", "f", "Кно́пки лежа́т в коро́бке.", "Die Reißzwecken liegen in der Schachtel.", "в коро́бке – Präpositiv, denn wo? Endung -а → -е."),
    ("knopki", "кно́пки", "die Reißzwecken", "pl", "Приколи́ лист кно́пками.", "Befestige das Blatt mit Reißzwecken.", "кно́пками – Instrumental Mehrzahl, denn womit? Endung -ами."),
    ("linii", "ли́нии", "die Linien (Linienkarte)", "pl", "Одна́ из ли́ний длинне́е.", "Eine der Linien ist länger.", "из ли́ний – Genitiv Mehrzahl, denn из (von den) verlangt ihn."),
    ("mozg", "мозг", "das Gehirn", "m", "Э́то моде́ль мо́зга.", "Das ist ein Modell des Gehirns.", "мо́зга – Genitiv, denn wessen Modell? Endung -а, die Betonung wandert auf den Stamm."),
    ("vesy", "весы́", "die Waage", "pl", "Весы́ пока́зывают оди́н и тот же вес.", "Die Waage zeigt dasselbe Gewicht.", "весы́ gibt es nur in der Mehrzahl: весы́ пока́зывают."),
    ("takhistoskop", "тахистоско́п", "das Tachistoskop (zeigt Bilder ganz kurz)", "m", "Смотри́те в тахистоско́п.", "Schauen Sie ins Tachistoskop.", "в тахистоско́п – Akkusativ, denn wohin schaut man? Unbelebt: wie im Nominativ."),
    ("portret", "портре́т", "das Porträt", "m", "На портре́те учёный.", "Auf dem Porträt ist ein Wissenschaftler.", "на портре́те – Präpositiv, denn wo? Endung -е."),
    ("anketa", "анке́та", "der Fragebogen", "f", "Запо́лните, пожа́луйста, анке́ту.", "Füllen Sie bitte den Fragebogen aus.", "анке́ту – Akkusativ, denn was? Endung -а → -у."),
    ("zerkalo", "зе́ркало", "der Spiegel", "n", "Я смотрю́ в зе́ркало.", "Ich schaue in den Spiegel.", "в зе́ркало – Akkusativ, denn wohin? Sächlich: wie im Nominativ."),
]


def _u(i, ru, de, g, satz, sd, hinweis):
    return (i, ru, de, g, satz, sd, hinweis)


U = [
    _u("stol", "стол", "der Tisch", "m", "На столе́ лежи́т тетра́дь.", "Auf dem Tisch liegt ein Heft.", "на столе́ – Präpositiv, denn wo? Endung -е́ mit Betonung am Ende."),
    _u("stul", "стул", "der Stuhl", "m", "Сади́тесь на стул.", "Setzen Sie sich auf den Stuhl.", "на стул – Akkusativ, denn wohin? Männlich und unbelebt: wie im Nominativ."),
    _u("stanok", "стано́к", "das Versuchsgestell", "m", "Соба́ка стои́т в станке́.", "Der Hund steht im Gestell.", "в станке́ – Präpositiv, denn wo? Das о fällt aus: стано́к → в станке́."),
    _u("zvonok", "звоно́к", "die Klingel", "m", "Звоно́к гро́мко звени́т.", "Die Klingel läutet laut.", "звоно́к – Nominativ, denn was läutet?"),
    _u("spichki", "спи́чки", "die Streichhölzer", "pl", "Зажги́ свечу́ спи́чкой.", "Zünde die Kerze mit einem Streichholz an.", "спи́чкой – Instrumental, denn womit? Einzahl: спи́чка."),
    _u("tetrad", "тетра́дь", "das Heft", "f", "Я пишу́ в тетра́ди.", "Ich schreibe ins Heft.", "в тетра́ди – Präpositiv, denn wo schreibe ich? Weiblich auf -ь: Endung -и."),
    _u("ruchka", "ру́чка", "der Stift, Kuli", "f", "Возьми́ ру́чку.", "Nimm den Stift.", "ру́чку – Akkusativ, denn was? Endung -а → -у."),
    _u("pesochnye", "песо́чные часы́", "die Sanduhr", "pl", "Песо́чные часы́ пока́зывают одну́ мину́ту.", "Die Sanduhr misst eine Minute.", "часы́ (Uhr) gibt es nur in der Mehrzahl: песо́чные часы́."),
    _u("telefon", "телефо́н", "das Telefon", "m", "Не смотри́ в телефо́н.", "Schau nicht aufs Telefon.", "в телефо́н – Akkusativ, denn wohin schaut man?"),
    _u("plakat", "плака́т", "das Plakat", "m", "На плака́те нарисо́ван мозг.", "Auf dem Plakat ist ein Gehirn gezeichnet.", "на плака́те – Präpositiv, denn wo? Endung -е."),
    _u("karniz", "карни́з", "die Gardinenstange", "m", "Што́ры вися́т на карни́зе.", "Die Vorhänge hängen an der Stange.", "на карни́зе – Präpositiv, denn wo? Endung -е."),
    _u("shtory", "што́ры", "die Vorhänge", "pl", "Закро́йте што́ры.", "Ziehen Sie die Vorhänge zu.", "што́ры – Akkusativ Mehrzahl, denn was? Unbelebt: wie im Nominativ."),
    _u("doska", "доска́", "die Tafel", "f", "На доске́ крива́я забыва́ния.", "An der Tafel ist die Vergessenskurve.", "на доске́ – Präpositiv, denn wo? Endung -а́ → -е́."),
    _u("mel", "мел", "die Kreide", "m", "Профе́ссор пи́шет ме́лом.", "Die Professorin schreibt mit Kreide.", "ме́лом – Instrumental, denn womit? Endung -ом."),
    _u("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают де́сять.", "Die Uhr zeigt zehn.", "часы́ gibt es nur in der Mehrzahl."),
    _u("diagramma", "диагра́мма", "das Diagramm", "f", "Посмотри́те на диагра́мму.", "Sehen Sie sich das Diagramm an.", "на диагра́мму – Akkusativ, denn wohin blickt man? Endung -а → -у."),
    _u("shkaf", "шкаф", "der Schrank", "m", "Прибо́ры стоя́т в шкафу́.", "Die Geräte stehen im Schrank.", "в шкафу́ – Präpositiv mit der besonderen Endung -у́, denn wo?"),
    _u("polka", "по́лка", "das Regalbrett", "f", "Кни́ги на по́лке.", "Die Bücher sind auf dem Regal.", "на по́лке – Präpositiv, denn wo? Endung -а → -е."),
    _u("knigi", "кни́ги", "die Bücher", "pl", "Э́то кни́ги о па́мяти.", "Das sind Bücher über das Gedächtnis.", "о па́мяти – Präpositiv, denn о (über) verlangt ihn. Weiblich auf -ь: -и."),
    _u("papka", "па́пка", "der Ordner", "f", "Протоко́лы лежа́т в па́пке.", "Die Protokolle liegen im Ordner.", "в па́пке – Präpositiv, denn wo? Endung -а → -е."),
    _u("lampa", "ла́мпа", "die Lampe", "f", "Включи́те ла́мпу.", "Schalten Sie die Lampe ein.", "ла́мпу – Akkusativ, denn was? Endung -а → -у."),
    _u("tsvetok", "цвето́к", "die Zimmerpflanze", "m", "Полива́йте цвето́к.", "Gießen Sie die Pflanze.", "цвето́к – Akkusativ, denn was? Unbelebt: wie im Nominativ."),
    _u("korzina", "корзи́на", "der Papierkorb", "f", "Бро́сьте бума́гу в корзи́ну.", "Werfen Sie das Papier in den Korb.", "в корзи́ну – Akkusativ, denn wohin? Endung -а → -у."),
    _u("khalat", "хала́т", "der Laborkittel", "m", "Лабора́нт надева́ет хала́т.", "Der Laborassistent zieht den Kittel an.", "хала́т – Akkusativ, denn was zieht er an?"),
    _u("vitrina", "витри́на", "die Vitrine", "f", "Меда́ль лежи́т в витри́не.", "Die Medaille liegt in der Vitrine.", "в витри́не – Präpositiv, denn wo? Endung -а → -е."),
    _u("medal", "меда́ль", "die Medaille", "f", "Э́то ко́пия меда́ли.", "Das ist eine Kopie der Medaille.", "меда́ли – Genitiv, denn wessen Kopie? Weiblich auf -ь: -и."),
    _u("pismo", "письмо́", "der Brief", "n", "Я чита́ю письмо́.", "Ich lese den Brief.", "письмо́ – Akkusativ, denn was? Sächlich: wie im Nominativ."),
    _u("kartina", "карти́на", "das Bild", "f", "На карти́не го́род на Неве́.", "Auf dem Bild ist die Stadt an der Newa.", "на карти́не – Präpositiv, denn wo? на Неве́ – Präpositiv: an der Newa."),
    _u("tarelka", "таре́лка", "der Teller", "f", "На таре́лке сла́дость.", "Auf dem Teller liegt eine Süßigkeit.", "на таре́лке – Präpositiv, denn wo? Endung -а → -е."),
    _u("zefir", "зефи́р", "der Sefir (russischer Schaumzucker)", "m", "Ребёнок ждёт и не ест зефи́р.", "Das Kind wartet und isst den Sefir nicht.", "зефи́р – Akkusativ, denn was isst es nicht? Unbelebt: wie im Nominativ."),
    _u("chashka", "ча́шка", "die Tasse", "f", "Официа́нт принёс ча́шку ко́фе.", "Der Kellner brachte eine Tasse Kaffee.", "ча́шку – Akkusativ, denn was brachte er? ко́фе – Genitiv der Menge, unveränderlich."),
    _u("schet", "счёт", "die Rechnung", "m", "Принеси́те, пожа́луйста, счёт.", "Bringen Sie bitte die Rechnung.", "счёт – Akkusativ, denn was? Unbelebt: wie im Nominativ."),
    _u("gorilla", "гори́лла", "der Gorilla", "f", "Вы заме́тили гори́ллу?", "Haben Sie den Gorilla bemerkt?", "гори́ллу – Akkusativ, denn wen? Weiblich: -а → -у, auch bei Tieren."),
    _u("glaz", "глаз", "das Auge", "m", "Глаз ви́дит, а внима́ние за́нято.", "Das Auge sieht, aber die Aufmerksamkeit ist beschäftigt.", "глаз – Nominativ, denn wer sieht? Mehrzahl: глаза́."),
    _u("litsa", "ли́ца", "die Gesichter", "pl", "Посмотри́те на ли́ца.", "Schauen Sie die Gesichter an.", "на ли́ца – Akkusativ Mehrzahl, denn wohin? Einzahl: лицо́."),
    _u("mishen", "мише́нь", "die Zielscheibe", "f", "У него́ есть цель, как мише́нь.", "Er hat ein Ziel, wie eine Zielscheibe.", "как мише́нь – Nominativ im Vergleich. мише́нь ist weiblich."),
    _u("myach", "мяч", "der Ball", "m", "Они́ броса́ют мяч.", "Sie werfen den Ball.", "мяч – Akkusativ, denn was werfen sie? Unbelebt: wie im Nominativ."),
    _u("podarok", "пода́рок", "das Geschenk", "m", "Я рад пода́рку.", "Ich freue mich über das Geschenk.", "пода́рку – Dativ, denn рад (froh über) verlangt ihn. Das о fällt aus."),
    _u("podushka", "поду́шка", "das Kissen", "f", "На сту́ле поду́шка.", "Auf dem Stuhl ist ein Kissen.", "на сту́ле – Präpositiv, denn wo?"),
    _u("tumba", "ту́мба", "das Schränkchen", "f", "Че́реп стои́т на ту́мбе.", "Der Schädel steht auf dem Schränkchen.", "на ту́мбе – Präpositiv, denn wo? Endung -а → -е."),
    _u("cherep", "че́реп", "der Schädel (Modell)", "m", "Э́то моде́ль че́репа.", "Das ist ein Modell des Schädels.", "че́репа – Genitiv, denn wessen Modell? Endung -а."),
    _u("prut", "прут", "die Eisenstange", "m", "Желе́зный прут лежи́т на подста́вке.", "Die Eisenstange liegt auf der Halterung.", "на подста́вке – Präpositiv, denn wo?"),
    _u("molotok", "молото́к", "der Hammer", "m", "Рабо́чий бьёт молотко́м.", "Der Arbeiter schlägt mit dem Hammer.", "молотко́м – Instrumental, denn womit? Das о fällt aus: молото́к → молотко́м."),
    _u("kamera", "ка́мера", "die Kamera", "f", "Ка́мера снима́ет движе́ние.", "Die Kamera filmt die Bewegung.", "движе́ние – Akkusativ, denn was filmt sie? Sächlich: wie im Nominativ."),
    _u("professor", "профе́ссор", "die Professorin", "m", "Профе́ссор объясня́ет о́пыт.", "Die Professorin erklärt den Versuch.", "профе́ссор bleibt männlich, auch für eine Frau; das Verb in der Vergangenheit richtet sich nach der Person."),
    _u("laborant", "лабора́нт", "der Laborassistent", "m", "Спроси́те лабора́нта.", "Fragen Sie den Assistenten.", "лабора́нта – Akkusativ, denn wen? Belebt: wie im Genitiv."),
    _u("studentka", "студе́нтка", "die Studentin", "f", "Студе́нтка пи́шет протоко́л.", "Die Studentin schreibt das Protokoll.", "протоко́л – Akkusativ, denn was schreibt sie?"),
    _u("stena", "стена́", "die Wand", "f", "На стене́ виси́т плака́т.", "An der Wand hängt ein Plakat.", "на стене́ – Präpositiv, denn wo? Endung -а́ → -е́."),
    _u("pol", "пол", "der Fußboden", "m", "Мяч лежи́т на полу́.", "Der Ball liegt auf dem Boden.", "на полу́ – Präpositiv mit der besonderen Endung -у́, denn wo?"),
    _u("potolok", "потоло́к", "die Decke", "m", "Ла́мпа виси́т на потолке́.", "Die Lampe hängt an der Decke.", "на потолке́ – Präpositiv, denn wo? Das о fällt aus."),
    _u("plintus", "пли́нтус", "die Fußleiste", "m", "Пли́нтус бе́лый.", "Die Fußleiste ist weiß.", "пли́нтус – Nominativ; бе́лый richtet sich danach."),
    _u("okno", "окно́", "das Fenster", "n", "Откро́йте окно́.", "Öffnen Sie das Fenster.", "окно́ – Akkusativ, denn was? Sächlich: wie im Nominativ."),
    _u("podokonnik", "подоко́нник", "die Fensterbank", "m", "На подоко́ннике пу́сто.", "Auf der Fensterbank ist nichts.", "на подоко́ннике – Präpositiv, denn wo?"),
    _u("dver", "дверь", "die Tür", "f", "Закро́йте дверь, идёт о́пыт.", "Schließen Sie die Tür, ein Versuch läuft.", "дверь – Akkusativ, denn was? Weiblich auf -ь: unverändert."),
    _u("batareya", "батаре́я", "der Heizkörper", "f", "Под окно́м батаре́я.", "Unter dem Fenster ist ein Heizkörper.", "под окно́м – Instrumental, denn под bei „wo?“."),
    _u("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Где выключа́тель?", "Wo ist der Lichtschalter?", "выключа́тель – Nominativ; männlich, obwohl auf -ь."),
    _u("rozetka", "розе́тка", "die Steckdose", "f", "Прибо́р включён в розе́тку.", "Das Gerät ist eingesteckt.", "в розе́тку – Akkusativ, denn wohin? Endung -а → -у."),
    _u("lyustra", "лю́стра", "die Deckenlampe", "f", "Лю́стра све́тит я́рко.", "Die Deckenlampe leuchtet hell.", "лю́стра – Nominativ, denn was leuchtet?"),
]

RAUM = dict(
    helligkeit=1.2, start=dict(x=1.1, z=-0.7, dreh=-0.62, neig=-0.24),
    orte=[dict(ru="Вся лаборато́рия", de="ganzes Labor"),
          dict(ru="Стенд Па́влова", de="Pawlows Stand", x=2.3, z=-2.2, dreh=0.8, neig=-0.28),
          dict(ru="Стол для о́пытов", de="Versuchstisch", x=3.1, z=-0.6, dreh=0, neig=-0.55),
          dict(ru="Доска́ и свеча́", de="Tafel und Kerze", x=3.6, z=-2.6, dreh=-pi / 2, neig=-0.12),
          dict(ru="Портре́ты", de="Porträts und Linien", x=4.2, z=-2.4, dreh=-0.1, neig=0.0),
          dict(ru="Витри́на", de="Vitrine und Cafétisch", x=3.9, z=-2.0, dreh=pi, neig=-0.25),
          dict(ru="Шкаф с мо́згом", de="Schrank mit Gehirn", x=1.7, z=-1.5, dreh=pi / 2, neig=-0.28)],
    spiegel=[3.0, 1.4, -2.0],
    figuren=dict(
        professor=dict(name="Ири́на Серге́евна", stimme="weiblich", frau=True, haar="#8d8780", oben="#5b4a6e", hose="#3a3a46", x=4.55, z=-3.35, ry=-0.55),
        laborant=dict(name="Анто́н", stimme="maennlich", haar="#2b211a", oben="#e8e6de", hose="#3f5068", x=1.25, z=-2.15, ry=0.9),
        studentka=dict(name="Да́ша", stimme="weiblich", frau=True, haar="#8a5230", oben="#c4694f", hose="#4a5a7a", x=2.75, z=-1.35, ry=pi, sitzt=True, beine=True, podest=0.0)),
)


def _lektion(nr):
    p = os.path.join(os.path.dirname(__file__), "lektionen", f"psy_{nr}.py")
    if not os.path.exists(p):
        return None
    s = importlib.util.spec_from_file_location("psy_" + nr, p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def _mit(gruppe, liste):
    return [dict(x, gruppe=gruppe) for x in liste]


KURSE = ["a1", "a2", "a3", "a4", "a5", "a6", "b", "d", "g", "h", "s2", "s8", "s11"]
_M = [m for m in map(_lektion, KURSE) if m]
_RU = [m for m in _M if m.__name__.startswith("psy_s")]     # Spezialkurse: russische Beiträge
_EIN = [m for m in _M if m not in _RU]
GESCHICHTEN = _mit("Einführung", [g for m in _EIN for g in m.LEKTIONEN]) + _mit("Russische Beiträge", [g for m in _RU for g in m.LEKTIONEN])


def _a(ru, de, ziel, hinweis, danach, **falsch):
    return dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach, falsch=falsch)


AUFTRAG = dict(stufe="Im Labor helfen", titel="Помоги́ в лаборато́рии", text="Die Professorin, Anton und Dascha bereiten Versuche vor. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    _a("Включи́ метроно́м.", "Schalte das Metronom ein.", "metronom", "Es steht auf dem kleinen Tisch beim Hund.", ("Тик-так. Отли́чно!", "Tick-tack. Ausgezeichnet!"), sekundomer="Das ist die Stoppuhr. Gesucht ist das Gerät, das den Takt schlägt."),
    _a("Дай мне секундоме́р, пожа́луйста.", "Gib mir bitte die Stoppuhr.", "sekundomer", "Er liegt auf dem Versuchstisch.", ("Спаси́бо! Начина́ем.", "Danke! Wir fangen an."), chasy="часы́ hängen an der Wand. Gesucht ist die Stoppuhr auf dem Tisch.", pesochnye="Das ist die Sanduhr."),
    _a("Зажги́ ла́мпочку пе́ред соба́кой.", "Mach das Lämpchen vor dem Hund an.", "lampochka", "Es steht auf einer Stange.", ("Гори́т. Смотри́ на слюну́!", "Es leuchtet. Achte auf den Speichel!"), lampa="Das ist die Tischlampe am Schrank. Gesucht ist das kleine Signallämpchen.", lyustra="лю́стра ist die Deckenlampe."),
    _a("Посмотри́, ско́лько в проби́рке.", "Schau, wie viel im Messröhrchen ist.", "probirka", "Das Glasröhrchen unter dem Hundemaul.", ("Четы́ре деле́ния. Запиши́!", "Vier Teilstriche. Schreib es auf!"), chashka="Das ist die Kaffeetasse."),
    _a("Покажи́ ка́рточки со сло́гами.", "Zeig die Kärtchen mit den Silben.", "kartochki", "ДЭК, ЗУФ, МИВ liegen auf dem Versuchstisch.", ("Дэк, зуф, мив. Запо́мнил?", "Dek, suf, miw. Gemerkt?"), litsa="ли́ца sind die Gesichter an der Wand."),
    _a("Принеси́ свечу́.", "Bring die Kerze.", "svecha", "Sie steht auf dem weißen Tisch.", ("Хорошо́. Тепе́рь коро́бку!", "Gut. Jetzt die Schachtel!"), spichki="Das sind die Streichhölzer."),
    _a("Где коро́бка?", "Wo ist die Schachtel?", "korobka", "Neben der Kerze.", ("Вот она́. Э́то и есть реше́ние!", "Da ist sie. Das ist schon die Lösung!"), spichki="Die kleine blaue Schachtel sind die Streichhölzer, спи́чки."),
    _a("Покажи́, где мозг.", "Zeig, wo das Gehirn ist.", "mozg", "Ein rosa Modell auf dem Schrank.", ("Вот ло́бные до́ли.", "Hier sind die Stirnlappen."), cherep="Das ist der Schädel, че́реп.", plakat="Das ist das Plakat mit der Zeichnung. Gesucht ist das Modell."),
    _a("Прове́рь весы́.", "Prüf die Waage.", "vesy", "Sie steht auf dem Schrank, mit zwei Schalen.", ("Опя́ть сто грамм. Надёжные!", "Wieder hundert Gramm. Zuverlässig!"), lampa="Das ist die Lampe."),
    _a("Брось ку́бик!", "Würfle!", "kubik", "Die Würfel liegen auf dem Versuchstisch.", ("Шесть! Э́то слу́чай.", "Eine Sechs! Das ist Zufall."), korobka="Das ist die Schachtel."),
    _a("Запо́лни анке́ту.", "Füll den Fragebogen aus.", "anketa", "Er liegt beim schwarzen Kasten.", ("Гото́во. Оди́н тест – не всё.", "Fertig. Ein Test ist nicht alles."), tetrad="Das ist das Protokollheft.", pismo="Das ist der alte Brief in der Vitrine."),
    _a("Посмотри́ в тахистоско́п.", "Schau ins Tachistoskop.", "takhistoskop", "Der schwarze Kasten mit dem Guckloch.", ("Что вы ви́дели? Крест!", "Was haben Sie gesehen? Ein Kreuz!"), kamera="Das ist die Filmkamera auf dem Stativ."),
    _a("Собери́ головоло́мку.", "Setz das Puzzle zusammen.", "golovolomka", "Ein Bild in Teilen auf dem Versuchstisch.", ("Стоп! Да́льше друго́е зада́ние.", "Stopp! Weiter mit der nächsten Aufgabe."), kubik="Das sind die Würfel."),
    _a("Где портре́т Па́влова?", "Wo ist das Porträt Pawlows?", "portret", "An der Wand neben dem Fenster.", ("Вот он, с бе́лой бородо́й.", "Da ist er, mit dem weißen Bart."), kartina="Das Bild zeigt die Stadt Leningrad.", gorilla="Das ist der Gorilla!"),
])


def _v(versuch, **mehr):
    return dict(versuch=versuch, **mehr)


VERSUCHE = [
    dict(id="v_wuerfe", titel="Selbstversuch: Würfe zählen", zeichen="🏐", art="versuch", runde=1,
         regel="<p>Du siehst eine kurze Szene mit Ballspielern. Zähle, wie oft der Ball geworfen wird. Es gibt keine Note, und nichts wird gespeichert.</p>", aufgaben=[_v("wuerfe")]),
    dict(id="v_silben", titel="Selbstversuch: Silben merken", zeichen="🔤", art="versuch", runde=1,
         regel="<p>Sechs sinnlose Silben, wie bei Ebbinghaus. Merke sie dir, dann kommt eine kleine Ablenkung. Kein Test deiner Person, nichts wird gespeichert.</p>", aufgaben=[_v("silben")]),
    dict(id="v_signal", titel="Selbstversuch: Metronom und Futter", zeichen="🐕", art="versuch", runde=1,
         regel="<p>Du leitest Pawlows Versuch am Modell: erst Metronom, dann Futter – und später nur das Metronom. Was passiert im Messröhrchen?</p>", aufgaben=[_v("signal")]),
    dict(id="v_linie", titel="Selbstversuch: Die Länge der Linie", zeichen="📏", art="versuch", runde=1,
         regel="<p>Wie bei Asch: Drei andere antworten vor dir. Du sagst, was du siehst. Es geht um keine Bewertung deiner Person.</p>", aufgaben=[_v("linie")]),
    dict(id="v_puzzle", titel="Selbstversuch: Unterbrochen", zeichen="🧩", art="versuch", runde=1,
         regel="<p>Vier kleine Aufgaben, wie bei Zeigarnik: Manche darfst du beenden, manche nicht. Danach fragen wir, woran du dich erinnerst.</p>", aufgaben=[_v("puzzle")]),
]

UEBUNGEN = _mit("Einführung", [u for m in _EIN for u in getattr(m, "UEBUNGEN", [])]) + _mit("Russische Beiträge", [u for m in _RU for u in getattr(m, "UEBUNGEN", [])])
# haus_inhalt.py prüft UEBUNGEN (luecke, bauen, paare); die Versuche kommen ungeprüft dazu
DAZU = dict(uebungen=_mit("Selbstversuche", VERSUCHE) + UEBUNGEN)
