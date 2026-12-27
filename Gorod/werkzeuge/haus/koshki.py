"""Katzenkeller der Eremitage (эрмита́жные коты́): Wörter, Drumherum, Raum, Lektionen, Aufträge, Übungen.
Grammatik: кому́? (Dativ: die Näpfe verteilen), кого́? (Akkusativ belebt), люби́ть + Akkusativ, у кого́ + Genitiv.
Fakten: werkzeuge/petersburg/quellen.md, „Katzen der Eremitage“. Die neun Katzen und die Helfer im Spiel sind erfunden.
Raum: werkzeuge/haus_blender/koshki.py · erzeugen: python -X utf8 werkzeuge/haus_inhalt.py koshki"""
from math import pi

ZIMMER = dict(titel=("Ко́шкин дом", "Katzenkeller der Eremitage"), praep="в", hin=("Я иду́ в подва́л к кота́м.", "Ich gehe in den Keller zu den Katzen."),
              laden="Die Katzen strecken sich …", farbe="#8a4a32", nebenan=["ermitazh"],
              hinweis="Du bist im Keller unter dem Winterpalast, im «Ко́шкин дом». Die neun Katzen und die beiden Helfer hier sind erfunden – tippe alles an!")

W = [   # (id, Russisch, Deutsch, Genus, Beispielsatz, Satz deutsch, Hinweis)
    ("ryzhik", "Ры́жик", "Ryschik, der rote Kater", "m", "Ры́жик сиди́т на ковре́.", "Ryschik sitzt auf dem Teppich.", "ры́жий – rot (Fell). Akkusativ: Ры́жика – belebt wie Genitiv."),
    ("dymka", "Ды́мка", "Dymka, die graue Katze", "f", "Ды́мка лежи́т на трубе́.", "Dymka liegt auf dem Rohr.", "дым – Rauch. на трубе́ – Präpositiv, denn wo? труба́ → на трубе́."),
    ("snezhok", "Снежо́к", "Sneschok, der weiße Kater", "m", "У Снежка́ голубы́е глаза́.", "Sneschok hat blaue Augen.", "у Снежка́ – Genitiv, denn у (bei) verlangt ihn. Das о fällt aus: Снежо́к → Снежка́."),
    ("ugolyok", "Уголёк", "Ugoljok, der schwarze Kater", "m", "Уголёк сиди́т на шкафу́.", "Ugoljok sitzt auf dem Schrank.", "у́голь – Kohle. на шкафу́ – Ort: шкаф bildet -у́ statt -е."),
    ("murka", "Му́рка", "Murka, die dreifarbige Katze", "f", "Му́рка боле́ет.", "Murka ist krank.", "боле́ть – krank sein; она́ боле́ет."),
    ("baron", "Баро́н", "Baron, der schwarz-weiße Kater", "m", "Баро́н ждёт у ку́хни.", "Baron wartet bei der Küche.", "у ку́хни – Genitiv, denn у (bei) verlangt ihn: ку́хня → ку́хни."),
    ("sonya", "Со́ня", "Sonja, die schlafende Katze", "f", "Со́ня спит на поду́шке.", "Sonja schläft auf dem Kissen.", "со́ня heißt auch „Schlafmütze“. на поду́шке – Präpositiv, denn wo?"),
    ("tishka", "Ти́шка", "Tischka, der getigerte Kater", "m", "Ти́шка ест из ми́ски.", "Tischka frisst aus dem Napf.", "из ми́ски – Genitiv, denn из (aus) verlangt ihn. Ти́шка ist männlich, beugt sich aber wie ein Wort auf -а."),
    ("pushok", "Пушо́к", "Puschok, der flauschige Kater", "m", "Пушо́к лежи́т на сту́ле.", "Puschok liegt auf dem Stuhl.", "пух – Flaum. на сту́ле – Präpositiv, denn wo?"),
    ("miska", "ми́ска", "der Napf", "f", "У ка́ждого кота́ своя́ ми́ска.", "Jede Katze hat ihren eigenen Napf.", "у ка́ждого кота́ – Genitiv, denn у verlangt ihn. своя́ ми́ска – Nominativ: der Napf ist da."),
    ("korm", "корм", "das Futter", "m", "Нам ну́жен корм.", "Wir brauchen Futter.", "ну́жен richtet sich nach корм (männlich)."),
    ("kasha", "ка́ша", "der Brei", "f", "Гали́на ва́рит ка́шу.", "Galina kocht Brei.", "ка́шу – Akkusativ, denn was? Weiblich: -а → -у."),
    ("ryba", "ры́ба", "der Fisch", "f", "Ры́жик лю́бит ры́бу.", "Ryschik mag Fisch.", "ры́бу – Akkusativ, denn was mag er? -а → -у."),
    ("kastryulya", "кастрю́ля", "der Kochtopf", "f", "Ка́ша в кастрю́ле.", "Der Brei ist im Topf.", "в кастрю́ле – Präpositiv, denn wo? -я → -е."),
    ("plita", "плита́", "der Herd", "f", "Кастрю́ля стои́т на плите́.", "Der Topf steht auf dem Herd.", "на плите́ – Präpositiv, denn wo? Die Betonung bleibt auf der Endung."),
    ("truba", "труба́", "das Rohr", "f", "Труба́ тёплая.", "Das Rohr ist warm.", "тёплая – weiblich wie труба́."),
    ("korzina", "корзи́на", "der Korb", "f", "Кот спит в корзи́не.", "Der Kater schläft im Korb.", "в корзи́не – Präpositiv, denn wo? -а → -е."),
    ("lestnitsa", "ле́стница", "die Leiter", "f", "Ле́стница стои́т у стены́.", "Die Leiter steht an der Wand.", "у стены́ – Genitiv, denn у (bei) verlangt ihn."),
]

U = [
    ("stena", "стена́", "die Wand", "f", "Стена́ из кирпича́.", "Die Wand ist aus Ziegeln.", "из кирпича́ – Genitiv, denn из (aus)."),
    ("potolok", "свод", "das Gewölbe", "m", "В подва́ле ни́зкий свод.", "Im Keller ist ein niedriges Gewölbe.", "в подва́ле – Präpositiv, denn wo?"),
    ("pol", "пол", "der Fußboden", "m", "Пол тёплый.", "Der Boden ist warm.", "männlich: тёплый пол."),
    ("dver", "дверь", "die Tür", "f", "Закро́йте дверь!", "Schließen Sie die Tür!", "дверь – Akkusativ, denn was? Weiblich auf -ь: wie im Nominativ."),
    ("okno", "окно́", "das Kellerfenster", "n", "Окно́ ма́ленькое.", "Das Fenster ist klein.", "sächlich: ма́ленькое окно́."),
    ("podokonnik", "подоко́нник", "die Fensterbank", "m", "Подоко́нник у́зкий.", "Die Fensterbank ist schmal.", "männlich: у́зкий."),
    ("vyklyuchatel", "выключа́тель", "der Lichtschalter", "m", "Выключа́тель у две́ри.", "Der Lichtschalter ist an der Tür.", "у две́ри – Genitiv, denn у."),
    ("lyustra", "ла́мпочка", "die Glühbirne", "f", "Гори́т ла́мпочка.", "Die Birne brennt.", "Verkleinerung von ла́мпа."),
    ("stol", "стол", "der Tisch", "m", "На столе́ лежи́т ры́ба.", "Auf dem Tisch liegt Fisch.", "на столе́ – Präpositiv, denn wo? Betonung auf der Endung."),
    ("kolonna", "столб", "der Pfeiler", "m", "Кот трётся о столб.", "Der Kater reibt sich am Pfeiler.", "о столб – Akkusativ, denn о (an) bei Bewegung."),
    ("kogtetochka", "когтето́чка", "das Kratzseil (zum Krallenwetzen)", "f", "Коты́ лю́бят когтето́чку.", "Die Katzen mögen das Kratzseil.", "когтето́чку – Akkusativ, denn was mögen sie?"),
    ("ventil", "ве́нтиль", "das Ventil", "m", "Ве́нтиль кра́сный.", "Das Ventil ist rot.", "männlich: кра́сный."),
    ("rakovina", "ра́ковина", "das Waschbecken", "f", "Ми́ски мо́ют в ра́ковине.", "Die Näpfe wäscht man im Becken.", "в ра́ковине – Präpositiv, denn wo?"),
    ("kran", "кран", "der Wasserhahn", "m", "Из кра́на идёт вода́.", "Aus dem Hahn kommt Wasser.", "из кра́на – Genitiv, denn из."),
    ("polka", "по́лка", "das Regal", "f", "Ми́ски стоя́т на по́лке.", "Die Näpfe stehen im Regal.", "на по́лке – Präpositiv, denn wo?"),
    ("banki", "ба́нки", "die Dosen", "pl", "В ба́нках консе́рвы.", "In den Dosen ist Nassfutter.", "в ба́нках – Präpositiv Mehrzahl, denn wo?"),
    ("vedro", "ведро́", "der Eimer", "n", "Ведро́ под столо́м.", "Der Eimer ist unter dem Tisch.", "под столо́м – Instrumental, denn под bei „wo?“."),
    ("kholodilnik", "холоди́льник", "der Kühlschrank", "m", "Ры́ба в холоди́льнике.", "Der Fisch ist im Kühlschrank.", "в холоди́льнике – Präpositiv, denn wo?"),
    ("lozhka", "ло́жка", "der Kochlöffel", "f", "Меша́йте ка́шу ло́жкой.", "Rühren Sie den Brei mit dem Löffel.", "ло́жкой – Instrumental, denn womit?"),
    ("korobka", "коро́бка", "die Kiste (Karton)", "f", "Ко́шки лю́бят коро́бки.", "Katzen lieben Kartons.", "коро́бки – Akkusativ Mehrzahl, denn was?"),
    ("odeyalo", "одея́ло", "die Decke (zum Zudecken)", "n", "Му́рка лежи́т на одея́ле.", "Murka liegt auf der Decke.", "на одея́ле – Präpositiv, denn wo?"),
    ("bint", "бинт", "der Verband", "m", "У Му́рки на ла́пе бинт.", "Murka hat einen Verband an der Pfote.", "у Му́рки – Genitiv; на ла́пе – Präpositiv, denn wo?"),
    ("shprits", "лека́рство", "die Medizin", "n", "Му́рке даю́т лека́рство.", "Murka bekommt Medizin.", "Му́рке – Dativ, denn wem? лека́рство – Akkusativ, denn was?"),
    ("aptechka", "апте́чка", "der Verbandskasten", "f", "Бинт лежи́т в апте́чке.", "Der Verband liegt im Verbandskasten.", "в апте́чке – Präpositiv, denn wo?"),
    ("perenoska", "перено́ска", "die Transportbox", "f", "Кота́ несу́т в перено́ске.", "Den Kater trägt man in der Box.", "в перено́ске – Präpositiv, denn wo?"),
    ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа гре́ет Му́рку.", "Die Lampe wärmt Murka.", "Му́рку – Akkusativ, denn wen?"),
    ("tablichka", "табли́чки с имена́ми", "die Namensschilder", "pl", "На табли́чках имена́ кото́в.", "Auf den Schildern stehen die Katzennamen.", "на табли́чках – Präpositiv; кото́в – Genitiv Mehrzahl, denn wessen Namen?"),
    ("shkaf", "шкаф", "der Schrank", "m", "Чёрный кот на шкафу́.", "Der schwarze Kater ist auf dem Schrank.", "на шкафу́ – Sonderform -у́ beim Ort."),
    ("podushka", "поду́шка", "das Kissen", "f", "Поду́шка мя́гкая.", "Das Kissen ist weich.", "weiblich: мя́гкая."),
    ("lezhanka", "лежа́нка", "das Körbchen (Schlafplatz)", "f", "Э́та лежа́нка свобо́дна.", "Dieses Körbchen ist frei.", "свобо́дна – Kurzform, weiblich."),
    ("kovyor", "ковёр", "der Teppich", "m", "Ры́жик сиди́т на ковре́.", "Ryschik sitzt auf dem Teppich.", "на ковре́ – Präpositiv, denn wo? Das ё fällt aus."),
    ("myshka", "игру́шечная мышь", "die Spielmaus", "f", "Коты́ игра́ют с мы́шью.", "Die Katzen spielen mit der Maus.", "с мы́шью – Instrumental, denn с (mit)."),
    ("klubok", "клубо́к", "das Wollknäuel", "m", "Кот игра́ет с клубко́м.", "Der Kater spielt mit dem Knäuel.", "с клубко́м – Instrumental; das о fällt aus."),
    ("voda", "вода́", "das Wasser", "f", "Коты́ пьют во́ду.", "Die Katzen trinken Wasser.", "во́ду – Akkusativ, denn was? Die Betonung wandert nach vorn."),
    ("stul", "стул", "der Stuhl", "m", "Пушо́к лежи́т на сту́ле.", "Puschok liegt auf dem Stuhl.", "на сту́ле – Präpositiv, denn wo?"),
    ("vyveska", "вы́веска", "das Schild", "f", "На вы́веске напи́сано «Ко́шкин дом».", "Auf dem Schild steht „Katzenhaus“.", "на вы́веске – Präpositiv, denn wo?"),
    ("plakat", "распоря́док дня", "der Tagesplan", "m", "Распоря́док дня виси́т на стене́.", "Der Tagesplan hängt an der Wand.", "дня – Genitiv von день."),
    ("kalendar", "плака́т", "das Plakat", "m", "Плака́т о Дне эрмита́жного кота́.", "Ein Plakat zum Tag der Eremitage-Katze.", "о Дне – Präpositiv, denn о (über): день → о дне."),
    ("stolik", "сто́лик", "das Tischchen", "m", "На сто́лике анке́та.", "Auf dem Tischchen liegt der Fragebogen.", "на сто́лике – Präpositiv, denn wo?"),
    ("kopilka", "копи́лка", "die Spendendose", "f", "Положи́те де́ньги в копи́лку.", "Legen Sie Geld in die Dose.", "в копи́лку – Akkusativ, denn wohin?"),
    ("anketa", "анке́та", "der Fragebogen", "f", "Запо́лните анке́ту.", "Füllen Sie den Fragebogen aus.", "анке́ту – Akkusativ, denn was?"),
    ("ruchka", "ру́чка", "der Kugelschreiber", "f", "Да́йте мне ру́чку.", "Geben Sie mir einen Stift.", "мне – Dativ (wem?), ру́чку – Akkusativ (was?)."),
    ("foto", "фотогра́фия", "das Foto", "f", "На фотогра́фии Эрмита́ж.", "Auf dem Foto ist die Eremitage.", "на фотогра́фии – Präpositiv, denn wo? Wörter auf -ия enden auf -ии."),
    ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают вре́мя.", "Die Uhr zeigt die Zeit.", "часы́ gibt es so nur in der Mehrzahl."),
    ("shvabra", "шва́бра", "der Wischmopp", "f", "Пол мо́ют шва́брой.", "Den Boden wischt man mit dem Mopp.", "шва́брой – Instrumental, denn womit?"),
    ("lotok", "лото́к", "das Katzenklo", "m", "Лото́к убира́ют ка́ждый день.", "Das Katzenklo macht man jeden Tag sauber.", "ка́ждый день – Akkusativ der Zeit."),
    ("pesok", "песо́к", "der Sand (Streu)", "m", "В лотке́ песо́к.", "Im Katzenklo ist Sand.", "в лотке́ – Präpositiv; das о fällt aus."),
    ("volontyorka", "волонтёрка", "die Helferin", "f", "Волонтёрка Гали́на ко́рмит кото́в.", "Die Helferin Galina füttert die Katzen.", "кото́в – Akkusativ, denn wen? Belebt wie Genitiv."),
    ("volontyor", "волонтёр", "der Helfer", "m", "Волонтёр Дени́с мо́ет ми́ски.", "Der Helfer Denis wäscht die Näpfe.", "ми́ски – Akkusativ Mehrzahl, denn was?"),
]

_FIG = dict(
    galina=dict(name="Гали́на", wort="volontyorka", stimme="weiblich", frau=True, tuch="#b23a34", latz="#d8c9a8", haar="#b9b2a8", oben="#3f6b5a", hose="#4a4a58", x=3.0, z=-5.05, ry=0.15),
    denis=dict(name="Дени́с", wort="volontyor", stimme="maennlich", haar="#3a2a20", oben="#b0674a", muetze="#2f4f6f", hose="#3a4a5f", x=7.45, z=-0.45, ry=-2.3),
    olga=dict(name="О́льга", stimme="weiblich", frau=True, haube="#6b3a22", halstuch="#e0b040", haar="#6b3a22", oben="#4f6f8f", hose="#3a3a48", x=1.2, z=-2.0, ry=-1.4, weg=True),
)

RAUM = dict(
    start=dict(x=3.5, z=-0.45, dreh=0.0, neig=-0.24),
    orte=[dict(ru="Весь подва́л", de="ganzer Keller"),
          dict(ru="Ку́хня", de="Futterküche", x=1.7, z=-3.6, dreh=0.15, neig=-0.2),
          dict(ru="Ми́ски", de="Napfregal", x=2.0, z=-2.6, dreh=pi / 2, neig=-0.2),
          dict(ru="Тёплая труба́", de="Rohr und Kissen", x=4.6, z=-3.6, dreh=-0.05, neig=-0.25),
          dict(ru="Для больны́х", de="Krankenecke", x=5.7, z=-3.7, dreh=-0.45, neig=-0.3),
          dict(ru="Шкаф и стул", de="Schrank und Stuhl", x=5.2, z=-2.2, dreh=-pi / 2 + 0.1, neig=-0.25)],
    helligkeit=1.5, figuren=_FIG,
    ansicht=dict(ruchka=dict(x=1.4, z=-1.35, auf=dict(x=0.49, y=0.73, z=-1.02))),     # Stift auf dem Tisch: von selbst nicht immer gefunden
    hindernisse=[[2.6, -5.4, 3.4, -4.65], [7.0, -0.9, 7.9, -0.1]],      # wo Galina und Denis stehen
)


def _o(x, z, ax, ay, az):
    return dict(x=x, z=z, auf=dict(x=ax, y=ay, z=az))


# Nah an die Katze: Der Blickpunkt liegt unter ihr, so steht sie im Bild oben und der Untertitel verdeckt sie nicht.
_RYZH = _o(3.05, -0.65, 2.82, 0.0, -2.0)
_KUECHE = _o(2.0, -2.9, 1.9, 0.9, -5.4)
_BARON = _o(1.9, -3.6, 1.2, -0.05, -4.82)
# Sprechende UND Katze im Bild: Sneschok sitzt hoch im Korb, Galina steht daneben.
_SNEZHOK_MIT = _o(5.6, -4.05, 7.6, 1.28, -4.1)
_NAH_SONYA = _o(4.62, -4.42, 4.85, -0.1, -5.27)
_NAEPFE = _o(2.5, -1.9, 2.25, -0.3, -3.3)
_TISHKA = _o(2.45, -2.25, 1.8, -0.15, -3.3)
_ROHR = _o(4.3, -4.2, 4.45, 0.7, -5.74)
_SONYA = _o(4.5, -3.95, 4.85, -0.25, -5.27)
_KRANK = _o(6.25, -4.05, 6.8, 0.55, -5.3)
_SCHRANK = _o(6.15, -2.3, 7.66, 0.95, -2.35)
_KORB = _o(6.3, -4.15, 7.72, 0.8, -4.37)
_STUHL = _o(6.0, -2.45, 6.55, 0.2, -1.27)
_SCHILD = _o(3.6, -2.6, 4.3, 1.6, -5.9)
_PLAKAT = _o(1.9, -1.6, 0.0, 1.35, -1.5)
_TISCH = _o(1.9, -1.5, 0.3, 0.8, -1.2)
_REGAL = _o(2.1, -3.2, 0.2, 0.9, -3.6)
_GALINA_TISCH = dict(x=1.2, z=-1.9, ry=-1.2)
_OLGA_TISCH = dict(x=1.2, z=-0.6, ry=-2.2, weg=False)


def _s(ru, de, ort, **kw):
    return dict(ru=ru, de=de, ort=ort, **kw)


GESCHICHTEN = [
    dict(id="den", ru="Оди́н день в подва́ле", de="Ein Tag im Keller", zeichen="🕙", thema="Uhrzeiten und Tageslauf",
         szenen=[
             _s("Под Зи́мним дворцо́м живу́т ко́шки.", "Unter dem Winterpalast leben Katzen.", _SCHILD),
             _s("Их приме́рно от пяти́десяти до семи́десяти.", "Es sind ungefähr fünfzig bis siebzig.", _o(3.6, -0.6, 3.6, 0.7, -4.0)),
             _s("В де́сять часо́в ко́шки уже́ ждут за́втрак.", "Um zehn Uhr warten die Katzen schon auf das Frühstück.", _BARON),
             _s("Волонтёры прино́сят корм и чи́стую во́ду.", "Die Helfer bringen Futter und frisches Wasser.", _NAEPFE),
             _s("По́сле за́втрака коты́ отдыха́ют.", "Nach dem Frühstück ruhen die Katzen.", _SONYA),
             _s("Одни́ спят на поду́шках, други́е лежа́т на тёплых тру́бах.", "Die einen schlafen auf Kissen, andere liegen auf warmen Rohren.", _ROHR),
             _s("Пото́м быва́ет небольшо́й переку́с.", "Dann gibt es einen kleinen Imbiss.", _NAEPFE),
             _s("Приме́рно в шесть часо́в ве́чера — у́жин.", "Gegen sechs Uhr abends gibt es Abendessen.", _PLAKAT),
             _s("Иногда́ помо́щники остаю́тся до восьми́.", "Manchmal bleiben die Helfer bis acht.", _PLAKAT),
             _s("По среда́м прихо́дит врач.", "Mittwochs kommt der Tierarzt.", _KRANK),
             _s("Тогда́ не́которые ко́шки пря́чутся!", "Dann verstecken sich manche Katzen!", _SCHRANK),
         ],
         fragen=[
             ("Где живу́т ко́шки?", "Wo wohnen die Katzen?", ("Под Зи́мним дворцо́м.", "Unter dem Winterpalast."),
              [("На кры́ше дворца́.", "Auf dem Dach des Palastes.", "под – unter. Lies den ersten Satz."), ("В зоопа́рке.", "Im Zoo.", "Sie leben beim Museum selbst.")]),
             ("Когда́ за́втрак?", "Wann ist Frühstück?", ("В де́сять часо́в.", "Um zehn Uhr."),
              [("В шесть часо́в.", "Um sechs Uhr.", "Um diese Zeit gibt es abends etwas."), ("В во́семь часо́в.", "Um acht Uhr.", "Die Acht kommt erst beim Abend vor.")]),
             ("Когда́ прихо́дит врач?", "Wann kommt der Tierarzt?", ("По среда́м.", "Mittwochs."),
              [("По суббо́там.", "Samstags.", "Ein anderer Wochentag steht im Text."), ("Ка́ждый ве́чер.", "Jeden Abend.", "Er kommt nur an einem Tag der Woche.")]),
             ("Что де́лают не́которые ко́шки, когда́ прихо́дит врач?", "Was tun manche Katzen, wenn der Arzt kommt?", ("Они́ пря́чутся.", "Sie verstecken sich."),
              [("Они́ пою́т.", "Sie singen.", "Lies den letzten Satz."), ("Они́ прино́сят ми́ски.", "Sie bringen die Näpfe.", "Näpfe bringen die Menschen.")]),
         ], ordnen=[3, 5, 7, 8, 10]),
    dict(id="korm", ru="Гото́вим еду́", de="Futter zubereiten", zeichen="🍲", thema="Кому́ что? Dativ",
         szenen=[
             _s("В подва́ле есть настоя́щая ко́шачья ку́хня.", "Im Keller gibt es eine richtige Katzenküche.", _KUECHE),
             _s("Гали́на ва́рит ка́шу в большо́й кастрю́ле.", "Galina kocht Brei in einem großen Topf.", _KUECHE, figuren=dict(galina=dict(x=1.1, z=-4.9, ry=-0.4))),
             _s("Дени́с, доста́нь, пожа́луйста, ры́бу!", "Denis, hol bitte den Fisch heraus!", _KUECHE, wer="galina", figuren=dict(galina=dict(x=1.1, z=-4.7, ry=0.5), denis=dict(x=2.9, z=-4.6, ry=-0.3))),
             _s("Сейча́с. Она́ в холоди́льнике.", "Sofort. Er ist im Kühlschrank.", _KUECHE, wer="denis"),
             _s("Ры́жику мы даём ры́бу.", "Ryschik geben wir Fisch.", _RYZH, wer="galina"),
             _s("А Снежку́?", "Und Sneschok?", _KORB, wer="denis"),
             _s("Снежку́ — ку́рицу. Ры́бу он не ест.", "Sneschok Huhn. Fisch frisst er nicht.", _KORB, wer="galina"),
             _s("А что лю́бит Баро́н?", "Und was mag Baron?", _BARON, wer="denis", figuren=dict(galina=dict(x=3.9, z=-2.0, ry=-1.0), denis=dict(x=4.6, z=-1.4, ry=-1.0))),
             _s("Баро́н лю́бит всё!", "Baron mag alles!", _BARON, wer="galina", figuren=dict(galina=dict(x=3.9, z=-2.0, ry=-1.0), denis=dict(x=4.6, z=-1.4, ry=-1.0))),
             _s("У ка́ждой ко́шки свой вкус.", "Jede Katze hat ihren eigenen Geschmack.", _NAEPFE),
             _s("Поэ́тому тут мно́го ра́зных ми́сок.", "Deshalb gibt es hier viele verschiedene Näpfe.", _REGAL),
         ],
         fragen=[
             ("Что ва́рит Гали́на?", "Was kocht Galina?", ("Она́ ва́рит ка́шу.", "Sie kocht Brei."),
              [("Она́ ва́рит суп для Дени́са.", "Sie kocht Suppe für Denis.", "Gekocht wird für die Katzen. Lies den zweiten Satz."), ("Она́ ва́рит ко́фе.", "Sie kocht Kaffee.", "Von Kaffee ist nicht die Rede.")]),
             ("Где ры́ба?", "Wo ist der Fisch?", ("В холоди́льнике.", "Im Kühlschrank."),
              [("В кастрю́ле.", "Im Topf.", "Im Topf ist etwas anderes."), ("Под столо́м.", "Unter dem Tisch.", "Denis sagt, wo er ist.")]),
             ("Кто не ест ры́бу?", "Wer frisst keinen Fisch?", ("Снежо́к.", "Sneschok."),
              [("Ры́жик.", "Ryschik.", "Ihm gibt man gerade Fisch."), ("Баро́н.", "Baron.", "Er mag alles.")]),
             ("Почему́ там мно́го ра́зных ми́сок?", "Warum gibt es so viele verschiedene Näpfe?", ("У ка́ждой ко́шки свой вкус.", "Jede Katze hat ihren eigenen Geschmack."),
              [("Ми́ски о́чень дешёвые.", "Näpfe sind sehr billig.", "Vom Preis steht nichts da."), ("Гали́на их собира́ет.", "Galina sammelt sie.", "Sie sind zum Fressen da.")]),
         ], ordnen=[2, 3, 5, 7, 9]),
    dict(id="istoriya", ru="Пётр, Елизаве́та, Екатери́на и коты́", de="Peter, Elisabeth, Katharina und die Katzen", zeichen="👑", thema="Geschichte: Vergangenheit",
         szenen=[
             _s("Коты́ живу́т во дворце́ о́чень давно́.", "Katzen leben schon sehr lange im Palast.", _SCHILD),
             _s("По леге́нде, Пётр Пе́рвый привёз кота́ из Голла́ндии.", "Der Legende nach brachte Peter der Erste einen Kater aus Holland mit.", _RYZH),
             _s("Пото́м пра́вила его́ дочь Елизаве́та.", "Später regierte seine Tochter Elisabeth.", _STUHL),
             _s("Во дворце́ бы́ло мно́го мыше́й и крыс.", "Im Palast gab es viele Mäuse und Ratten.", _o(3.6, -0.9, 3.4, 0.0, -1.62)),
             _s("В ты́сяча семьсо́т со́рок пя́том году́ Елизаве́та веле́ла привезти́ кото́в из Каза́ни.", "1745 ließ Elisabeth Katzen aus Kasan holen.", _SCHRANK),
             _s("Каза́нские коты́ хорошо́ лови́ли мыше́й.", "Die Kater aus Kasan fingen gut Mäuse.", _NAEPFE),
             _s("При Екатери́не Второ́й бы́ли ра́зные коты́.", "Unter Katharina der Zweiten gab es verschiedene Katzen.", _SONYA),
             _s("Ко́мнатные коты́ жи́ли в поко́ях.", "Die Zimmerkatzen lebten in den Gemächern.", _SONYA),
             _s("А придво́рные коты́ охо́тились в подва́лах.", "Und die Hofkatzen jagten in den Kellern.", _SCHRANK),
             _s("Сего́дня коты́ бо́льше не охо́тятся — они́ отдыха́ют.", "Heute jagen die Katzen nicht mehr – sie ruhen.", _STUHL),
         ],
         fragen=[
             ("Отку́да, по леге́нде, был кот Петра́?", "Woher stammte der Legende nach Peters Kater?", ("Из Голла́ндии.", "Aus Holland."),
              [("Из Каза́ни.", "Aus Kasan.", "Von dort kamen später andere Katzen."), ("Из Москвы́.", "Aus Moskau.", "Lies den zweiten Satz.")]),
             ("Кто веле́л привезти́ кото́в из Каза́ни?", "Wer ließ Katzen aus Kasan holen?", ("Елизаве́та.", "Elisabeth."),
              [("Екатери́на Втора́я.", "Katharina die Zweite.", "Unter ihr gab es schon zwei Sorten Katzen. Den Befehl gab jemand vor ihr."), ("Гали́на.", "Galina.", "Galina arbeitet heute im Keller.")]),
             ("Где охо́тились придво́рные коты́?", "Wo jagten die Hofkatzen?", ("В подва́лах.", "In den Kellern."),
              [("В поко́ях.", "In den Gemächern.", "Dort lebten die Zimmerkatzen."), ("В саду́.", "Im Garten.", "Vom Garten ist nicht die Rede.")]),
             ("Что де́лают коты́ сего́дня?", "Was tun die Katzen heute?", ("Они́ отдыха́ют.", "Sie ruhen."),
              [("Они́ охо́тятся весь день.", "Sie jagen den ganzen Tag.", "Der letzte Satz sagt das Gegenteil."), ("Они́ е́здят в Голла́ндию.", "Sie fahren nach Holland.", "Sie bleiben in Petersburg.")]),
         ], ordnen=[2, 3, 5, 7, 10]),
    dict(id="blokada", ru="Блока́да и коты́ из Яросла́вля", de="Die Blockade und die Katzen aus Jaroslawl", zeichen="🚂", thema="Eine Überlieferung",
         szenen=[
             _s("Во вре́мя войны́ го́род был в блока́де.", "Während des Krieges war die Stadt belagert.", _o(3.6, -0.7, 4.3, 1.5, -5.9)),
             _s("Лю́ди голода́ли, и ко́шек почти́ не оста́лось.", "Die Menschen hungerten, und es blieben fast keine Katzen.", _NAH_SONYA),
             _s("Пото́м в го́роде ста́ло о́чень мно́го крыс.", "Dann gab es in der Stadt sehr viele Ratten.", _o(3.6, -0.9, 3.4, 0.0, -1.62)),
             _s("Кры́сы е́ли проду́кты и порти́ли ве́щи.", "Die Ratten fraßen Lebensmittel und verdarben Sachen.", _KUECHE),
             _s("Расска́зывают, что в ты́сяча девятьсо́т со́рок тре́тьем году́ привезли́ кото́в из Яросла́вля.", "Man erzählt, dass 1943 Katzen aus Jaroslawl gebracht wurden.", _RYZH, wer="galina", figuren=dict(galina=dict(x=2.0, z=-2.1, ry=0.5))),
             _s("Говоря́т, что э́то бы́ли четы́ре ваго́на ко́шек.", "Es heißt, es seien vier Waggons Katzen gewesen.", _TISHKA),
             _s("Но то́чное число́ мы не зна́ем: э́то преда́ние.", "Aber die genaue Zahl kennen wir nicht: Das ist Überlieferung.", _SNEZHOK_MIT, wer="galina", figuren=dict(galina=dict(x=7.3, z=-3.62, ry=-1.85))),
             _s("Пото́м привезли́ кото́в и из Сиби́ри.", "Später brachte man auch Katzen aus Sibirien.", _STUHL),
             _s("На Ма́лой Садо́вой у́лице есть па́мятники коту́ и ко́шке.", "In der Malaja-Sadowaja-Straße stehen Denkmäler für einen Kater und eine Katze.", _PLAKAT),
             _s("Их зову́т Елисе́й и Васили́са.", "Sie heißen Jelissej und Wassilissa.", _PLAKAT),
         ],
         fragen=[
             ("Почему́ в го́роде ста́ло мно́го крыс?", "Warum gab es in der Stadt viele Ratten?", ("Ко́шек почти́ не оста́лось.", "Es gab fast keine Katzen mehr."),
              [("Кры́сы прие́хали из Сиби́ри.", "Die Ratten kamen aus Sibirien.", "Aus Sibirien kamen Katzen."), ("Бы́ло мно́го еды́.", "Es gab viel zu essen.", "Die Menschen hungerten.")]),
             ("Отку́да, по расска́зам, привезли́ кото́в в со́рок тре́тьем году́?", "Woher brachte man den Erzählungen nach 1943 Katzen?", ("Из Яросла́вля.", "Aus Jaroslawl."),
              [("Из Голла́ндии.", "Aus Holland.", "Holland gehört zu Peters Legende."), ("Из Москвы́.", "Aus Moskau.", "Lies den fünften Satz.")]),
             ("Что мы зна́ем о числе́ ваго́нов?", "Was wissen wir über die Zahl der Waggons?", ("Э́то преда́ние.", "Das ist Überlieferung."),
              [("Бы́ло то́чно де́сять ваго́нов.", "Es waren genau zehn Waggons.", "Der Text nennt eine andere Zahl und zweifelt an ihr."), ("Ваго́нов не́ было, коты́ шли пешко́м.", "Es gab keine Waggons, die Kater liefen zu Fuß.", "Davon steht nichts im Text.")]),
             ("Кому́ поста́вили па́мятники?", "Wem sind die Denkmäler gewidmet?", ("Коту́ и ко́шке.", "Einem Kater und einer Katze."),
              [("Кры́се.", "Einer Ratte.", "Die Ratten waren die Plage."), ("Волонтёрам.", "Den Helfern.", "Lies den neunten Satz.")]),
         ], ordnen=[1, 2, 3, 5, 8]),
    dict(id="vzyat", ru="Взять ко́шку домо́й", de="Eine Katze aufnehmen", zeichen="🏠", thema="Ein Gespräch mit Fragebogen",
         szenen=[
             _s("О́льга хо́чет взять эрмита́жного кота́.", "Olga möchte eine Eremitage-Katze aufnehmen.", _TISCH, figuren=dict(olga=dict(_OLGA_TISCH), galina=dict(_GALINA_TISCH))),
             _s("Здра́вствуйте! Мо́жно взять ко́шку домо́й?", "Guten Tag! Darf man eine Katze mit nach Hause nehmen?", _TISCH, wer="olga"),
             _s("Мо́жно. Ско́лько вам лет?", "Ja. Wie alt sind Sie?", _TISCH, wer="galina"),
             _s("Мне три́дцать лет.", "Ich bin dreißig.", _TISCH, wer="olga"),
             _s("Хорошо́: нам нужны́ лю́ди ста́рше восемна́дцати.", "Gut: Wir brauchen Menschen über achtzehn.", _TISCH, wer="galina"),
             _s("Запо́лните анке́ту, пото́м мы поговори́м.", "Füllen Sie den Fragebogen aus, dann reden wir.", _TISCH, wer="galina"),
             _s("Мне нра́вится вот э́тот ры́жий.", "Mir gefällt dieser rote da.", _RYZH, wer="olga", figuren=dict(olga=dict(x=2.0, z=-1.7, ry=1.6, weg=False), galina=dict(x=3.7, z=-2.3, ry=-1.4))),
             _s("Э́то Ры́жик. У него́ есть па́спорт и чип.", "Das ist Ryschik. Er hat einen Pass und einen Chip.", _RYZH, wer="galina"),
             _s("Пото́м пришли́те нам фотогра́фии из до́ма.", "Schicken Sie uns später Fotos von zu Hause.", _RYZH, wer="galina"),
             _s("Обяза́тельно! Спаси́бо!", "Unbedingt! Danke!", _RYZH, wer="olga"),
         ],
         fragen=[
             ("Кого́ хо́чет взять О́льга?", "Wen möchte Olga aufnehmen?", ("Ры́жика.", "Ryschik."),
              [("Снежка́.", "Sneschok.", "Ihr gefällt der rote."), ("Дени́са.", "Denis.", "Sie sucht eine Katze.")]),
             ("Ско́лько О́льге лет?", "Wie alt ist Olga?", ("Ей три́дцать лет.", "Sie ist dreißig."),
              [("Ей восемна́дцать лет.", "Sie ist achtzehn.", "Achtzehn ist das Mindestalter."), ("Ей во́семь лет.", "Sie ist acht.", "Lies den vierten Satz.")]),
             ("Что ну́жно запо́лнить?", "Was muss man ausfüllen?", ("Анке́ту.", "Den Fragebogen."),
              [("Па́спорт кота́.", "Den Pass des Katers.", "Den Pass hat der Kater schon."), ("Ми́ску.", "Den Napf.", "запо́лнить steht hier für ein Blatt Papier.")]),
             ("Что О́льга пришлёт из до́ма?", "Was wird Olga von zu Hause schicken?", ("Фотогра́фии.", "Fotos."),
              [("Ры́бу.", "Fisch.", "Galina bittet um etwas zum Ansehen."), ("Де́ньги.", "Geld.", "Von Geld ist hier nicht die Rede.")]),
         ], ordnen=[2, 3, 6, 7, 9]),
    dict(id="den_kota", ru="День эрмита́жного кота́", de="Der Tag der Eremitage-Katze", zeichen="🎉", thema="Ein Fest im Frühling",
         szenen=[
             _s("Ка́ждую весну́ в Эрмита́же есть осо́бый пра́здник.", "Jeden Frühling gibt es in der Eremitage ein besonderes Fest.", _PLAKAT),
             _s("Э́то День эрмита́жного кота́.", "Es ist der Tag der Eremitage-Katze.", _PLAKAT),
             _s("В две ты́сячи два́дцать шесто́м году́ его́ отмеча́ли в два́дцать шесто́й раз.", "2026 wurde er zum sechsundzwanzigsten Mal gefeiert.", _PLAKAT),
             _s("В э́тот день открыва́ют подва́лы.", "An diesem Tag öffnet man die Keller.", _o(3.6, -0.5, 3.6, 0.8, -4.5)),
             _s("Го́сти смо́трят, как живу́т коты́.", "Die Gäste schauen, wie die Katzen leben.", _NAEPFE),
             _s("Де́ти рису́ют ко́шек.", "Die Kinder malen Katzen.", _TISCH),
             _s("Тогда́ присла́ли о́коло четырёх ты́сяч рису́нков.", "Damals kamen etwa viertausend Zeichnungen.", _TISCH),
             _s("Рису́нки пришли́ бо́лее чем из десяти́ стран.", "Die Zeichnungen kamen aus mehr als zehn Ländern.", _TISCH),
             _s("Ещё был пра́здничный марш цирка́чей.", "Außerdem gab es einen festlichen Umzug von Zirkusleuten.", _o(3.6, -0.6, 3.6, 0.7, -4.0)),
             _s("А ко́шки? Они́ ду́мают: «Како́й шум!»", "Und die Katzen? Sie denken: „Was für ein Lärm!“", _SONYA),
         ],
         fragen=[
             ("Когда́ быва́ет пра́здник?", "Wann findet das Fest statt?", ("Весно́й.", "Im Frühling."),
              [("Зимо́й.", "Im Winter.", "Lies den ersten Satz."), ("О́сенью.", "Im Herbst.", "Eine andere Jahreszeit steht am Anfang.")]),
             ("Что открыва́ют в э́тот день?", "Was öffnet man an diesem Tag?", ("Подва́лы.", "Die Keller."),
              [("Ба́нки.", "Die Dosen.", "Gefragt ist, was für die Gäste aufgeht."), ("Кла́дбище.", "Den Friedhof.", "Davon ist nicht die Rede.")]),
             ("Что де́лают де́ти?", "Was machen die Kinder?", ("Они́ рису́ют ко́шек.", "Sie malen Katzen."),
              [("Они́ ва́рят ка́шу.", "Sie kochen Brei.", "Den Brei kochen die Helfer in der Küche, nicht die Kinder."), ("Они́ спят на поду́шках.", "Sie schlafen auf Kissen.", "Das tun eher die Katzen.")]),
             ("Отку́да пришли́ рису́нки?", "Woher kamen die Zeichnungen?", ("Бо́лее чем из десяти́ стран.", "Aus mehr als zehn Ländern."),
              [("То́лько из Петербу́рга.", "Nur aus Petersburg.", "Lies den achten Satz."), ("Из одно́й шко́лы.", "Aus einer Schule.", "Es waren viel mehr Orte.")]),
         ], ordnen=[2, 4, 6, 7, 10]),
]

AUFTRAG = dict(stufe="Im Keller helfen", titel="Помоги́ Гали́не", text="Galina braucht Hilfe. Hör zu und tippe die richtige Katze oder das richtige Ding an.", runde=8, aufgaben=[
    dict(ru="Покажи́ Ры́жика!", de="Zeig mir Ryschik!", ziel="ryzhik", hinweis="Ры́жика – Akkusativ, denn wen? Er ist rot und sitzt auf dem Teppich.", danach=("Мур-р!", "Schnurr!"), falsch=dict(pushok="Das ist Puschok: flauschig und hell. Ryschik ist rot.", tishka="Das ist Tischka: braun getigert. Ryschik ist rot mit weißer Brust.")),
    dict(ru="Где спит Со́ня?", de="Wo schläft Sonja?", ziel="sonya", hinweis="Sie liegt eingerollt auf dem großen Kissen unter dem Rohr.", danach=("Тс-с, не буди́!", "Pst, nicht wecken!"), falsch=dict(dymka="Das ist Dymka. Sie ist wach und liegt auf dem Rohr.", podushka="Das ist das Kissen. Gesucht ist die Katze darauf.")),
    dict(ru="Найди́ Ды́мку.", de="Finde Dymka.", ziel="dymka", hinweis="Ды́мку – Akkusativ. Sie ist grau und liegt oben auf dem Rohr.", danach=("Ей там тепло́.", "Dort ist ihr warm."), falsch=dict(truba="Das ist das Rohr. Gesucht ist die Katze darauf.")),
    dict(ru="Погла́дь Снежка́.", de="Streichle Sneschok.", ziel="snezhok", hinweis="Снежка́ – Akkusativ, denn wen? Er ist ganz weiß und sitzt im Korb an der Wand.", danach=("Он дово́лен.", "Er ist zufrieden."), falsch=dict(korzina="Das ist der Korb. Streichle den Kater darin.", pushok="Das ist Puschok. Sneschok ist ganz weiß und hat blaue Augen.")),
    dict(ru="Где Уголёк?", de="Wo ist Ugoljok?", ziel="ugolyok", hinweis="Schwarz wie Kohle, oben auf dem Schrank.", danach=("Вот он, на шкафу́.", "Da ist er, auf dem Schrank."), falsch=dict(baron="Das ist Baron: schwarz mit weißer Brust. Ugoljok ist ganz schwarz.")),
    dict(ru="Принеси́ Му́рке лека́рство.", de="Bring Murka die Medizin.", ziel="shprits", hinweis="Му́рке – Dativ (wem?). лека́рство: die Fläschchen auf dem Tisch in der Krankenecke.", danach=("Спаси́бо, тепе́рь ей лу́чше.", "Danke, jetzt geht es ihr besser."), falsch=dict(murka="Das ist Murka selbst. Gesucht ist die Medizin.", aptechka="Das ist der Verbandskasten an der Wand. Die Fläschchen stehen auf dem Tisch.")),
    dict(ru="Покажи́ Баро́на.", de="Zeig Baron.", ziel="baron", hinweis="Schwarz-weiß, er bettelt vor der Küche.", danach=("Он всегда́ хо́чет есть!", "Er will immer fressen!"), falsch=dict(ugolyok="Das ist Ugoljok, ganz schwarz. Baron hat eine weiße Brust.")),
    dict(ru="Нале́й коту́ воды́.", de="Gieß der Katze Wasser ein.", ziel="voda", hinweis="коту́ – Dativ; воды́ – etwas Wasser. Die Schale auf dem Boden.", danach=("Тепе́рь есть све́жая вода́.", "Jetzt ist frisches Wasser da."), falsch=dict(miska="Das ist ein Futternapf. Das Wasser ist in der Schale mit dem hellblauen Inhalt.")),
    dict(ru="Помеша́й ка́шу.", de="Rühr den Brei um.", ziel="lozhka", hinweis="Womit? Mit dem Löffel im Topf.", danach=("Ка́ша почти́ гото́ва.", "Der Brei ist fast fertig."), falsch=dict(kastryulya="Das ist der Topf. Zum Rühren braucht man den Löffel.")),
    dict(ru="Доста́нь ры́бу из холоди́льника.", de="Hol den Fisch aus dem Kühlschrank.", ziel="kholodilnik", hinweis="из холоди́льника – Genitiv. Öffne den großen weißen Schrank.", danach=("Вот ры́ба!", "Hier ist der Fisch!"), falsch=dict(ryba="Der Teller auf dem Tisch ist schon gebraucht. Gemeint ist der Kühlschrank.")),
    dict(ru="Убери́ лото́к.", de="Mach das Katzenklo sauber.", ziel="lotok", hinweis="Die flache Wanne mit Sand bei der Tür.", danach=("Чи́сто!", "Sauber!"), falsch=dict(pesok="Das ist der Sand. Gemeint ist die ganze Wanne.")),
    dict(ru="Положи́ де́ньги в копи́лку.", de="Leg Geld in die Spendendose.", ziel="kopilka", hinweis="Blau, auf dem Tischchen an der Wand.", danach=("Спаси́бо от кото́в!", "Danke von den Katzen!"), falsch=dict(anketa="Das ist der Fragebogen.")),
    dict(ru="Возьми́ анке́ту.", de="Nimm den Fragebogen.", ziel="anketa", hinweis="Das Blatt auf dem Tischchen.", danach=("Запо́лни, пожа́луйста.", "Bitte ausfüllen."), falsch=dict(stolik="Das ist das Tischchen. Gesucht ist das Blatt.")),
    dict(ru="Принеси́ перено́ску.", de="Bring die Transportbox.", ziel="perenoska", hinweis="Blau, unter dem Tisch in der Krankenecke.", danach=("Му́рку отнесу́т к врачу́.", "Murka bringt man zum Arzt."), falsch=dict(korobka="Das ist die offene Kiste. Die Box hat eine Gittertür.")),
    dict(ru="Дай Пушку́ игру́шку.", de="Gib Puschok ein Spielzeug.", ziel="myshka", hinweis="Пушку́ – Dativ (wem?). Die kleine graue Maus auf dem Teppich.", danach=("Пушку́ лень игра́ть.", "Puschok ist zu faul zum Spielen."), falsch=dict(klubok="Das Knäuel ist auch ein Spielzeug – nimm heute die Maus.")),
])

REGEL_KOMU = ("<p><b>Wem gebe ich etwas?</b> Dativ. Männlich: <b>-у</b>; weiblich auf -а/-я: <b>-е</b>. Das Ding selbst steht im Akkusativ.</p>"
              "<table><tr><th>Grundform</th><th>Dativ</th></tr><tr><td>Ры́жик</td><td><b>Ры́жику</b></td></tr><tr><td>Снежо́к</td><td><b>Снежку́</b></td></tr>"
              "<tr><td>Ды́мка</td><td><b>Ды́мке</b></td></tr><tr><td>Со́ня</td><td><b>Со́не</b></td></tr></table>")
REGEL_CHTO = ("<p><b>люби́ть что?</b> Akkusativ: weibliche Wörter auf -а bekommen <b>-у</b> (ры́ба → ры́бу); мя́со, паште́т und корм bleiben gleich.</p>")
REGEL_KTO = ("<p><b>у кого́?</b> Genitiv: <b>У Снежка́ голубы́е глаза́.</b> – Sneschok hat blaue Augen. Die Augen stehen im Nominativ.</p>")


def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


UEBUNGEN = [
    dict(id="kto", titel="Wer ist wer?", zeichen="🐈", art="luecke", regel=REGEL_KTO, runde=7, aufgaben=[
        _l("Ры́жий кот на ковре́ — э́то …", "Der rote Kater auf dem Teppich ist Ryschik.", "Ры́жик", "э́то + Nominativ: wer ist es?", ("Пушо́к", "Puschok", "Puschok ist hell und flauschig."), ("Ры́жика", "den Ryschik (Akkusativ)", "Nach э́то steht der Nominativ."), blick="ryzhik"),
        _l("Бе́лый кот в корзи́не — э́то …", "Der weiße Kater im Korb ist Sneschok.", "Снежо́к", "снег – Schnee: Sneschok ist weiß.", ("Уголёк", "Ugoljok", "у́голь ist Kohle: schwarz."), ("Снежка́", "den Sneschok", "Nach э́то steht der Nominativ."), blick="snezhok"),
        _l("У … голубы́е глаза́.", "Sneschok hat blaue Augen.", "Снежка́", "у + Genitiv: Снежо́к → Снежка́.", ("Снежо́к", "Sneschok (Grundform)", "Nach у steht der Genitiv."), ("Снежку́", "dem Sneschok", "Das ist der Dativ. у verlangt den Genitiv."), blick="snezhok"),
        _l("Чёрный кот на шкафу́ — э́то …", "Der schwarze Kater auf dem Schrank ist Ugoljok.", "Уголёк", "Nominativ nach э́то.", ("Баро́н", "Baron", "Baron ist schwarz-weiß."), ("Уголька́", "den Ugoljok", "Nach э́то steht der Nominativ."), blick="ugolyok"),
        _l("У … бинт на ла́пе.", "Murka hat einen Verband an der Pfote.", "Му́рки", "у + Genitiv: Му́рка → Му́рки (nach к steht -и, nicht -ы).", ("Му́рка", "Murka (Grundform)", "Nach у steht der Genitiv."), ("Му́рке", "der Murka", "Das ist der Dativ. у verlangt den Genitiv."), blick="murka"),
        _l("Се́рая ко́шка на трубе́ — э́то …", "Die graue Katze auf dem Rohr ist Dymka.", "Ды́мка", "дым – Rauch: grau.", ("Со́ня", "Sonja", "Sonja schläft unten auf dem Kissen."), ("Ды́мку", "die Dymka", "Nach э́то steht der Nominativ."), blick="dymka"),
        _l("Полоса́тый кот у ми́ски — э́то …", "Der getigerte Kater am Napf ist Tischka.", "Ти́шка", "полоса́тый – gestreift.", ("Му́рка", "Murka", "Murka ist dreifarbig und liegt in der Krankenecke."), ("Ти́шки", "von Tischka", "Nach э́то steht der Nominativ."), blick="tishka"),
    ]),
    dict(id="eda", titel="Wer frisst was?", zeichen="🐟", art="luecke", regel=REGEL_CHTO, runde=7, aufgaben=[
        _l("Ры́жик лю́бит …", "Ryschik mag Fisch.", "ры́бу", "Was? Akkusativ: ры́ба → ры́бу.", ("ры́ба", "der Fisch (Grundform)", "Nach люби́ть steht der Akkusativ."), ("ры́бы", "des Fisches", "Das ist der Genitiv."), blick="ryba"),
        _l("Снежо́к лю́бит …", "Sneschok mag Huhn.", "ку́рицу", "ку́рица → ку́рицу: Akkusativ, weibliches -а wird -у.", ("ку́рица", "das Huhn (Grundform)", "Nach люби́ть steht der Akkusativ."), ("ку́рицей", "mit dem Huhn", "Das ist der Instrumental."), blick="snezhok"),
        _l("Му́рка ест то́лько …", "Murka frisst nur Brei.", "ка́шу", "Was isst sie? Akkusativ: ка́ша → ка́шу.", ("ка́ша", "der Brei (Grundform)", "Nach есть (essen) steht der Akkusativ."), ("ка́ше", "dem Brei", "Das ist Dativ oder Präpositiv."), blick="kasha"),
        _l("Уголёк о́чень лю́бит …", "Ugoljok mag sehr gern Fleisch.", "мя́со", "Sächlich: Akkusativ wie Nominativ.", ("мя́са", "des Fleisches", "Das ist der Genitiv."), ("мя́сом", "mit Fleisch", "Das ist der Instrumental.")),
        _l("Со́ня ест …", "Sonja frisst Pastete.", "паште́т", "Männlich und unbelebt: Akkusativ wie Nominativ.", ("паште́та", "der Pastete", "Unbelebtes ändert sich im Akkusativ nicht."), ("паште́ту", "der Pastete (Dativ)", "Gefragt ist „was?“, nicht „wem?“."), blick="sonya"),
        _l("Ды́мка лю́бит сухо́й …", "Dymka mag Trockenfutter.", "корм", "сухо́й корм: männlich, unbelebt.", ("ко́рма", "des Futters", "Das ist der Genitiv."), ("ко́рмом", "mit dem Futter", "Das ist der Instrumental."), blick="korm"),
        _l("Баро́н ест …", "Baron frisst alles.", "всё", "всё – alles.", ("все", "alle (Personen)", "все meint mehrere Leute; hier: alles."), ("всех", "alle (Akkusativ, Lebewesen)", "Er frisst Dinge, keine Leute."), blick="baron"),
    ]),
    dict(id="miski", titel="Näpfe verteilen", zeichen="🥣", art="bauen", runde=7, regel=REGEL_KOMU, aufgaben=[
        dict(ru="Дай ми́ску Ры́жику.", de="Gib Ryschik den Napf.", dazu=["Ры́жика"], namen=["Ры́жику"], auch=["Дай Ры́жику ми́ску."], erkl="Ры́жику – Dativ, denn wem? ми́ску – Akkusativ, denn was?"),
        dict(ru="Дай ры́бу Снежку́.", de="Gib Sneschok den Fisch.", dazu=["Снежо́к"], namen=["Снежку́"], auch=["Дай Снежку́ ры́бу."], erkl="Снежку́ – Dativ; das о fällt aus."),
        dict(ru="Нале́йте Ды́мке воды́.", de="Gießen Sie Dymka Wasser ein.", dazu=["Ды́мку"], namen=["Ды́мке"], auch=["Нале́йте воды́ Ды́мке."], erkl="Ды́мке – Dativ: -а → -е. воды́ – etwas Wasser (Genitiv)."),
        dict(ru="Му́рке нужна́ ка́ша.", de="Murka braucht Brei.", dazu=["ну́жен"], namen=["Му́рке"], auch=["Ка́ша нужна́ Му́рке."], erkl="Му́рке – Dativ; нужна́ richtet sich nach ка́ша."),
        dict(ru="Со́не нра́вится поду́шка.", de="Sonja gefällt das Kissen.", dazu=["Со́ню"], namen=["Со́не"], auch=["Поду́шка нра́вится Со́не."], erkl="Со́не – Dativ, denn wem gefällt es?"),
        dict(ru="Гали́на даёт корм кота́м.", de="Galina gibt den Katzen Futter.", dazu=["коты́"], namen=["Гали́на"], auch=["Гали́на даёт кота́м корм.", "Гали́на кота́м даёт корм."], erkl="кота́м – Dativ Mehrzahl, denn wem?"),
        dict(ru="Баро́ну всегда́ ма́ло.", de="Baron ist es immer zu wenig.", dazu=["Баро́н"], namen=["Баро́ну"], auch=["Всегда́ Баро́ну ма́ло."], erkl="Баро́ну – Dativ: ihm ist es wenig."),
    ]),
    dict(id="anketa", titel="Der Fragebogen", zeichen="📝", art="paare", runde=3,
         regel="<p>Fragen und Antworten aus dem Fragebogen. Tippe links eine russische Zeile und rechts die passende deutsche an.</p>", aufgaben=[
        dict(titel="Fragen", paare=[["Как вас зову́т?", "Wie heißen Sie?"], ["Ско́лько вам лет?", "Wie alt sind Sie?"], ["Где вы живёте?", "Wo wohnen Sie?"], ["У вас есть де́ти?", "Haben Sie Kinder?"], ["Почему́ вы хоти́те кота́?", "Warum wollen Sie eine Katze?"]]),
        dict(titel="Antworten", paare=[["Меня́ зову́т О́льга.", "Ich heiße Olga."], ["Мне три́дцать лет.", "Ich bin dreißig."], ["Я живу́ в Петербу́рге.", "Ich wohne in Petersburg."], ["У меня́ нет дете́й.", "Ich habe keine Kinder."], ["Я люблю́ живо́тных.", "Ich mag Tiere."]]),
        dict(titel="Fell und Farbe", paare=[["ры́жий", "rot (Fell)"], ["се́рый", "grau"], ["бе́лый", "weiß"], ["чёрный", "schwarz"], ["полоса́тый", "getigert"], ["пуши́стый", "flauschig"]]),
    ]),
]
