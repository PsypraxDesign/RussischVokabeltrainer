# Wörterbuch zum Antippen, Teil 23 (erzeugt von woerterbuch.py zu static/woerterbuch.json)
# Kino im Mausoleum, Film „Alexander Newski“ (module/mavzoley/filme/nevskiy.js)
# Schreibweise: Betonung als ' hinter dem Vokal; unten wird daraus U+0301.
import re


def _b(t):
    return re.sub("(?<=[аеёиоуыэюяАЕЁИОУЫЭЮЯ])'", "́", t)


_ROH = {
    "александра": ("Алекса'ндр", "Alexander", "Eigenname m, Akkusativ Sg. – Akkusativ, denn попроси'ли + wen? попроси'ли Алекса'ндра = sie baten Alexander"),
    "александре": ("Алекса'ндр", "Alexander", "Eigenname m, Präpositiv Sg. – Präpositiv, denn об + worüber? фильм об Алекса'ндре = ein Film über Alexander"),
    "бондарчук": ("Бондарчу'к", "Bondartschuk", "Familienname eines russischen Regisseurs (drehte „Krieg und Frieden“)"),
    "вернуться": ("верну'ться", "zurückkehren", "Verb (vollendet), Infinitiv – попроси'ли верну'ться = sie baten, zurückzukehren"),
    "встали": ("встать", "sich hinstellen, antreten", "Verb (vollendet), Präteritum Pl. – они' вста'ли на льду' = sie traten auf dem Eis an"),
    "ливонии": ("Ливо'ния", "Livland", "Eigenname f, Genitiv Sg. – Genitiv, denn из + woher? из Ливо'нии = aus Livland (heute Lettland und Estland)"),
    "ливония": ("Ливо'ния", "Livland", "Eigenname f, Nominativ Sg. – das alte Livland im Baltikum"),
    "льду": ("лёд", "das Eis", "Nomen m, Präpositiv Sg. – Präpositiv, denn на + wo? на льду' = auf dem Eis"),
    "монголов": ("монго'л", "der Mongole", "Nomen m, Genitiv Pl. (belebt: wie Akkusativ) – победи'л монго'лов = er besiegte die Mongolen"),
    "музыку": ("му'зыка", "die Musik", "Nomen f, Akkusativ Sg. – Akkusativ, denn написа'л + was? написа'л му'зыку = er schrieb die Musik"),
    "нева": ("Нева'", "die Newa", "Eigenname f, Nominativ Sg. – der Fluss von Petersburg zum Finnischen Meerbusen"),
    "невском": ("Не'вский", "Newski („der von der Newa“)", "Beiname, Präpositiv Sg. – об Алекса'ндре Не'вском = über Alexander Newski"),
    "неву": ("Нева'", "die Newa", "Eigenname f, Akkusativ Sg. – Akkusativ, denn в + wohin? в Неву' = in die Newa"),
    "новгородцы": ("новгоро'дец", "der Nowgoroder", "Nomen m, Nominativ Pl. – die Einwohner von Но'вгород"),
    "об": ("о", "über", "Präposition + Präpositiv (vor Vokal: об) – фильм об Алекса'ндре = ein Film über Alexander"),
    "озера": ("о'зеро", "der See", "Nomen n, Genitiv Sg. – на льду' Чу'дского о'зера = auf dem Eis des Peipussees"),
    "орду": ("Орда'", "die Horde", "Nomen f, Akkusativ Sg. – Akkusativ, denn в + wohin? в Орду' = in die Horde"),
    "отступили": ("отступи'ть", "sich zurückziehen", "Verb (vollendet), Präteritum Pl. – Ры'цари отступи'ли = die Ritter zogen sich zurück"),
    "попросили": ("попроси'ть", "bitten", "Verb (vollendet), Präteritum Pl. – они' попроси'ли = sie baten"),
    "прокофьев": ("Проко'фьев", "Prokofjew", "Familienname des Komponisten Sergej Prokofjew"),
    "псков": ("Псков", "Pskow", "Eigenname m, Nominativ/Akkusativ Sg. – die Stadt westlich von Nowgorod"),
    "снял": ("снять", "drehen (einen Film)", "Verb (vollendet), Präteritum m – Эйзенште'йн снял фильм = Eisenstein drehte einen Film"),
    "фильм": ("фильм", "der Film", "Nomen m, Nominativ/Akkusativ Sg."),
    "хану": ("хан", "der Khan", "Nomen m, Dativ Sg. – Dativ, denn к + wem? к хану' = zum Khan"),
    "чудского": ("Чу'дский", "Peipus- (Tschudischer)", "Adjektiv, m/n Genitiv Sg. – Чу'дское о'зеро = der Peipussee"),
    "шведы": ("швед", "der Schwede", "Nomen m, Nominativ Pl. – шве'ды = die Schweden"),
    "эйзенштейн": ("Эйзенште'йн", "Eisenstein", "Familienname des Regisseurs Sergej Eisenstein"),
}

EINTRAEGE = {k: tuple(_b(x) for x in v) for k, v in _ROH.items()}
