"""Wörterbuch: Formen aus der Zahnarztpraxis (haus/zubnoy.py). ' = Betonung hinter dem Vokal."""


def _b(t):
    return t.replace("'", "\u0301")


_V = "Verb (uv.), "
_P = "Verb (v.), "
_ROH = {
    "ассистентка": ("ассисте'нтка", "die Zahnarzthelferin", "Nomen f, Nominativ Sg."), "баночке": ("ба'ночка", "das Döschen", "Nomen f, Präpositiv Sg."),
    "больно": ("бо'льно", "es tut weh", "Adverb"), "бор": ("бор", "der Bohrer (Einsatz)", "Nomen m, Nominativ Sg."),
    "бориса": ("Бори'с", "Boris", "Name m, Genitiv/Akkusativ"),
    "бормашина": ("бормаши'на", "der Zahnbohrer", "Nomen f, Nominativ Sg."), "бормашину": ("бормаши'на", "der Zahnbohrer", "Nomen f, Akkusativ Sg."), "бормашины": ("бормаши'на", "der Zahnbohrer", "Nomen f, Genitiv Sg."),
    "бумажные": ("бума'жный", "Papier-", "Adjektiv, Nominativ Pl."), "валики": ("ва'лик", "die Rolle (ва'тные ва'лики – Watterollen)", "Nomen m, Nominativ Pl."),
    "ватку": ("ва'тка", "das Stück Watte", "Nomen f, Akkusativ Sg."), "губа": ("губа'", "die Lippe", "Nomen f, Nominativ Sg."),
    "даша": ("Да'ша", "Dascha", "Name f, Nominativ"), "дела": ("де'ло", "die Sache (у меня' дела' – ich habe zu tun)", "Nomen n, Nominativ Pl."),
    "десна": ("десна'", "das Zahnfleisch", "Nomen f, Nominativ Sg."), "десны": ("десна'", "das Zahnfleisch", "Nomen f, Nominativ Pl.: дёсны / Genitiv Sg.: десны'"),
    "достает": ("достава'ть", "er/sie holt heraus", _V + "Präsens er/sie"), "дыр": ("дыра'", "das Loch", "Nomen f, Genitiv Pl."), "дыра": ("дыра'", "das Loch", "Nomen f, Nominativ Sg."), "дыру": ("дыра'", "das Loch", "Nomen f, Akkusativ Sg."),
    "ешьте": ("есть", "esst!, essen Sie! (не е'шьте – essen Sie nicht)", _V + "Imperativ Sie"),
    "ж-ж-ж": ("ж-ж-ж", "sss! (Geräusch des Bohrers)", "Lautmalerei"), "жалко": ("жа'лко", "es tut leid (мне жа'лко его' – er tut mir leid)", "Adverb"),
    "жалюзи": ("жалюзи'", "die Jalousie", "Nomen Pl., ungebeugt"), "жужжит": ("жужжа'ть", "es summt", _V + "Präsens er/sie/es"),
    "закрывайте": ("закрыва'ть", "schließen Sie (не закрыва'йте – nicht schließen)", _V + "Imperativ Sie"), "замерзла": ("замёрзнуть", "sie ist taub geworden, erfroren", _P + "Vergangenheit f"),
    "заняло": ("заня'ть", "es hat gedauert", _P + "Vergangenheit n"), "зонд": ("зонд", "die Zahnsonde", "Nomen m, Nominativ/Akkusativ Sg."),
    "иногда": ("иногда'", "manchmal", "Adverb"), "комар": ("кома'р", "die Mücke", "Nomen m, Nominativ Sg."), "конфету": ("конфе'та", "das Bonbon", "Nomen f, Akkusativ Sg."),
    "корень": ("ко'рень", "die Wurzel", "Nomen m, Nominativ Sg."), "корни": ("ко'рень", "die Wurzel", "Nomen m, Nominativ Pl."),
    "кровоточит": ("кровоточи'ть", "es blutet", _V + "Präsens er/sie/es"), "марк": ("Марк", "Mark", "Name m, Nominativ"), "олегович": ("Оле'гович", "Olegowitsch (Vatersname)", "Name m, Nominativ"),
    "маска": ("ма'ска", "die Maske, der Mundschutz", "Nomen f, Nominativ Sg."), "маски": ("ма'ска", "die Maske", "Nomen f, Nominativ Pl."), "маску": ("ма'ска", "die Maske", "Nomen f, Akkusativ Sg."),
    "меняйте": ("меня'ть", "wechseln Sie!", _V + "Imperativ Sie"),
    "наклейка": ("накле'йка", "der Aufkleber", "Nomen f, Nominativ Sg."), "наклейкой": ("накле'йка", "der Aufkleber", "Nomen f, Instrumental Sg."), "наклейку": ("накле'йка", "der Aufkleber", "Nomen f, Akkusativ Sg."),
    "нерв": ("нерв", "der Nerv", "Nomen m, Nominativ Sg."), "нитку": ("ни'тка", "der Faden", "Nomen f, Akkusativ Sg."), "нить": ("нить", "der Faden (зубна'я нить – Zahnseide)", "Nomen f, Nominativ/Akkusativ Sg."),
    "обезболивание": ("обезбо'ливание", "die Betäubung", "Nomen n, Nominativ/Akkusativ Sg."), "одежду": ("оде'жда", "die Kleidung", "Nomen f, Akkusativ Sg."),
    "осмотр": ("осмо'тр", "die Untersuchung, Kontrolle", "Nomen m, Nominativ/Akkusativ Sg."), "остывал": ("остыва'ть", "er wurde kalt", _V + "Vergangenheit m"),
    "открыйте": ("откры'ть", "öffnen Sie!", _P + "Imperativ Sie"), "пациент": ("пацие'нт", "der Patient", "Nomen m, Nominativ Sg."),
    "педаль": ("педа'ль", "das Pedal", "Nomen f, Nominativ/Akkusativ Sg."), "пирожком": ("пирожо'к", "die Pirogge (gefülltes Gebäck)", "Nomen m, Instrumental Sg."),
    "пластмассы": ("пластма'сса", "der Kunststoff", "Nomen f, Genitiv Sg."),
    "плевайте": ("плева'ть", "spucken Sie!", _V + "Imperativ Sie"), "плевательница": ("плева'тельница", "das Spuckbecken", "Nomen f, Nominativ Sg."), "плевательницу": ("плева'тельница", "das Spuckbecken", "Nomen f, Akkusativ Sg."),
    "пломба": ("пло'мба", "die Füllung, Plombe", "Nomen f, Nominativ Sg."), "пломбу": ("пло'мба", "die Füllung", "Nomen f, Akkusativ Sg."),
    "плюнь": ("плю'нуть", "spuck!", _P + "Imperativ du"), "побойтесь": ("побоя'ться", "bekommen Sie Angst!", _P + "Imperativ Sie"), "подайте": ("пода'ть", "reichen Sie!", _P + "Imperativ Sie"),
    "подождет": ("подожда'ть", "er/sie/es wartet (dann)", _P + "Zukunft er/sie/es"), "понюхаю": ("поню'хать", "ich rieche daran", _P + "Zukunft ich"),
    "посмотрю": ("посмотре'ть", "ich schaue mal", _P + "Zukunft ich"), "посторожу": ("посторожи'ть", "ich passe auf", _P + "Zukunft ich"),
    "почистите": ("почи'стить", "putzen Sie!", _P + "Imperativ Sie"), "приводит": ("приводи'ть", "er/sie bringt mit, führt hin", _V + "Präsens er/sie"),
    "придите": ("прийти'", "kommen Sie!", _P + "Imperativ Sie"), "прием": ("приём", "der Termin, die Sprechstunde", "Nomen m, Nominativ/Akkusativ Sg."),
    "проблема": ("пробле'ма", "das Problem", "Nomen f, Nominativ Sg."), "прополощите": ("прополоска'ть", "spülen Sie aus!", _P + "Imperativ Sie"),
    "сверкает": ("сверка'ть", "er/sie/es glänzt", _V + "Präsens er/sie/es"), "серьезное": ("серьёзный", "ernst", "Adjektiv n, Nominativ/Akkusativ Sg."),
    "слюноотсос": ("слюноотсо'с", "der Speichelsauger", "Nomen m, Nominativ Sg."), "смелость": ("сме'лость", "der Mut, die Tapferkeit", "Nomen f, Akkusativ Sg."),
    "снимок": ("сни'мок", "die Aufnahme (Röntgenbild)", "Nomen m, Nominativ/Akkusativ Sg."), "собак": ("соба'ка", "der Hund", "Nomen f, Genitiv Pl."),
    "сплюнуть": ("сплю'нуть", "ausspucken", _P + "Infinitiv"), "сплюньте": ("сплю'нуть", "spucken Sie aus!", _P + "Imperativ Sie"),
    "стаканчика": ("стака'нчик", "der (Papp-)Becher", "Nomen m, Genitiv Sg."),
    "стерилизатор": ("стерилиза'тор", "der Sterilisator", "Nomen m, Nominativ Sg."), "стерилизаторе": ("стерилиза'тор", "der Sterilisator", "Nomen m, Präpositiv Sg."),
    "стоматолог": ("стомато'лог", "der Zahnarzt", "Nomen m, Nominativ Sg."), "стоматолога": ("стомато'лог", "der Zahnarzt", "Nomen m, Genitiv/Akkusativ Sg."),
    "стоматология": ("стоматоло'гия", "die Zahnarztpraxis, die Zahnheilkunde", "Nomen f, Nominativ Sg."), "сторожит": ("сторожи'ть", "er/sie bewacht", _V + "Präsens er/sie"),
    "съела": ("съесть", "sie hat gegessen", _P + "Vergangenheit f"), "съешьте": ("съесть", "essen Sie (auf)!", _P + "Imperativ Sie"),
    "темноты": ("темнота'", "die Dunkelheit", "Nomen f, Genitiv Sg."), "тима": ("Ти'ма", "Tima (Kurzform von Timofej)", "Name m, Nominativ"), "тиму": ("Ти'ма", "Tima", "Name m, Akkusativ"), "тимы": ("Ти'ма", "Tima", "Name m, Genitiv"),
    "тридцатая": ("тридца'тый", "die dreißigste", "Ordnungszahl f"), "тридцати": ("три'дцать", "dreißig", "Zahl, Genitiv/Dativ/Präpositiv"),
    "трогаете": ("тро'гать", "Sie fassen an", _V + "Präsens Sie"), "троньте": ("тро'нуть", "fassen Sie an!", _P + "Imperativ Sie"),
    "укол": ("уко'л", "die Spritze (der Einstich)", "Nomen m, Nominativ Sg."), "укола": ("уко'л", "die Spritze", "Nomen m, Genitiv Sg."),
    "фтором": ("фтор", "das Fluor", "Nomen m, Instrumental Sg."), "хранятся": ("храни'ться", "sie werden aufbewahrt", _V + "Präsens sie"),
    "целую": ("це'лый", "ganz (це'лую неде'лю – eine ganze Woche)", "Adjektiv f, Akkusativ Sg."), "челюсть": ("че'люсть", "der Kiefer", "Nomen f, Nominativ/Akkusativ Sg."),
    "чистим": ("чи'стить", "wir putzen", _V + "Präsens wir"), "чистит": ("чи'стить", "er/sie putzt", _V + "Präsens er/sie"), "чистите": ("чи'стить", "putzen Sie!", _V + "Imperativ Sie (auch: Sie putzen)"),
    "шире": ("широ'кий", "weiter (ши'ре – noch weiter)", "Komparativ"), "шприц": ("шприц", "die Spritze", "Nomen m, Nominativ/Akkusativ Sg."),
    "шумит": ("шуме'ть", "er/sie/es lärmt", _V + "Präsens er/sie/es"), "щека": ("щека'", "die Wange", "Nomen f, Nominativ Sg."), "щекой": ("щека'", "die Wange", "Nomen f, Instrumental Sg."),
    "эмаль": ("эма'ль", "der Zahnschmelz", "Nomen f, Nominativ Sg."),
}
EINTRAEGE = {k: (None if v is None else (_b(v[0]), _b(v[1]), _b(v[2]))) for k, v in _ROH.items()}
EINTRAEGE['годом'] = tuple(_b(x) for x in ('год', 'das Jahr', 'Nomen m, Instrumental Sg.'))
EINTRAEGE['онемела'] = tuple(_b(x) for x in ("онеме'ть", 'taub werden', 'Verb (v.), Vergangenheit f'))
