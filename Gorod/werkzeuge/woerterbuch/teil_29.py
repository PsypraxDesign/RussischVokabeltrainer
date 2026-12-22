"""Wörterbuch, Teil 29: Café-Drumherum (werkzeuge/cafe/). ' nach dem Vokal = Betonung."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = {
    "бублик": ("бу'блик", "der Teigkringel", "Nomen m, Nominativ Sg."),
    "бублики": ("бу'блик", "der Teigkringel", "Nomen m, Nominativ Pl."),
    "буфете": ("буфе'т", "die Anrichte, das Büfett; der Imbiss", "Nomen m, Präpositiv Sg. – на буфе'те = auf der Anrichte"),
    "деревянная": ("деревя'нный", "hölzern, aus Holz", "Adjektiv, Nominativ Sg. f"),
    "диваном": ("дива'н", "das Sofa, die Polsterbank", "Nomen m, Instrumental Sg. – над дива'ном = über dem Sofa"),
    "забудьте": ("забы'ть", "vergessen", "Verb (vollendet), Imperativ (Sie, ihr) – не забу'дьте! = vergessen Sie nicht!"),
    "забыть": ("забы'ть", "vergessen", "Verb (vollendet), Grundform"),
    "закройте": ("закры'ть", "schließen, zumachen", "Verb (vollendet), Imperativ (Sie, ihr) – закро'йте! = machen Sie zu!"),
    "клетку": ("кле'тка", "das Karo; der Käfig", "Nomen f, Akkusativ Sg. – в кле'тку = kariert"),
    "пирожное": ("пиро'жное", "das Törtchen, das Gebäckstück", "Nomen n (wie ein Adjektiv gebeugt), Nominativ/Akkusativ Sg."),
    "пирожные": ("пиро'жное", "das Törtchen, das Gebäckstück", "Nomen n (wie ein Adjektiv gebeugt), Nominativ/Akkusativ Pl."),
    "полоску": ("поло'ска", "der Streifen", "Nomen f, Akkusativ Sg. – в поло'ску = gestreift"),
    "посетитель": ("посети'тель", "der Gast, der Besucher", "Nomen m, Nominativ Sg."),
    "расти": ("расти'", "wachsen", "Verb (unvollendet), Grundform – он растёт = er wächst"),
    "самоваре": ("самова'р", "der Samowar", "Nomen m, Präpositiv Sg. – в самова'ре = im Samowar"),
    "сахарнице": ("са'харница", "die Zuckerdose", "Nomen f, Präpositiv Sg. – в са'харнице = in der Zuckerdose"),
    "солонка": ("соло'нка", "der Salzstreuer", "Nomen f, Nominativ Sg."),
    "ью": ("-ью", "Endung", "Instrumental Sg. der weiblichen Wörter auf -ь – пе'ред две'рью = vor der Tür"),
}

EINTRAEGE = {k: tuple(_b(x) for x in v) for k, v in _ROH.items()}
