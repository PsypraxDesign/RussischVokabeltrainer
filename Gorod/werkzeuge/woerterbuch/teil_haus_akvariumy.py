"""Wörterbuch, Aquaristikabteilung. ' nach dem Vokal = Betonung."""


def _b(t):
    return t.replace("'", "\u0301")


_ROH = """
аквариум|аква'риум|das Aquarium|Nomen m, Nominativ/Akkusativ Sg.
аквариумами|аква'риум|das Aquarium|Nomen m, Instrumental Pl.
аквариумах|аква'риум|das Aquarium|Nomen m, Präpositiv Pl.
аквариуме|аква'риум|das Aquarium|Nomen m, Präpositiv Sg.
аквариумом|аква'риум|das Aquarium|Nomen m, Instrumental Sg.
аквариуму|аква'риум|das Aquarium|Nomen m, Dativ Sg.
акк|акк.|Abkürzung für Akkusativ|Abkürzung
бактерии|бакте'рия|die Bakterie|Nomen f, Nominativ Pl.
вверх|вверх|nach oben|Adverb (wohin?)
включают|включа'ть|einschalten|Verb, они' включа'ют
владычицей|влады'чица|die Herrscherin|Nomen f, Instrumental Sg.
водоросли|во'доросль|die Wasserpflanze, Alge|Nomen f, Nominativ Pl.
водоросль|во'доросль|die Wasserpflanze, Alge|Nomen f, Nominativ Sg.
гравием|гра'вий|der Kies|Nomen m, Instrumental Sg.
гравий|гра'вий|der Kies|Nomen m, Nominativ/Akkusativ Sg.
грот|грот|die Höhle, Grotte|Nomen m, Nominativ Sg.
гроте|грот|die Höhle, Grotte|Nomen m, Präpositiv Sg.
гуппи|гу'ппи|der Guppy|Nomen (unveränderlich)
делала|де'лать|machen, tun|Verb, Vergangenheit f
дне|дно|der Grund, Boden (eines Gewässers)|Nomen n, Präpositiv Sg.
дно|дно|der Grund, Boden (eines Gewässers)|Nomen n, Nominativ Sg.
должны|до'лжен|müssen|Kurzform Pl. – они' должны'
жадничать|жа'дничать|gierig sein|Verb, Grundform
заболеют|заболе'ть|krank werden|Verb, они' заболе'ют
замок|за'мок|das Schloss (Gebäude)|Nomen m, Nominativ Sg.
захотела|захоте'ть|wollen, Lust bekommen|Verb, Vergangenheit f
золота|зо'лото|das Gold|Nomen n, Genitiv Sg.
золотую|золото'й|golden|Adjektiv f, Akkusativ
качество|ка'чество|die Qualität|Nomen n, Akkusativ Sg.
кислород|кислоро'д|der Sauerstoff|Nomen m, Akkusativ Sg.
коралл|кора'лл|die Koralle|Nomen m, Nominativ Sg.
кораллами|кора'лл|die Koralle|Nomen m, Instrumental Pl.
кораллом|кора'лл|die Koralle|Nomen m, Instrumental Sg.
корми|корми'ть|füttern|Verb, Befehlsform
кормите|корми'ть|füttern|Verb, Befehlsform (Sie)
корыто|коры'то|der Trog|Nomen n, Nominativ/Akkusativ Sg.
коряга|коря'га|die Wurzel (knorriges Holz)|Nomen f, Nominativ Sg.
коряге|коря'га|die Wurzel (knorriges Holz)|Nomen f, Präpositiv Sg.
корягой|коря'га|die Wurzel (knorriges Holz)|Nomen f, Instrumental Sg.
корягу|коря'га|die Wurzel (knorriges Holz)|Nomen f, Akkusativ Sg.
креветка|креве'тка|die Garnele|Nomen f, Nominativ Sg.
креветки|креве'тка|die Garnele|Nomen f, Nominativ Pl. / Genitiv Sg.
креветку|креве'тка|die Garnele|Nomen f, Akkusativ Sg.
креветок|креве'тка|die Garnele|Nomen f, Genitiv Pl.
крышке|кры'шка|der Deckel|Nomen f, Präpositiv Sg.
ловил|лови'ть|fangen, fischen|Verb, Vergangenheit m
медленно|ме'дленно|langsam|Adverb
мокрыми|мо'крый|nass|Adjektiv, Instrumental Pl.
молча|мо'лча|schweigend|Adverb
морской|морско'й|Meeres-|Adjektiv, Instrumental f
морском|морско'й|Meeres-|Adjektiv, Präpositiv m
насыпают|насыпа'ть|hineinschütten|Verb, они' насыпа'ют
насыпьте|насы'пать|hineinschütten|Verb, Befehlsform (Sie)
неон|нео'н|der Neonsalmler|Nomen m, Nominativ Sg.
неонов|нео'н|der Neonsalmler|Nomen m, Akkusativ Pl.
неоны|нео'н|der Neonsalmler|Nomen m, Nominativ Pl.
обогреватель|обогрева'тель|der Heizstab|Nomen m, Nominativ/Akkusativ Sg.
оборудование|обору'дование|die Ausrüstung, das Zubehör|Nomen n, Nominativ Sg.
отмечены|отме'тить|markieren|Partizip – они' отме'чены (sind markiert)
отнес|отнести'|hinbringen|Verb, Vergangenheit m – отнёс
отпусти|отпусти'ть|freilassen|Verb, Befehlsform
отпустил|отпусти'ть|freilassen|Verb, Vergangenheit m
пестрые|пёстрый|bunt|Adjektiv Pl.
плавают|пла'вать|schwimmen|Verb, они' пла'вают
поймал|пойма'ть|fangen|Verb, Vergangenheit m
ползет|ползти'|kriechen|Verb, она' ползёт
посадите|посади'ть|pflanzen|Verb, Befehlsform (Sie)
пресная|пре'сный|Süß- (Wasser)|Adjektiv f
проверь|прове'рить|prüfen|Verb, Befehlsform
просила|проси'ть|bitten|Verb, Vergangenheit f
простор|просто'р|der viele Platz, die Weite|Nomen m, Akkusativ Sg.
растении|расте'ние|die Pflanze|Nomen n, Präpositiv Sg.
рыб|ры'ба|der Fisch|Nomen f, Genitiv Pl.
рыба-клоун|ры'ба-кло'ун|der Clownfisch|Nomen f, Nominativ Sg.
рыбки|ры'бка|das Fischlein|Nomen f, Nominativ Pl. / Genitiv Sg.
рыбок|ры'бка|das Fischlein|Nomen f, Genitiv/Akkusativ Pl.
рыбу-клоуна|ры'ба-кло'ун|der Clownfisch|Nomen f, Akkusativ Sg.
сачка|сачо'к|der Kescher|Nomen m, Genitiv Sg.
сачок|сачо'к|der Kescher|Nomen m, Nominativ/Akkusativ Sg.
скалярию|скаля'рия|der Skalar|Nomen f, Akkusativ Sg.
скалярия|скаля'рия|der Skalar|Nomen f, Nominativ Sg.
слабо|сла'бо|schwach|Adverb
сом|сом|der Wels|Nomen m, Nominativ Sg.
сома|сом|der Wels|Nomen m, Akkusativ/Genitiv Sg.
сомов|сом|der Wels|Nomen m, Genitiv Pl.
спешит|спеши'ть|sich beeilen|Verb, она' спеши'т
средство|сре'дство|das Mittel|Nomen n, Nominativ/Akkusativ Sg.
стаей|ста'я|der Schwarm|Nomen f, Instrumental Sg.
старуха|стару'ха|die alte Frau|Nomen f, Nominativ Sg.
старухи|стару'ха|die alte Frau|Nomen f, Genitiv Sg.
старухой|стару'ха|die alte Frau|Nomen f, Instrumental Sg.
стекле|стекло'|das Glas, die Scheibe|Nomen n, Präpositiv Sg.
стеллажом|стелла'ж|das Regal|Nomen m, Instrumental Sg.
темно-синяя|тёмно-си'ний|dunkelblau|Adjektiv f
темноту|темнота'|die Dunkelheit|Nomen f, Akkusativ Sg.
температуру|температу'ра|die Temperatur|Nomen f, Akkusativ Sg.
тесты|тест|der Test|Nomen m, Nominativ Pl.
тумбу|ту'мба|der Unterschrank, Sockel|Nomen f, Akkusativ Sg.
улитка|ули'тка|die Schnecke|Nomen f, Nominativ Sg.
улитки|ули'тка|die Schnecke|Nomen f, Nominativ Pl.
улитку|ули'тка|die Schnecke|Nomen f, Akkusativ Sg.
улиток|ули'тка|die Schnecke|Nomen f, Genitiv Pl.
уплыла|уплы'ть|fortschwimmen|Verb, Vergangenheit f
учительницей|учи'тельница|die Lehrerin|Nomen f, Instrumental Sg.
фильтр|фильтр|der Filter|Nomen m, Nominativ/Akkusativ Sg.
фильтре|фильтр|der Filter|Nomen m, Präpositiv Sg.
фильтром|фильтр|der Filter|Nomen m, Instrumental Sg.
хотела|хоте'ть|wollen|Verb, Vergangenheit f
царицей|цари'ца|die Zarin|Nomen f, Instrumental Sg.
чистой|чи'стый|sauber|Adjektiv f, Instrumental
шагов|шаг|der Schritt|Nomen m, Genitiv Pl.
шум|шум|der Lärm|Nomen m, Akkusativ Sg.
"""

EINTRAEGE = {}
for _z in _ROH.strip().splitlines():
    _k, *_v = _z.split("|")
    EINTRAEGE[_k] = tuple(_b(x) for x in _v)
