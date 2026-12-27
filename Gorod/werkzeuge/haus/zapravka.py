"""Tankstelle (запра́вка): Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen; Rückfahrt mit dem Auto (Stufe avto).
Grammatik: литр – ли́тра – ли́тров, Ordnungszahlen (тре́тья коло́нка), куда? на запра́вку – где? на запра́вке.
Raum: werkzeuge/haus_blender/zapravka.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py zapravka"""
import importlib.util
import os
import sys
from math import pi

HIER = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HIER, "..", "gorod_alltag"))
from avto import AVTO_ZURUECK

_spec = importlib.util.spec_from_file_location("haus_garazh_auto", os.path.join(HIER, "garazh.py"))
_G = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_G)
_AUS_DER_GARAGE = {e[0]: e for e in _G.W + _G.U}          # dasselbe Auto, dieselben Wörter


def _wie_garage(*ids):
    return [_AUS_DER_GARAGE[i] for i in ids]


ZIMMER = dict(titel=("Запра́вка", "Tankstelle"), praep="на", hin=("Я е́ду на запра́вку.", "Ich fahre zur Tankstelle."),
              laden="Die Zapfsäulen kommen näher …", farbe="#1f8a5b", nebenan=["garazh"], stufen_dazu=["avto"],
              hinweis="Schau dich an der Tankstelle um. Tippe alles an: Jedes Ding hat einen Namen. Zurück geht es mit dem Auto (Stufe „Losfahren“).")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis: Fall + Grund, dann die Endung)
    ("kolonka", "коло́нка", "die Zapfsäule", "f", "Маши́на стои́т у тре́тьей коло́нки.", "Das Auto steht an der dritten Säule.", "у коло́нки – Genitiv nach у: коло́нка → коло́нки."),
    ("pistolet", "пистоле́т", "die Zapfpistole", "m", "Вста́вьте пистоле́т в бак.", "Stecken Sie die Zapfpistole in den Tank.", "пистоле́т – Akkusativ, denn was? Männlich und unbelebt: wie im Nominativ."),
    ("shlang", "шланг", "der Schlauch", "m", "Из коло́нки идёт дли́нный шланг.", "Aus der Säule kommt ein langer Schlauch.", "из коло́нки – Genitiv nach из."),
    ("bak", "бак", "der Tank", "m", "Бак почти́ пусто́й.", "Der Tank ist fast leer.", "бак ist männlich, daher пусто́й."),
    ("tablo", "табло́ с це́нами", "die Preistafel", "n", "На табло́ це́ны за литр.", "Auf der Tafel stehen die Preise pro Liter.", "на табло́ – Präpositiv; табло́ ändert sich nie. с це́нами – Instrumental Plural."),
    ("kassa", "ка́сса", "die Kasse", "f", "Снача́ла заплати́те на ка́ссе.", "Zahlen Sie zuerst an der Kasse.", "на ка́ссе – Präpositiv, denn wo? Endung -а → -е."),
    ("chek", "чек", "der Kassenbon", "m", "Не забу́дьте чек.", "Vergessen Sie den Bon nicht.", "чек – Akkusativ, männlich und unbelebt: wie im Nominativ."),
    ("karta", "термина́л для ка́рты", "das Kartenlesegerät", "m", "Приложи́те ка́рту к термина́лу.", "Halten Sie die Karte an das Gerät.", "ка́рту – Akkusativ; к термина́лу – Dativ nach к."),
    ("kofe", "ко́фе", "der Kaffee", "m", "Мне, пожа́луйста, оди́н ко́фе.", "Für mich bitte einen Kaffee.", "ко́фе ist männlich und ändert sich nie: оди́н горя́чий ко́фе."),
    ("kofemashina", "кофемаши́на", "die Kaffeemaschine", "f", "Кофемаши́на стои́т у ка́ссы.", "Die Kaffeemaschine steht bei der Kasse.", "у ка́ссы – Genitiv nach у."),
    ("moyka", "автомо́йка", "die Autowaschanlage", "f", "Пое́дем на автомо́йку.", "Fahren wir in die Waschanlage.", "на автомо́йку – Akkusativ, denn wohin? Endung -а → -у."),
    ("nasos", "компре́ссор", "der Luftkompressor", "m", "Накача́й ши́ны компре́ссором.", "Pump die Reifen mit dem Kompressor auf.", "компре́ссором – Instrumental, denn womit?"),
    ("naves", "наве́с", "das Vordach", "m", "Под наве́сом су́хо.", "Unter dem Dach ist es trocken.", "под наве́сом – Instrumental nach под, denn wo?"),
    ("zapravshchik", "запра́вщик", "der Tankwart", "m", "Запра́вщик налива́ет бензи́н.", "Der Tankwart füllt Benzin ein.", "Person: männlich und belebt – Akkusativ запра́вщика."),
    ("maslo", "ма́сло", "das Motoröl", "n", "Прове́рьте ма́сло в мото́ре.", "Prüfen Sie das Öl im Motor.", "ма́сло ist sächlich; в мото́ре – Präpositiv."),
] + _wie_garage("mashina")

U = [
    ("asfalt", "асфа́льт", "der Asphalt", "m", "Асфа́льт мо́крый.", "Der Asphalt ist nass.", "асфа́льт ist männlich."),
    ("trava", "трава́", "das Gras", "f", "За забо́ром трава́.", "Hinter dem Zaun ist Gras.", "за забо́ром – Instrumental nach за, denn wo?"),
    ("nebo", "не́бо", "der Himmel", "n", "Не́бо се́рое.", "Der Himmel ist grau.", "не́бо ist sächlich, daher се́рое."),
    ("derevo", "де́рево", "der Baum", "n", "За забо́ром высо́кое де́рево.", "Hinter dem Zaun steht ein hoher Baum.", "де́рево ist sächlich."),
    ("zabor", "забо́р", "der Zaun", "m", "Маши́на стои́т не у забо́ра.", "Das Auto steht nicht am Zaun.", "у забо́ра – Genitiv nach у."),
    ("stolb", "столб", "der Pfeiler", "m", "Наве́с де́ржат два столба́.", "Das Dach wird von zwei Pfeilern getragen.", "два столба́ – nach 2 steht der Genitiv Einzahl."),
    ("vyveska", "вы́веска", "das Schild (mit Namen)", "f", "На вы́веске напи́сано «Запра́вка».", "Auf dem Schild steht „Tankstelle“.", "на вы́веске – Präpositiv, denn wo?"),
    ("znak", "знак", "das Verbots- oder Hinweisschild", "m", "Э́тот знак зна́чит: не кури́ть.", "Dieses Schild heißt: Rauchen verboten.", "знак ist männlich."),
    ("ostrovok", "острово́к", "die Insel unter den Säulen", "m", "Коло́нки стоя́т на островке́.", "Die Säulen stehen auf der Insel.", "на островке́ – Präpositiv; das о in -ок fällt aus."),
    ("shchetki", "щётки мо́йки", "die Bürsten der Waschanlage", "pl", "Щётки кру́тятся.", "Die Bürsten drehen sich.", "щётки – Mehrzahl von щётка."),
    ("magazin", "магази́н", "der Laden", "m", "Ка́сса в магази́не.", "Die Kasse ist im Laden.", "в магази́не – Präpositiv, denn wo?"),
    ("polka", "по́лка", "das Regal", "f", "Чи́псы лежа́т на по́лке.", "Die Chips liegen im Regal.", "на по́лке – Präpositiv, denn wo?"),
    ("chipsy", "чи́псы", "die Chips", "pl", "Возьми́ чи́псы в доро́гу.", "Nimm Chips für die Fahrt mit.", "в доро́гу – Akkusativ: für die Fahrt."),
    ("shokolad", "шокола́д", "die Schokolade", "m", "Купи́ мне шокола́д.", "Kauf mir eine Schokolade.", "мне – Dativ, denn wem?"),
    ("pechenye", "пече́нье", "die Kekse", "n", "Пече́нье вку́сное.", "Die Kekse sind lecker.", "пече́нье ist im Russischen Einzahl und sächlich."),
    ("voda", "вода́ в буты́лках", "die Wasserflaschen", "f", "Возьми́ буты́лку воды́.", "Nimm eine Flasche Wasser.", "буты́лку воды́ – Akkusativ + Genitiv: Flasche wovon?"),
    ("prilavok", "прила́вок", "die Theke", "m", "Чек лежи́т на прила́вке.", "Der Bon liegt auf der Theke.", "на прила́вке – Präpositiv; das о in -ок fällt aus."),
    ("dengi", "де́ньги", "das Geld", "pl", "Вот ва́ши де́ньги.", "Hier ist Ihr Geld.", "де́ньги gibt es nur in der Mehrzahl."),
    ("vedro", "ведро́", "der Eimer", "n", "В ведре́ вода́ для стёкол.", "Im Eimer ist Wasser für die Scheiben.", "в ведре́ – Präpositiv, denn wo?"),
    ("shchetka", "щётка для стёкол", "die Scheibenbürste mit Stiel", "f", "Помо́й стекло́ щёткой.", "Wasch die Scheibe mit der Bürste.", "щёткой – Instrumental, denn womit? стёкол – Genitiv Plural nach для."),
    ("urna", "у́рна", "der Abfalleimer", "f", "Брось чек в у́рну.", "Wirf den Bon in den Abfalleimer.", "в у́рну – Akkusativ, denn wohin?"),
    ("ognetushitel", "огнетуши́тель", "der Feuerlöscher", "m", "Огнетуши́тель всегда́ ря́дом.", "Der Feuerlöscher ist immer in der Nähe.", "огнетуши́тель ist männlich (auf -ь)."),
    ("yashchik", "я́щик с песко́м", "die Sandkiste", "m", "В я́щике песо́к.", "In der Kiste ist Sand.", "с песко́м – Instrumental: womit gefüllt?"),
    ("skameyka", "скаме́йка", "die Bank zum Sitzen", "f", "Ма́ма сиди́т на скаме́йке.", "Mama sitzt auf der Bank.", "на скаме́йке – Präpositiv, denn wo?"),
    ("fonar", "фона́рь", "die Laterne", "m", "Ве́чером гори́т фона́рь.", "Am Abend brennt die Laterne.", "фона́рь ist männlich (auf -ь)."),
    ("papa", "па́па", "der Papa", "m", "Па́па пла́тит за бензи́н.", "Papa bezahlt das Benzin.", "за бензи́н – Akkusativ nach за (bezahlen für)."),
    ("kassir", "касси́р", "die Kassiererin", "m", "Касси́р даёт чек.", "Die Kassiererin gibt den Bon.", "касси́р ist grammatisch männlich, auch für eine Frau."),
] + _wie_garage("koleso", "fara", "bamper", "nomer", "kapot", "rul", "sidenye", "dver_mashiny", "zerkalo", "bagazhnik", "chemodan", "arbuz")

RAUM = dict(helligkeit=1.3,
    start=dict(x=4.2, z=-0.6, dreh=0.0, neig=-0.14),
    orte=[dict(ru="Вся запра́вка", de="Die ganze Tankstelle"), dict(ru="Коло́нки", de="Zapfsäulen", x=5.6, z=-4.9, dreh=0.35, neig=-0.2),
          dict(ru="Маши́на", de="Auto", x=3.4, z=-3.4, dreh=0.0, neig=-0.28), dict(ru="Ка́сса", de="Kasse", x=9.6, z=-6.2, dreh=0.0, neig=-0.18),
          dict(ru="Автомо́йка", de="Waschanlage", x=2.55, z=-7.45, dreh=0.19, neig=0.2), dict(ru="Во́здух и вода́", de="Luft und Wasser", x=2.2, z=-0.7, dreh=0.35, neig=-0.4),
          dict(ru="Табло́", de="Preistafel", x=9.6, z=-0.6, dreh=-0.5, neig=0.0)],
    spiegel=[6.0, 1.5, -6.0],
    himmel=True,
    boden="asfalt",
    figuren=dict(
        zapravshchik=dict(name="запра́вщик Оле́г", stimme="maennlich", haar="#4a3628", oben="#e07a2f", hose="#2f3a4a", x=7.0, z=-6.9, ry=-0.9),
        kassir=dict(name="Све́та", stimme="weiblich", frau=True, haar="#c9963f", oben="#1f8a5b", hose="#3a3f4a", x=9.4, z=-9.75, ry=0.0),
        papa=dict(name="Андре́й", stimme="maennlich", haar="#3a2a20", oben="#7d93ab", hose="#3a3f4a", x=6.3, z=-4.1, ry=-2.4)),
)

DAZU = dict(avto=AVTO_ZURUECK)     # Stufe „Losfahren“: Heimfahrt


def _f(x, z, ry):
    return dict(x=x, z=z, ry=ry)


GESCHICHTEN = [
    dict(id="bak", ru="По́лный бак!", de="Voll tanken!", zeichen="⛽", thema="литр – ли́тра – ли́тров; an der Kasse zahlen",
         szenen=[
             dict(ru="Андре́й приезжа́ет на запра́вку.", de="Andrej kommt an der Tankstelle an.", ort=0, licht="morgen", figuren=dict(papa=_f(4.3, -4.2, pi))),
             dict(ru="Он ста́вит маши́ну у тре́тьей коло́нки.", de="Er stellt das Auto an die dritte Säule.", blick="kolonka"),
             dict(ru="До́брый день! Ско́лько вам бензи́на?", de="Guten Tag! Wie viel Benzin möchten Sie?", wer="zapravshchik"),
             dict(ru="По́лный бак, пожа́луйста!", de="Volltanken, bitte!", wer="papa", blick="bak"),
             dict(ru="Снача́ла заплати́те на ка́ссе.", de="Zahlen Sie zuerst an der Kasse.", wer="zapravshchik", blick="kassa"),
             dict(ru="Андре́й идёт в магази́н к ка́ссе.", de="Andrej geht in den Laden zur Kasse.", ort=3, figuren=dict(papa=_f(9.0, -8.2, pi))),
             dict(ru="Тре́тья коло́нка, два́дцать оди́н литр.", de="Dritte Säule, einundzwanzig Liter.", wer="papa"),
             dict(ru="Па́па пла́тит ка́ртой и берёт чек.", de="Papa bezahlt mit Karte und nimmt den Bon.", blick="chek"),
             dict(ru="Запра́вщик вставля́ет пистоле́т в бак.", de="Der Tankwart steckt die Zapfpistole in den Tank.", ort=1, figuren=dict(zapravshchik=_f(6.2, -7.4, -1.2))),
             dict(ru="Ой! Бак уже́ по́лный, а ли́тров то́лько пятна́дцать.", de="Oh! Der Tank ist schon voll, aber es sind erst fünfzehn Liter.", wer="zapravshchik"),
             dict(ru="Зна́чит, в ба́ке ещё был бензи́н!", de="Also war noch Benzin im Tank!", wer="papa", figuren=dict(papa=_f(6.3, -4.1, -2.4))),
             dict(ru="Иди́те на ка́ссу: вам верну́т де́ньги.", de="Gehen Sie zur Kasse: Man gibt Ihnen das Geld zurück.", wer="zapravshchik", blick="dengi"),
         ],
         fragen=[
             ("Где стои́т маши́на?", "Wo steht das Auto?", ("У тре́тьей коло́нки.", "An der dritten Säule."),
              [("У пе́рвой коло́нки.", "An der ersten Säule.", "Lies den zweiten Satz: Welche Nummer wird genannt?"), ("У мо́йки.", "An der Waschanlage.", "Gewaschen wird heute nicht.")]),
             ("Что Андре́й де́лает снача́ла?", "Was macht Andrej zuerst an der Tankstelle?", ("Пла́тит на ка́ссе.", "Er bezahlt an der Kasse."),
              [("Сам налива́ет бензи́н.", "Er füllt selbst Benzin ein.", "Einfüllen macht hier der Tankwart – und erst später."), ("Пьёт ко́фе.", "Er trinkt Kaffee.", "Vom Kaffee ist keine Rede.")]),
             ("Ско́лько ли́тров вошло́ в бак?", "Wie viele Liter gingen in den Tank?", ("Пятна́дцать ли́тров.", "Fünfzehn Liter."),
              [("Два́дцать оди́н литр.", "Einundzwanzig Liter.", "Das hat Andrej bezahlt. Frag nach dem, was in den Tank passte."), ("Три́дцать ли́тров.", "Dreißig Liter.", "Diese Zahl kommt nicht vor.")]),
             ("Почему́ Андре́й идёт на ка́ссу ещё раз?", "Warum geht Andrej noch einmal zur Kasse?", ("Ему́ верну́т де́ньги.", "Er bekommt Geld zurück."),
              [("Он забы́л чек.", "Er hat den Bon vergessen.", "Den Bon hat er genommen."), ("Он хо́чет воды́.", "Er will Wasser.", "Vom Wasser ist nicht die Rede.")]),
         ], ordnen=[1, 4, 6, 9, 10]),
    dict(id="kakaya", ru="Кака́я коло́нка?", de="Welche Säule?", zeichen="🔢", thema="Ordnungszahlen: пе́рвая, втора́я, тре́тья",
         szenen=[
             dict(ru="Андре́й стои́т на ка́ссе и ду́мает.", de="Andrej steht an der Kasse und überlegt.", ort=3, licht=None, figuren=dict(papa=_f(9.0, -8.2, pi))),
             dict(ru="Кака́я у вас коло́нка?", de="Welche Säule haben Sie?", wer="kassir"),
             dict(ru="Втора́я. И́ли нет… пе́рвая?", de="Die zweite. Oder nein … die erste?", wer="papa"),
             dict(ru="Посмотри́те в окно́, пожа́луйста.", de="Sehen Sie bitte hinaus.", wer="kassir"),
             dict(ru="Андре́й выхо́дит и счита́ет коло́нки.", de="Andrej geht hinaus und zählt die Säulen.", ort=1, figuren=dict(papa=_f(5.0, -5.0, pi))),
             dict(ru="Пе́рвая, втора́я, тре́тья.", de="Erste, zweite, dritte.", wer="papa", blick="kolonka"),
             dict(ru="Маши́на стои́т у тре́тьей коло́нки.", de="Das Auto steht an der dritten Säule.", blick="mashina"),
             dict(ru="А кто же стои́т у второ́й?", de="Und wer steht an der zweiten?", wer="papa"),
             dict(ru="Никого́: там уже́ пусто́.", de="Niemand: Dort ist es schon leer.", wer="zapravshchik"),
             dict(ru="Андре́й бежи́т обра́тно на ка́ссу.", de="Andrej läuft zurück zur Kasse.", ort=3, figuren=dict(papa=_f(9.0, -8.2, pi))),
             dict(ru="Тре́тья! Тре́тья коло́нка!", de="Die dritte! Säule drei!", wer="papa"),
             dict(ru="Спаси́бо, что прове́рили, — говори́т Све́та.", de="Danke, dass Sie nachgesehen haben, sagt Sweta.", blick="kassir"),
         ],
         fragen=[
             ("Что спра́шивает касси́р?", "Was fragt die Kassiererin?", ("Кака́я коло́нка?", "Welche Säule?"),
              [("Како́й бензи́н?", "Welches Benzin?", "Nach der Sorte wird hier nicht gefragt."), ("Ско́лько ли́тров?", "Wie viele Liter?", "Nach Litern wird nicht gefragt. Lies den zweiten Satz.")]),
             ("Что де́лает Андре́й во дворе́?", "Was macht Andrej draußen?", ("Счита́ет коло́нки.", "Er zählt die Säulen."),
              [("Мо́ет маши́ну.", "Er wäscht das Auto.", "Gewaschen wird nichts."), ("Пьёт ко́фе.", "Er trinkt Kaffee.", "Er trinkt nichts, er zählt.")]),
             ("У како́й коло́нки стои́т маши́на?", "An welcher Säule steht das Auto?", ("У тре́тьей.", "An der dritten."),
              [("У второ́й.", "An der zweiten.", "Dort steht niemand."), ("У пе́рвой.", "An der ersten.", "Lies den siebten Satz.")]),
             ("Кто стои́т у второ́й коло́нки?", "Wer steht an der zweiten Säule?", ("Никого́.", "Niemand."),
              [("Запра́вщик.", "Der Tankwart.", "Der Tankwart sagt es nur."), ("Грузови́к.", "Ein Lastwagen.", "Ein Lastwagen kommt nicht vor.")]),
         ], ordnen=[1, 3, 5, 7, 11]),
    dict(id="kofe", ru="Ко́фе в доро́гу", de="Kaffee für unterwegs", zeichen="☕", thema="Wohin und wo? – und: einen Kaffee, bitte",
         szenen=[
             dict(ru="Па́па запра́вил маши́ну и захоте́л ко́фе.", de="Papa hat getankt und möchte einen Kaffee.", ort=3, licht="abend", figuren=dict(papa=_f(10.6, -8.0, pi))),
             dict(ru="Оди́н ко́фе, пожа́луйста, и шокола́д.", de="Einen Kaffee bitte, und eine Schokolade.", wer="papa", blick="kofemashina"),
             dict(ru="Вам большо́й и́ли ма́ленький?", de="Einen großen oder einen kleinen?", wer="kassir"),
             dict(ru="Большо́й! Нам е́хать далеко́.", de="Einen großen! Wir haben weit zu fahren.", wer="papa"),
             dict(ru="Кофемаши́на шуми́т и выпуска́ет пар.", de="Die Kaffeemaschine lärmt und dampft.", blick="kofemashina"),
             dict(ru="Андре́й берёт стака́н и идёт к маши́не.", de="Andrej nimmt den Becher und geht zum Auto.", ort=2, figuren=dict(papa=_f(4.1, -4.8, 2.7))),
             dict(ru="Он ста́вит ко́фе на кры́шу маши́ны.", de="Er stellt den Kaffee aufs Autodach.", blick="mashina"),
             dict(ru="Андре́й сади́тся и заво́дит мото́р.", de="Andrej steigt ein und lässt den Motor an.", figuren=dict(papa=dict(x=3.35, z=-6.1, ry=-pi / 2, sitzt=True, beine=True))),
             dict(ru="Стой! Ваш ко́фе на кры́ше!", de="Halt! Ihr Kaffee ist auf dem Dach!", wer="zapravshchik"),
             dict(ru="Андре́й выхо́дит и смеётся.", de="Andrej steigt aus und lacht.", figuren=dict(papa=_f(3.5, -4.2, -0.3))),
             dict(ru="Тепе́рь ко́фе холо́дный, зато́ весь на ме́сте.", de="Jetzt ist der Kaffee kalt, dafür ist er noch ganz da.", wer="papa"),
         ],
         fragen=[
             ("Что хо́чет купи́ть па́па?", "Was möchte Papa kaufen?", ("Ко́фе и шокола́д.", "Kaffee und Schokolade."),
              [("Ко́фе и пече́нье.", "Kaffee und Kekse.", "Lies den zweiten Satz."), ("Чай и чи́псы.", "Tee und Chips.", "Weder Tee noch Chips.")]),
             ("Како́й ко́фе берёт па́па?", "Was für einen Kaffee nimmt Papa?", ("Большо́й.", "Einen großen."),
              [("Ма́ленький.", "Einen kleinen.", "Er hat noch weit zu fahren."), ("Холо́дный.", "Einen kalten.", "Kalt wird er erst am Ende.")]),
             ("Где стои́т ко́фе, когда́ па́па сади́тся в маши́ну?", "Wo steht der Kaffee, als Papa einsteigt?", ("На кры́ше маши́ны.", "Auf dem Autodach."),
              [("На сиде́нье.", "Auf dem Sitz.", "Dort wäre er sicher. Lies den siebten Satz."), ("На прила́вке.", "Auf der Theke.", "Von der Theke hat er ihn mitgenommen.")]),
             ("Кто кричи́т «Стой!»?", "Wer ruft „Halt!“?", ("Запра́вщик.", "Der Tankwart."),
              [("Касси́р.", "Die Kassiererin.", "Sie ist im Laden."), ("Ко́ля.", "Kolja.", "Kolja ist nicht mitgefahren.")]),
         ], ordnen=[2, 5, 7, 9, 11]),
]


def _a(ru, de, ziel, hinweis, danach, **falsch):
    d = dict(ru=ru, de=de, ziel=ziel, hinweis=hinweis, danach=danach)
    if falsch:
        d["falsch"] = falsch
    return d


AUFTRAG = dict(stufe="Richtig tanken", titel="Запра́вь маши́ну", text="Andrej braucht Hilfe an der Tankstelle. Hör zu und tippe das Richtige an – in der ersten Runde in der richtigen Reihenfolge.", runde=7, aufgaben=[
    _a("Посмотри́ це́ны на табло́.", "Sieh dir die Preise auf der Tafel an.", "tablo", "Die hohe Tafel vorne rechts.", ("Бензи́н до́рого сто́ит.", "Benzin ist teuer.")),
    _a("Заплати́ на ка́ссе.", "Zahl an der Kasse.", "kassa", "на ка́ссе – im Laden, auf der Theke.", ("Тре́тья коло́нка, два́дцать ли́тров.", "Dritte Säule, zwanzig Liter."), prilavok="Das ist die ganze Theke. Gesucht ist die Kasse darauf."),
    _a("Возьми́ чек.", "Nimm den Bon.", "chek", "Der kleine weiße Zettel auf der Theke.", ("Чек у меня́.", "Ich habe den Bon."), dengi="Das ist Geld. чек ist der Kassenzettel."),
    _a("Подойди́ к тре́тьей коло́нке.", "Geh zur dritten Säule.", "kolonka", "тре́тья = dritte. Die Säulen tragen Nummern.", ("Вот она́, тре́тья.", "Da ist sie, die dritte.")),
    _a("Откро́й бак.", "Öffne den Tank.", "bak", "Die kleine runde Klappe hinten am Auto, auf der Seite der Säulen.", ("Бак откры́т.", "Der Tank ist offen."), bagazhnik="Das ist der Kofferraum, nicht der Tank."),
    _a("Вста́вь пистоле́т в бак.", "Steck die Zapfpistole in den Tank.", "pistolet", "Der Griff mit dem Schlauch an der Säule.", ("Бензи́н идёт.", "Das Benzin läuft."), shlang="Das ist der Schlauch. Gesucht ist der Griff, den man in den Tank steckt."),
    _a("Прове́рь ма́сло.", "Prüf das Öl.", "maslo", "Die gelben Flaschen im Laden.", ("Ма́сло в поря́дке.", "Das Öl ist in Ordnung.")),
    _a("Накача́й колесо́. Где компре́ссор?", "Pump den Reifen auf. Wo ist der Kompressor?", "nasos", "Der gelbe Kasten vorne links.", ("Ши́ны твёрдые.", "Die Reifen sind hart."), koleso="Das ist das Rad selbst. Gesucht ist das Gerät für die Luft."),
    _a("Помо́й стекло́. Возьми́ щётку.", "Wasch die Scheibe. Nimm die Bürste.", "shchetka", "Die Bürste mit Stiel neben dem Eimer.", ("Стекло́ чи́стое.", "Die Scheibe ist sauber."), shchetki="Das sind die großen Bürsten der Waschanlage."),
    _a("Купи́ ко́фе. Где кофемаши́на?", "Kauf Kaffee. Wo ist die Kaffeemaschine?", "kofemashina", "Rechts im Laden.", ("Ко́фе гото́в.", "Der Kaffee ist fertig."), kofe="Das ist schon der fertige Kaffee im Becher."),
    _a("Вы́брось чек в у́рну.", "Wirf den Bon in den Abfalleimer.", "urna", "Der grüne Eimer bei den Säulen.", ("Чи́сто!", "Sauber!"), vedro="Im Eimer ist Wasser für die Scheiben."),
    _a("Пое́дем на автомо́йку. Где она́?", "Fahren wir in die Waschanlage. Wo ist sie?", "moyka", "Hinter den Säulen links, mit Schild.", ("Маши́на блести́т!", "Das Auto glänzt!")),
    _a("Бензи́н проли́лся! Возьми́ песо́к.", "Benzin ist verschüttet! Nimm Sand.", "yashchik", "Die rote Kiste beim rechten Pfeiler.", ("Споко́йно, мы убра́ли.", "Ganz ruhig, wir haben es beseitigt."), ognetushitel="Der Feuerlöscher ist für Feuer. Für Verschüttetes nimmt man Sand."),
    _a("Где огнетуши́тель? Покажи́.", "Wo ist der Feuerlöscher? Zeig ihn.", "ognetushitel", "Rot, hinten beim rechten Pfeiler.", ("Хорошо́, он здесь.", "Gut, er ist da.")),
], folgen=[[1, 2, 3, 4, 5, 6, 11], [8, 9, 10, 7, 12, 14, 13]])

REGEL = ("<p><b>Wie viel?</b> Nach der Zahl richtet sich die Form:</p>"
         "<table><tr><th>Zahl</th><th>Form</th></tr><tr><td>1, 21, 31 …</td><td><b>литр</b></td></tr><tr><td>2, 3, 4, 22 …</td><td><b>ли́тра</b></td></tr><tr><td>5–20, 25–30 …</td><td><b>ли́тров</b></td></tr></table>"
         "<p><b>Welche?</b> – Ordnungszahlen sind Adjektive: <b>пе́рвая, втора́я, тре́тья</b> коло́нка; an der Säule: <b>у тре́тьей коло́нки</b> (Genitiv).</p>"
         "<p><b>Wohin?</b> на запра́вку (Akkusativ). <b>Wo?</b> на запра́вке (Präpositiv).</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="kassa", titel="An der Kasse: Liter und Säule", zeichen="⛽", art="luecke", regel=REGEL, runde=8, aufgaben=[
        _l("Два́дцать … бензи́на, пожа́луйста.", "Zwanzig Liter Benzin, bitte.", "ли́тров", "ли́тров – Genitiv Mehrzahl, denn nach 5–20 (auch 20).", ("ли́тра", "Liter (nach 2, 3, 4)", "ли́тра steht nach 2, 3 und 4. два́дцать ist 20."), ("литр", "ein Liter", "литр steht nach 1, 21, 31 …")),
        _l("Три … бензи́на, пожа́луйста.", "Drei Liter Benzin, bitte.", "ли́тра", "ли́тра – Genitiv Einzahl, denn nach 2, 3, 4.", ("ли́тров", "Liter (nach 5 und mehr)", "ли́тров steht ab fünf."), ("литр", "ein Liter", "литр steht nach 1, 21, 31 …")),
        _l("Два́дцать оди́н …", "Einundzwanzig Liter.", "литр", "литр – Nominativ, denn das letzte Zahlwort ist оди́н.", ("ли́тра", "Liter (nach 2, 3, 4)", "ли́тра steht nach 2, 3, 4. Hier endet die Zahl auf оди́н."), ("ли́тров", "Liter (nach 5 und mehr)", "Bei …оди́н kommt wieder die Grundform.")),
        _l("Запра́вьте маши́ну у … коло́нки.", "Tanken Sie das Auto an der dritten Säule.", "тре́тьей", "тре́тьей – Genitiv nach у, weiblich: -ьей.", ("тре́тья", "die dritte", "Das ist der Nominativ. Nach у steht der Genitiv."), ("тре́тью", "die dritte (Akk.)", "Das ist der Akkusativ. у verlangt den Genitiv."), blick="kolonka"),
        _l("Втора́я и́ли … коло́нка?", "Die zweite oder die dritte Säule?", "тре́тья", "тре́тья – Nominativ, weiblich, denn коло́нка ist weiblich.", ("тре́тий", "der dritte", "тре́тий ist männlich. коло́нка ist weiblich."), ("тре́тье", "das dritte", "тре́тье ist sächlich.")),
        _l("Мы е́дем на …", "Wir fahren zur Tankstelle.", "запра́вку", "запра́вку – Akkusativ, denn wohin? Endung -а → -у.", ("запра́вке", "an der Tankstelle", "Präpositiv antwortet auf wo? Hier ist wohin? gefragt."), ("запра́вка", "die Tankstelle", "Nach на bei wohin? steht der Akkusativ.")),
        _l("Па́па стои́т на …", "Papa steht an der Tankstelle.", "запра́вке", "запра́вке – Präpositiv, denn wo? Endung -а → -е.", ("запра́вку", "zur Tankstelle", "Akkusativ antwortet auf wohin? Hier ist wo? gefragt."), ("запра́вки", "der Tankstelle", "Das ist der Genitiv. на + wo? verlangt den Präpositiv.")),
        _l("Заплати́ за бензи́н на …", "Bezahl das Benzin an der Kasse.", "ка́ссе", "ка́ссе – Präpositiv, denn wo? Endung -а → -е.", ("ка́ссу", "zur Kasse", "на ка́ссу wäre wohin? Hier: wo bezahlt man?"), ("ка́сса", "die Kasse", "Nach на steht bei wo? der Präpositiv."), blick="kassa"),
        _l("Мне оди́н … ко́фе.", "Für mich einen großen Kaffee.", "большо́й", "большо́й – ко́фе ist männlich, Akkusativ unbelebt wie Nominativ.", ("большу́ю", "eine große", "ко́фе ist männlich."), ("большо́е", "ein großes", "Im Alltag hört man das, richtig ist aber männlich: большо́й ко́фе."), blick="kofe"),
    ]),
    dict(id="bau", titel="Sätze an der Tankstelle", zeichen="🧩", art="bauen", runde=7,
         regel="<p>Lege den Satz aus den Wörtern. <b>Куда́?</b> на запра́вку, в бак (Akkusativ) – <b>где?</b> на запра́вке, в ба́ке (Präpositiv).</p>", aufgaben=[
        dict(ru="Вста́вьте пистоле́т в бак.", de="Stecken Sie die Zapfpistole in den Tank.", dazu=["ба́ке"], erkl="в бак – Akkusativ, denn wohin?"),
        dict(ru="Пое́дем на запра́вку.", de="Fahren wir zur Tankstelle.", dazu=["запра́вке"], erkl="на запра́вку – Akkusativ, denn wohin? Endung -а → -у."),
        dict(ru="Маши́на стои́т у тре́тьей коло́нки.", de="Das Auto steht an der dritten Säule.", dazu=["тре́тья"], auch=["У тре́тьей коло́нки стои́т маши́на."], erkl="у тре́тьей коло́нки – Genitiv nach у."),
        dict(ru="Снача́ла заплати́те на ка́ссе.", de="Zahlen Sie zuerst an der Kasse.", dazu=["ка́ссу"], auch=["Заплати́те снача́ла на ка́ссе."], erkl="на ка́ссе – Präpositiv, denn wo?"),
        dict(ru="Па́па прове́рил ма́сло и ши́ны.", de="Papa hat das Öl und die Reifen geprüft.", dazu=["ши́ну"], auch=["Па́па прове́рил ши́ны и ма́сло."], erkl="ма́сло, ши́ны – Akkusativ, denn was? Unbelebt: wie im Nominativ."),
        dict(ru="Заглуши́ мото́р, пожа́луйста.", de="Stell bitte den Motor ab.", dazu=["мото́ра"], auch=["Пожа́луйста, заглуши́ мото́р."], erkl="мото́р – Akkusativ, männlich und unbelebt: wie im Nominativ."),
        dict(ru="Мы дое́хали до запра́вки.", de="Wir sind bis zur Tankstelle gekommen.", dazu=["запра́вку"], erkl="до запра́вки – Genitiv nach до, Endung -а → -и."),
    ]),
    dict(id="paare", titel="Lämpchen, Reifen, Öl", zeichen="🚨", art="paare", runde=3,
         regel="<p>Wenn am Armaturenbrett etwas leuchtet: <b>Что гори́т?</b> Lerne die Wörter für Lämpchen, Reifen und Öl.</p>", aufgaben=[
        dict(titel="Was leuchtet?", paare=[["ла́мпочка бензи́на", "das Benzin wird knapp"], ["ла́мпочка ма́сла", "zu wenig Öl"], ["ла́мпочка аккумуля́тора", "die Batterie lädt nicht"], ["ла́мпочка ремня́", "nicht angeschnallt"], ["ла́мпочка ручника́", "die Handbremse ist an"]]),
        dict(titel="Was tun?", paare=[["прове́рить ма́сло", "Öl prüfen"], ["накача́ть ши́ны", "Reifen aufpumpen"], ["заглуши́ть мото́р", "Motor abstellen"], ["запра́вить бак", "volltanken"], ["помы́ть стекло́", "Scheibe waschen"]]),
        dict(titel="Sorten", paare=[["девяно́сто второ́й", "Benzin 92"], ["девяно́сто пя́тый", "Benzin 95"], ["ДТ", "Diesel"], ["по́лный бак", "Tank voll"], ["на ты́сячу рубле́й", "für tausend Rubel"]]),
    ]),
]
