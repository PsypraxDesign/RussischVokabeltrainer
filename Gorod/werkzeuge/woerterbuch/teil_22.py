# Wörterbuch zum Antippen, Teil 22 (erzeugt von woerterbuch.py zu static/woerterbuch.json)
# Küche: Wörter, die die Bausteine selbst zusammensetzen (Küchenuhr, Rezeptkarte, Teller)
# Schreibweise: Betonung als ' hinter dem Vokal; unten wird daraus U+0301.
import re


def _b(t):
    return re.sub("(?<=[аеёиоуыэюяАЕЁИОУЫЭЮЯ])'", "́", t)


_ROH = {
    "двадцати": ("два'дцать", "zwanzig", "Zahlwort, Genitiv – Genitiv, denn без + wovon? без двадцати' три = zwanzig vor drei"),
    "десяти": ("де'сять", "zehn", "Zahlwort, Genitiv – Genitiv, denn без + wovon? без десяти' три = zehn vor drei"),
    "пяти": ("пять", "fünf", "Zahlwort, Genitiv – Genitiv, denn без + wovon? без пяти' три = fünf vor drei"),
    "дзинь-дзинь": ("дзинь", "klingeling", "Lautmalerei – so klingelt der Küchentimer"),
    "ккал": ("килокало'рия", "kcal (Kilokalorie)", "Abkürzung für килокало'рии"),
    "кухонный": ("ку'хонный", "Küchen-", "Adjektiv, m Nominativ Sg. – ку'хонный та'ймер = der Küchentimer"),
    "минута": ("мину'та", "die Minute", "Nomen f, Nominativ Sg. – одна' мину'та = eine Minute"),
    "минуту": ("мину'та", "die Minute", "Nomen f, Akkusativ Sg. – Akkusativ, denn wie lange? жди мину'ту = warte eine Minute"),
    "питательность": ("пита'тельность", "der Nährwert", "Nomen f, Nominativ Sg. – von пита'ть (nähren)"),
    "полная": ("по'лный", "voll", "Adjektiv, f Nominativ Sg. – таре'лка по'лная = der Teller ist voll"),
    "посмотри": ("посмотре'ть", "schauen, ansehen", "Verb, vollendet, Imperativ (du) – посмотри' на часы' = schau auf die Uhr (на + Akkusativ: wohin?)"),
    "посуда": ("посу'да", "das Geschirr", "Nomen f, Nominativ Sg. – nur Einzahl; hier: Geräte und Geschirr zum Kochen"),
    "продукты": ("проду'кт", "das Lebensmittel", "Nomen m, Nominativ Pl. – проду'кты = die Lebensmittel, hier: die Zutaten"),
    "пуста": ("пусто'й", "leer", "Adjektiv, Kurzform f – таре'лка пуста' = der Teller ist leer"),
    "блюдце": ("блю'дце", "die Untertasse", "Nomen n, Akkusativ Sg. (wie Nominativ) – Akkusativ, denn на + wohin? на блю'дце = auf die Untertasse"),
    "повесь": ("пове'сить", "aufhängen, hängen (wohin?)", "Verb (vollendet), Imperativ Sg. – пове'сь фа'ртук на стул = häng die Schürze über den Stuhl"),
    "рецепт": ("реце'пт", "das Rezept", "Nomen m, Nominativ Sg. – реце'пт борща' = das Borschtsch-Rezept"),
    "ровно": ("ро'вно", "genau, Punkt …", "Adverb – ро'вно три часа' = Punkt drei Uhr"),
}

EINTRAEGE = {k: tuple(_b(x) for x in v) for k, v in _ROH.items()}
