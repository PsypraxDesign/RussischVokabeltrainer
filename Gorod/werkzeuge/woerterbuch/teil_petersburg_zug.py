import re


def _b(t):
    return re.sub("(?<=[аеёиоуыэюяАЕЁИОУЫЭЮЯ])'", "́", t)


_ROH = {
    "бельем": ("бельё", "die Wäsche, die Bettwäsche", "Nomen n, Instrumental Sg. – nur Einzahl: бельём"),
    "бологое": ("Болого'е", "Bologoje (Stadt zwischen Moskau und Petersburg)", "Ortsname n, Akkusativ Sg. – че'рез Болого'е = über Bologoje"),
    "бологом": ("Болого'е", "Bologoje", "Ortsname n, Präpositiv Sg. – Präpositiv, denn wo? в Болого'м (beugt sich wie ein Adjektiv)"),
    "волочек": ("Вы'шний Волочёк", "Wyschni Wolotschok (Stadt)", "Ortsname m, Akkusativ Sg. – по'езд проезжа'ет Вы'шний Волочёк"),
    "вставайте": ("встава'ть", "aufstehen", "Verb, unvollendet, Imperativ Pl./höflich – встава'йте = stehen Sie auf"),
    "выйдите": ("вы'йти", "hinausgehen, aussteigen", "Verb, vollendet, Imperativ Pl./höflich – вы'йдите из ваго'на = verlassen Sie den Wagen (из + Genitiv)"),
    "выйду": ("вы'йти", "hinausgehen, aussteigen", "Verb, vollendet, 1. Pers. Sg. Zukunft – я вы'йду = ich werde aussteigen"),
    "выходите": ("выходи'ть", "aussteigen, hinausgehen", "Verb, unvollendet, 2. Pers. Pl./höflich – вы выхо'дите? = steigen Sie aus?"),
    "вышний": ("Вы'шний Волочёк", "Wyschni Wolotschok (Stadt)", "Teil des Ortsnamens, Akkusativ m – Вы'шний Волочёк"),
    "дневной": ("дневно'й", "Tages-", "Adjektiv, Nominativ m – дневно'й по'езд = Tageszug"),
    "вдали": ("вдали'", "in der Ferne", "Adverb – вдали' дере'вня = in der Ferne liegt ein Dorf"),
    "деревня": ("дере'вня", "das Dorf", "Nomen f, Nominativ Sg."),
    "лесом": ("лес", "der Wald", "Nomen m, Instrumental Sg. – Instrumental, denn wo? над ле'сом = über dem Wald"),
    "проезжаем": ("проезжа'ть", "durchfahren, vorbeifahren", "Verb, unvollendet, 1. Pers. Pl. – мы проезжа'ем по'ле = wir fahren am Feld vorbei (Akkusativ)"),
    "жаль": ("жаль", "schade", "Prädikativ – как жаль = wie schade"),
    "окуловку": ("Окуло'вка", "Okulowka (Stadt)", "Ortsname f, Akkusativ Sg. – Akkusativ nach че'рез: че'рез Окуло'вку"),
    "петербургу": ("Петербу'рг", "Petersburg", "Ortsname m, Dativ Sg. – Dativ nach к: к Петербу'ргу = auf Petersburg zu"),
    "подъезжаем": ("подъезжа'ть", "sich nähern (mit Fahrzeug)", "Verb, unvollendet, 1. Pers. Pl. – мы подъезжа'ем к + Dativ = wir nähern uns"),
    "половину": ("полови'на", "die Hälfte", "Nomen f, Akkusativ Sg. – Akkusativ, denn was? полови'ну пути' = den halben Weg"),
    "понравилась": ("понра'виться", "gefallen", "Verb, vollendet, Vergangenheit f – понра'вилась, wenn das Gefallende weiblich ist; wem? steht im Dativ"),
    "понравился": ("понра'виться", "gefallen", "Verb, vollendet, Vergangenheit m – мне понра'вился + Nominativ = mir hat … gefallen"),
    "примерно": ("приме'рно", "ungefähr, etwa", "Adverb – приме'рно полови'на = etwa die Hälfte"),
    "проехали": ("прое'хать", "durchfahren, vorbeifahren, zurücklegen", "Verb, vollendet, Vergangenheit Pl. – мы прое'хали Тверь = wir sind an Twer vorbei (Akkusativ)"),
    "санкт-петербургу": ("Санкт-Петербу'рг", "Sankt Petersburg", "Ortsname m, Dativ Sg. – Dativ nach к: к Санкт-Петербу'ргу"),
    "сдайте": ("сдать", "abgeben", "Verb, vollendet, Imperativ Pl./höflich – сда'йте бельё = geben Sie die Bettwäsche ab"),
    "чудово": ("Чу'дово", "Tschudowo (Stadt)", "Ortsname n, Akkusativ Sg. – че'рез Чу'дово = über Tschudowo"),
}

EINTRAEGE = {k: (_b(a), b, _b(c)) for k, (a, b, c) in _ROH.items()}
