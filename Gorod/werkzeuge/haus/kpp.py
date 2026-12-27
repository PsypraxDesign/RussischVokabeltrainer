"""Kontrollposten bei Murmansk (КПП): „Geheime Mission“ – Wörter, Drumherum, Raum, Geschichten, Aufträge, Übungen. Fantasiebehörde, Spiel-Requisit.
Raum: werkzeuge/haus_blender/kpp.py · Fundstellen: werkzeuge/murmansk/quellen.md · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py kpp"""
import os
import sys
from math import pi

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "gorod_alltag"))
from avto import AVTO_KPP
from dopros import DOPROS

ZIMMER = dict(titel=("Пропускно́й пункт", "Kontrollposten"), praep="на", hin=("Я е́ду на пропускно́й пункт.", "Ich fahre zum Kontrollposten."),
              laden="Die Polarnacht wird angezündet …", farbe="#2c4a7a", nebenan=["prichal", "poezd"], stufen_dazu=["avto", "dopros"], titel_dazu=dict(dopros="Verhör"),
              klang=dict(titel="Polarnacht", spuren=[                                  # Aufnahmen aus soundfiles/, zugeschnitten mit klang_schleife.py / klang_schritte.py
                  dict(datei="/module/kpp/klang/wind.ogg", laut=0.34),
                  dict(datei="/module/kpp/klang/schritte.ogg", schritte=12, laut=0.5),
                  dict(datei="/module/kpp/klang/hubschrauber.ogg", laut=0.5, erstmals=25, pause=[100, 200])]),
              hinweis="Polarnacht vor Seweromorsk. Tippe alles an: Jedes Ding hat einen Namen.")

W = [
    ("shlagbaum", "шлагба́ум", "die Schranke", "m", "Шлагба́ум закры́т.", "Die Schranke ist geschlossen.", "шлагба́ум ist männlich: закры́т."),
    ("budka", "бу́дка", "das Wachhäuschen", "f", "Часово́й сиди́т в бу́дке.", "Der Posten sitzt im Wachhäuschen.", "в бу́дке – Präpositiv, denn wo? Endung -а → -е."),
    ("propusk", "про́пуск", "der Passierschein", "m", "Покажи́те ваш про́пуск!", "Zeigen Sie Ihren Passierschein!", "ваш про́пуск – Akkusativ, denn was? Unbelebt: unverändert."),
    ("vezdekhod", "вездехо́д", "der Geländewagen", "m", "Вездехо́д стои́т у шлагба́ума.", "Der Geländewagen steht an der Schranke.", "у шлагба́ума – Genitiv, denn у (bei) verlangt ihn."),
    ("chasovoy", "часово́й", "der Wachposten", "m", "Часово́й проверя́ет докуме́нты.", "Der Posten prüft die Papiere.", "часово́й endet wie ein Adjektiv: часово́го, часово́му."),
    ("sugrob", "сугро́б", "die Schneewehe", "m", "Кот пры́гнул в сугро́б.", "Der Kater sprang in die Schneewehe.", "в сугро́б – Akkusativ, denn wohin?"),
    ("yolka", "ёлка", "die Fichte", "f", "Под ёлкой снег.", "Unter der Fichte liegt Schnee.", "под ёлкой – Instrumental, denn под bei „wo?“: -а → -ой."),
    ("siyanie", "поля́рное сия́ние", "das Polarlicht", "n", "В не́бе поля́рное сия́ние.", "Am Himmel ist Polarlicht.", "сия́ние ist sächlich: поля́рное."),
    ("znak", "знак", "das Verkehrsschild", "m", "На зна́ке напи́сано «Стой!».", "Auf dem Schild steht „Halt!“.", "на зна́ке – Präpositiv, denn wo?"),
    ("fonar", "фона́рь", "die Laterne", "m", "Фона́рь све́тит жёлтым све́том.", "Die Laterne leuchtet gelb.", "фона́рь ist männlich; жёлтым све́том – Instrumental: womit?"),
    ("zabor", "забо́р", "der Zaun", "m", "За забо́ром начина́ется го́род.", "Hinter dem Zaun beginnt die Stadt.", "за забо́ром – Instrumental, denn за bei „wo?“."),
    ("pechat", "печа́ть", "der Stempel", "f", "Часово́й ста́вит печа́ть.", "Der Posten setzt den Stempel.", "печа́ть – weiblich auf -ь: Akkusativ = Nominativ."),
    ("termometr", "термо́метр", "das Thermometer", "m", "Термо́метр пока́зывает ми́нус два́дцать.", "Das Thermometer zeigt minus zwanzig.", "термо́метр ist männlich."),
    ("sobaka", "соба́ка", "der Hund", "f", "Соба́ка сиди́т у конуры́.", "Der Hund sitzt an der Hütte.", "у конуры́ – Genitiv, denn у (bei) verlangt ihn: конура́ → конуры́."),
    ("bochka", "бо́чка", "das Fass", "f", "В бо́чке гори́т ого́нь.", "Im Fass brennt Feuer.", "в бо́чке – Präpositiv, denn wo?"),
    ("ushanka", "уша́нка", "die Fellmütze mit Ohrenklappen", "f", "Без уша́нки хо́лодно.", "Ohne Fellmütze ist es kalt.", "без уша́нки – Genitiv, denn без (ohne) verlangt ihn."),
    ("valenki", "ва́ленки", "die Filzstiefel", "pl", "Ва́ленки о́чень тёплые.", "Filzstiefel sind sehr warm.", "ва́ленки – Mehrzahl: тёплые. Ein Stiefel: ва́ленок."),
    ("rukavitsy", "рукави́цы", "die Fäustlinge", "pl", "Наде́ньте рукави́цы!", "Ziehen Sie die Fäustlinge an!", "рукави́цы – Akkusativ, unbelebt: wie Nominativ."),
]

U = [
    ("sneg", "снег", "der Schnee", "m", "Снег бе́лый и мя́гкий.", "Der Schnee ist weiß und weich.", "снег ist männlich: бе́лый."),
    ("nebo", "не́бо", "der Himmel", "n", "Не́бо тёмное, без со́лнца.", "Der Himmel ist dunkel, ohne Sonne.", "без со́лнца – Genitiv, denn без verlangt ihn."),
    ("luna", "луна́", "der Mond", "f", "Луна́ све́тит над горо́й.", "Der Mond scheint über dem Berg.", "над горо́й – Instrumental, denn над (über) verlangt ihn."),
    ("gora", "гора́", "der Berg", "f", "На горе́ мно́го сне́га.", "Auf dem Berg liegt viel Schnee.", "мно́го сне́га – Genitiv, denn nach мно́го."),
    ("doroga", "доро́га", "die Straße", "f", "Доро́га ведёт в го́род.", "Die Straße führt in die Stadt.", "в го́род – Akkusativ, denn wohin?"),
    ("sledy", "следы́", "die Spuren", "pl", "На снегу́ следы́ от колёс.", "Im Schnee sind Reifenspuren.", "на снегу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("okno", "око́шко", "das Schiebefenster", "n", "Переда́йте про́пуск в око́шко.", "Reichen Sie den Passierschein durch das Fensterchen.", "в око́шко – Akkusativ, denn wohin?"),
    ("dver", "дверь", "die Tür", "f", "Дверь бу́дки откры́та.", "Die Tür des Häuschens ist offen.", "бу́дки – Genitiv, denn wessen Tür?"),
    ("krysha", "кры́ша", "das Dach", "f", "На кры́ше лежи́т снег.", "Auf dem Dach liegt Schnee.", "на кры́ше – Präpositiv, denn wo?"),
    ("sneg_na_kryshe", "сне́жная ша́пка", "die Schneehaube", "f", "Сне́жная ша́пка о́чень больша́я.", "Die Schneehaube ist sehr groß.", "ша́пка ist weiblich: сне́жная, больша́я."),
    ("truba", "труба́", "das Ofenrohr", "f", "Из трубы́ идёт дым.", "Aus dem Rohr kommt Rauch.", "из трубы́ – Genitiv, denn из (aus) verlangt ihn."),
    ("prilavok", "прила́вок", "die Ablage am Fenster", "m", "На прила́вке лежи́т про́пуск.", "Auf der Ablage liegt der Passierschein.", "на прила́вке – Präpositiv, das о fällt aus: прила́вок → прила́вке."),
    ("zhurnal", "журна́л", "das Wachbuch", "m", "Часово́й пи́шет в журна́ле.", "Der Posten schreibt ins Buch.", "в журна́ле – Präpositiv, denn wo schreibt er?"),
    ("stakan", "стака́н", "das Teeglas", "m", "Стака́н с горя́чим ча́ем.", "Ein Glas mit heißem Tee.", "с горя́чим ча́ем – Instrumental, denn с (mit) verlangt ihn."),
    ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа гори́т в бу́дке.", "Die Lampe brennt im Häuschen.", "в бу́дке – Präpositiv, denn wo?"),
    ("chainik", "ча́йник", "der Teekessel", "m", "Ча́йник кипи́т.", "Der Kessel kocht.", "ча́йник ist männlich."),
    ("telefon", "телефо́н", "das Telefon", "m", "Часово́й звони́т по телефо́ну.", "Der Posten ruft an.", "по телефо́ну – Dativ, denn по verlangt ihn."),
    ("karta", "схе́ма", "der Lageplan", "f", "На схе́ме есть фьорд.", "Auf dem Plan ist ein Fjord.", "на схе́ме – Präpositiv, denn wo?"),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ в бу́дке иду́т.", "Die Uhr im Häuschen geht.", "часы́ steht immer in der Mehrzahl."),
    ("lopata", "лопа́та", "die Schneeschaufel", "f", "Лопа́той чи́стят снег.", "Mit der Schaufel räumt man Schnee.", "лопа́той – Instrumental, denn womit?"),
    ("steklo", "окно́ маши́ны", "das Wagenfenster", "n", "Окно́ маши́ны замёрзло.", "Das Wagenfenster ist zugefroren.", "маши́ны – Genitiv, denn wessen Fenster?"),
    ("koleso", "колесо́", "das Rad", "n", "Колесо́ в снегу́.", "Das Rad steckt im Schnee.", "в снегу́ – Präpositiv, denn wo? Sonderendung -у́."),
    ("fara", "фа́ра", "der Scheinwerfer", "f", "Фа́ры горя́т.", "Die Scheinwerfer brennen.", "фа́ры – Mehrzahl von фа́ра."),
    ("nomer_mashiny", "но́мер маши́ны", "das Kennzeichen", "m", "Како́й но́мер маши́ны?", "Welches Kennzeichen hat der Wagen?", "маши́ны – Genitiv, denn wessen Nummer?"),
    ("kanistra", "кани́стра", "der Kanister", "f", "В кани́стре бензи́н.", "Im Kanister ist Benzin.", "в кани́стре – Präpositiv, denn wo?"),
    ("tablichka", "табли́чка", "das Hinweisschild", "f", "На табли́чке «КПП».", "Auf dem Schild steht „KPP“.", "на табли́чке – Präpositiv, denn wo?"),
    ("ukazatel", "указа́тель", "der Wegweiser", "m", "Указа́тель пока́зывает на Северомо́рск.", "Der Wegweiser zeigt nach Seweromorsk.", "на Северомо́рск – Akkusativ, denn wohin?"),
    ("ogon", "ого́нь", "das Feuer", "m", "Ого́нь тёплый.", "Das Feuer ist warm.", "ого́нь ist männlich; Genitiv: огня́."),
    ("drova", "дрова́", "das Brennholz", "pl", "Дрова́ лежа́т в снегу́.", "Das Holz liegt im Schnee.", "дрова́ steht nur in der Mehrzahl."),
    ("skameika", "скаме́йка", "die Bank", "f", "На скаме́йке лежи́т уша́нка.", "Auf der Bank liegt die Mütze.", "на скаме́йке – Präpositiv, denn wo?"),
    ("termos", "те́рмос", "die Thermoskanne", "m", "В те́рмосе горя́чий чай.", "In der Kanne ist heißer Tee.", "в те́рмосе – Präpositiv, denn wo?"),
    ("ryukzak", "рюкза́к", "der Rucksack", "m", "В рюкзаке́ паке́т.", "Im Rucksack ist ein Päckchen.", "в рюкзаке́ – Präpositiv, die Betonung wandert ans Ende."),
    ("konvert", "конве́рт", "der Umschlag", "m", "В конве́рте реце́пт.", "Im Umschlag ist ein Rezept.", "в конве́рте – Präpositiv, denn wo?"),
    ("kot", "кот", "der Kater", "m", "Кот сиди́т у бу́дки.", "Der Kater sitzt am Häuschen.", "у бу́дки – Genitiv, denn у verlangt ihn."),
    ("konura", "конура́", "die Hundehütte", "f", "Конура́ стои́т у забо́ра.", "Die Hütte steht am Zaun.", "у забо́ра – Genitiv, denn у verlangt ihn."),
    ("les", "лес", "der Wald", "m", "За забо́ром лес.", "Hinter dem Zaun ist Wald.", "за забо́ром – Instrumental, denn за bei „wo?“."),
    ("doma", "дома́", "die Häuser", "pl", "В дома́х гори́т свет.", "In den Häusern brennt Licht.", "в дома́х – Präpositiv Mehrzahl: дом → в дома́х."),
    ("mayak", "мая́к", "der Leuchtturm", "m", "Мая́к све́тит над мо́рем.", "Der Leuchtturm leuchtet über dem Meer.", "над мо́рем – Instrumental, denn над (über) verlangt ihn."),
    ("korabl", "кора́бль", "das Schiff", "m", "Кора́бль стои́т на мо́ре.", "Das Schiff liegt auf dem Meer.", "на мо́ре – Präpositiv, denn wo?"),
    ("more", "мо́ре", "das Meer", "n", "Зимо́й мо́ре тёмное.", "Im Winter ist das Meer dunkel.", "мо́ре ist sächlich: тёмное."),
]

DAZU = dict(avto=AVTO_KPP, dopros=DOPROS)     # Stufe „Losfahren“: mit Wanja vom Bahnhof Murmansk hierher (static/bausteine/avto.js)
RAUM = dict(
    helligkeit=4.5,      # Menschen: bei Nacht gut erkennbar
    start=dict(x=5.0, z=-1.0, dreh=0.0, neig=-0.05),
    orte=[dict(ru="Шлагба́ум", de="Schranke", x=5.0, z=-3.9, dreh=0.0, neig=-0.1),
          dict(ru="Бу́дка", de="Wachhäuschen", x=3.6, z=-3.3, dreh=0.45, neig=-0.1),
          dict(ru="Вездехо́д", de="Geländewagen", x=5.0, z=-3.3, dreh=-pi / 2, neig=-0.2),
          dict(ru="Костёр", de="Feuertonne", x=4.5, z=-2.2, dreh=pi / 2 - 0.3, neig=-0.2),
          dict(ru="За шлагба́умом", de="hinter der Schranke", x=5.0, z=-7.2, dreh=0.0, neig=0.0)],
    figuren=dict(
        chasovoy=dict(name="Часово́й Серёжа", stimme="maennlich", haar="#5a3a24", oben="#4d6340", hose="#3b4a32", x=4.05, z=-6.5, ry=0.25, wort="chasovoy"),
        lida=dict(name="Сержа́нт Ли́да", stimme="weiblich", haar="#8a5a24", oben="#3f5a46", hose="#2f3a2c", x=5.75, z=-6.55, ry=-0.25, wort="serzhant"),
        voditel=dict(name="Води́тель Ва́ня", stimme="maennlich", haar="#2e2018", oben="#8a5a32", hose="#2f3a50", x=6.15, z=-1.95, ry=-1.1, wort="voditel")),
    boden="sneg",
)

U += [
    ("serzhant", "сержа́нт", "der Sergeant, die Sergeantin", "m", "Сержа́нт Ли́да всё запи́сывает.", "Sergeantin Lida schreibt alles auf.", "сержа́нт bleibt auch bei einer Frau männlich in der Form; das Verb richtet sich nach der Person."),
    ("voditel", "води́тель", "der Fahrer", "m", "Води́тель ждёт в маши́не.", "Der Fahrer wartet im Wagen.", "в маши́не – Präpositiv, denn wo?"),
]


def _s(ru, de, **kw):
    return dict(ru=ru, de=de, **kw)


def _o(x, z, ax, ay, az):
    return dict(x=x, z=z, auf=dict(x=ax, y=ay, z=az))


SCHRANKE = _o(5.0, -3.4, 4.4, 1.2, -6.5)
BUDKA = _o(3.9, -3.5, 2.1, 1.1, -5.2)
WAGEN = _o(4.8, -3.0, 6.9, 1.0, -2.6)
KATER = _o(5.0, -3.0, 3.7, 0.4, -4.55)
HIMMEL = _o(5.0, -2.0, 5.0, 4.6, -12.0)
FAHRER = _o(4.6, -1.0, 6.3, 1.2, -2.0)

GESCHICHTEN = [
    dict(id="propusk", ru="Ваш про́пуск!", de="Ihr Passierschein!", zeichen="🪪", thema="Kontrolle: кто, куда́, отку́да",
         hinweis="Das «Особый пропуск» und die Behörde dahinter sind erfunden – ein Spielzeug für diese Geschichte.",
         szenen=[
             _s("Вы прие́хали на КПП.", "Sie sind am Kontrollposten angekommen.", ort=SCHRANKE),
             _s("Шлагба́ум закры́т.", "Die Schranke ist zu.", blick="shlagbaum"),
             _s("Стой! Кто идёт?", "Halt! Wer da?", wer="chasovoy"),
             _s("Я аге́нт из Москвы́.", "Ich bin ein Agent aus Moskau.", ort=SCHRANKE),
             _s("Покажи́те ваш про́пуск!", "Zeigen Sie Ihren Passierschein!", wer="chasovoy"),
             _s("Вот он, осо́бый про́пуск.", "Hier ist er, der Sonderausweis.", blick="propusk"),
             _s("Хм… Министе́рство Борща́?", "Hm … Ministerium für Borschtsch?", wer="chasovoy"),
             _s("Да, э́то о́чень ва́жно!", "Ja, das ist sehr wichtig!", ort=SCHRANKE),
             _s("Часово́й ста́вит печа́ть.", "Der Posten setzt den Stempel.", blick="pechat"),
             _s("Проезжа́йте, пожа́луйста.", "Fahren Sie bitte durch.", wer="chasovoy"),
         ],
         fragen=[
             ("Отку́да аге́нт?", "Woher kommt der Agent?", ("Он из Москвы́.", "Er kommt aus Moskau."),
              [("Он из Му́рманска.", "Er kommt aus Murmansk.", "Er ist von weiter her gekommen. Lies den vierten Satz."), ("Он из Северомо́рска.", "Er kommt aus Seweromorsk.", "Dorthin will er erst.")]),
             ("Что на́до показа́ть?", "Was muss man zeigen?", ("На́до показа́ть про́пуск.", "Man muss den Passierschein zeigen."),
              [("На́до показа́ть биле́т.", "Man muss eine Fahrkarte zeigen.", "Die Fahrkarte braucht man im Zug."), ("На́до показа́ть зуб.", "Man muss einen Zahn zeigen.", "Hier ist nicht der Zahnarzt.")]),
             ("Отку́да э́тот про́пуск?", "Von wem ist dieser Ausweis?", ("Из Министе́рства Борща́.", "Vom Borschtsch-Ministerium."),
              [("Из Министе́рства Здоро́вья.", "Vom Gesundheitsministerium.", "Der Posten wundert sich über einen anderen Namen."), ("Из шко́лы.", "Aus der Schule.", "Die Schule stellt keine Passierscheine aus.")]),
             ("Что де́лает часово́й в конце́?", "Was tut der Posten am Ende?", ("Он ста́вит печа́ть.", "Er setzt einen Stempel."),
              [("Он звони́т в поли́цию.", "Er ruft die Polizei.", "Die Geschichte endet freundlich."), ("Он закрыва́ет глаза́.", "Er schließt die Augen.", "Davon steht nichts da.")]),
         ], ordnen=[1, 3, 5, 7, 9]),
    dict(id="konvert", ru="Что в конве́рте?", de="Was ist im Umschlag?", zeichen="✉️", thema="Fragen beantworten: заче́м, что в …",
         szenen=[
             _s("Часово́й смо́трит на рюкза́к.", "Der Posten schaut auf den Rucksack.", ort=_o(4.3, -0.5, 6.2, 0.9, -1.7)),
             _s("Что у вас в рюкзаке́?", "Was haben Sie im Rucksack?", wer="chasovoy"),
             _s("Бутербро́ды и конве́рт.", "Brote und ein Umschlag.", ort=WAGEN),
             _s("Откро́йте конве́рт!", "Öffnen Sie den Umschlag!", wer="chasovoy"),
             _s("В конве́рте реце́пт борща́.", "Im Umschlag ist ein Borschtsch-Rezept.", blick="konvert"),
             _s("Заче́м вам реце́пт?", "Wozu brauchen Sie das Rezept?", wer="chasovoy"),
             _s("Кок на ло́дке потеря́л свой.", "Der Koch auf dem Boot hat seines verloren.", ort=SCHRANKE),
             _s("Э́то действи́тельно беда́!", "Das ist wirklich ein Unglück!", wer="chasovoy"),
             _s("Мо́жно мне ко́пию?", "Darf ich eine Kopie haben?", wer="chasovoy"),
             _s("Аге́нт улыба́ется и говори́т: «Коне́чно».", "Der Agent lächelt und sagt: „Natürlich.“", ort=SCHRANKE),
         ],
         fragen=[
             ("Что в конве́рте?", "Was ist im Umschlag?", ("Там реце́пт борща́.", "Darin ist ein Borschtsch-Rezept."),
              [("Там де́ньги.", "Darin ist Geld.", "Geld will hier niemand."), ("Там ка́рта.", "Darin ist eine Karte.", "Die Karte hängt im Häuschen.")]),
             ("Кто потеря́л реце́пт?", "Wer hat das Rezept verloren?", ("Кок на ло́дке.", "Der Koch auf dem Boot."),
              [("Часово́й.", "Der Posten.", "Der Posten will nur eine Kopie."), ("Води́тель.", "Der Fahrer.", "Der Fahrer wartet im Wagen.")]),
             ("Чего́ хо́чет часово́й?", "Was möchte der Posten?", ("Он хо́чет ко́пию реце́пта.", "Er möchte eine Kopie des Rezepts."),
              [("Он хо́чет пое́хать домо́й.", "Er möchte nach Hause fahren.", "Lies den neunten Satz."), ("Он хо́чет бутербро́д.", "Er möchte ein Brot.", "Die Brote sind im Rucksack, aber er fragt nach etwas anderem.")]),
             ("Где бы́ли бутербро́ды?", "Wo waren die Brote?", ("В рюкзаке́.", "Im Rucksack."),
              [("В конве́рте.", "Im Umschlag.", "Im Umschlag ist nur Papier."), ("В бу́дке.", "Im Häuschen.", "Der Agent hat sie mitgebracht.")]),
         ], ordnen=[2, 4, 6, 7, 9]),
    dict(id="kot", ru="Кот без про́пуска", de="Der Kater ohne Ausweis", zeichen="🐾", thema="нельзя́ / мо́жно und без + Genitiv",
         szenen=[
             _s("У бу́дки сиди́т кот.", "Am Häuschen sitzt ein Kater.", ort=KATER),
             _s("Он хо́чет пройти́ за шлагба́ум.", "Er will hinter die Schranke.", ort=KATER),
             _s("Стой, ко́тик! Где твой про́пуск?", "Halt, Katerchen! Wo ist dein Passierschein?", wer="chasovoy"),
             _s("Кот молчи́т и умыва́ется.", "Der Kater schweigt und putzt sich.", blick="kot"),
             _s("Без про́пуска нельзя́.", "Ohne Passierschein geht es nicht.", wer="chasovoy"),
             _s("Води́тель Ва́ня смеётся.", "Fahrer Wanja lacht.", ort=FAHRER),
             _s("Э́то Ми́чман, он живёт на ло́дке!", "Das ist Mitschman, er wohnt auf dem Boot!", wer="voditel"),
             _s("Ах так! Тогда́ ему́ ну́жен про́пуск.", "Ach so! Dann braucht er einen Ausweis.", wer="chasovoy"),
             _s("Часово́й ста́вит печа́ть на конве́рт.", "Der Posten stempelt den Umschlag.", blick="pechat"),
             _s("Тепе́рь у кота́ есть свой про́пуск.", "Jetzt hat der Kater seinen eigenen Ausweis.", ort=KATER),
         ],
         fragen=[
             ("Где сиди́т кот?", "Wo sitzt der Kater?", ("Он сиди́т у бу́дки.", "Er sitzt am Häuschen."),
              [("Он сиди́т на кры́ше.", "Er sitzt auf dem Dach.", "Lies den ersten Satz."), ("Он сиди́т в вездехо́де.", "Er sitzt im Geländewagen.", "Der Kater wartet draußen.")]),
             ("Что говори́т часово́й снача́ла?", "Was sagt der Posten zuerst?", ("Без про́пуска нельзя́.", "Ohne Ausweis geht es nicht."),
              [("Проходи́, дру́жище!", "Komm durch, Kumpel!", "Erst ist er streng."), ("Ры́бы нет.", "Es gibt keinen Fisch.", "Von Fisch ist nicht die Rede.")]),
             ("Кто тако́й Ми́чман?", "Wer ist Mitschman?", ("Э́то кот с ло́дки.", "Das ist der Kater vom Boot."),
              [("Э́то соба́ка.", "Das ist ein Hund.", "Der Hund sitzt an der Hütte, heißt aber nicht so."), ("Э́то часово́й.", "Das ist der Posten.", "Der Posten heißt Serjoscha.")]),
             ("Что получа́ет кот?", "Was bekommt der Kater?", ("Он получа́ет свой про́пуск.", "Er bekommt seinen eigenen Ausweis."),
              [("Он получа́ет кни́гу.", "Er bekommt ein Buch.", "Was bekommt man von einem Posten?"), ("Он получа́ет уша́нку.", "Er bekommt eine Mütze.", "Die Mütze liegt auf der Bank und bleibt dort.")]),
         ], ordnen=[1, 3, 5, 7, 10]),
    dict(id="siyanie", ru="Поля́рное сия́ние", de="Das Polarlicht", zeichen="🌌", thema="Erklären: потому́ что, когда́",
         hinweis="Polarlicht entsteht, wenn Teilchen von der Sonne auf die oberen Luftschichten treffen. Grün ist die häufigste Farbe.",
         quellen=[["Aurora (Polarlicht)", "https://en.wikipedia.org/wiki/Aurora"]],
         szenen=[
             _s("«Посмотри́те на не́бо!» – говори́т Ва́ня.", "„Schauen Sie in den Himmel!“, sagt Wanja.", ort=HIMMEL),
             _s("Како́е краси́вое сия́ние!", "Was für ein schönes Polarlicht!", ort=HIMMEL),
             _s("Зелёные по́лосы танцу́ют.", "Grüne Streifen tanzen.", ort=HIMMEL),
             _s("Иногда́ быва́ют и фиоле́товые.", "Manchmal gibt es auch violette.", ort=HIMMEL),
             _s("Из-за чего́ оно́ све́тится?", "Wovon leuchtet es?", wer="voditel", ort=FAHRER),
             _s("Ча́стицы от Со́лнца летя́т к Земле́.", "Teilchen von der Sonne fliegen zur Erde.", ort=HIMMEL),
             _s("Они́ ударя́ются о во́здух.", "Sie stoßen auf die Luft.", ort=HIMMEL),
             _s("И во́здух начина́ет свети́ться.", "Und die Luft beginnt zu leuchten.", ort=HIMMEL),
             _s("Лу́чше всего́ ви́дно в тёмную ночь.", "Am besten sieht man es in einer dunklen Nacht.", ort=HIMMEL),
         ],
         fragen=[
             ("Како́го цве́та сия́ние ча́ще всего́?", "Welche Farbe hat das Polarlicht meistens?", ("Зелёного цве́та.", "Grün."),
              [("Кра́сного цве́та.", "Rot.", "Im dritten Satz steht eine andere Farbe."), ("Бе́лого цве́та.", "Weiß.", "Weiß ist hier der Schnee.")]),
             ("Отку́да ча́стицы?", "Woher kommen die Teilchen?", ("Они́ летя́т от Со́лнца.", "Sie kommen von der Sonne."),
              [("Они́ летя́т из мо́ря.", "Sie kommen aus dem Meer.", "Lies den sechsten Satz."), ("Они́ летя́т из сне́га.", "Sie kommen aus dem Schnee.", "Der Schnee liegt nur am Boden.")]),
             ("Когда́ лу́чше всего́ ви́дно сия́ние?", "Wann sieht man es am besten?", ("В тёмную ночь.", "In einer dunklen Nacht."),
              [("Со́лнечным днём.", "An einem sonnigen Tag.", "Am Tag überstrahlt die Sonne alles."), ("В тума́н.", "Bei Nebel.", "Nebel verdeckt den Himmel.")]),
             ("Что начина́ет свети́ться?", "Was beginnt zu leuchten?", ("Во́здух.", "Die Luft."),
              [("Снег.", "Der Schnee.", "Lies den achten Satz."), ("Мо́ре.", "Das Meer.", "Das Meer leuchtet nicht.")]),
         ], ordnen=[1, 3, 6, 7, 8]),
    dict(id="moroz", ru="Моро́з!", de="Frost!", zeichen="❄️", thema="Warm anziehen: Наде́ньте …, без … хо́лодно",
         szenen=[
             _s("Термо́метр пока́зывает ми́нус два́дцать.", "Das Thermometer zeigt minus zwanzig.", blick="termometr"),
             _s("Ох, как хо́лодно!", "Oh, wie kalt!", ort=WAGEN),
             _s("Наде́ньте уша́нку!", "Setzen Sie die Fellmütze auf!", wer="chasovoy", ort=SCHRANKE),
             _s("Вот она́, на скаме́йке.", "Hier ist sie, auf der Bank.", blick="ushanka"),
             _s("А на но́ги что?", "Und was an die Füße?", ort=SCHRANKE),
             _s("Возьми́те ва́ленки.", "Nehmen Sie die Filzstiefel.", wer="chasovoy", ort=SCHRANKE),
             _s("Ру́ки замёрзли!", "Die Hände sind eiskalt!", ort=SCHRANKE),
             _s("Рукави́цы вися́т у две́ри.", "Die Fäustlinge hängen neben der Tür.", blick="rukavitsy"),
             _s("Тепе́рь мне тепло́.", "Jetzt ist mir warm.", ort=SCHRANKE),
             _s("Вот молоде́ц! Пе́йте чай.", "Sehr gut! Trinken Sie einen Tee.", wer="chasovoy"),
         ],
         fragen=[
             ("Ско́лько гра́дусов?", "Wie viel Grad?", ("Ми́нус два́дцать.", "Minus zwanzig."),
              [("Ми́нус два.", "Minus zwei.", "Das wäre mild. Lies den ersten Satz."), ("Плюс два́дцать.", "Plus zwanzig.", "Ein Sommertag im Winter? Nein.")]),
             ("Что на но́ги?", "Was gehört an die Füße?", ("Ва́ленки.", "Filzstiefel."),
              [("Уша́нка.", "Die Fellmütze.", "Die Mütze gehört auf den Kopf."), ("Рукави́цы.", "Die Fäustlinge.", "Fäustlinge gehören an die Hände.")]),
             ("Где вися́т рукави́цы?", "Wo hängen die Fäustlinge?", ("Они́ вися́т у две́ри.", "Sie hängen neben der Tür."),
              [("Они́ лежа́т на скаме́йке.", "Sie liegen auf der Bank.", "Auf der Bank liegt die Mütze."), ("Они́ в конве́рте.", "Sie sind im Umschlag.", "Im Umschlag ist das Rezept.")]),
             ("Что предлага́ет часово́й в конце́?", "Was bietet der Posten am Ende an?", ("Он предлага́ет чай.", "Er bietet Tee an."),
              [("Он предлага́ет сок.", "Er bietet Saft an.", "Bei Frost trinkt man etwas Heißes."), ("Он предлага́ет молоко́.", "Er bietet Milch an.", "Lies den letzten Satz.")]),
         ], ordnen=[1, 3, 6, 8, 10]),
    dict(id="gorod", ru="Закры́тый го́род", de="Die geschlossene Stadt", zeichen="🏙️", thema="Wo liegt die Stadt? на се́веро-восто́к от …",
         hinweis="Seweromorsk ist eine geschlossene Stadt: Ohne Erlaubnis darf man nicht hinein. Fristen und Verfahren ändern sich, deshalb nennt das Spiel keine.",
         quellen=[["Severomorsk", "https://en.wikipedia.org/wiki/Severomorsk"]],
         szenen=[
             _s("Северомо́рск стои́т на берегу́ фьо́рда.", "Seweromorsk liegt am Ufer des Fjords.", blick="more"),
             _s("Он на се́веро-восто́ке от Му́рманска.", "Die Stadt liegt nordöstlich von Murmansk.", blick="ukazatel"),
             _s("От Му́рманска до него́ киломе́тров два́дцать пять.", "Von Murmansk sind es etwa 25 Kilometer.", blick="ukazatel"),
             _s("Э́то гла́вная ба́за Се́верного фло́та.", "Es ist der Hauptstützpunkt der Nordflotte.", blick="korabl"),
             _s("Го́род закры́тый.", "Die Stadt ist geschlossen.", ort=SCHRANKE),
             _s("Без про́пуска туда́ не пуска́ют.", "Ohne Passierschein lässt man niemanden hinein.", wer="chasovoy"),
             _s("У жи́телей есть свои́ пропуска́.", "Die Einwohner haben ihre eigenen Passierscheine.", ort=SCHRANKE),
             _s("Тури́сты приезжа́ют с гру́ппой.", "Touristen kommen mit einer Gruppe.", blick="vezdekhod"),
             _s("И смо́трят ло́дку К-21.", "Und sie besichtigen das Boot K-21.", blick="korabl"),
         ],
         fragen=[
             ("Где стои́т Северомо́рск?", "Wo liegt Seweromorsk?", ("На се́веро-восто́ке от Му́рманска.", "Nordöstlich von Murmansk."),
              [("На ю́ге от Москвы́.", "Südlich von Moskau.", "Moskau liegt weit im Süden. Lies den zweiten Satz."), ("Ря́дом с Петербу́ргом.", "Neben Petersburg.", "Petersburg ist nicht in der Geschichte.")]),
             ("Ско́лько киломе́тров от Му́рманска?", "Wie viele Kilometer sind es von Murmansk?", ("О́коло двадцати́ пяти́.", "Etwa fünfundzwanzig."),
              [("О́коло двухсо́т.", "Etwa zweihundert.", "So weit ist es nicht."), ("О́коло двух.", "Etwa zwei.", "Lies den dritten Satz.")]),
             ("Что ну́жно, что́бы въе́хать?", "Was braucht man, um hineinzukommen?", ("Ну́жен про́пуск.", "Man braucht einen Passierschein."),
              [("Ну́жен биле́т в теа́тр.", "Man braucht eine Theaterkarte.", "Es geht um die Einreise in eine geschlossene Stadt."), ("Ну́жна рыба́цкая у́дочка.", "Man braucht eine Angel.", "Angeln hilft hier nicht.")]),
             ("Что смо́трят тури́сты?", "Was besichtigen die Touristen?", ("Они́ смо́трят ло́дку К-21.", "Sie sehen sich das Boot K-21 an."),
              [("Они́ смо́трят раке́ту.", "Sie sehen sich eine Rakete an.", "Lies den letzten Satz."), ("Они́ смо́трят самолёты.", "Sie sehen sich Flugzeuge an.", "Vom Fliegen ist nicht die Rede.")]),
         ], ordnen=[1, 2, 5, 6, 9]),
]

AUFTRAG = dict(stufe="Am Kontrollposten", titel="На КПП", text="Der Posten und der Fahrer bitten dich um etwas. Hör zu und tippe das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Покажи́те ваш про́пуск!", de="Zeigen Sie Ihren Passierschein!", ziel="propusk", hinweis="про́пуск – der rote Ausweis auf der Ablage.", danach=("Всё в поря́дке!", "Alles in Ordnung!"), falsch=dict(zhurnal="Das ist das Wachbuch. Der Ausweis ist rot.")),
    dict(ru="Поста́вьте печа́ть!", de="Setzen Sie den Stempel!", ziel="pechat", hinweis="Aus Holz, auf der Ablage.", danach=("Гото́во!", "Fertig!"), falsch=dict(stakan="Das ist das Teeglas. Die печа́ть ist ein Holzstempel.")),
    dict(ru="Подними́те шлагба́ум!", de="Öffnen Sie die Schranke!", ziel="shlagbaum", hinweis="Der rot-weiße Balken.", danach=("Шлагба́ум поднима́ется.", "Die Schranke geht hoch."), falsch=dict(zabor="Das ist der Zaun. Die Schranke ist rot-weiß.")),
    dict(ru="Откро́йте конве́рт!", de="Öffnen Sie den Umschlag!", ziel="konvert", hinweis="Er liegt auf dem Rucksack.", danach=("Там реце́пт борща́!", "Darin ist das Borschtsch-Rezept!"), falsch=dict(propusk="Das ist der Ausweis. Der Umschlag liegt beim Wagen.")),
    dict(ru="Наде́ньте уша́нку!", de="Setzen Sie die Fellmütze auf!", ziel="ushanka", hinweis="Auf der Bank.", danach=("Тепе́рь тепло́!", "Jetzt ist es warm!"), falsch=dict(rukavitsy="Das sind die Fäustlinge. Die Mütze liegt auf der Bank.")),
    dict(ru="Возьми́те ва́ленки.", de="Nehmen Sie die Filzstiefel.", ziel="valenki", hinweis="Grau, neben der Tür.", danach=("Но́ги не замёрзнут.", "Die Füße frieren nicht."), falsch=dict(ushanka="Das ist die Mütze. Die Filzstiefel sind grau.")),
    dict(ru="Наде́ньте рукави́цы.", de="Ziehen Sie die Fäustlinge an.", ziel="rukavitsy", hinweis="Sie hängen neben der Tür des Häuschens.", danach=("Ру́ки в тепле́.", "Die Hände haben es warm."), falsch=dict(valenki="Die Filzstiefel sind für die Füße.")),
    dict(ru="Нале́йте ча́ю из те́рмоса.", de="Gießen Sie Tee aus der Thermoskanne ein.", ziel="termos", hinweis="Blau, auf der Bank.", danach=("Спаси́бо, горячо́!", "Danke, schön heiß!"), falsch=dict(chainik="Der Kessel steht im Häuschen. Die Thermoskanne liegt draußen.")),
    dict(ru="Погре́йтесь у бо́чки.", de="Wärmen Sie sich am Fass.", ziel="bochka", hinweis="Darin brennt ein Feuer.", danach=("А-а, тепло́!", "Ah, warm!"), falsch=dict(fonar="Die Laterne gibt Licht, aber keine Wärme.")),
    dict(ru="Накорми́те соба́ку!", de="Füttern Sie den Hund!", ziel="sobaka", hinweis="Grau, vor der Hütte.", danach=("Гав!", "Wau!"), falsch=dict(kot="Das ist der Kater. Der Hund sitzt bei der Hütte.")),
    dict(ru="Погла́дьте кота́.", de="Streicheln Sie den Kater.", ziel="kot", hinweis="кота́ – Akkusativ, denn wen?", danach=("Мур-мур!", "Schnurr!"), falsch=dict(sobaka="Das ist der Hund. Der Kater ist rot.")),
    dict(ru="Возьми́те лопа́ту.", de="Nehmen Sie die Schaufel.", ziel="lopata", hinweis="Sie lehnt am Häuschen.", danach=("Чи́стим доро́гу!", "Wir räumen die Straße!"), falsch=dict(drova="Das ist Holz. Die Schaufel hat einen Stiel.")),
    dict(ru="Прове́рьте термо́метр.", de="Lesen Sie das Thermometer ab.", ziel="termometr", hinweis="An der Wand des Häuschens.", danach=("Ми́нус два́дцать!", "Minus zwanzig!"), falsch=dict(chasy="Die Uhr zeigt die Zeit, nicht die Kälte.")),
    dict(ru="Осмотри́те вездехо́д.", de="Schauen Sie sich den Geländewagen an.", ziel="vezdekhod", hinweis="Der grüne Wagen rechts.", danach=("Всё в поря́дке.", "Alles in Ordnung."), falsch=dict(kanistra="Das ist der Kanister am Wagen.")),
    dict(ru="Посмотри́те на сия́ние!", de="Schauen Sie sich das Polarlicht an!", ziel="siyanie", hinweis="Ganz oben am Himmel.", danach=("Краси́во, пра́вда?", "Schön, nicht wahr?"), falsch=dict(luna="Das ist der Mond. Das Polarlicht leuchtet grün.")),
])

REGEL_KPP = ("<p><b>Fragen am Kontrollposten:</b> <b>Кто вы?</b> · <b>Отку́да?</b> (из + Genitiv) · <b>Куда́?</b> (в + Akkusativ) · <b>К кому́?</b> (к + Dativ) · <b>С кем?</b> (с + Instrumental).</p>"
             "<table><tr><th>Frage</th><th>Fall</th><th>Beispiel</th></tr><tr><td>отку́да</td><td>Genitiv</td><td><b>из Москвы́</b></td></tr>"
             "<tr><td>куда́</td><td>Akkusativ</td><td><b>в Му́рманск</b></td></tr><tr><td>к кому́</td><td>Dativ</td><td><b>к ко́ку</b></td></tr><tr><td>с кем</td><td>Instrumental</td><td><b>с води́телем</b></td></tr></table>")
REGEL_GRAD = ("<p><b>Grad:</b> 1 (und 21, 31 …) <b>гра́дус</b> · 2, 3, 4 <b>гра́дуса</b> · 5 und mehr <b>гра́дусов</b>. Unter null: <b>ми́нус</b>.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="kontrolle", titel="Ваш про́пуск! – Ihr Passierschein", zeichen="🪪", art="luecke", regel=REGEL_KPP, runde=8, aufgaben=[
        _l("Я из …", "Ich komme aus Moskau.", "Москвы́", "из + Genitiv: Москва́ → Москвы́.", ("Москву́", "nach Moskau (Akkusativ)", "из verlangt den Genitiv."), ("Москве́", "in Moskau (Präpositiv)", "Nach из steht der Genitiv.")),
        _l("Я е́ду в …", "Ich fahre nach Murmansk.", "Му́рманск", "Wohin? Akkusativ, männlich unbelebt: unverändert.", ("Му́рманске", "in Murmansk", "Das ist „wo?“. Hier ist die Frage „wohin?“."), ("Му́рманска", "Murmansks (Genitiv)", "в + Akkusativ: unverändert.")),
        _l("Я е́ду к …", "Ich fahre zum Koch.", "ко́ку", "к + Dativ: кок → ко́ку.", ("ко́ка", "den Koch (Akkusativ)", "к verlangt den Dativ."), ("ко́ком", "mit dem Koch", "Das ist der Instrumental.")),
        _l("Я с …", "Ich bin mit dem Fahrer.", "води́телем", "с + Instrumental: води́тель → води́телем.", ("води́теля", "des Fahrers", "с „mit“ verlangt den Instrumental."), ("води́телю", "dem Fahrer", "Dativ passt nach к, nicht nach с.")),
        _l("Без … нельзя́.", "Ohne Passierschein geht es nicht.", "про́пуска", "без + Genitiv: про́пуск → про́пуска.", ("про́пуск", "der Passierschein (Grundform)", "Nach без steht der Genitiv."), ("про́пуске", "im Passierschein", "Das ist der Präpositiv.")),
        _l("Переда́йте в …", "Reichen Sie es durchs Fensterchen.", "око́шко", "Wohin? Akkusativ: unverändert.", ("око́шке", "im Fensterchen", "Das wäre „wo?“."), ("око́шка", "des Fensterchens", "Genitiv passt nicht.")),
        _l("Часово́й сиди́т в …", "Der Posten sitzt im Häuschen.", "бу́дке", "Wo? Präpositiv: бу́дка → бу́дке.", ("бу́дку", "ins Häuschen", "Das ist „wohin?“."), ("бу́дка", "das Häuschen (Grundform)", "Nach в „wo?“ steht der Präpositiv.")),
        _l("Кот идёт за …", "Der Kater geht hinter die Schranke.", "шлагба́ум", "Wohin? за + Akkusativ.", ("шлагба́умом", "hinter der Schranke", "Instrumental steht bei „wo?“."), ("шлагба́уме", "an der Schranke", "за verlangt hier den Akkusativ.")),
        _l("Покажи́те ваш …", "Zeigen Sie Ihren Ausweis.", "про́пуск", "Was? Akkusativ, unbelebt: unverändert.", ("про́пуску", "dem Ausweis", "Dativ passt nicht: Was zeigt man?"), ("про́пуском", "mit dem Ausweis", "Das ist der Instrumental.")),
    ]),
    dict(id="grad", titel="Wie kalt ist es?", zeichen="🌡️", art="luecke", regel=REGEL_GRAD, runde=7, aufgaben=[
        _l("Ми́нус оди́н …", "Minus ein Grad.", "гра́дус", "Nach 1 steht der Nominativ: гра́дус.", ("гра́дуса", "Grad (2–4)", "Nach оди́н steht der Nominativ."), ("гра́дусов", "Grad (5 und mehr)", "гра́дусов steht erst ab fünf.")),
        _l("Ми́нус два …", "Minus zwei Grad.", "гра́дуса", "Nach 2, 3, 4: Genitiv Einzahl гра́дуса.", ("гра́дус", "Grad (nach 1)", "Nur nach оди́н."), ("гра́дусов", "Grad (ab 5)", "Ab fünf.")),
        _l("Ми́нус пять …", "Minus fünf Grad.", "гра́дусов", "Ab fünf: Genitiv Mehrzahl.", ("гра́дуса", "Grad (2–4)", "Fünf gehört zur Gruppe mit гра́дусов."), ("гра́дус", "Grad (nach 1)", "Nur nach оди́н.")),
        _l("Ми́нус два́дцать …", "Minus zwanzig Grad.", "гра́дусов", "два́дцать endet auf 0: Genitiv Mehrzahl.", ("гра́дуса", "Grad (2–4)", "Zwanzig gehört zur Gruppe ab fünf."), ("гра́дус", "Grad (1)", "Nur bei 1.")),
        _l("Ми́нус два́дцать оди́н …", "Minus einundzwanzig Grad.", "гра́дус", "Zählt die letzte Ziffer 1: гра́дус.", ("гра́дусов", "Grad (ab 5)", "Die letzte Ziffer ist 1."), ("гра́дуса", "Grad (2–4)", "Die letzte Ziffer ist 1.")),
        _l("Ми́нус три́дцать три …", "Minus dreiunddreißig Grad.", "гра́дуса", "Letzte Ziffer 3: гра́дуса.", ("гра́дусов", "Grad (ab 5)", "Die letzte Ziffer ist 3."), ("гра́дус", "Grad (1)", "Die letzte Ziffer ist 3.")),
        _l("Ско́лько …?", "Wie viel Grad?", "гра́дусов", "Nach ско́лько: Genitiv Mehrzahl.", ("гра́дуса", "des Grads", "ско́лько verlangt die Mehrzahl."), ("гра́дусы", "die Grade", "Nach ско́лько steht der Genitiv.")),
    ]),
    dict(id="bauen", titel="Wo steht was?", zeichen="🧭", art="bauen", runde=7,
         regel="<p><b>Где?</b> на / в + Präpositiv · у + Genitiv · за + Instrumental. <b>Куда́?</b> в / на / за + Akkusativ.</p>", aufgaben=[
        dict(ru="Вездехо́д стои́т у шлагба́ума.", de="Der Geländewagen steht an der Schranke.", dazu=["шлагба́ум"], auch=["У шлагба́ума стои́т вездехо́д."], erkl="у шлагба́ума – Genitiv, denn у verlangt ihn."),
        dict(ru="Часово́й сиди́т в бу́дке.", de="Der Posten sitzt im Häuschen.", dazu=["бу́дку"], auch=["В бу́дке сиди́т часово́й."], erkl="в бу́дке – Präpositiv, denn wo?"),
        dict(ru="Соба́ка сиди́т у конуры́.", de="Der Hund sitzt an der Hütte.", dazu=["конура́"], auch=["У конуры́ сиди́т соба́ка."], erkl="у конуры́ – Genitiv."),
        dict(ru="Кот идёт в бу́дку.", de="Der Kater geht ins Häuschen.", dazu=["бу́дке"], auch=["В бу́дку идёт кот."], erkl="в бу́дку – Akkusativ, denn wohin?"),
        dict(ru="За забо́ром стои́т лес.", de="Hinter dem Zaun steht Wald.", dazu=["забо́р"], auch=["Лес стои́т за забо́ром."], erkl="за забо́ром – Instrumental, denn за bei „wo?“."),
        dict(ru="На кры́ше лежи́т снег.", de="Auf dem Dach liegt Schnee.", dazu=["кры́шу"], auch=["Снег лежи́т на кры́ше."], erkl="на кры́ше – Präpositiv."),
        dict(ru="Про́пуск лежи́т на прила́вке.", de="Der Ausweis liegt auf der Ablage.", dazu=["прила́вок"], auch=["На прила́вке лежи́т про́пуск."], erkl="на прила́вке – Präpositiv, das о fällt aus."),
        dict(ru="Мая́к све́тит над мо́рем.", de="Der Leuchtturm leuchtet über dem Meer.", dazu=["мо́ре"], auch=["Над мо́рем све́тит мая́к."], erkl="над мо́рем – Instrumental."),
    ]),
    dict(id="shifr", titel="Шифро́вка", zeichen="🔐", art="luecke", runde=6,
         regel="<p><b>Buchstabieren am Funk:</b> Jeder Name steht für seinen ersten Buchstaben: <b>Бори́с</b> = Б, <b>О́льга</b> = О. Zahlen: <b>оди́н</b> 1, <b>два</b> 2, <b>три</b> 3, <b>четы́ре</b> 4, <b>пять</b> 5, <b>шесть</b> 6, <b>семь</b> 7, <b>во́семь</b> 8, <b>де́вять</b> 9, <b>ноль</b> 0. Geheimzahlen liest man oft Ziffer für Ziffer.</p>", aufgaben=[
        _l('Бори́с – О́льга – Рома́н – Щу́ка: …', 'Entschlüssle das Wort.', 'борщ', 'Die Anfangsbuchstaben: Б, О, Р, Щ.', ('порт', 'der Hafen', 'Бори́с steht für Б, nicht für П.'), ('бок', 'die Seite', 'Es sind vier Namen, also vier Buchstaben.')),
        _l('Константи́н – О́льга – Татья́на: …', 'Entschlüssle das Wort.', 'кот', 'Die Buchstaben К, О, Т: кот.', ('код', 'der Code', 'Татья́на ist Т, nicht Д.'), ('кок', 'der Koch', 'Der letzte Name ist Татья́на: Т.')),
        _l('Па́вел – А́нна – Рома́н – О́льга – Ль: …', 'Entschlüssle: ein Wort mit Weichheitszeichen.', 'паро́ль', 'Die Buchstaben П, А, Р, О, Ль: паро́ль (die Parole).', ('парк', 'der Park', 'Der vierte Name ist О́льга, nicht Константи́н.'), ('по́ле', 'das Feld', 'Der zweite Name ist А́нна: А.')),
        _l('Два – пять – семь: …', 'Schreib die Geheimzahl in Ziffern.', '257', 'Die Ziffern: два = 2, пять = 5, семь = 7.', ('275', '275', 'Die Reihenfolge zählt: zuerst пять, dann семь.'), ('259', '259', 'де́вять ist 9, семь ist 7.')),
        _l('Оди́н – во́семь – ноль: …', 'Schreib die Geheimzahl in Ziffern.', '180', 'Die Ziffern: оди́н = 1, во́семь = 8, ноль = 0.', ('160', '160', 'шесть ist 6, во́семь ist 8.'), ('108', '108', 'Zuerst во́семь, dann ноль.')),
        _l('Четы́ре – шесть – три: …', 'Schreib die Geheimzahl in Ziffern.', '463', 'Die Ziffern: четы́ре = 4, шесть = 6, три = 3.', ('436', '436', 'Zuerst шесть, dann три.'), ('963', '963', 'де́вять ist 9, четы́ре ist 4.')),
        _l('Семён – Никола́й – Еле́на – Григо́рий: …', 'Entschlüssle das Wort.', 'снег', 'Die Buchstaben С, Н, Е, Г: снег.', ('сок', 'der Saft', 'Es sind vier Namen, also vier Buchstaben.'), ('сон', 'der Traum', 'Der letzte Name ist Григо́рий: Г.')),
    ]),
]
