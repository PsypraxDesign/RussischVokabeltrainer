"""Wörterbuch, Eremitage. ' nach dem Vokal = Betonung."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = """
блудный|блу'дный|verloren, verschwenderisch|Adjektiv m – Блу'дный сын = der verlorene Sohn
богатым|бога'тый|reich|Adjektiv, Instrumental – стать бога'тым
больших|большо'й|groß|Adjektiv, Genitiv Pl.
бурная|бу'рный|stürmisch|Adjektiv f
бурное|бу'рный|stürmisch|Adjektiv n
бурю|бу'ря|der Sturm|Nomen f, Akkusativ Sg.
вазой|ва'за|die Vase|Nomen f, Instrumental Sg.
вернулся|верну'ться|zurückkehren|Verb, Vergangenheit, он
вид|вид|der Anblick, die Aussicht|Nomen m, Nominativ Sg.
голодал|голода'ть|hungern|Verb, Vergangenheit, он
голодать|голода'ть|hungern|Verb, Grundform
гоцковский|Гоцко'вский|Gotzkowsky (Berliner Kaufmann)|Name, Nominativ
дама|да'ма|die Dame|Nomen f, Nominativ Sg.
джеймс|Джеймс|James|Name
екатерины|Екатери'на|Katharina|Name, Genitiv
елизаветы|Елизаве'та|Elisabeth|Name, Genitiv
заводят|заводи'ть|aufziehen (Uhr)|Verb, они' заво'дят – man zieht auf
заднем|за'дний|hinterer|Adjektiv m, Präpositiv – на за'днем пла'не = im Hintergrund
заказал|заказа'ть|bestellen, in Auftrag geben|Verb, Vergangenheit, он
заказали|заказа'ть|bestellen|Verb, Vergangenheit, Pl.
знаменитые|знамени'тый|berühmt|Adjektiv, Pl.
истратил|истра'тить|ausgeben, verbrauchen|Verb, Vergangenheit, он
картин|карти'на|das Gemälde|Nomen f, Genitiv Pl.
кокс|Кокс|Cox (englischer Uhrmacher)|Name
коленях|коле'но|das Knie|Nomen n, Präpositiv Pl. – на коле'нях = auf Knien
коллекция|колле'кция|die Sammlung|Nomen f, Nominativ Sg.
колонну|коло'нна|die Säule|Nomen f, Akkusativ Sg.
кораблю|кора'бль|das Schiff|Nomen m, Dativ Sg.
корабля|кора'бль|das Schiff|Nomen m, Genitiv Sg.
король|коро'ль|der König|Nomen m, Nominativ Sg.
короля|коро'ль|der König|Nomen m, Genitiv Sg.
ку-ка-реку|ку-ка-реку'|kikeriki|Lautwort
левый|ле'вый|linker|Adjektiv m
миллиона|миллио'н|die Million|Nomen m, Genitiv Sg.
младший|мла'дший|jüngerer|Adjektiv m
мотивам|моти'в|das Motiv|Nomen m, Dativ Pl. – по моти'вам = nach Motiven von
музеев|музе'й|das Museum|Nomen m, Genitiv Pl.
настоящие|настоя'щий|echt|Adjektiv, Pl.
натюрморте|натюрмо'рт|das Stillleben|Nomen m, Präpositiv Sg.
началось|нача'ться|beginnen|Verb, Vergangenheit, оно'
овец|овца'|das Schaf|Nomen f, Genitiv/Akkusativ Pl.
овцы|овца'|das Schaf|Nomen f, Nominativ Pl.
опишем|описа'ть|beschreiben|Verb, мы опи'шем
оригинал|оригина'л|das Original|Nomen m, Nominativ Sg.
отцом|оте'ц|der Vater|Nomen m, Instrumental Sg. – пе'ред отцо'м
павлин|павли'н|der Pfau|Nomen m, Nominativ Sg.
павлина|павли'н|der Pfau|Nomen m, Genitiv/Akkusativ Sg.
пастух|пасту'х|der Hirte|Nomen m, Nominativ Sg.
пастуха|пасту'х|der Hirte|Nomen m, Genitiv/Akkusativ Sg.
пастуху|пасту'х|der Hirte|Nomen m, Dativ Sg.
пейзаж|пейза'ж|die Landschaft (Bild)|Nomen m, Nominativ/Akkusativ Sg.
пейзаже|пейза'ж|die Landschaft (Bild)|Nomen m, Präpositiv Sg.
переднем|пере'дний|vorderer|Adjektiv m, Präpositiv – на пере'днем пла'не = im Vordergrund
передний|пере'дний|vorderer|Adjektiv m, Nominativ
петуха|пету'х|der Hahn|Nomen m, Genitiv/Akkusativ Sg.
плана|план|der Plan|Nomen m, Genitiv Sg.
повернула|поверну'ть|drehen, wenden|Verb, Vergangenheit, она'
поднимаемся|поднима'ться|hinaufgehen|Verb, мы поднима'емся
посиди|посиде'ть|ein Weilchen sitzen|Verb, Befehlsform (du)
потемкин|Потёмкин|Potjomkin|Familienname
приехало|прие'хать|ankommen (mit Fahrzeug)|Verb, Vergangenheit, оно' – bei Zahlen
прошлом|про'шлый|vergangen, letzter|Adjektiv, Präpositiv – в про'шлом году' = letztes Jahr
раскрывает|раскрыва'ть|öffnen, ausbreiten|Verb, он раскрыва'ет
рембрандт|Ре'мбрандт|Rembrandt|Name
рембрандта|Ре'мбрандт|Rembrandt|Name, Genitiv
решил|реши'ть|beschließen|Verb, Vergangenheit, он
ругает|руга'ть|schimpfen|Verb, он руга'ет
самых|са'мый|der meiste; -ste|Pronomen, Genitiv Pl. – са'мых больши'х = der größten
светлана|Светла'на|Swetlana|Name
сдает|сдава'ть|abgeben|Verb, он сдаёт
сдай|сдать|abgeben|Verb, Befehlsform (du)
сдачу|сда'ча|das Wechselgeld|Nomen f, Akkusativ Sg.
сдают|сдава'ть|abgeben|Verb, они' сдаю'т – man gibt ab
сияет|сия'ть|strahlen|Verb, она' сия'ет
смотрительница|смотри'тельница|die Aufseherin|Nomen f, Nominativ Sg.
смотрительницы|смотри'тельница|die Aufseherin|Nomen f, Genitiv Sg.
собирал|собира'ть|sammeln|Verb, Vergangenheit, он
собрал|собра'ть|zusammentragen|Verb, Vergangenheit (vollendet), он
сове|сова'|die Eule|Nomen f, Dativ Sg.
сову|сова'|die Eule|Nomen f, Akkusativ Sg.
спокойная|споко'йный|ruhig|Adjektiv f
спокойный|споко'йный|ruhig|Adjektiv m
статуя|ста'туя|die Statue|Nomen f, Nominativ Sg.
страшная|стра'шный|unheimlich, schrecklich|Adjektiv f
ступень|ступе'нь|die Stufe|Nomen f, Nominativ Sg.
темная|тёмный|dunkel|Adjektiv f
трогаю|тро'гать|berühren|Verb, я тро'гаю
упадешь|упа'сть|fallen|Verb, ты упадёшь
фридрих|Фри'дрих|Friedrich|Name
фридриха|Фри'дрих|Friedrich|Name, Genitiv
хвосте|хвост|der Schwanz|Nomen m, Präpositiv Sg.
центра|центр|die Mitte|Nomen m, Genitiv Sg.
циферблат|цифербла'т|das Zifferblatt|Nomen m, Nominativ Sg.
шляпке|шля'пка|der Hut (eines Pilzes)|Nomen f, Präpositiv Sg.
штора|што'ра|der Vorhang|Nomen f, Nominativ Sg.
экспонатов|экспона'т|das Ausstellungsstück|Nomen m, Genitiv Pl.
эрмитажным|эрмита'жный|zur Eremitage gehörend|Adjektiv, Dativ Pl.
"""

EINTRAEGE = {}
for zeile in _ROH.strip().split("\n"):
    form, grund, de, art = zeile.split("|")
    EINTRAEGE[form] = (_b(grund), de, _b(art))
