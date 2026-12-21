# Drumherum des Bades: alles, was beim Entdecken antippbar ist, aber in keiner Stufe abgefragt wird.
# (id, Russisch, Deutsch, Genus, Beispielsatz, Satz auf Deutsch, Hinweis)
# Die Flächen meldet module/vannaya/raum3d.js unter diesen ids (k.zone).
U = [
 ("pol", "пол", "der Boden, der Fußboden", "m", "Пол в ва́нной тёплый.", "Der Boden im Bad ist warm.",
  "на полу́ – auf dem Boden (wo? → Präpositiv mit Sonderendung -у́); в ва́нной – im Bad (ва́нная ко́мната: Adjektiv, Präpositiv -ой)"),
 ("stena", "стена́", "die Wand", "f", "На стене́ виси́т зе́ркало.", "An der Wand hängt ein Spiegel.",
  "на стене́ – an der Wand (wo? → Präpositiv, Endung -е); Mehrzahl сте́ны (die Betonung springt nach vorn)"),
 ("plitka", "пли́тка", "die Fliese, die Fliesen", "f", "Пли́тка на стене́ све́тлая.", "Die Fliesen an der Wand sind hell.",
  "пли́тка steht oft für alle Fliesen zusammen; auch „Kochplatte“ und „Tafel“ (пли́тка шокола́да)"),
 ("potolok", "потоло́к", "die Decke", "m", "Потоло́к в ва́нной бе́лый.", "Die Decke im Bad ist weiß.",
  "на потолке́ – an der Decke (wo? → Präpositiv, Endung -е; das о fällt aus: потоло́к → потолка́)"),
 ("okno", "окно́", "das Fenster", "n", "Окно́ в ва́нной из ма́тового стекла́.", "Das Fenster im Bad ist aus Milchglas.",
  "из ма́тового стекла́ – aus mattem Glas (из + Genitiv, Endung -а); ма́товое стекло́ – Milchglas (man sieht nicht hindurch)"),
 ("podokonnik", "подоко́нник", "die Fensterbank", "m", "На подоко́ннике стои́т цвето́к.", "Auf der Fensterbank steht eine Blume.",
  "на подоко́ннике – auf der Fensterbank (wo? → Präpositiv, Endung -е); под + окно́: was unter dem Fenster ist"),
 ("tsvetok", "цвето́к", "die Blume, die Topfpflanze", "m", "Цвето́к лю́бит вла́жный во́здух.", "Die Pflanze mag feuchte Luft.",
  "Mehrzahl цветы́; цвето́к в горшке́ – die Topfpflanze"),
 ("dver", "дверь", "die Tür", "f", "Закро́й дверь, пожа́луйста.", "Mach bitte die Tür zu.",
  "дверь – Akkusativ gleich wie Nominativ (закро́й дверь); weiblich auf -ь: э́та дверь; Mehrzahl две́ри; закры́ть / откры́ть – zu- / aufmachen"),
 ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа на потолке́ кру́глая.", "Die Lampe an der Decke ist rund.",
  "на потолке́ – an der Decke (wo? → Präpositiv, Endung -е); включи́ть ла́мпу – die Lampe einschalten (wen/was? → Akkusativ, -а wird zu -у)"),
 ("podsvetka", "подсве́тка", "die Beleuchtung (über dem Spiegel)", "f", "Над зе́ркалом подсве́тка.", "Über dem Spiegel ist eine Beleuchtung.",
  "над зе́ркалом – über dem Spiegel (над + Instrumental: wo? → Endung -ом); подсве́тка – von под- und свет (das Licht)"),
 ("ventilyatsiya", "вентиля́ция", "die Lüftung", "f", "Вентиля́ция убира́ет пар.", "Die Lüftung zieht den Dampf ab.",
  "пар – der Dampf; убира́ть – wegräumen, entfernen"),
 ("rozetka", "розе́тка", "die Steckdose", "f", "Фен включён в розе́тку.", "Der Föhn ist eingesteckt.",
  "в розе́тку – in die Steckdose (в + Akkusativ: wohin?, -а wird zu -у); включён – eingeschaltet, angeschlossen (Kurzform)"),
 ("polotentsesushitel", "полотенцесуши́тель", "der Handtuchheizkörper", "m", "Полоте́нца со́хнут на полотенцесуши́теле.", "Die Handtücher trocknen auf dem Handtuchheizkörper.",
  "полоте́нце + суши́ть: „Handtuchtrockner“; со́хнуть – (von selbst) trocknen"),
 ("kovrik", "ко́врик", "die Badematte", "m", "Ко́врик лежи́т пе́ред ва́нной.", "Die Badematte liegt vor der Badewanne.",
  "пе́ред ва́нной – vor der Badewanne (пе́ред + Instrumental: -а wird zu -ой); ко́врик – kleiner Teppich (ковёр)"),
 ("shkafchik", "шка́фчик", "das Schränkchen", "m", "Под ра́ковиной шка́фчик.", "Unter dem Waschbecken ist ein Schränkchen.",
  "под ра́ковиной – unter dem Waschbecken (под + Instrumental bei wo?: -а wird zu -ой); шка́фчик – kleiner шкаф (Schrank)"),
 ("stoleshnitsa", "столе́шница", "die Platte (des Waschtischs)", "f", "На столе́шнице лежи́т расчёска.", "Auf der Platte liegt ein Kamm.",
  "на столе́шнице – auf der Platte (wo? → Präpositiv, Endung -е); столе́шница – die Platte eines Tisches (стол)"),
 ("polochka", "по́лочка", "die Ablage", "f", "На по́лочке стоя́т духи́.", "Auf der Ablage steht das Parfüm.",
  "на по́лочке – auf der Ablage (wo? → Präpositiv, Endung -е); по́лочка – kleines Brett, Verkleinerung von по́лка"),
 ("polka", "по́лка", "das Regal", "f", "На по́лке лежа́т полоте́нца.", "Auf dem Regal liegen Handtücher.",
  "на по́лке – auf dem Regal (Präpositiv); кни́жная по́лка – das Bücherregal"),
 ("korzina", "корзи́на для белья́", "der Wäschekorb", "f", "Гря́зное бельё лежи́т в корзи́не.", "Die schmutzige Wäsche liegt im Korb.",
  "в корзи́не – im Korb (wo? → Präpositiv, Endung -е); для белья́ – für die Wäsche (для + Genitiv von бельё)"),
 ("poroshok", "стира́льный порошо́к", "das Waschpulver", "m", "Стира́льный порошо́к стои́т на маши́не.", "Das Waschpulver steht auf der Maschine.",
  "порошо́к – Pulver (von по́рох, Schießpulver); стира́льный – Wasch- (von стира́ть)"),
 ("yorshik", "ёршик", "die Klobürste", "m", "Ёршик стои́т ря́дом с унита́зом.", "Die Klobürste steht neben der Toilette.",
  "ря́дом с унита́зом – neben der Toilette (ря́дом с + Instrumental, -ом); ёрш ist der Kaulbarsch – ein stacheliger Fisch, ёршик ist „Stachel-Bürste“"),
 ("utochka", "у́точка", "das Gummientchen", "f", "Ребёнок игра́ет с у́точкой.", "Das Kind spielt mit dem Gummientchen.",
  "с у́точкой – mit dem Entchen (игра́ть с + Instrumental, -а wird zu -ой); у́точка – Verkleinerung von у́тка (die Ente); рези́новая у́точка – die Gummiente"),
 ("vatnye_diski", "ва́тные ди́ски", "die Wattepads", "pl", "Ва́тные ди́ски лежа́т в стака́не.", "Die Wattepads liegen im Glas.",
  "в стака́не – im Glas (wo? → Präpositiv, Endung -е); ва́та – die Watte; диск – die Scheibe"),
 ("musornoe_vedro", "му́сорное ведро́", "der Mülleimer", "n", "Му́сорное ведро́ стои́т у ра́ковины.", "Der Mülleimer steht beim Waschbecken.",
  "у ра́ковины – beim Waschbecken (у + Genitiv, Endung -ы); му́сор – der Müll; ведро́ – der Eimer"),
]

SOLL = [u[0] for u in U]
BLOCK = [dict(id=i, ru=ru, de=de, genus=g, satz=satz, satz_de=satz_de, hinweis=h) for i, ru, de, g, satz, satz_de, h in U]


def pruefe(block, ids):
    f = []
    ist = [w["id"] for w in block]
    if len(set(ist)) != len(ist):
        f.append("doppelte ids")
    for w in block:
        for k in ("ru", "de", "satz", "satz_de", "hinweis"):
            if not w.get(k):
                f.append(f"{w['id']}: '{k}' fehlt")
        if w["genus"] not in ("m", "f", "n", "pl"):
            f.append(f"{w['id']}: Genus '{w['genus']}'")
        for teil in w["ru"].split():
            if "\u0301" not in teil and "ё" not in teil and sum(c in "аеёиоуыэюя" for c in teil) > 1:
                f.append(f"{w['id']}: Betonung fehlt in '{teil}'")
    return f
