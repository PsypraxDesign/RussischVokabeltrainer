"""Wörterbuch: Formen aus dem Hotel (restoran_gost). ' = Betonung hinter dem Vokal."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = {
    "администратор": ("администра'тор", "der Empfangschef, die Empfangsdame", "Nomen m, Nominativ Sg."),
    "берите": ("брать", "nehmen Sie", "Verb (uv.), Befehlsform"),
    "блестеть": ("блесте'ть", "glänzen", "Verb (uv.), Infinitiv"),
    "блина": ("блин", "Pfannkuchen (nach zwei, drei, vier)", "Nomen m, Genitiv Sg."),
    "бутерброда": ("бутербро'д", "des belegten Brots", "Nomen m, Genitiv Sg."),
    "бутербродом": ("бутербро'д", "mit dem belegten Brot", "Nomen m, Instrumental Sg."),
    "буфетом": ("буфе'т", "über/mit dem Büfett", "Nomen m, Instrumental Sg."),
    "вишни": ("ви'шня", "der Kirschen", "Nomen f, Genitiv Sg."),
    "включено": ("включённый", "inbegriffen", "Kurzform n (включено')"),
    "господин": ("господи'н", "Herr", "Nomen m, Nominativ Sg."),
    "гостья": ("го'стья", "der Gast (Frau)", "Nomen f, Nominativ Sg."),
    "гостями": ("гость", "mit den Gästen; для госте'й = für Gäste", "Nomen m, Instrumental Pl."),
    "дарья": ("Да'рья", "Darja", "Vorname f"),
    "завтраков": ("за'втрак", "der Frühstücke", "Nomen m, Genitiv Pl."),
    "заказывает": ("зака'зывать", "er/sie bestellt", "Verb (uv.), Präsens er/sie"),
    "занят": ("за'нятый", "besetzt", "Kurzform m (за'нят)"),
    "занято": ("за'нятый", "besetzt", "Kurzform n (за'нято)"),
    "занятый": ("за'нятый", "besetzt, beschäftigt", "Adjektiv m, Nominativ Sg."),
    "культурно": ("культу'рно", "kultiviert, wie es sich gehört", "Adverb"),
    "ломтик": ("ло'мтик", "die Scheibe", "Nomen m, Nominativ/Akkusativ Sg."),
    "любом": ("любо'й", "jedem (beliebigen)", "Pronomen, Präpositiv Sg."),
    "мини-бар": ("ми'ни-ба'р", "die Minibar", "Nomen m, Nominativ/Akkusativ Sg."),
    "накладывайте": ("накла'дывать", "legen Sie (sich) auf", "Verb (uv.), Befehlsform"),
    "намажьте": ("нама'зать", "bestreichen Sie", "Verb (v.), Befehlsform"),
    "напитков": ("напи'ток", "der Getränke", "Nomen m, Genitiv Pl."),
    "номеров": ("но'мер", "der Zimmer(nummern)", "Nomen m, Genitiv Pl."),
    "перечница": ("пе'речница", "der Pfefferstreuer", "Nomen f, Nominativ Sg."),
    "пятнадцатого": ("пятна'дцатый", "fünfzehnten", "Ordnungszahl, Genitiv"),
    "режьте": ("ре'зать", "schneiden Sie", "Verb (uv.), Befehlsform"),
    "сахарницу": ("са'харница", "die Zuckerdose", "Nomen f, Akkusativ Sg."),
    "себе": ("себя'", "sich", "Pronomen, Dativ"),
    "сковородки": ("сковоро'дка", "der Pfanne", "Nomen f, Genitiv Sg."),
    "советует": ("сове'товать", "er/sie rät, empfiehlt", "Verb (uv.), Präsens er/sie"),
    "солонке": ("соло'нка", "im Salzstreuer", "Nomen f, Präpositiv Sg."),
    "списке": ("спи'сок", "in der Liste", "Nomen m, Präpositiv Sg."),
    "сырника": ("сы'рник", "Quarkpuffer (nach zwei, drei, vier)", "Nomen m, Genitiv Sg."),
    "таблички": ("табли'чка", "die Schildchen", "Nomen f, Nominativ Pl."),
    "томатный": ("тома'тный", "Tomaten-", "Adjektiv m, Nominativ Sg."),
    "улыбаются": ("улыба'ться", "sie lächeln", "Verb (uv.), Präsens sie"),
    "халате": ("хала'т", "im Bademantel", "Nomen m, Präpositiv Sg."),
    "чистую": ("чи'стый", "sauberen", "Adjektiv f, Akkusativ Sg."),
    "шведский": ("шве'дский", "schwedisch; шве'дский стол = Büfett", "Adjektiv m, Nominativ Sg."),
    "шведскому": ("шве'дский", "zum Büfett (шве'дскому столу')", "Adjektiv m, Dativ Sg."),
}

EINTRAEGE = {k: (_b(g), d, _b(f)) for k, (g, d, f) in _ROH.items()}
