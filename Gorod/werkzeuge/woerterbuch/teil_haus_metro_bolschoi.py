"""Wörterbuch: Metrofahrt Universität → Bolschoi. ' nach dem Vokal = Betonung."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = {
    "большому": ("Большо'й теа'тр", "das Bolschoi-Theater („großes Theater“)", "Adjektiv m, Dativ Sg. – к Большо'му теа'тру = zum Bolschoi-Theater"),
    "воробьевы": ("Воробьёвы го'ры", "die Sperlingsberge", "Eigenname, Nominativ Pl."),
    "костюмах": ("костю'м", "das Kostüm, die Tracht", "Nomen m, Präpositiv Pl. – в костю'мах = in Trachten"),
    "культуры": ("культу'ра", "die Kultur", "Nomen f, Genitiv Sg. – Парк культу'ры = Kulturpark"),
    "москвой-рекой": ("Москва'-река'", "die Moskwa (Fluss)", "Eigenname f, Instrumental Sg. – над Москво'й-реко'й = über der Moskwa"),
    "московскому": ("моско'вский", "Moskauer", "Adjektiv m, Dativ Sg. – к Моско'вскому университе'ту"),
    "национальных": ("национа'льный", "national", "Adjektiv, Präpositiv Pl."),
    "переходите": ("переходи'ть", "hinübergehen, umsteigen", "Verb, Imperativ höflich (unvollendet)"),
    "спортивную": ("«Спорти'вная»", "Sportiwnaja (Station)", "Eigenname f, Akkusativ Sg."),
    "театральная": ("«Театра'льная»", "Teatralnaja (Theaterstation)", "Eigenname f, Nominativ Sg."),
    "театру": ("теа'тр", "das Theater", "Nomen m, Dativ Sg. – к теа'тру = zum Theater"),
    "университету": ("университе'т", "die Universität", "Nomen m, Dativ Sg. – к университе'ту = zur Universität"),
    "фарфоровую": ("фарфо'ровый", "aus Porzellan", "Adjektiv f, Akkusativ Sg."),
    "фарфоровые": ("фарфо'ровый", "aus Porzellan", "Adjektiv, Nominativ/Akkusativ Pl."),
    "фигуру": ("фигу'ра", "die Figur", "Nomen f, Akkusativ Sg."),
    "фрунзенскую": ("«Фру'нзенская»", "Frunsenskaja (Station)", "Eigenname f, Akkusativ Sg."),
}
_ROH["театральную"] = ("«Театра'льная»", "Teatralnaja (Theaterstation)", "Eigenname f, Akkusativ Sg.")

_ROH["поездка"] = ("пое'здка", "die Fahrt, die Reise", "Nomen f, Nominativ Sg.")

EINTRAEGE = {k: tuple(_b(x) for x in v) for k, v in _ROH.items()}
