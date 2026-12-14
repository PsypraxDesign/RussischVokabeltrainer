# Wörterbuch zum Antippen, Teil 12 (erzeugt von woerterbuch.py zu static/woerterbuch.json)
# Herrenmode im GUM: Aufräumen (на/в + Akkusativ), Einkleiden, Maßatelier (Zentimeter, Wochentage), Drumherum, Auskunft
# Schreibweise: Betonung als ' hinter dem Vokal; unten wird daraus U+0301.
import re


def _b(t):
    return re.sub("(?<=[аеёиоуыэюя])'", "́", t)


_ROH = {
    "ковре": ("ковёр", "der Teppich", "Nomen m, Präpositiv Sg. – на ковре' = auf dem Teppich (das ё wird zu е)"),
    "подольск": ("Подо'льск", "Podolsk (Stadt bei Moskau)", "Eigenname – ПОДОЛЬСК steht in Goldschrift auf alten Nähmaschinen"),
    # ---------------- Atelier, Bestellung, Maße
    "ателье": ("ателье'", "das Atelier", "Nomen n, unveränderlich – в ателье' = im Atelier"),
    "бюст": ("бюст", "die Büste (Schneiderbüste)", "Nomen m, Nominativ Sg."),
    "портной": ("портно'й", "der Schneider", "Nomen m, Nominativ Sg. – eigentlich ein Adjektiv („Schneider-“)"),
    "портниха": ("портни'ха", "die Schneiderin", "Nomen f, Nominativ Sg. – weibliche Form zu портно'й"),
    "шить": ("шить", "nähen", "Verb, Infinitiv – шить = nähen"),
    "шьет": ("шить", "nähen", "Verb, 3. Pers. Sg. Präsens – он шьёт = er näht"),
    "швейная": ("шве'йный", "Näh-", "Adjektiv, f Nominativ Sg. – шве'йная маши'на = die Nähmaschine"),
    "швейной": ("шве'йный", "Näh-", "Adjektiv, f Genitiv Sg. – у шве'йной маши'ны = bei der Nähmaschine (у + Genitiv)"),
    "швейный": ("шве'йный", "Näh-", "Adjektiv, m Nominativ Sg."),
    "машины": ("маши'на", "die Maschine", "Nomen f, Genitiv Sg. – у шве'йной маши'ны = bei der Nähmaschine (у + Genitiv)"),
    "нитка": ("ни'тка", "der Faden", "Nomen f, Nominativ Sg. – meist im Plural: ни'тки"),
    "нитки": ("ни'тка", "der Faden", "Nomen f, Nominativ Pl. – ни'тки = das Garn"),
    "ножницы": ("но'жницы", "die Schere", "Nomen, nur Plural – Но'жницы лежа'т на столе'. = Die Schere liegt auf dem Tisch"),
    "ткань": ("ткань", "der Stoff", "Nomen f, Nominativ Sg. – э'та ткань (weiblich, obwohl auf -ь)"),
    "ткани": ("ткань", "der Stoff", "Nomen f, Nominativ Pl. – Вот тка'ни = Hier sind Stoffe"),
    "обхват": ("обхва'т", "der Umfang", "Nomen m, Nominativ Sg. – обхва'т груди' = Brustumfang (Schneidersprache)"),
    "груди": ("грудь", "die Brust", "Nomen f, Genitiv Sg. – обхва'т груди' = Brustumfang (wörtlich: Umfang der Brust)"),
    "талии": ("та'лия", "die Taille", "Nomen f, Genitiv Sg. – обхва'т та'лии = Taillenumfang"),
    "надеть": ("наде'ть", "anziehen", "Verb (vollendet), Infinitiv – наде'ть куртку = eine Jacke anziehen (Kleidung im Akkusativ, на + Akkusativ: auf wen/was)"),
    "рост": ("рост", "die Körpergröße", "Nomen m, Nominativ Sg. – мой рост = meine Körpergröße"),
    "грудь": ("грудь", "die Brust", "Nomen f, Nominativ Sg. – моя' грудь = mein Brustumfang (weiblich, obwohl auf -ь)"),
    "талия": ("та'лия", "die Taille", "Nomen f, Nominativ Sg. – моя' та'лия = meine Taille"),
    "рукава": ("рука'в", "der Ärmel", "Nomen m, Nominativ/Akkusativ Pl. – рукава' коро'че = kürzere Ärmel"),
    "сантиметр": ("сантиме'тр", "der Zentimeter", "Nomen m, Nominativ Sg. – nach 1: оди'н сантиме'тр"),
    "сантиметра": ("сантиме'тр", "der Zentimeter", "Nomen m, Genitiv Sg. – nach 2, 3 und 4: два сантиме'тра"),
    "сантиметров": ("сантиме'тр", "der Zentimeter", "Nomen m, Genitiv Pl. – ab 5: пять сантиме'тров"),
    "короче": ("коро'че", "kürzer", "Komparativ, unveränderlich – коро'че на два сантиме'тра = um zwei Zentimeter kürzer"),
    "длиннее": ("длинне'е", "länger", "Komparativ, unveränderlich – длинне'е на два сантиме'тра = um zwei Zentimeter länger"),
    "сделайте": ("сде'лать", "machen", "Verb, Imperativ (Sie/ihr) – сде'лайте коро'че = machen Sie es kürzer"),
    "заказать": ("заказа'ть", "bestellen, in Auftrag geben", "Verb, Infinitiv (vollendet) – Я хочу' заказа'ть костю'м. = Ich möchte einen Anzug bestellen"),
    "записано": ("записа'ть", "aufschreiben", "Kurzform des Partizips, sächlich – всё запи'сано = alles ist notiert"),
    "измеряем": ("измеря'ть", "messen", "Verb, 1. Pers. Pl. Präsens – измеря'ем = wir messen"),
    "пожелания": ("пожела'ние", "der Wunsch", "Nomen n, Nominativ Pl. – Каки'е у вас пожела'ния? = Welche Wünsche haben Sie?"),
    "хотеть": ("хоте'ть", "wollen, möchten", "Verb, Infinitiv – я хочу', ты хо'чешь, он хо'чет"),
    "хочет": ("хоте'ть", "wollen, möchten", "Verb, 3. Pers. Sg. Präsens – он хо'чет (zu я gehört хочу')"),
    "хочешь": ("хоте'ть", "wollen, möchten", "Verb, 2. Pers. Sg. Präsens – ты хо'чешь"),
    "приду": ("прийти'", "kommen, hinkommen", "Verb, 1. Pers. Sg. Futur (vollendet) – я приду' = ich werde kommen"),
    "ждем": ("ждать", "warten, erwarten", "Verb, 1. Pers. Pl. Präsens – ждём вас = wir erwarten Sie"),
    "воскресенье": ("воскресе'нье", "der Sonntag", "Nomen n, Nominativ/Akkusativ Sg. – в воскресе'нье = am Sonntag (в + Akkusativ: wann?)"),
    "воскресеньем": ("воскресе'нье", "der Sonntag", "Nomen n, Instrumental Sg. – nach в („am“) steht der Akkusativ: в воскресе'нье"),
    "суббота": ("суббо'та", "der Samstag", "Nomen f, Nominativ Sg. – „am Samstag“ heißt в суббо'ту (Akkusativ)"),
    # ---------------- Ort, Auskunft
    "задней": ("за'дний", "hinter-", "Adjektiv, f Genitiv Sg. – у за'дней стены' = an der hinteren Wand (у + Genitiv)"),
    "посередине": ("посереди'не", "in der Mitte", "Adverb – на по'лке посереди'не = auf dem Regal in der Mitte"),
    "середине": ("середи'на", "die Mitte", "Nomen f, Präpositiv Sg. – в середи'не за'ла = in der Mitte des Raums"),
    "около": ("о'коло", "bei, neben", "Präposition + Genitiv – о'коло ве'шалки = bei der Kleiderstange"),
    "вешалки": ("ве'шалка", "die Kleiderstange", "Nomen f, Genitiv Sg. – о'коло ве'шалки = bei der Kleiderstange (о'коло + Genitiv)"),
    "галстуками": ("га'лстук", "die Krawatte", "Nomen m, Instrumental Pl. – ря'дом с га'лстуками = neben den Krawatten (ря'дом с + Instrumental)"),
    "галстуков": ("га'лстук", "die Krawatte", "Nomen m, Genitiv Pl. – сто'йка для га'лстуков = Ständer für Krawatten (для + Genitiv)"),
    "костюма": ("костю'м", "der Anzug", "Nomen m, Genitiv Sg. – ткань для костю'ма = Stoff für den Anzug (для + Genitiv)"),
    "костюмами": ("костю'м", "der Anzug", "Nomen m, Instrumental Pl. – ря'дом с костю'мами = neben den Anzügen"),
    "шапкой": ("ша'пка", "die Mütze", "Nomen f, Instrumental Sg. – ря'дом с ша'пкой = neben der Mütze (ря'дом с + Instrumental)"),
    # ---------------- Drumherum
    "магазине": ("магази'н", "das Geschäft", "Nomen m, Präpositiv Sg. – в магази'не = im Geschäft"),
    "дверью": ("дверь", "die Tür", "Nomen f, Instrumental Sg. – над две'рью = über der Tür (над + Instrumental)"),
    "галерее": ("галере'я", "die Galerie", "Nomen f, Dativ Sg. – по галере'е = durch die Galerie (по + Dativ)"),
    "пакете": ("паке'т", "die Tüte", "Nomen m, Präpositiv Sg. – в паке'те = in der Tüte (в + Präpositiv: wo?)"),
    "пакеты": ("паке'т", "die Tüte", "Nomen m, Nominativ Pl."),
    "плакаты": ("плака'т", "das Plakat", "Nomen m, Nominativ Pl."),
    "экраны": ("экра'н", "der Bildschirm", "Nomen m, Nominativ Pl."),
    "покупателю": ("покупа'тель", "der Kunde", "Nomen m, Dativ Sg. – помога'ть покупа'телю = dem Kunden helfen (помога'ть + Dativ)"),
    "обувь": ("о'бувь", "das Schuhwerk", "Nomen f, Nominativ Sg. – nur Einzahl, meint alle Arten von Schuhen"),
    "обуви": ("о'бувь", "das Schuhwerk", "Nomen f, Genitiv Sg. – по'лка для о'буви = Regal für Schuhe (для + Genitiv)"),
    # ---------------- Einkleiden, Aufräumen: Fälle (wohin? / wo?)
    "даче": ("да'ча", "die Datscha", "Nomen f, Präpositiv Sg. – на да'че = auf der Datscha (на + Präpositiv: wo?)"),
    "зимой": ("зима'", "der Winter", "Nomen f, Instrumental Sg. – зимо'й = im Winter (feste Zeitangabe)"),
    "прогулку": ("прогу'лка", "der Spaziergang", "Nomen f, Akkusativ Sg. – идти' на прогу'лку = spazieren gehen (на + Akkusativ: wohin?)"),
    "свадьбу": ("сва'дьба", "die Hochzeit", "Nomen f, Akkusativ Sg. – идти' на сва'дьбу = zu einer Hochzeit gehen (на + Akkusativ: wohin?)"),
    "коробку": ("коро'бка", "die Schachtel", "Nomen f, Akkusativ Sg. – в коро'бку = in die Schachtel (в + Akkusativ: wohin?)"),
    "стойку": ("сто'йка", "der Ständer", "Nomen f, Akkusativ Sg. – на сто'йку = an den Ständer (на + Akkusativ: wohin?)"),
    "стуле": ("стул", "der Stuhl", "Nomen m, Präpositiv Sg. – на сту'ле = auf dem Stuhl (на + Präpositiv: wo?)"),
    "рубашку": ("руба'шка", "das Hemd", "Nomen f, Akkusativ Sg. – наде'ть руба'шку = ein Hemd anziehen"),
    "серую": ("се'рый", "grau", "Adjektiv, f Akkusativ Sg. – се'рую ша'пку = die graue Mütze"),
    "бежевая": ("бе'жевый", "beige", "Adjektiv, f Nominativ Sg. – бе'жевая ткань = der beige Stoff"),
    "бежевую": ("бе'жевый", "beige", "Adjektiv, f Akkusativ Sg. – бе'жевую ткань; nach нра'вится steht aber der Nominativ"),
    "голубую": ("голубо'й", "hellblau", "Adjektiv, f Akkusativ Sg. – голубу'ю ткань; nach нра'вится steht aber der Nominativ"),
}

EINTRAEGE = {k: tuple(_b(x) for x in v) for k, v in _ROH.items()}
