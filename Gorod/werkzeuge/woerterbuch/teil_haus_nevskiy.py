"""Wörterbuch: Formen vom Newski-Prospekt (haus/nevskiy.py). ' = Betonung hinter dem Vokal. Spalten: Form | Grundform | Deutsch | Angabe."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = """
адмиралтейства|Адмиралте'йство|die Admiralität|Nomen n, Genitiv Sg.
адмиралтействе|Адмиралте'йство|die Admiralität|Nomen n, Präpositiv Sg.
адмиралтейство|Адмиралте'йство|die Admiralität|Nomen n, Nominativ Sg.
адмиралтейству|Адмиралте'йство|die Admiralität|Nomen n, Dativ Sg.
алексеевна|Алексе'евна|Alexejewna (Vatersname)|Name f, Nominativ
аничков|Ани'чков|Anitschkow- (Brücke)|Name, Adjektiv m
балкон|балко'н|der Balkon|Nomen m, Nominativ/Akkusativ Sg.
балконе|балко'н|der Balkon|Nomen m, Präpositiv Sg.
берегу|бе'рег|das Ufer|Nomen m, Präpositiv (на берегу')
болота|боло'то|der Sumpf|Nomen n, Nominativ Pl.
бронзовый|бро'нзовый|bronzen|Adjektiv m, Nominativ Sg.
бывают|быва'ть|es gibt, sie kommen vor|Verb (uv.), Präsens sie
верьте|ве'рить|glauben Sie!, trauen Sie!|Verb (uv.), Imperativ Sie
вокзалом|вокза'л|der Bahnhof|Nomen m, Instrumental Sg.
гоголь|Го'голь|Gogol (Dichter)|Name m, Nominativ
гоголю|Го'голь|Gogol (Dichter)|Name m, Dativ
голубями|го'лубь|die Taube|Nomen m, Instrumental Pl.
горы|гора'|der Berg|Nomen f, Nominativ Pl.
гостиный|Гости'ный двор|Gostiny Dwor (Kaufhaus, Kaufmannshof)|Adjektiv m, Nominativ/Akkusativ
грибоедова|Грибое'дов|Gribojedow (Dichter)|Name m, Genitiv
гуляйте|гуля'ть|spazieren Sie!|Verb (uv.), Imperativ Sie
другим|друго'й|anders|Adjektiv m, Instrumental Sg.
закопали|закопа'ть|sie vergruben|Verb (v.), Vergangenheit Pl.
зингер|Зи'нгер|Singer (Firma)|Name m, Nominativ
зингера|Зи'нгер|Singer (Firma)|Name m, Genitiv
издалека|издалека'|von Weitem|Adverb
кажется|каза'ться|es scheint|Verb (uv.), Präsens er/sie/es
каналу|кана'л|der Kanal|Nomen m, Dativ Sg.
катер|ка'тер|das Ausflugsboot|Nomen m, Nominativ/Akkusativ Sg.
катере|ка'тер|das Ausflugsboot|Nomen m, Präpositiv Sg.
кафа|кафе'|(diese Form gibt es nicht: кафе' bleibt unverändert)|-
кафу|кафе'|(diese Form gibt es nicht: кафе' bleibt unverändert)|-
километра|киломе'тр|der Kilometer|Nomen m, Genitiv Sg.
клодт|Клодт|Klodt (Bildhauer)|Name m, Nominativ
клодта|Клодт|Klodt (Bildhauer)|Name m, Genitiv
колес|колесо'|das Rad|Nomen n, Genitiv Pl.
колонн|коло'нна|die Säule|Nomen f, Genitiv Pl.
колоннами|коло'нна|die Säule|Nomen f, Instrumental Pl.
колоннах|коло'нна|die Säule|Nomen f, Präpositiv Pl.
компании|компа'ния|die Firma|Nomen f, Genitiv Sg.
коней|конь|das Pferd, das Ross|Nomen m, Genitiv/Akkusativ Pl.
конем|конь|das Pferd, das Ross|Nomen m, Instrumental Sg.
кони|конь|das Pferd, das Ross|Nomen m, Nominativ Pl.
конь|конь|das Pferd, das Ross|Nomen m, Nominativ Sg.
коня|конь|das Pferd, das Ross|Nomen m, Genitiv/Akkusativ Sg.
кошами|ко'шка|die Katze|Nomen f, Instrumental Pl.
красавицами|краса'вица|die Schöne|Nomen f, Instrumental Pl.
красавицей|краса'вица|die Schöne|Nomen f, Instrumental Sg.
купец|купе'ц|der Kaufmann|Nomen m, Nominativ Sg.
кутузов|Куту'зов|Kutusow (Feldherr)|Name m, Nominativ
кутузова|Куту'зов|Kutusow (Feldherr)|Name m, Genitiv
кутузову|Куту'зов|Kutusow (Feldherr)|Name m, Dativ
любил|люби'ть|er liebte|Verb (uv.), Vergangenheit m
медведями|медве'дь|der Bär|Nomen m, Instrumental Pl.
метр|метр|der Meter|Nomen m, Nominativ Sg.
метру|метр|der Meter|Nomen m, Dativ Sg.
мечта|мечта'|der Traum|Nomen f, Nominativ Sg.
мечтает|мечта'ть|er/sie träumt|Verb (uv.), Präsens er/sie
мечтой|мечта'|der Traum|Nomen f, Instrumental Sg.
монастырю|монасты'рь|das Kloster|Nomen m, Dativ Sg.
мороженых|моро'женое|das Speiseeis|Nomen n, Genitiv Pl.
моста|мост|die Brücke|Nomen m, Genitiv Sg.
мостами|мост|die Brücke|Nomen m, Instrumental Pl.
мосты|мост|die Brücke|Nomen m, Nominativ/Akkusativ Pl.
набережная|на'бережная|die Uferstraße|Nomen f (Adjektivform), Nominativ Sg.
невскому|Не'вский|Newski-|Adjektiv m, Dativ Sg.
недалеко|недалеко'|nicht weit|Adverb
ненадолго|ненадо'лго|für kurze Zeit|Adverb
остановка|остано'вка|die Haltestelle|Nomen f, Nominativ Sg.
остановке|остано'вка|die Haltestelle|Nomen f, Präpositiv Sg.
остановку|остано'вка|die Haltestelle|Nomen f, Akkusativ Sg.
пере
перейди|перейти'|geh hinüber!|Verb (v.), Imperativ du
перейдите|перейти'|gehen Sie hinüber!|Verb (v.), Imperativ Sie
переходит|переходи'ть|er/sie geht hinüber|Verb (uv.), Präsens er/sie
переходу|перехо'д|der Übergang|Nomen m, Dativ Sg.
петух|пету'х|der Hahn|Nomen m, Nominativ Sg.
пирогов|Пирого'в|Pirogow (Figur bei Gogol)|Name m, Nominativ
пискарев|Пискарёв|Piskarjow (Figur bei Gogol)|Name m, Nominativ
плывем|плыть|wir fahren (auf dem Wasser), schwimmen|Verb (uv.), Präsens wir
плыть|плыть|schwimmen, mit dem Schiff fahren|Verb (uv.), Infinitiv
поверните|поверну'ть|biegen Sie ab!|Verb (v.), Imperativ Sie
повернуть|поверну'ть|abbiegen|Verb (v.), Infinitiv
повесть|по'весть|die Erzählung|Nomen f, Nominativ Sg.
полетит|полете'ть|er/sie wird fliegen|Verb (v.), Zukunft er/sie
поручик|пору'чик|der Leutnant (historisch)|Nomen m, Nominativ Sg.
посидим|посиде'ть|wir setzen uns ein Weilchen|Verb (v.), Zukunft wir
похоронен|похорони'ть|begraben|Kurzform Partizip m
приди|прийти'|komm!|Verb (v.), Imperativ du
принадлежал|принадлежа'ть|er/es gehörte|Verb (uv.), Vergangenheit m
продавала|продава'ть|sie verkaufte|Verb (uv.), Vergangenheit f
происходит|происходи'ть|es geschieht|Verb (uv.), Präsens er/es
проспект|проспе'кт|der Prospekt, die Prachtstraße|Nomen m, Nominativ/Akkusativ Sg.
проспекта|проспе'кт|der Prospekt, die Prachtstraße|Nomen m, Genitiv Sg.
проспекте|проспе'кт|der Prospekt, die Prachtstraße|Nomen m, Präpositiv Sg.
проспекту|проспе'кт|der Prospekt, die Prachtstraße|Nomen m, Dativ Sg.
пустыня|пусты'ня|die Wüste|Nomen f, Nominativ Sg.
разбивается|разбива'ться|er/es zerbricht|Verb (uv.), Präsens er/es
разводные|разводно'й|zum Aufklappen (Brücke)|Adjektiv, Nominativ Pl.
разводят|разводи'ть|man öffnet (Brücken)|Verb (uv.), Präsens sie
сбывается|сбыва'ться|er/es erfüllt sich|Verb (uv.), Präsens er/es
свободен|свобо'дный|frei|Adjektiv, Kurzform m
севере|се'вер|der Norden|Nomen m, Präpositiv Sg.
скромный|скро'мный|bescheiden|Adjektiv m, Nominativ Sg.
скульптор|ску'льптор|der Bildhauer|Nomen m, Nominativ Sg.
снаружи|снару'жи|draußen, von außen|Adverb
собором|собо'р|die Kathedrale|Nomen m, Instrumental Sg.
собору|собо'р|die Kathedrale|Nomen m, Dativ Sg.
софья|Со'фья|Sofja (Vorname)|Name f, Nominativ
спали|спать|sie schliefen|Verb (uv.), Vergangenheit Pl.
спешат|спеши'ть|sie eilen; (Uhr) geht vor|Verb (uv.), Präsens sie
спроси|спроси'ть|frag!|Verb (v.), Imperativ du
спрятали|спря'тать|sie versteckten|Verb (v.), Vergangenheit Pl.
сравнивает|сра'внивать|er/sie vergleicht|Verb (uv.), Präsens er/sie
тридцатом|тридца'тый|der dreißigste|Ordnungszahl m, Präpositiv
троллейбус|тролле'йбус|der Obus|Nomen m, Nominativ/Akkusativ Sg.
троллейбуса|тролле'йбус|der Obus|Nomen m, Genitiv Sg.
троллейбусе|тролле'йбус|der Obus|Nomen m, Präpositiv Sg.
троллейбусом|тролле'йбус|der Obus|Nomen m, Instrumental Sg.
троллейбусы|тролле'йбус|der Obus|Nomen m, Nominativ Pl.
усмиряет|усмиря'ть|er/sie bändigt|Verb (uv.), Präsens er/sie
фирма|фи'рма|die Firma|Nomen f, Nominativ Sg.
фирме|фи'рма|die Firma|Nomen f, Dativ Sg.
фонаря|фона'рь|die Laterne|Nomen m, Genitiv Sg.
фонарям|фона'рь|die Laterne|Nomen m, Dativ Pl.
фонтанка|Фонта'нка|die Fontanka (Fluss)|Name f, Nominativ
фонтанке|Фонта'нка|die Fontanka (Fluss)|Name f, Dativ/Präpositiv
художник|худо'жник|der Maler, Künstler|Nomen m, Nominativ Sg.
художника|худо'жник|der Maler, Künstler|Nomen m, Genitiv Sg.
цирку|цирк|der Zirkus|Nomen m, Dativ Sg.
чему|что|was|Fragewort, Dativ
шаром|шар|die Kugel|Nomen m, Instrumental Sg.
швейные|шве'йный|Näh-|Adjektiv, Akkusativ Pl.
шпиле|шпиль|die Turmspitze|Nomen m, Präpositiv Sg.
шпиль|шпиль|die Turmspitze|Nomen m, Nominativ/Akkusativ Sg.
шпиля|шпиль|die Turmspitze|Nomen m, Genitiv Sg.
эрмитаж|Эрмита'ж|die Eremitage|Name m, Nominativ/Akkusativ
эрмитажу|Эрмита'ж|die Eremitage|Name m, Dativ
юге|юг|der Süden|Nomen m, Präpositiv Sg.
юноша|ю'ноша|der junge Mann|Nomen m, Nominativ Sg.
знаменитый|знамени'тый|berühmt|Adjektiv, Nominativ Sg. m
петербуржцы|петербу'ржец|die Petersburger|Nomen m, Nominativ Pl.
петропавловская|Петропа'вловская|Peter-und-Paul-|Adjektiv, Nominativ Sg. f
дворцовый|Дворцо'вый|Schloss- (Palastbrücke)|Adjektiv, Nominativ Sg. m
поднимают|поднима'ть|heben, hochklappen|Verb, 3. Person Pl., unvollendet
поднят|подня'ть|heben, hochklappen|Partizip, Kurzform m (hochgeklappt)
поплыть|поплы'ть|losschwimmen|Verb, Infinitiv, vollendet
прошли|пройти'|hindurchfahren, vorbeigehen|Verb, Vergangenheit Pl., vollendet
прыгнуть|пры'гнуть|springen|Verb, Infinitiv, vollendet
разводным|разводно'й|Klapp- (zum Öffnen)|Adjektiv, Instrumental Sg. m
автобус|авто'бус|der Bus|Nomen m, Nominativ Sg.
санкт-петербургский|санкт-петербу'ргский|Sankt Petersburger|Adjektiv, Nominativ Sg. m
достоевского|Достое'вский|Dostojewski|Name m, Genitiv
квартал|кварта'л|das Stadtviertel|Nomen m, Akkusativ Sg.
киностудию|киносту'дия|das Filmstudio|Nomen f, Akkusativ Sg.
кронштадт|Кроншта'дт|Kronstadt|Name m, Akkusativ
петропавловскую|Петропа'вловская|Peter-und-Paul-|Adjektiv, Akkusativ Sg. f
юсуповский|Юсу'повский|Jussupow-|Adjektiv, Akkusativ Sg. m
кошками|ко'шка|die Katze|Nomen f, Instrumental Pl.
фонтанку|Фонта'нка|die Fontanka (Fluss)|Name f, Akkusativ
"""
EINTRAEGE = {z.split("|")[0]: tuple(_b(x) for x in z.split("|")[1:]) if "|" in z else None for z in _ROH.strip().split("\n")}
