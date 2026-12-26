"""Wörterbuch, Teil 38: Hörsaal und Etagen der Universität. ' nach dem Vokal = Betonung."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = {
    "биологический": ("биологи'ческий", "biologisch", "Adjektiv m, Nominativ Sg."),
    "географический": ("географи'ческий", "geografisch", "Adjektiv m, Nominativ Sg."),
    "математический": ("математи'ческий", "mathematisch", "Adjektiv m, Nominativ Sg."),
    "физический": ("физи'ческий", "physikalisch; auch: körperlich", "Adjektiv m, Nominativ Sg."),
    "филологический": ("филологи'ческий", "philologisch (Sprachen und Literatur)", "Adjektiv m, Nominativ Sg."),
    "химический": ("хими'ческий", "chemisch", "Adjektiv m, Nominativ Sg."),
    "деканат": ("декана'т", "das Dekanat (Büro der Fakultät)", "Nomen m, Nominativ/Akkusativ Sg."),
    "факультет": ("факульте'т", "die Fakultät", "Nomen m, Nominativ/Akkusativ Sg."),
    # ersetzt ältere Einträge (teil_11, teil_16): im Hörsaal ist es die Wandtafel und die Leinwand
    "доске": ("доска'", "die Tafel; das Brett", "Nomen f, Präpositiv Sg. – на доске' = an der Tafel / am Brett (на + Präpositiv: wo?)"),
    "экране": ("экра'н", "der Bildschirm; die Leinwand", "Nomen m, Präpositiv Sg. – на экра'не = auf dem Bildschirm / der Leinwand (на + Präpositiv: wo?)"),
    "кафедра": ("ка'федра", "das Rednerpult; der Lehrstuhl", "Nomen f, Nominativ Sg."),
    "кафедрой": ("ка'федра", "das Rednerpult; der Lehrstuhl", "Nomen f, Instrumental Sg. – за ка'федрой = hinter dem Rednerpult"),
    "конспект": ("конспе'кт", "die Mitschrift", "Nomen m, Nominativ/Akkusativ Sg."),
    "лекцию": ("ле'кция", "die Vorlesung", "Nomen f, Akkusativ Sg."),
    "мелом": ("мел", "die Kreide", "Nomen m, Instrumental Sg. – ме'лом = mit Kreide"),
    "менделеева": ("Менделе'ев", "Mendelejew (russischer Chemiker)", "Familienname m, Genitiv – табли'ца Менделе'ева = Mendelejews Tabelle"),
    "микрофон": ("микрофо'н", "das Mikrofon", "Nomen m, Nominativ/Akkusativ Sg."),
    "ноутбук": ("ноутбу'к", "der Laptop", "Nomen m, Nominativ/Akkusativ Sg."),
    "партия": ("па'ртия", "die Partei", "Nomen f, Nominativ Sg."),
    "профессор": ("профе'ссор", "der Professor, die Professorin", "Nomen m, Nominativ Sg."),
    "ряды": ("ряд", "die Reihe", "Nomen m, Nominativ/Akkusativ Pl."),
    "ступенька": ("ступе'нька", "die Stufe", "Nomen f, Nominativ Sg."),
    "ступеньки": ("ступе'нька", "die Stufe", "Nomen f, Nominativ/Akkusativ Pl. oder Genitiv Sg."),
    "таблица": ("табли'ца", "die Tabelle", "Nomen f, Nominativ Sg."),
    "чей": ("чей", "wessen?", "Fragewort m, Nominativ Sg."),
    "чья": ("чей", "wessen?", "Fragewort f, Nominativ Sg."),
    "чье": ("чей", "wessen?", "Fragewort n, Nominativ/Akkusativ Sg."),
}

EINTRAEGE = {k: tuple(_b(x) for x in v) for k, v in _ROH.items()}
