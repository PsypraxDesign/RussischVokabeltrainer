"""Wörterbuch: Formen aus den Selbstversuchen (static/bausteine/versuch.js). ' = Betonung hinter dem Vokal."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = """
алфавиту|алфави'т|dem Alphabet (nach dem Alphabet)|Nomen m, Dativ Sg.
аша|Аш|Aschs (Solomon Asch, Psychologe)|Name m, Genitiv
белорусского|белору'сский|Weißrussischen (Belorussischer Bahnhof)|Adjektiv m, Genitiv Sg.
бросков|бросо'к|Würfe|Nomen m, Genitiv Pl.
бросят|бро'сить|sie werfen (man wirft)|Verb, 3. Person Pl. (Zukunft)
думаете|ду'мать|Sie meinen, ihr denkt|Verb, 2. Person Pl.
заметил|заме'тить|bemerkt (er)|Verb, Vergangenheit m
подтверждают|подтвержда'ть|sie bestätigen|Verb, 3. Person Pl.
послушать|послу'шать|anhören, sich anhören|Verb, Grundform
посчитайте|посчита'ть|rechnen Sie, zählen Sie|Verb, Imperativ
соберите|собра'ть|setzen Sie zusammen, sammeln Sie|Verb, Imperativ
согласились|согласи'ться|Sie haben zugestimmt, sie stimmten zu|Verb, Vergangenheit Pl.
"""

# Kunstsilben (Ebbinghaus-Versuch, absichtlich ohne Bedeutung) und Silbenteile: kein Wort, nicht antippbar
_KEINE_WOERTER = "дэк зуф мив рох тыж гац луш фиц бож вэг хюм ро".split()

EINTRAEGE = {}
for _z in _ROH.strip().split("\n"):
    _k, _g, _d, _f = _z.split("|")
    EINTRAEGE[_k] = (_b(_g), _d, _f)
EINTRAEGE.update({_k: None for _k in _KEINE_WOERTER})
