"""Garage mit Hof (гара́ж): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen.
Grammatik: das Werkzeug im Instrumental (забива́ть молотко́м) und die Aspektpaare unvollendet/vollendet (чини́л – почини́л, мыл – помы́л).
Raum: werkzeuge/haus_blender/garazh.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py garazh"""
import os
import sys
from math import pi

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "gorod_alltag"))
from avto import AVTO_HIN

ZIMMER = dict(titel=("Гара́ж", "Garage und Hof"), praep="в", hin=("Я иду́ в гара́ж.", "Ich gehe in die Garage."),
              laden="Das Garagentor rollt hoch …", farbe="#3f93b8", nebenan=["sad", "prikhozhaya", "podval"], stufen_dazu=["avto"],
              hinweis="Schau dich in der Garage und im Hof um. Tippe alles an: Jedes Ding hat einen Namen.")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("mashina", "маши́на", "das Auto", "f", "Па́па мо́ет маши́ну.", "Papa wäscht das Auto.", "маши́ну – Akkusativ, denn was wäscht er? Endung -а → -у."),
    ("koleso", "колесо́", "das Rad", "n", "У маши́ны четы́ре колеса́.", "Das Auto hat vier Räder.", "четы́ре колеса́ – nach 2, 3, 4 steht der Genitiv Einzahl: колесо́ → колеса́."),
    ("fara", "фа́ра", "der Scheinwerfer", "f", "Ле́вая фа́ра не гори́т.", "Der linke Scheinwerfer brennt nicht.", "ле́вая – weibliches Adjektiv auf -ая, denn фа́ра ist weiblich."),
    ("kapot", "капо́т", "die Motorhaube", "m", "Па́па открыва́ет капо́т.", "Papa öffnet die Motorhaube.", "капо́т – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("dver_mashiny", "дверь маши́ны", "die Autotür", "f", "Закро́й дверь маши́ны.", "Mach die Autotür zu.", "маши́ны – Genitiv, denn wessen Tür? Endung -а → -ы."),
    ("bagazhnik", "бага́жник", "der Kofferraum", "m", "Чемода́н лежи́т в бага́жнике.", "Der Koffer liegt im Kofferraum.", "в бага́жнике – Präpositiv, denn wo? Endung -е."),
    ("rul", "руль", "das Lenkrad", "m", "Ко́ля кру́тит руль.", "Kolja dreht am Lenkrad.", "руль – Akkusativ, denn was dreht er? Männlich (auf -ь!): мой руль. Genitiv: руля́."),
    ("velosiped", "велосипе́д", "das Fahrrad", "m", "Ко́ля е́дет на велосипе́де.", "Kolja fährt Fahrrad.", "на велосипе́де – Präpositiv nach на: womit (mit welchem Fahrzeug) fährt man? Endung -е."),
    ("instrumenty", "инструме́нты", "das Werkzeug", "pl", "Инструме́нты вися́т на стене́.", "Das Werkzeug hängt an der Wand.", "инструме́нты – Mehrzahl von инструме́нт. на стене́ – Präpositiv, denn wo?"),
    ("verstak", "верста́к", "die Werkbank", "m", "Тиски́ стоя́т на верстаке́.", "Der Schraubstock steht auf der Werkbank.", "на верстаке́ – Präpositiv, denn wo? Die Betonung wandert auf die Endung: верста́к → верстаке́."),
    ("molotok", "молото́к", "der Hammer", "m", "Па́па забива́ет гвоздь молотко́м.", "Papa schlägt den Nagel mit dem Hammer ein.", "молотко́м – Instrumental, denn womit? Ohne Präposition. Das о fällt aus: молото́к → молотко́м."),
    ("klyuch", "га́ечный ключ", "der Schraubenschlüssel", "m", "Он кру́тит га́йку ключо́м.", "Er dreht die Mutter mit dem Schraubenschlüssel.", "ключо́м – Instrumental, denn womit? Endung -о́м (betont)."),
    ("nasos", "насо́с", "die Luftpumpe", "m", "Ко́ля нака́чивает колесо́ насо́сом.", "Kolja pumpt das Rad mit der Pumpe auf.", "насо́сом – Instrumental, denn womit? Endung -ом."),
    ("domkrat", "домкра́т", "der Wagenheber", "m", "Па́па поднима́ет маши́ну домкра́том.", "Papa hebt das Auto mit dem Wagenheber an.", "домкра́том – Instrumental, denn womit? Endung -ом."),
    ("vedro", "ведро́", "der Eimer", "n", "В ведре́ тёплая вода́.", "Im Eimer ist warmes Wasser.", "в ведре́ – Präpositiv, denn wo? Endung -о → -е́."),
    ("gubka", "гу́бка", "der Schwamm", "f", "Ма́ша мо́ет фа́ры гу́бкой.", "Mascha wäscht die Scheinwerfer mit dem Schwamm.", "гу́бкой – Instrumental, denn womit? Endung -а → -ой."),
    ("lestnitsa", "ле́стница", "die Leiter", "f", "Ле́стница стои́т у стены́.", "Die Leiter steht an der Wand.", "у стены́ – Genitiv, denn у (bei, an) verlangt ihn: стена́ → стены́."),
    ("kanistra", "кани́стра", "der Benzinkanister", "f", "В кани́стре бензи́н.", "Im Kanister ist Benzin.", "в кани́стре – Präpositiv, denn wo? Endung -а → -е."),
]

U = [
    ("vorota", "воро́та", "das Garagentor", "pl", "Воро́та гаража́ откры́ты.", "Das Garagentor ist offen.", "воро́та gibt es nur in der Mehrzahl, darum откры́ты. гаража́ – Genitiv, denn wessen Tor?"),
    ("vyveska", "вы́веска", "das Schild", "f", "На вы́веске напи́сано «Гара́ж».", "Auf dem Schild steht „Garage“.", "на вы́веске – Präpositiv, denn wo? Endung -а → -е."),
    ("krysha", "кры́ша", "das Dach", "f", "На кры́ше сиди́т пти́ца.", "Auf dem Dach sitzt ein Vogel.", "на кры́ше – Präpositiv, denn wo? Endung -а → -е."),
    ("zabor", "забо́р", "die Mauer, der Zaun", "m", "За забо́ром сосе́дский сад.", "Hinter der Mauer ist der Garten der Nachbarn.", "за забо́ром – Instrumental, denn за (hinter) bei „wo?“ verlangt ihn."),
    ("kalitka", "кали́тка", "die Gartenpforte", "f", "Закро́й кали́тку.", "Mach die Pforte zu.", "кали́тку – Akkusativ, denn was? Endung -а → -у."),
    ("tablichka", "табли́чка", "das Warnschild", "f", "На табли́чке нарисо́вана ко́шка.", "Auf dem Schild ist eine Katze gezeichnet.", "на табли́чке – Präpositiv, denn wo? Endung -а → -е."),
    ("derevo", "де́рево", "der Baum", "n", "За забо́ром растёт де́рево.", "Hinter der Mauer wächst ein Baum.", "за забо́ром – Instrumental, denn за bei „wo?“."),
    ("kust", "куст", "der Busch", "m", "Под кусто́м спит кот.", "Unter dem Busch schläft der Kater.", "под кусто́м – Instrumental, denn под bei „wo?“: куст → кусто́м."),
    ("klumba", "клу́мба", "das Blumenbeet", "f", "Ба́бушка сде́лала клу́мбу из ши́ны.", "Oma hat aus einem Reifen ein Blumenbeet gemacht.", "клу́мбу – Akkusativ, denn was? из ши́ны – Genitiv, denn из (aus) verlangt ihn."),
    ("trava", "трава́", "das Gras", "f", "Трава́ зелёная.", "Das Gras ist grün.", "зелёная – weibliches Adjektiv auf -ая, denn трава́ ist weiblich."),
    ("dvor", "двор", "der Hof", "m", "Де́ти игра́ют во дворе́.", "Die Kinder spielen im Hof.", "во дворе́ – Präpositiv, denn wo? во statt в, weil zwei Konsonanten folgen: во дворе́."),
    ("pol", "пол", "der Betonboden", "m", "На полу́ пятно́ ма́сла.", "Auf dem Boden ist ein Ölfleck.", "на полу́ – Präpositiv, denn wo? Sonderendung -у́. пятно́ ма́сла – Genitiv: wovon?"),
    ("stena", "стена́", "die Wand", "f", "На стене́ вися́т са́нки.", "An der Wand hängt ein Schlitten.", "на стене́ – Präpositiv, denn wo? Endung -а → -е́."),
    ("potolok", "потоло́к", "die Decke (oben)", "m", "Ла́мпы вися́т под потолко́м.", "Die Lampen hängen unter der Decke.", "под потолко́м – Instrumental, denn под bei „wo?“: потоло́к → потолко́м."),
    ("lyuzha", "лу́жа", "die Pfütze, der Fleck", "f", "Ко́ля пры́гает по лу́жам.", "Kolja hüpft durch die Pfützen.", "по лу́жам – Dativ Mehrzahl nach по: durch, über (etwas hin)."),
    ("motor", "мото́р", "der Motor", "m", "Мото́р молчи́т.", "Der Motor ist stumm.", "мото́р ist männlich. молча́ть – schweigen: мото́р молчи́т."),
    ("akkumulyator", "аккумуля́тор", "die Batterie", "m", "Па́па проверя́ет аккумуля́тор.", "Papa prüft die Batterie.", "аккумуля́тор – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("bamper", "ба́мпер", "die Stoßstange", "m", "Ба́мпер блести́т.", "Die Stoßstange glänzt.", "ба́мпер ist männlich: блестя́щий ба́мпер."),
    ("nomer", "но́мер", "das Nummernschild", "m", "На но́мере три ци́фры.", "Auf dem Nummernschild stehen drei Ziffern.", "на но́мере – Präpositiv, denn wo? Endung -е."),
    ("sidenye", "сиде́нье", "der Sitz", "n", "На сиде́нье лежи́т ка́рта.", "Auf dem Sitz liegt eine Karte.", "на сиде́нье – Präpositiv. Wörter auf -ье behalten oft -ье: на сиде́нье."),
    ("zerkalo", "зе́ркало", "der Seitenspiegel", "n", "Па́па смо́трит в зе́ркало.", "Papa schaut in den Spiegel.", "в зе́ркало – Akkusativ, denn wohin schaut er?"),
    ("chemodan", "чемода́н", "der Koffer", "m", "Чемода́н о́чень тяжёлый.", "Der Koffer ist sehr schwer.", "тяжёлый – männliches Adjektiv auf -ый, denn чемода́н ist männlich."),
    ("arbuz", "арбу́з", "die Wassermelone", "m", "Мы везём арбу́з на да́чу.", "Wir bringen eine Wassermelone auf die Datsche.", "арбу́з – Akkusativ, denn was? на да́чу – Akkusativ, denn wohin?"),
    ("tiski", "тиски́", "der Schraubstock", "pl", "Дед зажима́ет до́ску в тиска́х.", "Opa spannt das Brett im Schraubstock ein.", "тиски́ gibt es nur in der Mehrzahl. в тиска́х – Präpositiv Mehrzahl."),
    ("gvozdi", "гво́зди", "die Nägel", "pl", "Гво́зди лежа́т в ба́нке.", "Die Nägel liegen im Glas.", "Einzahl: гвоздь (männlich). в ба́нке – Präpositiv, denn wo?"),
    ("yashchik_instr", "я́щик с инструме́нтами", "der Werkzeugkasten", "m", "Откро́й я́щик с инструме́нтами.", "Öffne den Werkzeugkasten.", "с инструме́нтами – Instrumental Mehrzahl nach с (mit): -ами."),
    ("maslyonka", "маслёнка", "die Ölkanne", "f", "В маслёнке ма́ло ма́сла.", "In der Ölkanne ist wenig Öl.", "ма́ло ма́сла – nach ма́ло (wenig) steht der Genitiv: ма́сло → ма́сла."),
    ("tryapka", "тря́пка", "der Lappen", "f", "Па́па вытира́ет ру́ки тря́пкой.", "Papa wischt sich die Hände mit dem Lappen ab.", "тря́пкой – Instrumental, denn womit? Endung -а → -ой."),
    ("pila", "пила́", "die Säge", "f", "Дед пи́лит до́ску пило́й.", "Opa sägt das Brett mit der Säge.", "пило́й – Instrumental, denn womit? Endung -а → -о́й."),
    ("otvertka", "отвёртка", "der Schraubendreher", "f", "Он кру́тит винт отвёрткой.", "Er dreht die Schraube mit dem Schraubendreher.", "отвёрткой – Instrumental, denn womit? Endung -а → -ой."),
    ("polka", "по́лка", "das Regal", "f", "Кра́ска стои́т на по́лке.", "Die Farbe steht auf dem Regal.", "на по́лке – Präpositiv, denn wo? Endung -а → -е."),
    ("kraska", "кра́ска", "die Farbe (zum Streichen)", "f", "Ба́нка с кра́ской закры́та.", "Die Farbdose ist zu.", "с кра́ской – Instrumental nach с (mit)."),
    ("kist", "кисть", "der Pinsel", "f", "Ки́сти лежа́т на по́лке.", "Die Pinsel liegen auf dem Regal.", "кисть ist weiblich (auf -ь): больша́я кисть. Mehrzahl: ки́сти."),
    ("korobka", "коро́бка", "die Schachtel", "f", "Что в коро́бке?", "Was ist in der Schachtel?", "в коро́бке – Präpositiv, denn wo? Endung -а → -е."),
    ("plakat", "плака́т", "das Plakat", "m", "Плака́т виси́т над верстако́м.", "Das Plakat hängt über der Werkbank.", "над верстако́м – Instrumental, denn над (über) verlangt ihn."),
    ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа гори́т я́рко.", "Die Lampe leuchtet hell.", "ла́мпа ist weiblich: я́ркая ла́мпа."),
    ("shiny", "ши́ны", "die Reifen", "pl", "Ши́ны лежа́т в углу́.", "Die Reifen liegen in der Ecke.", "Einzahl: ши́на. в углу́ – Präpositiv, Sonderendung -у́."),
    ("lopata", "лопа́та", "die Schneeschaufel", "f", "Зимо́й дед убира́ет снег лопа́той.", "Im Winter räumt Opa den Schnee mit der Schaufel weg.", "лопа́той – Instrumental, denn womit? Endung -а → -ой."),
    ("sanki", "са́нки", "der Schlitten", "pl", "Ле́том са́нки вися́т на стене́.", "Im Sommer hängt der Schlitten an der Wand.", "са́нки gibt es nur in der Mehrzahl. ле́том – im Sommer: Instrumental der Zeit."),
    ("ognetushitel", "огнетуши́тель", "der Feuerlöscher", "m", "Огнетуши́тель кра́сный.", "Der Feuerlöscher ist rot.", "огнетуши́тель ist männlich (auf -тель)."),
    ("shlang", "шланг", "der Gartenschlauch", "m", "Из шла́нга течёт вода́.", "Aus dem Schlauch fließt Wasser.", "из шла́нга – Genitiv, denn из (aus) verlangt ihn: шланг → шла́нга."),
    ("myach", "мяч", "der Ball", "m", "Ма́ша игра́ет с мячо́м.", "Mascha spielt mit dem Ball.", "с мячо́м – Instrumental nach с (mit): мяч → мячо́м."),
    ("kot", "кот", "der Kater", "m", "Ба́рсик спит на кры́ше маши́ны.", "Barsik schläft auf dem Autodach.", "на кры́ше маши́ны – wo? Präpositiv кры́ше, dazu Genitiv: wessen Dach?"),
    ("nebo", "не́бо", "der Himmel", "n", "Сего́дня не́бо голубо́е.", "Heute ist der Himmel blau.", "голубо́е – sächliches Adjektiv auf -ое, denn не́бо ist sächlich."),
    ("papa", "па́па", "der Papa", "m", "Па́па чи́нит маши́ну.", "Papa repariert das Auto.", "па́па endet auf -а, ist aber männlich. маши́ну – Akkusativ, denn was?"),
    ("kolya", "Ко́ля", "Kolja (der Junge)", "m", "Ко́ле пять лет.", "Kolja ist fünf Jahre alt.", "Ко́ле – Dativ, denn beim Alter steht die Person im Dativ. пять лет – nach 5 Genitiv Mehrzahl."),
]

RAUM = dict(helligkeit=1.3,
    start=dict(x=3.9, z=-0.6, dreh=0.12, neig=-0.16),
    orte=[dict(ru="Весь гара́ж", de="Garage und Hof"), dict(ru="Маши́на", de="Auto", x=3.3, z=-4.3, dreh=0.0, neig=-0.28),
          dict(ru="Мото́р", de="Motorraum", x=1.0, z=-4.4, dreh=-0.75, neig=-0.4), dict(ru="Верста́к", de="Werkbank", x=2.4, z=-7.9, dreh=0.0, neig=-0.2),
          dict(ru="Бага́жник", de="Kofferraum", x=5.7, z=-4.3, dreh=0.45, neig=-0.4), dict(ru="Велосипе́д", de="Fahrrad", x=2.0, z=-0.8, dreh=0.35, neig=-0.4),
          dict(ru="Ведро́", de="Eimer und Ball", x=4.2, z=-1.3, dreh=-0.4, neig=-0.55)],
    spiegel=[3.25, 1.5, -5.0],
    himmel=True,
    boeden=[["dvor", 0.0, -3.95, 6.5, 0.0]],
    figuren=dict(
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", x=6.15, z=-3.5, ry=-pi / 2),
        kolya=dict(name="Ко́ля", stimme="weiblich", haar="#a8743e", oben="#5f9a6a", hose="#4a6a94", gross=0.68, x=1.5, z=-1.65, ry=pi),
        masha=dict(name="Ма́ша", stimme="weiblich", frau=True, haar="#8a5a30", oben="#d8a23f", hose="#4f6f8f", gross=0.78, x=4.3, z=-4.5, ry=pi, weg=True),
        mama=dict(name="Ве́ра", stimme="weiblich", frau=True, haar="#6b4226", oben="#d9a7a0", hose="#4a4f66", x=3.2, z=-2.6, ry=pi, weg=True)),
)

DAZU = dict(avto=AVTO_HIN)     # Stufe „Losfahren“ (static/bausteine/avto.js)

GESCHICHTEN = [
    dict(id="motor", ru="Маши́на не заво́дится", de="Das Auto springt nicht an", zeichen="🚗", thema="Reparieren: womit? (Instrumental)",
         szenen=[
             dict(ru="Суббо́та. Андре́й хо́чет пое́хать на да́чу.", de="Samstag. Andrej will auf die Datsche fahren.", ort=dict(x=2.6, z=-1.2, auf=(1.7, 1.0, -5.0)), licht="morgen", figuren=dict(papa=dict(x=0.85, z=-4.75, ry=0.5), kolya=dict(x=1.5, z=-1.65, ry=pi))),
             dict(ru="Он сади́тся в маши́ну и пово́рачивает ключ.", de="Er setzt sich ins Auto und dreht den Schlüssel.", blick="rul", figuren=dict(papa=dict(x=3.35, z=-6.1, ry=-pi / 2, sitzt=True, beine=True))),
             dict(ru="Мото́р молчи́т.", de="Der Motor bleibt stumm.", blick="motor"),
             dict(ru="Что же тако́е?", de="Was ist denn das?", wer="papa"),
             dict(ru="Андре́й открыва́ет капо́т и смо́трит внутрь.", de="Andrej öffnet die Haube und schaut hinein.", ort=dict(x=2.3, z=-3.2, auf=(1.1, 1.1, -4.9)), figuren=dict(papa=dict(x=0.85, z=-4.75, ry=2.3, sitzt=False))),
             dict(ru="Он проверя́ет аккумуля́тор ключо́м.", de="Er prüft die Batterie mit dem Schraubenschlüssel.", blick="akkumulyator"),
             dict(ru="Прихо́дит Ко́ля с гу́бкой в руке́.", de="Kolja kommt mit einem Schwamm in der Hand.", blick="kolya", figuren=dict(kolya=dict(x=2.0, z=-3.7, ry=2.8))),
             dict(ru="Па́па, а бензи́н есть?", de="Papa, ist denn Benzin da?", wer="kolya"),
             dict(ru="Коне́чно есть! Я вчера́ запра́вил маши́ну.", de="Natürlich! Ich habe gestern getankt.", wer="papa"),
             dict(ru="Андре́й смо́трит на прибо́ры. Бензи́на нет!", de="Andrej schaut auf die Anzeigen. Kein Benzin!", blick="rul", figuren=dict(papa=dict(x=3.35, z=-6.1, ry=-pi / 2, sitzt=True, beine=True))),
             dict(ru="Он нали́л бензи́н из кани́стры.", de="Er hat Benzin aus dem Kanister eingefüllt.", blick="kanistra", figuren=dict(papa=dict(x=0.9, z=-6.35, ry=-pi / 2, sitzt=False))),
             dict(ru="Молоде́ц, Ко́ля! Тепе́рь ты гла́вный меха́ник.", de="Gut gemacht, Kolja! Jetzt bist du der Chefmechaniker.", wer="papa", blick="kolya", figuren=dict(papa=dict(x=2.9, z=-3.8, ry=-1.2))),
         ],
         fragen=[
             ("Почему́ маши́на не заво́дится?", "Warum springt das Auto nicht an?", ("В маши́не нет бензи́на.", "Im Auto ist kein Benzin."),
              [("Мото́р слома́лся.", "Der Motor ist kaputt.", "Andrej schaut nach dem Motor, aber der ist nicht das Problem. Denk an Koljas Frage."), ("Аккумуля́тор разряди́лся.", "Die Batterie ist leer.", "Die Batterie prüft Andrej zwar, aber die Lösung liegt woanders.")]),
             ("Чем Андре́й проверя́ет аккумуля́тор?", "Womit prüft Andrej die Batterie?", ("Он проверя́ет ключо́м.", "Er prüft sie mit dem Schraubenschlüssel."),
              [("Он проверя́ет молотко́м.", "Er prüft sie mit dem Hammer.", "Mit dem Hammer schlägt man Nägel ein. Lies den sechsten Satz."), ("Он проверя́ет гу́бкой.", "Er prüft sie mit dem Schwamm.", "Den Schwamm hat Kolja in der Hand, nicht Andrej.")]),
             ("Что у Ко́ли в руке́?", "Was hat Kolja in der Hand?", ("У него́ гу́бка.", "Er hat einen Schwamm."),
              [("У него́ кани́стра.", "Er hat einen Kanister.", "Den Kanister holt erst Andrej."), ("У него́ насо́с.", "Er hat eine Pumpe.", "Die Pumpe kommt in dieser Geschichte nicht vor.")]),
             ("Кто тепе́рь Ко́ля?", "Was ist Kolja jetzt?", ("Он гла́вный меха́ник.", "Er ist der Chefmechaniker."),
              [("Он гла́вный води́тель.", "Er ist der Cheffahrer.", "Fahren darf Kolja noch nicht. Andrej lobt ihn anders."), ("Он гла́вный по́вар.", "Er ist der Chefkoch.", "Ums Kochen geht es hier nicht. Es geht um das Auto.")]),
         ], ordnen=[1, 3, 5, 8, 11]),
    dict(id="shina", ru="Мы чи́ним велосипе́д", de="Wir reparieren das Fahrrad", zeichen="🚲", thema="чини́ть – почини́ть: gerade dabei oder fertig",
         szenen=[
             dict(ru="Ко́ля стои́т во дворе́ и пла́чет.", de="Kolja steht im Hof und weint.", blick="kolya", licht=None, figuren=dict(kolya=dict(x=1.5, z=-1.65, ry=0), papa=dict(x=0.85, z=-4.75, ry=2.3))),
             dict(ru="Па́па, колесо́ мя́гкое!", de="Papa, das Rad ist weich!", wer="kolya", blick="velosiped"),
             dict(ru="Не плачь! Сейча́с мы почи́ним его́.", de="Nicht weinen! Gleich reparieren wir es.", wer="papa", figuren=dict(papa=dict(x=2.6, z=-1.8, ry=-pi / 2 - 0.4))),
             dict(ru="Андре́й нака́чивает колесо́ насо́сом.", de="Andrej pumpt das Rad mit der Pumpe auf.", blick="nasos"),
             dict(ru="Но во́здух сно́ва выхо́дит.", de="Aber die Luft geht wieder heraus.", blick="velosiped"),
             dict(ru="Где же ды́рка?", de="Wo ist denn das Loch?", wer="papa"),
             dict(ru="Ко́ля мо́чит ши́ну в ведре́ с водо́й.", de="Kolja taucht den Reifen in den Eimer mit Wasser.", blick="vedro", figuren=dict(kolya=dict(x=4.3, z=-3.05, ry=pi / 2))),
             dict(ru="Па́па, смотри́: пузырьки́!", de="Papa, schau: Blasen!", wer="kolya"),
             dict(ru="В ши́не торчи́т ма́ленький гвоздь.", de="Im Reifen steckt ein kleiner Nagel.", blick="velosiped", figuren=dict(kolya=dict(x=1.5, z=-1.65, ry=pi))),
             dict(ru="Андре́й вы́тащил гвоздь и закле́ил ды́рку.", de="Andrej hat den Nagel gezogen und das Loch zugeklebt.", blick="velosiped"),
             dict(ru="Всё, мы почини́ли велосипе́д!", de="Fertig, wir haben das Fahrrad repariert!", wer="papa"),
             dict(ru="Э́то мой гвоздь! Я его́ вчера́ иска́л.", de="Das ist mein Nagel! Den habe ich gestern gesucht.", wer="papa", blick="papa"),
         ],
         fragen=[
             ("Почему́ Ко́ля пла́чет?", "Warum weint Kolja?", ("У него́ мя́гкое колесо́.", "Sein Rad ist weich."),
              [("Он потеря́л гвоздь.", "Er hat den Nagel verloren.", "Den Nagel hat jemand anderes gesucht. Lies den zweiten Satz."), ("Он упа́л в ведро́.", "Er ist in den Eimer gefallen.", "Das passiert nicht. Kolja taucht nur den Reifen ins Wasser.")]),
             ("Чем Андре́й нака́чивает колесо́?", "Womit pumpt Andrej das Rad auf?", ("Он нака́чивает насо́сом.", "Er pumpt mit der Pumpe."),
              [("Он нака́чивает шла́нгом.", "Er pumpt mit dem Schlauch.", "Durch den Schlauch kommt Wasser, keine Luft."), ("Он нака́чивает домкра́том.", "Er pumpt mit dem Wagenheber.", "Der домкра́т hebt das Auto an. Gefragt ist das Gerät für Luft.")]),
             ("Как Ко́ля нашёл ды́рку?", "Wie hat Kolja das Loch gefunden?", ("Он уви́дел пузырьки́ в воде́.", "Er hat Blasen im Wasser gesehen."),
              [("Он нашёл её рука́ми в траве́.", "Er hat es mit den Händen im Gras gefunden.", "Vom Gras steht nichts da. Kolja benutzt den Eimer."), ("Он услы́шал свист.", "Er hat ein Pfeifen gehört.", "Gehört hat er nichts. Er sieht etwas im Wasser.")]),
             ("Что сказа́л па́па в конце́?", "Was sagte Papa am Ende?", ("Э́то его́ гвоздь.", "Das ist sein Nagel."),
              [("Э́то гвоздь Ко́ли.", "Das ist Koljas Nagel.", "Wer hat den Nagel gestern gesucht? Lies den letzten Satz."), ("Э́то не гвоздь.", "Das ist kein Nagel.", "Es ist sehr wohl ein Nagel: Er steckte im Reifen.")]),
         ], ordnen=[2, 4, 7, 9, 11]),
    dict(id="moika", ru="Автомо́йка", de="Autowäsche", zeichen="🧽", thema="мыть – помы́ть: Waschen mit Schwamm und Schlauch",
         szenen=[
             dict(ru="Ма́ша и Ко́ля мо́ют маши́ну.", de="Mascha und Kolja waschen das Auto.", ort=dict(x=3.4, z=-1.2, auf=(3.2, 0.9, -4.8)), licht="morgen", figuren=dict(masha=dict(x=4.3, z=-4.5, ry=pi, weg=False), kolya=dict(x=2.0, z=-4.4, ry=pi), papa=dict(x=0.85, z=-4.75, ry=2.3, weg=True))),
             dict(ru="В ведре́ тёплая вода́ и мно́го пе́ны.", de="Im Eimer ist warmes Wasser mit viel Schaum.", blick="vedro"),
             dict(ru="Ма́ша трёт фа́ры гу́бкой.", de="Mascha reibt die Scheinwerfer mit dem Schwamm.", ort=dict(x=2.3, z=-2.9, auf=(1.1, 0.9, -4.9)), figuren=dict(masha=dict(x=0.85, z=-4.75, ry=2.3))),
             dict(ru="Ко́ля берёт шланг и включа́ет во́ду.", de="Kolja nimmt den Schlauch und dreht das Wasser auf.", blick="shlang", figuren=dict(kolya=dict(x=5.3, z=-2.3, ry=pi / 2))),
             dict(ru="Осторо́жно! Не на меня́!", de="Vorsicht! Nicht auf mich!", wer="masha", figuren=dict(kolya=dict(x=4.6, z=-3.8, ry=-pi / 2 - 0.6), masha=dict(x=2.2, z=-4.5, ry=1.6))),
             dict(ru="Но уже́ по́здно: Ма́ша вся мо́края.", de="Aber es ist schon zu spät: Mascha ist ganz nass.", blick="lyuzha"),
             dict(ru="Ма́ша броса́ет в бра́та мо́крую гу́бку.", de="Mascha wirft den nassen Schwamm nach ihrem Bruder.", ort=dict(x=3.6, z=-1.0, auf=(3.4, 0.8, -4.2))),
             dict(ru="Начина́ется настоя́щая во́дная би́тва!", de="Eine richtige Wasserschlacht beginnt!", ort=dict(x=3.6, z=-1.0, auf=(3.4, 0.6, -4.2))),
             dict(ru="Во двор выхо́дит Ве́ра.", de="Wera kommt auf den Hof.", ort=dict(x=3.0, z=-3.9, auf=(3.3, 1.2, -1.6)), figuren=dict(mama=dict(x=3.3, z=-1.6, ry=pi, weg=False))),
             dict(ru="Кто мне объясни́т э́тот пото́п?", de="Wer erklärt mir diese Überschwemmung?", wer="mama"),
             dict(ru="Ма́ма, мы мы́ли маши́ну!", de="Mama, wir haben das Auto gewaschen!", wer="masha"),
             dict(ru="Ве́ра берёт шланг: тепе́рь моя́ о́чередь!", de="Wera nimmt den Schlauch: Jetzt bin ich dran!", wer="mama", figuren=dict(mama=dict(x=5.3, z=-2.3, ry=-pi / 2))),
         ],
         fragen=[
             ("Что де́лают де́ти?", "Was machen die Kinder?", ("Они́ мо́ют маши́ну.", "Sie waschen das Auto."),
              [("Они́ чи́нят маши́ну.", "Sie reparieren das Auto.", "Repariert wird hier nichts. Schau auf den ersten Satz."), ("Они́ мо́ют велосипе́д.", "Sie waschen das Fahrrad.", "Sie waschen etwas Größeres.")]),
             ("Чем Ма́ша трёт фа́ры?", "Womit reibt Mascha die Scheinwerfer?", ("Она́ трёт гу́бкой.", "Sie reibt mit dem Schwamm."),
              [("Она́ трёт тря́пкой.", "Sie reibt mit dem Lappen.", "Ein Lappen wäre möglich, aber hier steht ein anderes Wort: Es kommt aus dem Eimer."), ("Она́ трёт шла́нгом.", "Sie reibt mit dem Schlauch.", "Den Schlauch hat Kolja.")]),
             ("Почему́ Ма́ша вся мо́края?", "Warum ist Mascha ganz nass?", ("Ко́ля поли́л её из шла́нга.", "Kolja hat sie mit dem Schlauch bespritzt."),
              [("Она́ упа́ла в ведро́.", "Sie ist in den Eimer gefallen.", "Sie ist nicht gefallen. Was hat Kolja in der Hand?"), ("Начался́ дождь.", "Es fing an zu regnen.", "Vom Regen ist keine Rede.")]),
             ("Что де́лает Ве́ра в конце́?", "Was macht Wera am Ende?", ("Она́ берёт шланг.", "Sie nimmt den Schlauch."),
              [("Она́ ухо́дит домо́й.", "Sie geht nach Hause.", "Sie bleibt und macht selbst mit."), ("Она́ берёт гу́бку.", "Sie nimmt den Schwamm.", "Den Schwamm hat Mascha geworfen. Wera nimmt etwas, das noch mehr spritzt.")]),
         ], ordnen=[1, 4, 6, 9, 12]),
]

AUFTRAG = dict(stufe="In der Werkstatt helfen", titel="По́мощь в гараже́", text="Andrej braucht deine Hilfe beim Schrauben. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Дай мне молото́к. Я хочу́ заби́ть гвоздь.", de="Gib mir den Hammer. Ich will einen Nagel einschlagen.", ziel="molotok", hinweis="Er liegt auf der Werkbank oder hängt an der Lochwand.", danach=("Спаси́бо! Бах – и гото́во.", "Danke! Peng – und fertig."), falsch=dict(klyuch="Das ist der Schraubenschlüssel: Damit dreht man, man schlägt nicht.")),
    dict(ru="Накача́й колесо́. Чем? Насо́сом!", de="Pump das Rad auf. Womit? Mit der Pumpe!", ziel="nasos", hinweis="Sie steht im Hof neben dem Fahrrad.", danach=("Тепе́рь колесо́ твёрдое.", "Jetzt ist das Rad hart."), falsch=dict(velosiped="Das ist das Fahrrad. Gesucht ist das Gerät für die Luft.")),
    dict(ru="Подними́ маши́ну. Где домкра́т?", de="Heb das Auto an. Wo ist der Wagenheber?", ziel="domkrat", hinweis="Rot, liegt am Boden vor dem Auto.", danach=("Отли́чно, маши́на подняла́сь.", "Prima, das Auto ist oben."), falsch=dict(mashina="Das ist das Auto selbst. Gesucht ist das Werkzeug, mit dem man es anhebt.")),
    dict(ru="Помо́й фа́ру гу́бкой.", de="Wasch den Scheinwerfer mit dem Schwamm.", ziel="gubka", hinweis="гу́бкой – Instrumental, denn womit? Such den Schwamm am Eimer.", danach=("Фа́ра блести́т!", "Der Scheinwerfer glänzt!"), falsch=dict(tryapka="Das ist der Lappen. Der Schwamm ist gelb und liegt am Eimer.")),
    dict(ru="Открути́ га́йку. Мне ну́жен ключ.", de="Dreh die Mutter los. Ich brauche den Schlüssel.", ziel="klyuch", hinweis="Er hängt an der Lochwand oder liegt auf der Werkbank.", danach=("Га́йка открути́лась.", "Die Mutter ist los."), falsch=dict(otvertka="Das ist der Schraubendreher: Er dreht Schrauben, keine Muttern.")),
    dict(ru="Принеси́ ведро́ с водо́й.", de="Bring den Eimer mit Wasser.", ziel="vedro", hinweis="Er ist blau und steht im Hof.", danach=("Вот спаси́бо!", "Na, vielen Dank!"), falsch=dict(kanistra="Im Kanister ist Benzin, kein Wasser.")),
    dict(ru="Поста́вь ле́стницу к стене́.", de="Stell die Leiter an die Wand.", ziel="lestnitsa", hinweis="ле́стницу – Akkusativ, denn was? Sie steht links hinten in der Garage.", danach=("Осторо́жно на ле́стнице!", "Vorsicht auf der Leiter!"), falsch=dict(sanki="Das ist der Schlitten an der Wand, keine Leiter.")),
    dict(ru="Зале́й бензи́н. Возьми́ кани́стру.", de="Füll Benzin ein. Nimm den Kanister.", ziel="kanistra", hinweis="Er ist grün und steht an der linken Wand.", danach=("По́лный бак!", "Voller Tank!"), falsch=dict(maslyonka="Das ist die Ölkanne. Gesucht ist, was Benzin enthält.", vedro="Im Eimer ist Wasser zum Waschen.")),
    dict(ru="Откро́й бага́жник.", de="Öffne den Kofferraum.", ziel="bagazhnik", hinweis="Er ist hinten am Auto.", danach=("Ой, там арбу́з!", "Oh, da ist eine Wassermelone!"), falsch=dict(kapot="Das ist die Motorhaube: Sie ist vorn.")),
    dict(ru="Загляни́ под капо́т.", de="Schau unter die Motorhaube.", ziel="kapot", hinweis="капо́т ist vorn am Auto.", danach=("Мото́р чи́стый.", "Der Motor ist sauber."), falsch=dict(bagazhnik="Das ist der Kofferraum: Er ist hinten.")),
    dict(ru="Возьми́ маслёнку и сма́жь цепь.", de="Nimm die Ölkanne und öle die Kette.", ziel="maslyonka", hinweis="Sie steht rechts auf der Werkbank.", danach=("Тепе́рь не скрипи́т.", "Jetzt quietscht nichts mehr."), falsch=dict(kanistra="Der Kanister ist für Benzin. Gesucht ist die kleine Ölkanne.")),
    dict(ru="Ско́ро прие́дет па́па. Вы́три ру́ки!", de="Papa kommt gleich. Wisch dir die Hände ab!", ziel="tryapka", hinweis="Der rote Lappen liegt auf der Werkbank.", danach=("Ру́ки чи́стые.", "Die Hände sind sauber."), falsch=dict(gubka="Der Schwamm ist zum Waschen des Autos. Für die Hände nimmst du den Lappen.")),
    dict(ru="Пожа́р! Чем туши́ть?", de="Feuer! Womit löschen?", ziel="ognetushitel", hinweis="Er ist rot und hängt an der linken Wand.", danach=("Споко́йно, э́то то́лько игра́.", "Keine Angst, es ist nur ein Spiel."), falsch=dict(domkrat="Der Wagenheber löscht kein Feuer.")),
    dict(ru="Нажми́ на сигна́л. Где руль?", de="Drück auf die Hupe. Wo ist das Lenkrad?", ziel="rul", hinweis="Er ist im Auto, hinter der offenen Tür.", danach=("Би-би́п! Все во дворе́ слы́шат.", "Tut-tut! Das hört man auf dem ganzen Hof."), falsch=dict(koleso="Das ist ein Rad. руль ist das Lenkrad im Auto.")),
])

REGEL = ("<p><b>Womit?</b> – das Werkzeug steht im <b>Instrumental</b>, ohne Präposition.</p>"
         "<table><tr><th>Nominativ</th><th>Instrumental</th></tr><tr><td>молото́к</td><td><b>молотко́м</b></td></tr><tr><td>насо́с</td><td><b>насо́сом</b></td></tr>"
         "<tr><td>гу́бка</td><td><b>гу́бкой</b></td></tr><tr><td>пила́</td><td><b>пило́й</b></td></tr></table>"
         "<p><b>чини́ть</b> (gerade dabei, immer wieder) → <b>почини́ть</b> (fertig, mit Ergebnis). <b>мыть</b> → <b>помы́ть</b>.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="chem", titel="Womit? Und: fertig?", zeichen="🔧", art="luecke", regel=REGEL, runde=8, aufgaben=[
        _l("Па́па забива́ет гвоздь …", "Papa schlägt den Nagel mit dem Hammer ein.", "молотко́м", "молотко́м – Instrumental, denn womit? Endung -о́м, das о fällt aus.", ("молото́к", "der Hammer", "Das ist der Nominativ. Womit? verlangt den Instrumental."), ("молотка́", "des Hammers", "Das ist der Genitiv. Womit? verlangt den Instrumental."), blick="molotok"),
        _l("Ко́ля нака́чивает колесо́ …", "Kolja pumpt das Rad mit der Pumpe auf.", "насо́сом", "насо́сом – Instrumental, denn womit? Endung -ом.", ("насо́с", "die Pumpe", "Das ist der Nominativ. Womit? verlangt den Instrumental."), ("насо́са", "der Pumpe", "Das ist der Genitiv. Womit? verlangt den Instrumental."), blick="nasos"),
        _l("Ма́ша мо́ет фа́ры …", "Mascha wäscht die Scheinwerfer mit dem Schwamm.", "гу́бкой", "гу́бкой – Instrumental, denn womit? Endung -а → -ой.", ("гу́бка", "der Schwamm", "Das ist der Nominativ. Womit? verlangt den Instrumental."), ("гу́бку", "den Schwamm", "Das ist der Akkusativ. Die Scheinwerfer werden gewaschen, der Schwamm ist das Werkzeug."), blick="gubka"),
        _l("Дед пи́лит до́ску …", "Opa sägt das Brett mit der Säge.", "пило́й", "пило́й – Instrumental, denn womit? Endung -а → -о́й.", ("пила́", "die Säge", "Das ist der Nominativ. Womit? verlangt den Instrumental."), ("пилу́", "die Säge (Akk.)", "Das ist der Akkusativ. Gesägt wird das Brett, die Säge ist das Werkzeug."), blick="pila"),
        _l("Па́па поднима́ет маши́ну …", "Papa hebt das Auto mit dem Wagenheber an.", "домкра́том", "домкра́том – Instrumental, denn womit? Endung -ом.", ("домкра́т", "der Wagenheber", "Das ist der Nominativ. Womit? verlangt den Instrumental."), ("домкра́ту", "dem Wagenheber", "Das ist der Dativ. Womit? verlangt den Instrumental."), blick="domkrat"),
        _l("Вчера́ Андре́й це́лый час … маши́ну, но не почини́л её.", "Gestern hat Andrej eine ganze Stunde am Auto repariert, es aber nicht fertig bekommen.", "чини́л", "чини́л – unvollendet: Es geht um die Dauer (це́лый час), nicht um das Ergebnis.", ("почини́л", "hat (fertig) repariert", "почини́л heißt „fertig repariert“. Der Satz sagt aber, dass es nicht geklappt hat."), ("почини́т", "wird reparieren", "Das ist Zukunft. Der Satz spricht von gestern.")),
        _l("Всё, гото́во! Я … маши́ну.", "Fertig! Ich habe das Auto gewaschen.", "помы́л", "помы́л – vollendet: Die Arbeit ist getan, das Ergebnis ist da (гото́во).", ("мыл", "habe gewaschen (war dabei)", "мыл sagt nur, dass du dabei warst. гото́во verlangt das Ergebnis."), ("помо́ю", "werde waschen", "Das ist Zukunft. гото́во zeigt: Es ist schon geschehen.")),
        _l("Ка́ждую суббо́ту па́па … маши́ну.", "Jeden Samstag wäscht Papa das Auto.", "мо́ет", "мо́ет – unvollendet: etwas wiederholt sich (ка́ждую суббо́ту).", ("помы́л", "hat (einmal) gewaschen", "Bei ка́ждую суббо́ту wiederholt es sich: dafür nimmt man den unvollendeten Aspekt."), ("помо́ет", "wird (einmal) waschen", "помо́ет ist einmalige Zukunft. Hier geht es um jede Woche.")),
        _l("Ско́лько раз ты уже́ … э́тот велосипе́д?", "Wie oft hast du dieses Fahrrad schon repariert?", "чини́л", "чини́л – unvollendet: Gefragt ist, wie oft etwas geschehen ist.", ("почини́т", "wird reparieren (er, sie)", "Die Frage ist nach der Vergangenheit, und zu ты passt почини́т nicht."), ("чи́нишь", "reparierst", "уже́ fragt hier nach früher: Vergangenheit чини́л.")),
        _l("Подожди́ мину́тку, я сейча́с … насо́с.", "Warte einen Moment, ich hole gleich die Pumpe.", "принесу́", "принесу́ – vollendet: eine einzelne Handlung, die gleich fertig ist.", ("приношу́", "bringe (immer wieder)", "приношу́ ist unvollendet: für etwas Wiederholtes. Gemeint ist ein einziges Mal."), ("принёс", "habe gebracht", "Das ist Vergangenheit. сейча́с zeigt: Es kommt noch."), blick="nasos"),
    ]),
    dict(id="bau", titel="Sätze aus der Werkstatt", zeichen="🧩", art="bauen", runde=7,
         regel="<p>Lege den Satz aus den Wörtern. Das Werkzeug steht im <b>Instrumental</b>, der Gegenstand, an dem man arbeitet, im <b>Akkusativ</b>: Па́па забива́ет гвоздь молотко́м.</p>", aufgaben=[
        dict(ru="Па́па чи́нит маши́ну.", de="Papa repariert das Auto.", dazu=["маши́на"], auch=["Маши́ну чи́нит па́па."], erkl="маши́ну – Akkusativ, denn was repariert er? Endung -а → -у."),
        dict(ru="Ко́ля мо́ет колесо́ гу́бкой.", de="Kolja wäscht das Rad mit dem Schwamm.", dazu=["гу́бка"], namen=["Ко́ля"], auch=["Ко́ля гу́бкой мо́ет колесо́.", "Колесо́ Ко́ля мо́ет гу́бкой."], erkl="гу́бкой – Instrumental, denn womit? Endung -а → -ой."),
        dict(ru="Мы почини́ли велосипе́д.", de="Wir haben das Fahrrad repariert (und es ist fertig).", dazu=["чини́ли"], auch=["Велосипе́д мы почини́ли."], erkl="почини́ли – vollendet: die Reparatur ist fertig."),
        dict(ru="Инструме́нты вися́т на стене́.", de="Das Werkzeug hängt an der Wand.", dazu=["сте́ну"], auch=["На стене́ вися́т инструме́нты."], erkl="на стене́ – Präpositiv, denn wo? Endung -а → -е."),
        dict(ru="Чемода́н лежи́т в бага́жнике.", de="Der Koffer liegt im Kofferraum.", dazu=["бага́жник"], auch=["В бага́жнике лежи́т чемода́н.", "Чемода́н в бага́жнике лежи́т."], erkl="в бага́жнике – Präpositiv, denn wo? Endung -е."),
        dict(ru="Ма́ша берёт ведро́ и гу́бку.", de="Mascha nimmt den Eimer und den Schwamm.", dazu=["гу́бкой"], namen=["Ма́ша"], auch=["Ма́ша берёт гу́бку и ведро́."], erkl="гу́бку – Akkusativ, denn was nimmt sie? Endung -а → -у. ведро́ bleibt im Akkusativ unverändert."),
        dict(ru="Дай мне, пожа́луйста, ключ.", de="Gib mir bitte den Schlüssel.", dazu=["ключо́м"], auch=["Пожа́луйста, дай мне ключ.", "Дай мне ключ, пожа́луйста."], erkl="ключ – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ. мне – Dativ, denn wem?"),
    ]),
    dict(id="paare", titel="Werkzeug und Tätigkeit", zeichen="🛠️", art="paare", runde=3,
         regel="<p>Viele russische Verben haben ein <b>Paar</b>: unvollendet (ich bin dabei) und vollendet (es ist fertig). Oft kommt beim vollendeten eine <b>Vorsilbe</b> dazu: мыть – <b>по</b>мы́ть, чини́ть – <b>по</b>чини́ть.</p>", aufgaben=[
        dict(titel="Was macht man damit?", paare=[["молото́к", "Nägel einschlagen"], ["пила́", "sägen"], ["насо́с", "aufpumpen"], ["гу́бка", "abwaschen"], ["домкра́т", "anheben"]]),
        dict(titel="Fertig! (vollendet)", paare=[["помы́ть", "waschen und fertig sein"], ["почини́ть", "reparieren und fertig sein"], ["накача́ть", "aufpumpen"], ["открути́ть", "losdrehen"], ["поста́вить", "hinstellen"]]),
        dict(titel="Autoteile", paare=[["колесо́", "das Rad"], ["руль", "das Lenkrad"], ["фа́ра", "der Scheinwerfer"], ["капо́т", "die Haube"], ["бага́жник", "der Kofferraum"]]),
    ]),
]
