# Wörterbuch zum Antippen, Teil 27 (erzeugt von woerterbuch.py zu static/woerterbuch.json)
# Bad, Stufe „Morgenroutine“ (werkzeuge/vannaya/utro.py, 21.12.2026)
# Schreibweise: Betonung als ' hinter dem Vokal; unten wird daraus U+0301.
import re


def _b(t):
    return re.sub("(?<=[аеёиоуыэюяАЕЁИОУЫЭЮЯ])'", "́", t)


_ROH = {
    "аккуратно": ("аккура'тно", "vorsichtig, ordentlich", "Adverb – Аккура'тно! = Vorsichtig!"),
    "брр": ("брр", "brr", "Ausruf – wenn einem kalt ist"),
    "ванну": ("ва'нна", "die Badewanne, das Bad", "Nomen f, Akkusativ Sg. – принима'ть ва'нну = baden (wörtlich: ein Bad nehmen)"),
    "взвешиваться": ("взве'шиваться", "sich wiegen", "Verb (unvollendet, mit -ся), Infinitiv"),
    "взвешиваюсь": ("взве'шиваться", "sich wiegen", "Verb (unvollendet, mit -ся), 1. Person Sg. Präsens – я взве'шиваюсь = ich wiege mich"),
    "вставать": ("встава'ть", "aufstehen", "Verb (unvollendet), Infinitiv – я встаю', он встаёт"),
    "встает": ("встава'ть", "aufstehen", "Verb (unvollendet), 3. Person Sg. Präsens – он встаёт = er steht auf"),
    "вытирается": ("вытира'ться", "sich abtrocknen", "Verb (unvollendet, mit -ся), 3. Person Sg. Präsens – он вытира'ется = er trocknet sich ab"),
    "вытираться": ("вытира'ться", "sich abtrocknen", "Verb (unvollendet, mit -ся), Infinitiv"),
    "вытираюсь": ("вытира'ться", "sich abtrocknen", "Verb (unvollendet, mit -ся), 1. Person Sg. Präsens – я вытира'юсь = ich trockne mich ab"),
    "ванны": ("ва́нна", "die Badewanne, das Bad", "Nomen f, Genitiv Sg. – по́сле ва́нны = nach dem Bad (nach по́сле steht der Genitiv: -а wird zu -ы)"),
    "духами": ("духи́", "das Parfüm", "Nomen, nur Plural, Instrumental – ду́шится духа́ми = sie parfümiert sich mit Parfüm (womit? → Endung -ами)"),
    "глаза": ("глаз", "das Auge", "Nomen m, Nominativ Pl. – глаза' = die Augen (Mehrzahl auf betontes -а')"),
    "деда": ("Дед Моро'з", "Väterchen Frost (der russische Weihnachtsmann)", "Nomen m, Genitiv Sg. – как у Де'да Моро'за = wie bei Väterchen Frost (у + Genitiv); beide Teile werden gebeugt"),
    "мороза": ("Дед Моро'з", "Väterchen Frost (der russische Weihnachtsmann)", "Nomen m, Genitiv Sg. – как у Де'да Моро'за = wie bei Väterchen Frost; моро'з allein = der Frost"),
    "дезодорантом": ("дезодора'нт", "das Deo", "Nomen m, Instrumental Sg. – по'льзоваться дезодора'нтом = Deo benutzen (womit? → Endung -ом)"),
    "душится": ("души'ться", "sich parfümieren", "Verb (unvollendet, mit -ся), 3. Person Sg. Präsens – он/она' ду'шится (die Betonung springt nach vorn)"),
    "душиться": ("души'ться", "sich parfümieren", "Verb (unvollendet, mit -ся), Infinitiv – von духи' (Parfüm); я душу'сь, он ду'шится"),
    "душусь": ("души'ться", "sich parfümieren", "Verb (unvollendet, mit -ся), 1. Person Sg. Präsens – я душу'сь"),
    "з": ("з", "der Buchstabe з (s, stimmhaft)", "Buchstabe – in ма'зать wird з zu ж: она' ма'жет"),
    "завтракать": ("за'втракать", "frühstücken", "Verb (unvollendet), Infinitiv – иду' за'втракать = ich gehe frühstücken (nach идти' steht der Infinitiv)"),
    "килограммов": ("килогра'мм", "das Kilogramm", "Nomen m, Genitiv Pl. – се'мьдесят килогра'ммов = siebzig Kilo (ab 5: Genitiv Plural)"),
    "кожа": ("ко'жа", "die Haut", "Nomen f, Nominativ Sg."),
    "косметику": ("косме'тика", "die Kosmetik", "Nomen f, Akkusativ Sg. – кладёт косме'тику = legt die Kosmetik (was? → -а wird zu -у)"),
    "косметичку": ("косме'тичка", "die Kosmetiktasche", "Nomen f, Akkusativ Sg. – в косме'тичку = in die Kosmetiktasche (wohin? → -а wird zu -у)"),
    "красивые": ("краси'вый", "schön", "Adjektiv, Nominativ Pl. – краси'вые во'лосы = schöne Haare"),
    "красит": ("кра'сить", "färben, schminken, streichen", "Verb (unvollendet), 3. Person Sg. Präsens – она' кра'сит гу'бы = sie schminkt sich die Lippen"),
    "моется": ("мы'ться", "sich waschen", "Verb (unvollendet, mit -ся), 3. Person Sg. Präsens – он мо'ется = er wäscht sich (мы- wird zu мо-)"),
    "мокрое": ("мо'крый", "nass", "Adjektiv, n Nominativ Sg. – полоте'нце мо'крое = das Handtuch ist nass"),
    "нормально": ("норма'льно", "in Ordnung, normal", "Adverb – Норма'льно! = In Ordnung!"),
    "ноготь": ("но'готь", "der Fingernagel", "Nomen m, Nominativ Sg. – Mehrzahl но'гти (das о fällt aus)"),
    "ногти": ("но'готь", "der Fingernagel", "Nomen m, Akkusativ Pl. – стричь но'гти = die Nägel schneiden (das о fällt aus)"),
    "ножницами": ("но'жницы", "die Schere", "Nomen, nur Plural, Instrumental – но'жницами = mit der Schere"),
    "открывать": ("открыва'ть", "öffnen, aufdrehen", "Verb (unvollendet), Infinitiv – открыва'ть кран = den Hahn aufdrehen"),
    "открываю": ("открыва'ть", "öffnen, aufdrehen", "Verb (unvollendet), 1. Person Sg. Präsens – я открыва'ю кран = ich drehe den Hahn auf"),
    "пене": ("пе'на", "der Schaum", "Nomen f, Präpositiv Sg. – в пе'не = im Schaum, voller Schaum (wo? → Endung -е)"),
    "побриться": ("побри'ться", "sich rasieren (einmal, fertig)", "Verb (vollendet, mit -ся), Infinitiv – unvollendet: бри'ться"),
    "полотенцем": ("полоте'нце", "das Handtuch", "Nomen n, Instrumental Sg. – полоте'нцем = mit dem Handtuch (womit? → Endung -ем)"),
    "просыпаться": ("просыпа'ться", "aufwachen", "Verb (unvollendet, mit -ся), Infinitiv"),
    "просыпаюсь": ("просыпа'ться", "aufwachen", "Verb (unvollendet, mit -ся), 1. Person Sg. Präsens – я просыпа'юсь = ich wache auf"),
    "ресницы": ("ресни'ца", "die Wimper", "Nomen f, Akkusativ Pl. – кра'сить ресни'цы = die Wimpern tuschen"),
    "розами": ("ро'за", "die Rose", "Nomen f, Instrumental Pl. – па'хнет ро'зами = riecht nach Rosen (па'хнуть + Instrumental)"),
    "сразу": ("сра'зу", "sofort, gleich", "Adverb"),
    "стрижет": ("стричь", "schneiden (Haare, Nägel)", "Verb (unvollendet), 3. Person Sg. Präsens – он стрижёт но'гти = er schneidet sich die Nägel"),
    "стричь": ("стричь", "schneiden (Haare, Nägel)", "Verb (unvollendet), Infinitiv – я стригу', он стрижёт"),
    "сухие": ("сухо'й", "trocken", "Adjektiv, Nominativ Pl. – во'лосы сухи'е = die Haare sind trocken"),
    "сь": ("-сь", "Endung", "Rückbezügliche Endung nach einem Vokal: я умыва'юсь; nach einem Konsonanten steht -ся: он умыва'ется"),
    "тапочках": ("та'почки", "die Hausschuhe", "Nomen, Präpositiv Pl. – в та'почках = in Hausschuhen (wo? → Endung -ах)"),
    "умываться": ("умыва'ться", "sich (das Gesicht) waschen", "Verb (unvollendet, mit -ся), Infinitiv"),
    "умываюсь": ("умыва'ться", "sich (das Gesicht) waschen", "Verb (unvollendet, mit -ся), 1. Person Sg. Präsens – я умыва'юсь = ich wasche mir das Gesicht"),
    "щетку": ("щётка", "die Bürste", "Nomen f, Akkusativ Sg. – на щётку = auf die Bürste (wohin? → -а wird zu -у)"),
    "яркие": ("я'ркий", "hell, strahlend, leuchtend", "Adjektiv, Nominativ Pl. – глаза' я'ркие = die Augen strahlen"),
}

EINTRAEGE = {k: tuple(_b(x) for x in v) for k, v in _ROH.items()}
