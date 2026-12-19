# Drumherum der Küche: alles, was beim Entdecken antippbar ist, aber in keiner Stufe abgefragt wird.
# (id, Russisch, Deutsch, Genus, Beispielsatz, Satz auf Deutsch, Hinweis)
# Die ids stehen so im Vertrag; der Bauplan in module/kukhnya/*.js meldet die Flächen unter diesen ids.
U = [
 ("pol", "пол", "der Boden, der Fußboden", "m", "Пол на ку́хне чи́стый.", "Der Boden in der Küche ist sauber.",
  "на полу́ – auf dem Boden (Sonderendung -у́); ку́хня steht hier im Präpositiv: на ку́хне"),
 ("stena", "стена́", "die Wand", "f", "На стене́ вися́т часы́.", "An der Wand hängt eine Uhr.",
  "на стене́ – an der Wand (wo? → Präpositiv); Mehrzahl сте́ны (die Betonung springt nach vorn)"),
 ("potolok", "потоло́к", "die Decke", "m", "Потоло́к на ку́хне высо́кий.", "Die Decke in der Küche ist hoch.",
  "на потолке́ – an der Decke (das о fällt aus: потоло́к → потолка́)"),
 ("okno", "окно́", "das Fenster", "n", "Окно́ на ку́хне большо́е.", "Das Fenster in der Küche ist groß.",
  "Mehrzahl о́кна (Betonung springt nach vorn); в окне́ – im Fenster, у окна́ – am Fenster"),
 ("dver", "дверь", "die Tür", "f", "Дверь в ку́хню откры́та.", "Die Tür zur Küche ist offen.",
  "Weiblich auf -ь: э́та дверь; Mehrzahl две́ри; в ку́хню – wohin? → Akkusativ"),
 ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпа над столо́м гори́т.", "Die Lampe über dem Tisch brennt.",
  "над столо́м – über dem Tisch (над + Instrumental); гори́т – es brennt, es leuchtet"),
 ("shkafchik", "шка́фчик", "das Schränkchen", "m", "В шка́фчике стоя́т таре́лки.", "Im Schränkchen stehen Teller.",
  "Kleiner Schrank (шкаф + Verkleinerungssilbe -чик); в шка́фчике – im Schränkchen (Präpositiv)"),
 ("yashchik", "я́щик", "die Schublade", "m", "Ви́лки и ножи́ лежа́т в я́щике.", "Gabeln und Messer liegen in der Schublade.",
  "я́щик heißt Schublade und Kasten; в я́щике – in der Schublade (Präpositiv)"),
 ("stoleshnitsa", "столе́шница", "die Arbeitsplatte", "f", "На столе́шнице лежи́т доска́.", "Auf der Arbeitsplatte liegt ein Brett.",
  "Aus стол (Tisch) + -ешница: „Tischplatte“; на столе́шнице – auf der Arbeitsplatte"),
 ("vytyazhka", "вы́тяжка", "die Dunstabzugshaube", "f", "Вы́тяжка виси́т над плито́й.", "Die Dunstabzugshaube hängt über dem Herd.",
  "над плито́й – über dem Herd (над + Instrumental: плита́ → плито́й); вытя́гивать = herausziehen, absaugen"),
 ("polka", "по́лка", "das Regal, das Brett", "f", "Крупа́ стои́т на по́лке.", "Die Grütze steht auf dem Regal.",
  "на по́лке – auf dem Regal (Präpositiv); im Zug heißt auch die Liege по́лка"),
 ("plitka", "пли́тка", "die Fliese", "f", "Пли́тки на стене́ – си́ние и бе́лые.", "Die Fliesen an der Wand sind blau und weiß.",
  "Auch „Tafel“: пли́тка шокола́да = eine Tafel Schokolade; Blau-Weiß ist die berühmte Malerei aus Gschel"),
 ("stul", "стул", "der Stuhl", "m", "Ната́ша сади́тся на стул.", "Natascha setzt sich auf den Stuhl.",
  "Mehrzahl сту́лья (Betonung springt); на сту́ле – auf dem Stuhl (wo?), на стул – wohin? (Akkusativ)"),
 ("skatert", "ска́терть", "die Tischdecke", "f", "На столе́ лежи́т бе́лая ска́терть.", "Auf dem Tisch liegt eine weiße Tischdecke.",
  "Weiblich auf -ь: ска́терть, Mehrzahl ска́терти; на столе́ – auf dem Tisch (Präpositiv)"),
 ("musornoe_vedro", "му́сорное ведро́", "der Mülleimer", "n", "Му́сорное ведро́ стои́т под ра́ковиной.", "Der Mülleimer steht unter dem Spülbecken.",
  "му́сор = Müll, ведро́ = Eimer; под ра́ковиной – unter dem Becken (под + Instrumental, wo?)"),
 ("rozetka", "розе́тка", "die Steckdose", "f", "Включи́ ча́йник в розе́тку.", "Steck den Wasserkocher in die Steckdose.",
  "в розе́тку – wohin? → Akkusativ (-у); включи́ть – einschalten, anstecken"),
 ("kran", "кран", "der Wasserhahn", "m", "Закро́й кран, пожа́луйста.", "Dreh bitte den Hahn zu.",
  "Dasselbe Wort heißt auch „Baukran“; закры́ть – schließen, zudrehen; откры́ть – öffnen, aufdrehen"),
 ("gubka", "гу́бка", "der Schwamm", "f", "Я мо́ю таре́лку гу́бкой.", "Ich wasche den Teller mit dem Schwamm.",
  "гу́бкой – womit? → Instrumental; мыть – waschen: я мо́ю, ты мо́ешь"),
 ("polotentse", "полоте́нце", "das Handtuch, das Geschirrtuch", "n", "Кра́сное полоте́нце виси́т у плиты́.", "Das rote Geschirrtuch hängt am Herd.",
  "Ganz: ку́хонное полоте́нце; sächlich auf -це; Mehrzahl полоте́нца; у плиты́ – am Herd (у + Genitiv)"),
 ("tsvetok", "цвето́к", "die Blume", "m", "Цвето́к на окне́ краси́вый.", "Die Blume am Fenster ist schön.",
  "Das о fällt aus: цвето́к → цветка́; Mehrzahl цветы́; männlich, obwohl deutsch „die“"),
 ("kartina", "карти́на", "das Bild, das Gemälde", "f", "На стене́ виси́т карти́на.", "An der Wand hängt ein Bild.",
  "карти́на = gemaltes Bild; ein Foto ist фотогра́фия; виси́т – es hängt"),
 ("zanaveska", "занаве́ска", "die Gardine", "f", "Занаве́ска на окне́ бе́лая.", "Die Gardine am Fenster ist weiß.",
  "Für leichte Fenstervorhänge; schwere Vorhänge heißen што́ры"),
 ("podokonnik", "подоко́нник", "die Fensterbank", "m", "На подоко́ннике стои́т цвето́к.", "Auf der Fensterbank steht eine Blume.",
  "Aus под (unter) + окно́ (Fenster): „das Unter-dem-Fenster“; на подоко́ннике – auf der Fensterbank"),
 ("khozyayka", "хозя́йка", "die Hausfrau, die Gastgeberin", "f", "Хозя́йка гото́вит обе́д.", "Die Gastgeberin kocht das Mittagessen.",
  "Der Gastgeber heißt хозя́ин; хозя́йка ist auch die Vermieterin; hier: Ве́ра"),
 ("kot", "кот", "der Kater", "m", "Ры́жий кот спит на сту́ле.", "Der rote Kater schläft auf dem Stuhl.",
  "кот = Kater (männlich), ко́шка = Katze; ры́жий = rothaarig, fuchsrot – daher der Name Ры́жик"),
 ("fartuk", "фа́ртук", "die Schürze", "m", "Ве́ра надева́ет фа́ртук.", "Wera zieht die Schürze an.",
  "Männlich: фа́ртук (kommt von „Vortuch“); надева́ть – anziehen (Kleidung); Gegenteil: снима́ть"),
 ("kovrik", "ко́врик", "der Küchenläufer, die kleine Matte", "m", "Ко́врик лежи́т пе́ред плито́й.", "Die kleine Matte liegt vor dem Herd.",
  "Verkleinerung von ковёр (der Teppich): ковёр → ко́врик; пе́ред плито́й – vor dem Herd (Instrumental)"),
 ("magnit", "магни́т", "der Magnet", "m", "На холоди́льнике вися́т магни́ты.", "Am Kühlschrank hängen Magnete.",
  "на холоди́льнике – am Kühlschrank (Russisch: „auf“ dem Kühlschrank); Mehrzahl магни́ты"),
 ("korzina", "корзи́на", "der Korb", "f", "В корзи́не лежи́т карто́фель.", "Im Korb liegen Kartoffeln.",
  "в корзи́не – im Korb (Präpositiv); корзи́на ist weiblich, obwohl deutsch „der Korb“"),
 ("banka", "ба́нка", "das Glas, die Dose", "f", "В ба́нке – солёные огурцы́.", "Im Glas sind Salzgurken.",
  "Einmachglas oder Blechdose; ба́нка варе́нья – ein Glas Konfitüre (Genitiv); стака́н = Trinkglas"),
 ("butylka", "буты́лка", "die Flasche", "f", "В буты́лке – расти́тельное ма́сло.", "In der Flasche ist Pflanzenöl.",
  "буты́лка воды́ – eine Flasche Wasser (Genitiv nach Mengen); Mehrzahl буты́лки"),
]

SOLL = "pol stena potolok okno dver lampa shkafchik yashchik stoleshnitsa vytyazhka polka plitka stul skatert musornoe_vedro rozetka kran gubka polotentse tsvetok kartina zanaveska podokonnik khozyayka kot fartuk kovrik magnit korzina banka butylka".split()
BLOCK = [dict(id=i, ru=ru, de=de, genus=g, satz=satz, satz_de=satz_de, hinweis=h) for i, ru, de, g, satz, satz_de, h in U]


def pruefe(block, ids):
    f = []
    ist = [w["id"] for w in block]
    f += [f"Drumherum '{i}' fehlt" for i in SOLL if i not in ist]
    f += [f"Drumherum '{i}' steht nicht im Vertrag" for i in ist if i not in SOLL]
    if len(set(ist)) != len(ist):
        f.append("doppelte ids")
    for w in block:
        for k in ("ru", "de", "satz", "satz_de", "hinweis"):
            if not w.get(k):
                f.append(f"{w['id']}: '{k}' fehlt")
        if w["genus"] not in ("m", "f", "n", "pl"):
            f.append(f"{w['id']}: Genus '{w['genus']}'")
        if "\u0301" not in w["ru"] and "ё" not in w["ru"] and sum(c in "аеёиоуыэюя" for c in w["ru"]) > 1:
            f.append(f"{w['id']}: Betonung fehlt in '{w['ru']}'")
    return f
