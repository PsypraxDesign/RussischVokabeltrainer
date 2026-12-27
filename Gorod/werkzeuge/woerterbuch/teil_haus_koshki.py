"""Wörterbuch, Katzenkeller der Eremitage. ' nach dem Vokal = Betonung."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = """
банках|ба'нка|die Dose|Nomen f, Präpositiv Pl.
барон|Баро'н|Baron (Katername)|Name, Nominativ
барона|Баро'н|Baron (Katername)|Name, Genitiv/Akkusativ
барону|Баро'н|Baron (Katername)|Name, Dativ
блокаде|блока'да|die Blockade, Belagerung|Nomen f, Präpositiv Sg.
более|бо'лее|mehr|Adverb – бо'лее чем = mehr als
больных|больно'й|krank; der Kranke|Genitiv Pl.
василиса|Васили'са|Wassilissa|Name
велела|веле'ть|befehlen, anordnen|Verb, Vergangenheit, она'
вентиль|ве'нтиль|das Ventil|Nomen m, Nominativ Sg.
весну|весна'|der Frühling|Nomen f, Akkusativ Sg. – ка'ждую весну' = jeden Frühling
волонтер|волонтёр|der freiwillige Helfer|Nomen m, Nominativ Sg.
волонтерам|волонтёр|der freiwillige Helfer|Nomen m, Dativ Pl.
волонтерка|волонтёрка|die freiwillige Helferin|Nomen f, Nominativ Sg.
волонтеры|волонтёр|der freiwillige Helfer|Nomen m, Nominativ Pl.
галина|Гали'на|Galina|Name
голодали|голода'ть|hungern|Verb, Vergangenheit, Pl.
дворцом|дворе'ц|der Palast|Nomen m, Instrumental Sg. – под дворцо'м
денис|Дени'с|Denis|Name
дениса|Дени'с|Denis|Name, Genitiv
дешевые|дешёвый|billig|Adjektiv, Pl.
дымка|Ды'мка|Dymka (Katzenname)|Name, Nominativ
дымке|Ды'мка|Dymka (Katzenname)|Name, Dativ
дымку|Ды'мка|Dymka (Katzenname)|Name, Akkusativ
елизавета|Елизаве'та|Elisabeth|Name
елисей|Елисе'й|Jelissej|Name
живете|жить|leben, wohnen|Verb, вы живёте
живу|жить|leben, wohnen|Verb, я живу'
заполнить|запо'лнить|ausfüllen|Verb, Grundform
заполняйте|заполня'ть|ausfüllen|Verb, Befehlsform (Sie)
зимним|зи'мний|Winter-|Adjektiv m, Instrumental Sg. – Зи'мний дворе'ц = Winterpalast
зоопарке|зоопа'рк|der Zoo|Nomen m, Präpositiv Sg.
игрушку|игру'шка|das Spielzeug|Nomen f, Akkusativ Sg.
именами|и'мя|der Name|Nomen n, Instrumental Pl.
казанские|каза'нский|aus Kasan, Kasaner|Adjektiv, Pl.
кладбище|кла'дбище|der Friedhof|Nomen n, Nominativ/Akkusativ Sg.
клубком|клубо'к|das Knäuel|Nomen m, Instrumental Sg.
клубок|клубо'к|das Knäuel|Nomen m, Nominativ Sg.
комнатные|ко'мнатный|Zimmer-|Adjektiv, Pl.
корма|корм|das Futter|Nomen m, Genitiv Sg.
кормом|корм|das Futter|Nomen m, Instrumental Sg.
котам|кот|der Kater|Nomen m, Dativ Pl.
котов|кот|der Kater|Nomen m, Genitiv/Akkusativ Pl.
кошачья|коша'чий|Katzen-|Adjektiv f
кошкин|ко'шкин|der Katze gehörend, Katzen-|besitzanzeigend – Ко'шкин дом = Katzenhaus
крыс|кры'са|die Ratte|Nomen f, Genitiv Pl.
крысе|кры'са|die Ratte|Nomen f, Dativ Sg.
крысы|кры'са|die Ratte|Nomen f, Nominativ Pl.
курицей|ку'рица|das Huhn|Nomen f, Instrumental Sg.
курицу|ку'рица|das Huhn|Nomen f, Akkusativ Sg.
лапе|ла'па|die Pfote|Nomen f, Präpositiv Sg.
легенде|леге'нда|die Legende|Nomen f, Dativ Sg. – по леге'нде = der Legende nach
ловили|лови'ть|fangen|Verb, Vergangenheit, Pl.
лотке|лото'к|das Katzenklo, die Schale|Nomen m, Präpositiv Sg.
малой|ма'лый|klein|Adjektiv f, Präpositiv – Ма'лая Садо'вая (Straßenname)
мешайте|меша'ть|rühren; stören|Verb, Befehlsform (Sie)
мисок|ми'ска|der Napf|Nomen f, Genitiv Pl.
мур-р|мур|schnurr|Lautwort
мурка|Му'рка|Murka (Katzenname)|Name, Nominativ
мурке|Му'рка|Murka (Katzenname)|Name, Dativ
мурки|Му'рка|Murka (Katzenname)|Name, Genitiv
мурку|Му'рка|Murka (Katzenname)|Name, Akkusativ
небольшой|небольшо'й|klein, nicht groß|Adjektiv m
некоторые|не'который|mancher|Pronomen, Pl.
одеяле|одея'ло|die Decke|Nomen n, Präpositiv Sg.
ольге|О'льга|Olga|Name, Dativ
особый|осо'бый|besonderer|Adjektiv m
открывают|открыва'ть|öffnen|Verb, они' открыва'ют
отмечали|отмеча'ть|feiern, begehen|Verb, Vergangenheit, Pl.
отнесут|отнести'|hintragen, wegbringen|Verb, они' отнесу'т
охотились|охо'титься|jagen|Verb, Vergangenheit, Pl.
охотятся|охо'титься|jagen|Verb, они' охо'тятся
памятники|па'мятник|das Denkmal|Nomen m, Nominativ Pl.
паштет|паште'т|die Pastete|Nomen m, Nominativ/Akkusativ Sg.
паштета|паште'т|die Pastete|Nomen m, Genitiv Sg.
паштету|паште'т|die Pastete|Nomen m, Dativ Sg.
перекус|переку'с|der Imbiss|Nomen m, Nominativ Sg.
переноску|перено'ска|die Transportbox|Nomen f, Akkusativ Sg.
поговорим|поговори'ть|reden, sich unterhalten|Verb, мы поговори'м
подвалах|подва'л|der Keller|Nomen m, Präpositiv Pl.
подвалы|подва'л|der Keller|Nomen m, Akkusativ Pl.
подушках|поду'шка|das Kissen|Nomen f, Präpositiv Pl.
покоях|поко'и|die Gemächer|Nomen (Pl.), Präpositiv
полосатый|полоса'тый|gestreift, getigert|Adjektiv m
помощники|помо'щник|der Helfer|Nomen m, Nominativ Pl.
портили|по'ртить|verderben|Verb, Vergangenheit, Pl.
поют|петь|singen|Verb, они' пою'т
предание|преда'ние|die Überlieferung|Nomen n, Nominativ Sg.
привез|привезти'|mitbringen, herbringen (mit Fahrzeug)|Verb, Vergangenheit, он привёз
привезли|привезти'|mitbringen, herbringen|Verb, Vergangenheit, Pl.
привезти|привезти'|mitbringen, herbringen|Verb, Grundform
придворные|придво'рный|Hof-, zum Hof gehörend|Adjektiv, Pl.
приносят|приноси'ть|bringen|Verb, они' прино'сят
прислали|присла'ть|schicken, zusenden|Verb, Vergangenheit, Pl.
пришлет|присла'ть|schicken, zusenden|Verb, она' пришлёт
пришлите|присла'ть|schicken, zusenden|Verb, Befehlsform (Sie)
прячутся|пря'таться|sich verstecken|Verb, они' пря'чутся
пух|пух|der Flaum|Nomen m, Nominativ Sg.
пушистый|пуши'стый|flauschig|Adjektiv m
пушок|Пушо'к|Puschok (Katername)|Name, Nominativ
пятидесяти|пятьдеся'т|fünfzig|Zahlwort, Genitiv
распорядок|распоря'док|die Ordnung, der Ablauf|Nomen m – распоря'док дня = Tagesplan
рассказам|расска'з|die Erzählung|Nomen m, Dativ Pl. – по расска'зам = den Erzählungen nach
рассказывают|расска'зывать|erzählen|Verb, они' расска'зывают – man erzählt
рисунков|рису'нок|die Zeichnung|Nomen m, Genitiv Pl.
рисуют|рисова'ть|zeichnen, malen|Verb, они' рису'ют
рыжика|Ры'жик|Ryschik (Katername)|Name, Genitiv/Akkusativ
рыжику|Ры'жик|Ryschik (Katername)|Name, Dativ
садовой|садо'вый|Garten-|Adjektiv f – Ма'лая Садо'вая (Straßenname)
семидесяти|се'мьдесят|siebzig|Zahlwort, Genitiv
снежка|Снежо'к|Sneschok (Katername)|Name, Genitiv/Akkusativ
снежку|Снежо'к|Sneschok (Katername)|Name, Dativ
снежок|Снежо'к|Sneschok (Katername)|Name, Nominativ
собирает|собира'ть|sammeln|Verb, она' собира'ет
соне|Со'ня|Sonja (Katzenname)|Name, Dativ
соню|Со'ня|Sonja (Katzenname)|Name, Akkusativ
средам|среда'|der Mittwoch|Nomen f, Dativ Pl. – по среда'м = mittwochs
старше|ста'рше|älter|Steigerungsform von ста'рый – ста'рше восемна'дцати = über 18
табличках|табли'чка|das Schildchen|Nomen f, Präpositiv Pl.
теплых|тёплый|warm|Adjektiv, Präpositiv Pl.
тишка|Ти'шка|Tischka (Katername)|Name, Nominativ
тишки|Ти'шка|Tischka (Katername)|Name, Genitiv
точно|то'чно|genau|Adverb
трется|тере'ться|sich reiben|Verb, он трётся
трубах|труба'|das Rohr|Nomen f, Präpositiv Pl.
убирают|убира'ть|wegräumen, saubermachen|Verb, они' убира'ют
уголек|Уголёк|Ugoljok (Katername)|Name, Nominativ
уголька|Уголёк|Ugoljok (Katername)|Name, Genitiv/Akkusativ
циркачей|цирка'ч|der Zirkuskünstler|Nomen m, Genitiv Pl.
чип|чип|der Chip|Nomen m, Nominativ Sg.
числе|число'|die Zahl|Nomen n, Präpositiv Sg.
шваброй|шва'бра|der Wischmopp|Nomen f, Instrumental Sg.
эрмитаже|Эрмита'ж|die Eremitage|Nomen m, Präpositiv Sg.
эрмитажного|эрмита'жный|zur Eremitage gehörend|Adjektiv m, Genitiv
"""

EINTRAEGE = {}
for zeile in _ROH.strip().split("\n"):
    form, grund, de, art = zeile.split("|")
    EINTRAEGE[form] = (_b(grund), de, _b(art))
