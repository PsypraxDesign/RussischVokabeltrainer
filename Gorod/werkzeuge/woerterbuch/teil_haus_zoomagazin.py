"""Wörterbuch, Zoofachgeschäft. ' nach dem Vokal = Betonung."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = """
аквариумный|аква'риумный|Aquarien-|Adjektiv m
аквариумы|аква'риум|das Aquarium|Nomen m, Nominativ/Akkusativ Pl.
бегает|бе'гать|laufen, rennen|Verb, он бе'гает
берут|брать|nehmen|Verb, они' беру'т
вольер|волье'р|das Gehege|Nomen m, Nominativ Sg.
вольере|волье'р|das Gehege|Nomen m, Präpositiv Sg.
вытрите|вы'тереть|abwischen, abtreten|Verb, Befehlsform (Sie)
гав-гав|гав-гав|wau wau|Lautwort
гладит|гла'дить|streicheln|Verb, она' гла'дит
грызет|грызть|nagen|Verb, он грызёт
давать|дава'ть|geben|Verb, Grundform
жердочка|жёрдочка|die Sitzstange|Nomen f, Nominativ Sg.
жердочке|жёрдочка|die Sitzstange|Nomen f, Präpositiv Sg.
жердочку|жёрдочка|die Sitzstange|Nomen f, Akkusativ Sg.
заплати|заплати'ть|bezahlen|Verb, Befehlsform
зверьки|зверёк|das Tierchen|Nomen m, Nominativ Pl.
зоомагазин|зоомагази'н|das Zoofachgeschäft|Nomen m, Akkusativ Sg.
зоомагазине|зоомагази'н|das Zoofachgeschäft|Nomen m, Präpositiv Sg.
игрушечная|игру'шечный|Spielzeug-|Adjektiv f
игрушка-косточка|игру'шка-ко'сточка|der Spielknochen|Nomen f, Nominativ Sg.
именем|и'мя|der Name|Nomen n, Instrumental Sg.
ква-ква|ква-ква|quak|Lautwort
кеши|Ке'ша|Kescha|Name, Genitiv
коготь|ко'готь|die Kralle|Nomen m, Nominativ Sg.
когтеточка|когтето'чка|der Kratzbaum|Nomen f, Nominativ Sg.
когтеточку|когтето'чка|der Kratzbaum|Nomen f, Akkusativ Sg.
когти|ко'готь|die Kralle|Nomen m, Akkusativ Pl.
колесе|колесо'|das Rad|Nomen n, Präpositiv Sg.
колокольчик|колоко'льчик|das Glöckchen|Nomen m, Nominativ Sg.
консервы|консе'рвы|die Dosen, Konserven|Nomen (Pl.)
кормим|корми'ть|füttern|Verb, мы ко'рмим
кормушке|корму'шка|der Futternapf|Nomen f, Präpositiv Sg.
кормят|корми'ть|füttern|Verb, они' ко'рмят
косточку|ко'сточка|das Knöchelchen|Nomen f, Akkusativ Sg.
кошке|ко'шка|die Katze|Nomen f, Dativ Sg.
кошки|ко'шка|die Katze|Nomen f, Genitiv Sg.
красавица|краса'вица|die Schöne|Nomen f, Nominativ Sg.
кролик|кро'лик|das Kaninchen|Nomen m, Nominativ Sg.
кролика|кро'лик|das Kaninchen|Nomen m, Akkusativ/Genitiv Sg.
кролики|кро'лик|das Kaninchen|Nomen m, Nominativ Pl.
кролику|кро'лик|das Kaninchen|Nomen m, Dativ Sg.
крючках|крючо'к|der Haken|Nomen m, Präpositiv Pl.
крючки|крючо'к|der Haken|Nomen m, Nominativ Pl.
ку-ка-ре-ку|ку-ка-ре-ку'|kikeriki|Lautwort
купит|купи'ть|kaufen|Verb, она' ку'пит (Zukunft)
лает|ла'ять|bellen|Verb, он ла'ет
лакомств|ла'комство|das Leckerli|Nomen n, Genitiv Pl.
лакомства|ла'комство|das Leckerli|Nomen n, Nominativ/Akkusativ Pl.
лежанка|лежа'нка|das Körbchen, der Schlafplatz|Nomen f, Nominativ Sg.
лежанке|лежа'нка|das Körbchen, der Schlafplatz|Nomen f, Präpositiv Sg.
лежанку|лежа'нка|das Körbchen, der Schlafplatz|Nomen f, Akkusativ Sg.
ленивый|лени'вый|faul|Adjektiv m
лотка|лото'к|das Katzenklo|Nomen m, Genitiv Sg.
лоток|лото'к|das Katzenklo|Nomen m, Nominativ/Akkusativ Sg.
миски|ми'ска|der Napf|Nomen f, Genitiv Sg.
морская|морско'й|Meer-|Adjektiv f
морские|морско'й|Meer-|Adjektiv Pl.
морским|морско'й|Meer-|Adjektiv, Dativ Pl.
морских|морско'й|Meer-|Adjektiv, Genitiv/Akkusativ Pl.
мур-р-р|мур-р-р|schnurr|Lautwort
муся|Му'ся|Musja|Name der Katze
мышью|мышь|die Maus|Nomen f, Instrumental Sg.
мяукает|мяу'кать|miauen|Verb, она' мяу'кает
накорми|накорми'ть|füttern|Verb, Befehlsform
опилки|опи'лки|die Sägespäne, Einstreu|Nomen (Pl.)
ошейник|оше'йник|das Halsband|Nomen m, Nominativ/Akkusativ Sg.
парой|па'ра|das Paar|Nomen f, Instrumental Sg.
переноска|перено'ска|die Transportbox|Nomen f, Nominativ Sg.
переноске|перено'ска|die Transportbox|Nomen f, Präpositiv Sg.
пес|пёс|der Hund|Nomen m, Nominativ Sg.
пи-пи|пи-пи|piep|Lautwort
питомец|пито'мец|das Haustier|Nomen m, Nominativ Sg.
пищит|пища'ть|fiepen|Verb, она' пищи'т
плати|плати'ть|zahlen|Verb, Befehlsform
платите|плати'ть|zahlen|Verb, Befehlsform (Sie)
платят|плати'ть|zahlen|Verb, они' пла'тят
поводке|поводо'к|die Leine|Nomen m, Präpositiv Sg.
поводки|поводо'к|die Leine|Nomen m, Nominativ Pl.
поводок|поводо'к|die Leine|Nomen m, Nominativ/Akkusativ Sg.
подожду|подожда'ть|warten|Verb, я подожду' (Zukunft)
поилка|пои'лка|die Trinkflasche (Tränke)|Nomen f, Nominativ Sg.
поилке|пои'лка|die Trinkflasche (Tränke)|Nomen f, Präpositiv Sg.
поилку|пои'лка|die Trinkflasche (Tränke)|Nomen f, Akkusativ Sg.
покупаем|покупа'ть|kaufen|Verb, мы покупа'ем
покупайте|покупа'ть|kaufen|Verb, Befehlsform (Sie)
покупать|покупа'ть|kaufen|Verb, Grundform
помните|по'мнить|sich erinnern, denken an|Verb, Befehlsform (Sie)
попугаю|попуга'й|der Papagei|Nomen m, Dativ Sg.
приготовлю|пригото'вить|vorbereiten|Verb, я пригото'влю (Zukunft)
примерь|приме'рить|anprobieren|Verb, Befehlsform
приют|прию'т|das Tierheim, die Zuflucht|Nomen m, Akkusativ Sg.
приюта|прию'т|das Tierheim, die Zuflucht|Nomen m, Genitiv Sg.
продается|продава'ться|verkauft werden|Verb, он продаётся
роет|рыть|wühlen, graben|Verb, он ро'ет
рыбка|ры'бка|das Fischlein|Nomen f, Nominativ Sg.
рыбкой|ры'бка|das Fischlein|Nomen f, Instrumental Sg.
рыбку|ры'бка|das Fischlein|Nomen f, Akkusativ Sg.
салатом|сала'т|der Salat|Nomen m, Instrumental Sg.
свинка|сви'нка|das Schweinchen|Nomen f, Nominativ Sg.
свинкам|сви'нка|das Schweinchen|Nomen f, Dativ Pl.
свинке|сви'нка|das Schweinchen|Nomen f, Dativ Sg.
свинки|сви'нка|das Schweinchen|Nomen f, Nominativ Pl.
свинок|сви'нка|das Schweinchen|Nomen f, Genitiv/Akkusativ Pl.
свое|свой|sein, eigen|Possessivpronomen n
сена|се'но|das Heu|Nomen n, Genitiv Sg.
сено|се'но|das Heu|Nomen n, Nominativ Sg.
сеном|се'но|das Heu|Nomen n, Instrumental Sg.
собаке|соба'ка|der Hund|Nomen f, Dativ Sg.
собаки|соба'ка|der Hund|Nomen f, Genitiv Sg.
собаку|соба'ка|der Hund|Nomen f, Akkusativ Sg.
террариум|терра'риум|das Terrarium|Nomen m, Nominativ Sg.
террариуме|терра'риум|das Terrarium|Nomen m, Präpositiv Sg.
точит|точи'ть|wetzen, schärfen|Verb, она' то'чит
тс-с|тс-с|pst!|Ausruf
тумбе|ту'мба|der Untertisch, Sockel|Nomen f, Präpositiv Sg.
ха-ха-ха|ха-ха-ха|hahaha|Lautwort
хомяк|хомя'к|der Hamster|Nomen m, Nominativ Sg.
хомяка|хомя'к|der Hamster|Nomen m, Akkusativ/Genitiv Sg.
хомяков|хомя'к|der Hamster|Nomen m, Genitiv Pl.
хомяком|хомя'к|der Hamster|Nomen m, Instrumental Sg.
хомяку|хомя'к|der Hamster|Nomen m, Dativ Sg.
хрум-хрум|хрум-хрум|knusper, knusper|Lautwort
черепаха|черепа'ха|die Schildkröte|Nomen f, Nominativ Sg.
черепахе|черепа'ха|die Schildkröte|Nomen f, Dativ Sg.
черепахи|черепа'ха|die Schildkröte|Nomen f, Genitiv Sg.
черепаху|черепа'ха|die Schildkröte|Nomen f, Akkusativ Sg.
чешем|чеса'ть|kämmen, bürsten|Verb, мы че'шем
щенок|щено'к|der Welpe|Nomen m, Nominativ Sg.
"""

EINTRAEGE = {}
for _z in _ROH.strip().splitlines():
    _k, *_v = _z.split("|")
    EINTRAEGE[_k] = tuple(_b(x) for x in _v)
EINTRAEGE['кошкой'] = tuple(_b(x) for x in ("ко'шка", 'die Katze', 'Nomen f, Instrumental Sg.'))
