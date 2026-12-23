"""Wörterbuch, Teil 33: Durchsagen im Supermarkt (werkzeuge/supermarket_durchsagen.py). ' nach dem Vokal = Betonung."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = {
    "акция": ("а'кция", "die Aktion, das Sonderangebot", "Nomen f, Nominativ Sg."),
    "дорогие": ("дорого'й", "lieb; teuer", "Adjektiv, Nominativ Pl. – дороги'е пенсионе'ры = liebe Rentner"),
    "знаете": ("знать", "wissen, kennen", "Verb (unvollendet), Gegenwart: ihr / Sie"),
    "йогурта": ("йо'гурт", "der Joghurt", "Nomen m, Genitiv Sg. – nach 2, 3, 4: два йо'гурта"),
    "купите": ("купи'ть", "kaufen", "Verb (vollendet), Imperativ: Sie / ihr"),
    "маму": ("ма'ма", "die Mama", "Nomen f, Akkusativ Sg. – ждать кого'?"),
    "отдела": ("отде'л", "die Abteilung", "Nomen m, Genitiv Sg."),
    "пачки": ("па'чка", "die Packung, das Päckchen", "Nomen f, Genitiv Sg. – nach 2, 3, 4: две па'чки"),
    "пенсионеры": ("пенсионе'р", "der Rentner", "Nomen m, Nominativ Pl."),
    "печенья": ("пече'нье", "die Kekse, das Gebäck", "Nomen n, Genitiv Sg. – па'чка чего'?"),
    "подойдите": ("подойти'", "herankommen, hingehen", "Verb (vollendet), Imperativ: Sie / ihr – к + Dativ"),
    "покупатели": ("покупа'тель", "der Kunde, der Käufer", "Nomen m, Nominativ Pl."),
    "получите": ("получи'ть", "bekommen, erhalten", "Verb (vollendet), Zukunft: ihr / Sie – вы полу'чите"),
    "попробуйте": ("попро'бовать", "probieren, kosten", "Verb (vollendet), Imperativ: Sie / ihr"),
    "приятных": ("прия'тный", "angenehm", "Adjektiv, Genitiv Pl. – (жела'ем) прия'тных поку'пок"),
    "продаже": ("прода'жа", "der Verkauf", "Nomen f, Präpositiv Sg. – в прода'же = im Verkauf, erhältlich"),
    "процентов": ("проце'нт", "das Prozent", "Nomen m, Genitiv Pl. – nach 5–20, 30 …"),
    "скидка": ("ски'дка", "der Rabatt, der Preisnachlass", "Nomen f, Nominativ Sg. – ски'дка на что?"),
    "скидкой": ("ски'дка", "der Rabatt, der Preisnachlass", "Nomen f, Instrumental Sg. – со ски'дкой = mit Rabatt"),
    "специальной": ("специа'льный", "besonderer, Spezial-", "Adjektiv, Dativ Sg. f – по специа'льной цене' = zum Sonderpreis"),
    "хит": ("хит", "der Hit, der Renner", "Nomen m, Nominativ Sg."),
    # ersetzen ältere Einträge: hier steht die Form auch als Akkusativ bzw. nach „до“
    "подарок": ("пода'рок", "das Geschenk", "Nomen m, Nominativ / Akkusativ Sg. – в пода'рок = als Geschenk"),
    "чек": ("чек", "der Kassenbon", "Nomen m, Nominativ / Akkusativ Sg. – взять чек = den Bon mitnehmen"),
    "десяти": ("де'сять", "zehn", "Zahlwort, Genitiv – до десяти' = bis zehn (Uhr); без десяти' три = zehn vor drei"),
    "цене": ("цена'", "der Preis", "Nomen f, Dativ Sg. – по цене' = zum Preis"),
}

EINTRAEGE = {k: tuple(_b(x) for x in v) for k, v in _ROH.items()}
