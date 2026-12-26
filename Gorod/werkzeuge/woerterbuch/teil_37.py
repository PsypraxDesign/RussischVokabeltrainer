"""Wörterbuch, Teil 37: Foyer der Universität. ' nach dem Vokal = Betonung."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = {
    "аудитории": ("аудито'рия", "der Hörsaal, der Seminarraum", "Nomen f, Präpositiv Sg. – в аудито'рии = im Hörsaal (Wörter auf -ия: -ии)"),
    "аудитория": ("аудито'рия", "der Hörsaal, der Seminarraum", "Nomen f, Nominativ Sg."),
    "бросьте": ("бро'сить", "werfen", "Verb, vollendet, Imperativ (Sie/ihr)"),
    "встретимся": ("встре'титься", "sich treffen", "Verb, vollendet, Futur, wir – auch als Vorschlag: Treffen wir uns!"),
    "вывеску": ("вы'веска", "das Schild", "Nomen f, Akkusativ Sg."),
    "высокие": ("высо'кий", "hoch", "Adjektiv Pl., Nominativ"),
    "гардероб": ("гардеро'б", "die Garderobe", "Nomen m, Nominativ/Akkusativ Sg."),
    "гардеробе": ("гардеро'б", "die Garderobe", "Nomen m, Präpositiv Sg. – в гардеро'бе = in der Garderobe"),
    "гардеробщица": ("гардеро'бщица", "die Garderobenfrau", "Nomen f, Nominativ Sg."),
    "главное": ("гла'вный", "Haupt-, wichtigster", "Adjektiv n, Nominativ Sg. – гла'вное зда'ние = Hauptgebäude"),
    "зима": ("зима'", "der Winter", "Nomen f, Nominativ Sg."),
    "картине": ("карти'на", "das Bild, das Gemälde", "Nomen f, Präpositiv Sg. – на карти'не = auf dem Bild"),
    "лекция": ("ле'кция", "die Vorlesung", "Nomen f, Nominativ Sg."),
    "нажмите": ("нажа'ть", "drücken", "Verb, vollendet, Imperativ (Sie/ihr)"),
    "номерок": ("номеро'к", "die Garderobenmarke", "Nomen m, Nominativ/Akkusativ Sg."),
    "ограждением": ("огражде'ние", "die Absperrung", "Nomen n, Instrumental Sg. – за огражде'нием = hinter der Absperrung"),
    "одиннадцатого": ("оди'ннадцатый", "der elfte", "Ordnungszahl m, Genitiv Sg. – де'сять мину'т оди'ннадцатого = zehn nach zehn"),
    "охрана": ("охра'на", "die Wache, der Wachdienst", "Nomen f, Nominativ Sg."),
    "охранник": ("охра'нник", "der Wachmann", "Nomen m, Nominativ Sg."),
    "охранница": ("охра'нница", "die Wachfrau", "Nomen f, Nominativ Sg."),
    "проходим": ("проходи'ть", "hindurchgehen", "Verb, unvollendet, Präsens, wir"),
    "студентка": ("студе'нтка", "die Studentin", "Nomen f, Nominativ Sg."),
    "студенческий": ("студе'нческий", "Studenten-, studentisch", "Adjektiv m, Nominativ/Akkusativ Sg. – студе'нческий биле'т = Studentenausweis"),
    "турникет": ("турнике'т", "das Drehkreuz", "Nomen m, Nominativ/Akkusativ Sg."),
    "университета": ("университе'т", "die Universität", "Nomen m, Genitiv Sg."),
    "университете": ("университе'т", "die Universität", "Nomen m, Präpositiv Sg. – в университе'те = in der Universität"),
    "урну": ("у'рна", "der Abfalleimer", "Nomen f, Akkusativ Sg."),
    "читай": ("чита'ть", "lesen", "Verb, unvollendet, Imperativ (du)"),
}

EINTRAEGE = {k: tuple(_b(x) for x in v) for k, v in _ROH.items()}
