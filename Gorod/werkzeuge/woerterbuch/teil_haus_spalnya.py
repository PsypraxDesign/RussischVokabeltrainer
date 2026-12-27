"""Wörterbuch: Formen aus dem Schlafzimmer (haus/spalnya.py). ' = Betonung hinter dem Vokal."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = {
    "барсик": ("Ба'рсик", "Barsik (Katername)", "Name m, Nominativ"), "барсиком": ("Ба'рсик", "Barsik", "Name m, Instrumental"),
    "бойся": ("боя'ться", "hab Angst! (не бо'йся – hab keine Angst!)", "Verb (uv.), Imperativ du"), "боюсь": ("боя'ться", "ich habe Angst", "Verb (uv.), Präsens ich"),
    "боятся": ("боя'ться", "sie haben Angst", "Verb (uv.), Präsens sie (Mehrzahl)"), "бояться": ("боя'ться", "Angst haben, sich fürchten", "Verb (uv.), Infinitiv, mit Genitiv"),
    "буди": ("буди'ть", "weck!", "Verb (uv.), Imperativ du"), "будит": ("буди'ть", "er/sie weckt", "Verb (uv.), Präsens er/sie"),
    "букет": ("буке'т", "der Blumenstrauß", "Nomen m, Nominativ/Akkusativ Sg."), "вере": ("Ве'ра", "Wera", "Name f, Dativ/Präpositiv"),
    "видит": ("ви'деть", "er/sie sieht", "Verb (uv.), Präsens er/sie"), "вижу": ("ви'деть", "ich sehe", "Verb (uv.), Präsens ich"),
    "включает": ("включа'ть", "er/sie schaltet ein", "Verb (uv.), Präsens er/sie"), "включать": ("включа'ть", "einschalten", "Verb (uv.), Infinitiv"), "включаю": ("включа'ть", "ich schalte ein", "Verb (uv.), Präsens ich"),
    "вставай": ("встава'ть", "steh auf!", "Verb (uv.), Imperativ du"), "встаем": ("встава'ть", "wir stehen auf", "Verb (uv.), Präsens wir"), "встаемся": None, "встают": ("встава'ть", "sie stehen auf", "Verb (uv.), Präsens sie (Mehrzahl)"),
    "входит": ("входи'ть", "er/sie kommt herein", "Verb der Bewegung (uv.), Präsens er/sie"), "выглядишь": ("вы'глядеть", "du siehst aus", "Verb (uv.), Präsens du"), "выключи": ("вы'ключить", "schalte aus!", "Verb (v.), Imperativ du"),
    "выспалась": ("вы'спаться", "sie hat ausgeschlafen", "Verb (v.), Vergangenheit f"), "выспался": ("вы'спаться", "er hat ausgeschlafen", "Verb (v.), Vergangenheit m"), "выспаться": ("вы'спаться", "sich ausschlafen", "Verb (v.), Infinitiv"),
    "грозы": ("гроза'", "das Gewitter", "Nomen f, Genitiv Sg."), "грязная": ("гря'зный", "schmutzig", "Adjektiv f, Nominativ Sg."), "грязную": ("гря'зный", "schmutzig", "Adjektiv f, Akkusativ Sg."),
    "детскую": ("де'тская", "das Kinderzimmer", "Adjektiv als Nomen f, Akkusativ Sg."), "жених": ("жени'х", "der Bräutigam", "Nomen m, Nominativ Sg."),
    "закрывает": ("закрыва'ть", "er/sie schließt", "Verb (uv.), Präsens er/sie"), "закрывать": ("закрыва'ть", "schließen", "Verb (uv.), Infinitiv"),
    "засыпать": ("засыпа'ть", "einschlafen", "Verb (uv.), Infinitiv"), "за-сыпать": ("засыпа'ть", "einschlafen", "Verb (uv.), Infinitiv"), "засыпают": ("засыпа'ть", "sie schlafen ein", "Verb (uv.), Präsens sie (Mehrzahl)"),
    "звонит": ("звони'ть", "er/sie/es klingelt, ruft an", "Verb (uv.), Präsens er/sie/es"), "зеркальце": ("зе'ркальце", "der kleine Spiegel", "Nomen n, Nominativ/Akkusativ Sg."),
    "коля": ("Ко'ля", "Kolja", "Name m, Nominativ"), "коли": ("Ко'ля", "Kolja, Koljas", "Name m, Genitiv"), "колю": ("Ко'ля", "Kolja", "Name m, Akkusativ"), "кольцо": ("кольцо'", "der Ring", "Nomen n, Nominativ/Akkusativ Sg."),
    "кончает": ("конча'ть", "er/sie beendet", "Verb (uv.), Präsens er/sie"), "кончается": ("конча'ться", "es endet, hört auf", "Verb (uv.), Präsens er/sie/es"), "кончаться": ("конча'ться", "enden, aufhören", "Verb (uv.), Infinitiv"), "кончаются": ("конча'ться", "sie enden, hören auf", "Verb (uv.), Präsens sie (Mehrzahl)"),
    "котом": ("кот", "der Kater", "Nomen m, Instrumental Sg."), "кровати": ("крова'ть", "das Bett", "Nomen f, Genitiv/Dativ/Präpositiv Sg.; auch Nominativ Pl."), "кроватью": ("крова'ть", "das Bett", "Nomen f, Instrumental Sg."),
    "ложатся": ("ложи'ться", "sie legen sich hin", "Verb (uv.), Präsens sie (Mehrzahl)"), "ложимся": ("ложи'ться", "wir legen uns hin", "Verb (uv.), Präsens wir"), "ложись": ("ложи'ться", "leg dich hin!", "Verb (uv.), Imperativ du"),
    "ложится": ("ложи'ться", "er/sie legt sich hin", "Verb (uv.), Präsens er/sie"), "ложиться": ("ложи'ться", "sich hinlegen", "Verb (uv.), Infinitiv"), "ложусь": ("ложи'ться", "ich lege mich hin", "Verb (uv.), Präsens ich"),
    "невеста": ("неве'ста", "die Braut", "Nomen f, Nominativ Sg."), "ночная": ("ночно'й", "nächtlich, Nacht-", "Adjektiv f, Nominativ Sg."), "ночник": ("ночни'к", "die Nachttischlampe", "Nomen m, Nominativ/Akkusativ Sg."),
    "одеваем": ("одева'ть", "wir ziehen (jemanden) an", "Verb (uv.), Präsens wir"), "одеваемся": ("одева'ться", "wir ziehen uns an", "Verb (uv.), Präsens wir"), "одевает": ("одева'ть", "er/sie zieht (jemanden) an", "Verb (uv.), Präsens er/sie"),
    "одеваетесь": ("одева'ться", "ihr zieht euch an, Sie ziehen sich an", "Verb (uv.), Präsens ihr/Sie"), "одевается": ("одева'ться", "er/sie zieht sich an", "Verb (uv.), Präsens er/sie"), "одеваешься": ("одева'ться", "du ziehst dich an", "Verb (uv.), Präsens du"),
    "одевать": ("одева'ть", "(jemanden) anziehen", "Verb (uv.), Infinitiv"), "одеваться": ("одева'ться", "sich anziehen", "Verb (uv.), Infinitiv"), "одеваю": ("одева'ть", "ich ziehe (jemanden) an", "Verb (uv.), Präsens ich"),
    "одеваюсь": ("одева'ться", "ich ziehe mich an", "Verb (uv.), Präsens ich"), "одевают": ("одева'ть", "sie ziehen (jemanden) an", "Verb (uv.), Präsens sie (Mehrzahl)"), "одеваются": ("одева'ться", "sie ziehen sich an", "Verb (uv.), Präsens sie (Mehrzahl)"),
    "одеялом": ("одея'ло", "die Bettdecke", "Nomen n, Instrumental Sg."), "опаздываю": ("опа'здывать", "ich komme zu spät", "Verb (uv.), Präsens ich"), "отдохнуть": ("отдохну'ть", "sich ausruhen", "Verb (v.), Infinitiv"),
    "открой": ("откры'ть", "öffne!", "Verb (v.), Imperativ du"), "открывает": ("открыва'ть", "er/sie öffnet", "Verb (uv.), Präsens er/sie"), "очках": ("очки'", "die Brille", "Nomen, nur Mehrzahl, Präpositiv"), "очки": ("очки'", "die Brille", "Nomen, nur Mehrzahl, Nominativ/Akkusativ"),
    "подушке": ("поду'шка", "das Kissen", "Nomen f, Dativ/Präpositiv Sg."), "подушку": ("поду'шка", "das Kissen", "Nomen f, Akkusativ Sg."), "поздно": ("по'здно", "spät", "Adverb"), "посмотрись": ("посмотре'ться", "betrachte dich!", "Verb (v.), Imperativ du"),
    "про": ("про", "über, von", "Präposition mit Akkusativ; auch Vorsilbe"), "про-сыпаться": ("просыпа'ться", "aufwachen", "Verb (uv.), Infinitiv"), "просыпается": ("просыпа'ться", "er/sie wacht auf", "Verb (uv.), Präsens er/sie"),
    "просыпаешься": ("просыпа'ться", "du wachst auf", "Verb (uv.), Präsens du"), "просыпаются": ("просыпа'ться", "sie wachen auf", "Verb (uv.), Präsens sie (Mehrzahl)"), "пусто": ("пу'сто", "leer", "Adverb"),
    "раздеваться": ("раздева'ться", "sich ausziehen", "Verb (uv.), Infinitiv"), "рано": ("ра'но", "früh", "Adverb"), "светло": ("светло'", "hell", "Adverb"), "себя": ("себя'", "sich (selbst)", "Reflexivpronomen, Genitiv/Akkusativ"),
    "сладких": ("сла'дкий", "süß", "Adjektiv, Genitiv Pl."), "сладко": ("сла'дко", "süß", "Adverb"), "смеется": ("смея'ться", "er/sie lacht", "Verb (uv.), Präsens er/sie"),
    "смотреться": ("смотре'ться", "sich betrachten", "Verb (uv.), Infinitiv"), "смотрится": ("смотре'ться", "er/sie betrachtet sich", "Verb (uv.), Präsens er/sie"), "смотрюсь": ("смотре'ться", "ich betrachte mich", "Verb (uv.), Präsens ich"), "смотрятся": ("смотре'ться", "sie betrachten sich", "Verb (uv.), Präsens sie (Mehrzahl)"),
    "снов": ("сон", "die Träume", "Nomen m, Genitiv Pl."), "снова": ("сно'ва", "wieder, von Neuem", "Adverb"), "сном": ("сон", "der Schlaf", "Nomen m, Instrumental Sg."), "сон": ("сон", "der Schlaf, der Traum", "Nomen m, Nominativ/Akkusativ Sg."),
    "спальню": ("спа'льня", "das Schlafzimmer", "Nomen f, Akkusativ Sg."), "стирка": ("сти'рка", "die Wäsche, das Waschen", "Nomen f, Nominativ Sg."), "сыпаться": None,
    "тапок": ("та'пок", "der Hausschuh (umgangssprachlich)", "Nomen m, Nominativ/Akkusativ Sg."), "тапочку": ("та'почка", "der Hausschuh", "Nomen f, Akkusativ Sg."), "твоей": ("твой", "dein", "Possessivpronomen f, Präpositiv/Genitiv/Dativ/Instrumental Sg."),
    "тсс": ("тсс", "pst!", "Interjektion"), "тумбочке": ("ту'мбочка", "der Nachttisch", "Nomen f, Dativ/Präpositiv Sg."), "тумбочку": ("ту'мбочка", "der Nachttisch", "Nomen f, Akkusativ Sg."),
    "умываетесь": ("умыва'ться", "ihr wascht euch, Sie waschen sich", "Verb (uv.), Präsens ihr/Sie"), "умываешься": ("умыва'ться", "du wäschst dich", "Verb (uv.), Präsens du"), "ура": ("ура'", "hurra!", "Interjektion"),
    "чувствовать": ("чу'вствовать", "fühlen", "Verb (uv.), Infinitiv"), "чувствуете": ("чу'вствовать", "ihr fühlt, Sie fühlen", "Verb (uv.), Präsens ihr/Sie"), "чувствуетесь": None, "чувствуешь": ("чу'вствовать", "du fühlst", "Verb (uv.), Präsens du"),
    "шкатулка": ("шкату'лка", "das Schmuckkästchen", "Nomen f, Nominativ Sg."), "шкатулке": ("шкату'лка", "das Schmuckkästchen", "Nomen f, Dativ/Präpositiv Sg."),
    "атся": None, "ется": None, "ешься": None, "имся": None, "ится": None, "тся": None, "ться": None, "ца": None, "юсь": None,
}
EINTRAEGE = {k: tuple(_b(x) for x in v) if v else None for k, v in _ROH.items()}
