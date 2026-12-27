"""Wörterbuch: Formen aus dem Hotel (nomer). ' = Betonung hinter dem Vokal."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = {
    "администратору": ("администра'тор", "der Rezeption, der Empfangsdame", "Nomen m, Dativ Sg."),
    "беспокоить": ("беспоко'ить", "stören", "Verb (uv.), Infinitiv"),
    "бутылок": ("буты'лка", "Flaschen", "Nomen f, Genitiv Pl."),
    "включается": ("включа'ться", "geht an", "Verb (uv.), Präsens er/sie/es"),
    "войдет": ("войти'", "er/sie wird hereinkommen", "Verb (v.), Zukunft er/sie"),
    "вскипятите": ("вскипяти'ть", "bringen Sie zum Kochen", "Verb (v.), Befehlsform"),
    "выключен": ("вы'ключенный", "ausgeschaltet", "Kurzform m (вы'ключен)"),
    "выключите": ("вы'ключить", "schalten Sie aus", "Verb (v.), Befehlsform"),
    "голодная": ("голо'дный", "hungrig", "Adjektiv f, Nominativ Sg."),
    "горничная": ("го'рничная", "das Zimmermädchen", "Nomen f, Nominativ Sg."),
    "горячей": ("горя'чий", "heißen", "Adjektiv f, Genitiv Sg."),
    "горячо": ("горячо'", "heiß", "Adverb"),
    "гостиницы": ("гости'ница", "des Hotels", "Nomen f, Genitiv Sg."),
    "гостья": ("го'стья", "der Gast (Frau)", "Nomen f, Nominativ Sg."),
    "гостю": ("гость", "dem Gast", "Nomen m, Dativ Sg."),
    "гостя": ("гость", "des Gastes", "Nomen m, Genitiv Sg."),
    "жара": ("жа'ра", "die Hitze", "Nomen f, Nominativ Sg."),
    "жаркий": ("жа'ркий", "heiß", "Adjektiv m, Nominativ Sg."),
    "заказывает": ("зака'зывать", "er/sie bestellt", "Verb (uv.), Präsens er/sie"),
    "закончилась": ("зако'нчиться", "ist zu Ende gegangen, ist alle", "Verb (v.), Vergangenheit f"),
    "звонка": ("звоно'к", "den Anruf, des Klingelns", "Nomen m, Genitiv Sg."),
    "зина": ("Зи'на", "Sina", "Vorname f"),
    "канал": ("кана'л", "der Sender, Kanal", "Nomen m, Nominativ Sg."),
    "крана": ("кран", "des Wasserhahns", "Nomen m, Genitiv Sg."),
    "медный": ("ме'дный", "aus Kupfer, Messing-", "Adjektiv m, Nominativ Sg."),
    "мини-бар": ("ми'ни-ба'р", "die Minibar", "Nomen m, Nominativ/Akkusativ Sg."),
    "мини-бара": ("ми'ни-ба'р", "der Minibar", "Nomen m, Genitiv Sg."),
    "мини-баре": ("ми'ни-ба'р", "in der Minibar", "Nomen m, Präpositiv Sg."),
    "мягко": ("мя'гко", "weich", "Adverb"),
    "ногам": ("нога'", "den Füßen", "Nomen f, Dativ Pl."),
    "номерах": ("но'мер", "in den Zimmern", "Nomen m, Präpositiv Pl."),
    "обслуживание": ("обслу'живание", "der Service, die Bedienung", "Nomen n, Nominativ Sg."),
    "отнесите": ("отнести'", "bringen Sie hin", "Verb (v.), Befehlsform"),
    "погладить": ("погла'дить", "bügeln", "Verb (v.), Infinitiv"),
    "позвонить": ("позвони'ть", "anrufen", "Verb (v.), Infinitiv"),
    "поможет": ("помо'чь", "er/sie wird helfen", "Verb (v.), Zukunft er/sie"),
    "принести": ("принести'", "bringen", "Verb (v.), Infinitiv"),
    "пульта": ("пульт", "der Fernbedienung", "Nomen m, Genitiv Sg."),
    "пульте": ("пульт", "auf der Fernbedienung", "Nomen m, Präpositiv Sg."),
    "работал": ("рабо'тать", "er funktionierte, arbeitete", "Verb (uv.), Vergangenheit m"),
    "работаю": ("рабо'тать", "ich arbeite", "Verb (uv.), Präsens ich"),
    "сломан": ("сло'манный", "kaputt", "Kurzform m (сло'ман)"),
    "стучат": ("стуча'ть", "es klopft, sie klopfen", "Verb (uv.), Präsens sie"),
    "туалетной": ("туале'тный", "Toiletten-", "Adjektiv f, Genitiv Sg."),
    "туалетную": ("туале'тный", "Toiletten-", "Adjektiv f, Akkusativ Sg."),
    "услуг": ("услу'га", "der Dienstleistungen", "Nomen f, Genitiv Pl."),
    "утюгом": ("утю'г", "mit dem Bügeleisen", "Nomen m, Instrumental Sg."),
    "фена": ("фен", "des Föhns", "Nomen m, Genitiv Sg."),
    "широкая": ("широ'кий", "breit", "Adjektiv f, Nominativ Sg."),
    "шумно": ("шу'мно", "laut", "Adverb"),
    "эвакуации": ("эвакуа'ция", "der Evakuierung; план эвакуа'ции = Fluchtplan", "Nomen f, Genitiv Sg."),
}

EINTRAEGE = {k: (_b(g), d, _b(f)) for k, (g, d, f) in _ROH.items()}
EINTRAEGE['латунный'] = tuple(_b(x) for x in ("лату'нный", 'aus Messing, Messing-', 'Adjektiv'))
EINTRAEGE['латунь'] = tuple(_b(x) for x in ("лату'нь", 'das Messing', 'Nomen'))
