"""Wörterbuch, Teil 36: Durchsagen auf den Bahnsteigen der Metro. ' nach dem Vokal = Betonung."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = {
    "бегите": ("бежа'ть", "rennen, laufen", "Verb, unvollendet, Imperativ (Sie/ihr) – не беги'те = rennen Sie nicht"),
    "вежливы": ("ве'жливый", "höflich", "Kurzform Pl. – бу'дьте ве'жливы = seien Sie höflich"),
    "внимательны": ("внима'тельный", "aufmerksam", "Kurzform Pl. – бу'дьте внима'тельны = seien Sie aufmerksam"),
    "вокзалу": ("вокза'л", "der Bahnhof", "Nomen m, Dativ Sg. – к вокза'лу = zum Bahnhof"),
    "входите": ("входи'ть", "hineingehen, einsteigen", "Verb, unvollendet, Imperativ (Sie/ihr)"),
    "дверям": ("дверь", "die Tür", "Nomen f, Dativ Pl. – к дверя'м = an die Türen"),
    "детьми": ("де'ти", "die Kinder", "Nomen, Pl. von ребёнок, Instrumental – с детьми' = mit Kindern"),
    "киевскому": ("ки'евский", "Kiewer, Kiew-", "Adjektiv m, Dativ Sg. – к Ки'евскому вокза'лу"),
    "людям": ("лю'ди", "die Menschen, Leute", "Nomen, Pl. von челове'к, Dativ – wem? лю'дям"),
    "московское": ("моско'вский", "Moskauer", "Adjektiv n, Nominativ/Akkusativ Sg. – Моско'вское метро', моско'вское вре'мя"),
    "опасно": ("опа'сно", "gefährlich", "Adverb / Zustandswort – э'то опа'сно = das ist gefährlich"),
    "пересадку": ("переса'дка", "das Umsteigen", "Nomen f, Akkusativ Sg. – сде'лать переса'дку = umsteigen"),
    "пожилым": ("пожило'й", "älter, betagt", "Adjektiv, Dativ Pl. – пожилы'м лю'дям = älteren Menschen"),
    "позовите": ("позва'ть", "rufen, herbeirufen", "Verb, vollendet, Imperativ (Sie/ihr)"),
    "половины": ("полови'на", "die Hälfte", "Nomen f, Genitiv Sg. – с полови'ны шесто'го = ab halb sechs"),
    "придет": ("прийти'", "kommen, ankommen", "Verb, vollendet, Futur, он/она'/оно' – придёт = wird kommen"),
    "прислоняйтесь": ("прислоня'ться", "sich anlehnen", "Verb, unvollendet, Imperativ (Sie/ihr) – не прислоня'йтесь"),
    "следующий": ("сле'дующий", "der nächste, folgende", "Adjektiv m, Nominativ Sg."),
    "трогайте": ("тро'гать", "berühren, anfassen", "Verb, unvollendet, Imperativ (Sie/ihr) – не тро'гайте"),
    "уступайте": ("уступа'ть", "überlassen, abtreten", "Verb, unvollendet, Imperativ (Sie/ihr) – wem? + Dativ, was? + Akkusativ"),
    "часу": ("час", "die Stunde; ein Uhr", "Nomen m, Genitiv Sg. – besondere Form auf -у: до ча'су но'чи = bis ein Uhr nachts"),
    "чужую": ("чужо'й", "fremd", "Adjektiv f, Akkusativ Sg. – чужу'ю су'мку"),
}

EINTRAEGE = {k: tuple(_b(x) for x in v) for k, v in _ROH.items()}
