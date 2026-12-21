# Wörter des Bades: was Männer und Frauen im Bad brauchen (jedes bekommt `hs-<id>` im Raum und im Ersatzbild).
# (id, Russisch, Deutsch, Genus, Beispielsatz, Satz auf Deutsch, Hinweis)
# Die ids hängen an den Klickflächen in module/vannaya/raum3d.js und an den Lagen in werkzeuge/bad_blender/LIESMICH.md.
W = [
 # Waschen und Baden
 ("vanna", "ва́нна", "die Badewanne", "f", "Ве́чером я лежу́ в ва́нне.", "Abends liege ich in der Badewanne.",
  "в ва́нне – in der Wanne (wo? → Präpositiv, Endung -е); ва́нна ist die Wanne, ва́нная (ко́мната) das Badezimmer"),
 ("dush", "душ", "die Dusche", "m", "Ка́ждое у́тро я принима́ю душ.", "Jeden Morgen dusche ich.",
  "в ду́ше – in der Dusche (wo? → Präpositiv, Endung -е); принима́ть душ – duschen (wörtlich: eine Dusche nehmen)"),
 ("rakovina", "ра́ковина", "das Waschbecken", "f", "В ва́нной две ра́ковины.", "Im Bad gibt es zwei Waschbecken.",
  "Nach две/два steht der Genitiv Singular: две ра́ковины (Endung -ы); eigentlich „Muschel“ – in der Küche das Spülbecken, im Bad das Waschbecken"),
 ("kran", "кран", "der Wasserhahn", "m", "Закро́й кран, пожа́луйста.", "Dreh bitte den Wasserhahn zu.",
  "откры́ть / закры́ть кран – den Hahn auf- / zudrehen; кран heißt auch „Kran“ (auf der Baustelle)"),
 ("unitaz", "унита́з", "die Toilette (das Becken)", "m", "Унита́з стои́т у стены́.", "Die Toilette steht an der Wand.",
  "у стены́ – an der Wand (у + Genitiv: wo? → bei, Endung -ы́); унита́з ist das Becken selbst, der Raum heißt туале́т"),
 ("zerkalo", "зе́ркало", "der Spiegel", "n", "Она́ смо́трит в зе́ркало.", "Sie schaut in den Spiegel.",
  "в зе́ркало – in den Spiegel (wohin? → Akkusativ; bei Sächlichem gleich wie der Nominativ); в зе́ркале – im Spiegel (wo? → Präpositiv)"),
 ("mylo", "мы́ло", "die Seife", "n", "Я мо́ю ру́ки с мы́лом.", "Ich wasche mir die Hände mit Seife.",
  "с мы́лом – mit Seife (womit? → Instrumental, с + -ом); мыть – waschen: я мо́ю, ты мо́ешь"),
 ("shampun", "шампу́нь", "das Shampoo", "m", "Я мо́ю го́лову шампу́нем.", "Ich wasche mir die Haare mit Shampoo.",
  "шампу́нем – womit? → Instrumental (-ь wird zu -ем); шампу́нь ist männlich: э́тот шампу́нь; мыть го́лову – die Haare waschen (wörtlich: den Kopf)"),
 ("gel_dlya_dusha", "гель для ду́ша", "das Duschgel", "m", "Гель для ду́ша па́хнет лимо́ном.", "Das Duschgel riecht nach Zitrone.",
  "для ду́ша – für die Dusche (для + Genitiv); па́хнуть лимо́ном – nach Zitrone riechen (Instrumental: -ом)"),
 ("mochalka", "моча́лка", "der Waschlappen, der Badeschwamm", "f", "Я мо́юсь моча́лкой.", "Ich wasche mich mit dem Waschlappen.",
  "моча́лкой – womit? → Instrumental (-а wird zu -ой); мы́ться – sich waschen: я мо́юсь, ты мо́ешься; verwandt mit мочи́ть (nass machen)"),
 ("polotentse", "полоте́нце", "das Handtuch", "n", "Возьми́ чи́стое полоте́нце.", "Nimm ein sauberes Handtuch.",
  "Sächlich auf -е: чи́стое полоте́нце; Mehrzahl полоте́нца, „viele Handtücher“ = мно́го полоте́нец"),
 ("khalat", "хала́т", "der Bademantel", "m", "Хала́т виси́т на крючке́.", "Der Bademantel hängt am Haken.",
  "на крючке́ – am Haken (wo? → Präpositiv; крючо́к: das о fällt aus); висе́ть – hängen: он виси́т"),
 ("tapochki", "та́почки", "die Hausschuhe", "pl", "Та́почки стоя́т на ко́врике.", "Die Hausschuhe stehen auf der Matte.",
  "на ко́врике – auf der Matte (wo? → Präpositiv, Endung -е); та́почки ist die Mehrzahl von та́почка (ein Hausschuh); Schuhe „stehen“ (стоя́т), sie „liegen“ nicht"),
 # Zähne und Haare
 ("zubnaya_shchyotka", "зубна́я щётка", "die Zahnbürste", "f", "Зубна́я щётка стои́т в стака́не.", "Die Zahnbürste steht im Becher.",
  "в стака́не – im Becher (wo? → Präpositiv, Endung -е); зуб – der Zahn, зубно́й – Zahn-; щётка – die Bürste"),
 ("zubnaya_pasta", "зубна́я па́ста", "die Zahnpasta", "f", "Я чи́щу зу́бы зубно́й па́стой.", "Ich putze mir die Zähne mit Zahnpasta.",
  "зубно́й па́стой – womit? → Instrumental (beide Wörter enden auf -ой); чи́стить зу́бы – Zähne putzen: я чи́щу, ты чи́стишь"),
 ("raschyoska", "расчёска", "der Kamm", "f", "Он причёсывается расчёской.", "Er kämmt sich mit dem Kamm.",
  "расчёской – womit? → Instrumental (-а wird zu -ой); причёсываться – sich kämmen; verwandt mit чеса́ть (kratzen, kämmen); ё ist immer betont"),
 ("shchyotka_dlya_volos", "щётка для воло́с", "die Haarbürste", "f", "Она́ расчёсывает во́лосы щёткой.", "Sie bürstet sich die Haare.",
  "щёткой – womit? → Instrumental (-а wird zu -ой); для воло́с – für die Haare (Genitiv Plural von во́лосы); расчёсывать – kämmen, bürsten"),
 ("fen", "фен", "der Föhn", "m", "Она́ су́шит во́лосы фе́ном.", "Sie föhnt sich die Haare.",
  "фе́ном – womit? → Instrumental (-ом); суши́ть – trocknen: я сушу́, ты су́шишь"),
 ("nozhnitsy", "но́жницы", "die Schere", "pl", "Где но́жницы?", "Wo ist die Schere?",
  "но́жницы gibt es nur in der Mehrzahl: э́ти но́жницы; „eine Schere“ = одни́ но́жницы"),
 # Für ihn
 ("britva", "бри́тва", "der Rasierer", "f", "Па́па бре́ется электри́ческой бри́твой.", "Papa rasiert sich mit dem elektrischen Rasierer.",
  "бри́твой – womit? → Instrumental (-а wird zu -ой); бри́ться – sich rasieren: я бре́юсь, ты бре́ешься, он бре́ется; электробри́тва – der Elektrorasierer"),
 ("pena_dlya_britya", "пе́на для бритья́", "der Rasierschaum", "f", "Пе́на для бритья́ стои́т у зе́ркала.", "Der Rasierschaum steht am Spiegel.",
  "для бритья́ – zum Rasieren (для + Genitiv von бритьё); у зе́ркала – am Spiegel (у + Genitiv: wo? → bei); пе́на – der Schaum"),
 ("odekolon", "одеколо́н", "das Eau de Cologne, das Rasierwasser", "m", "По́сле бритья́ он по́льзуется одеколо́ном.", "Nach der Rasur benutzt er Rasierwasser.",
  "по́сле бритья́ – nach der Rasur (по́сле + Genitiv); по́льзоваться одеколо́ном – etwas benutzen (по́льзоваться + Instrumental); aus dem Französischen (eau de Cologne – „Kölnisch Wasser“)"),
 ("dezodorant", "дезодора́нт", "das Deo", "m", "Дезодора́нт стои́т на по́лочке.", "Das Deo steht auf der Ablage.",
  "на по́лочке – auf der Ablage (wo? → Präpositiv, Endung -е); по́лочка – kleines Brett, Verkleinerung von по́лка"),
 # Für sie
 ("dukhi", "духи́", "das Parfüm", "pl", "Э́то её люби́мые духи́.", "Das ist ihr Lieblingsparfüm.",
  "духи́ gibt es nur in der Mehrzahl (э́ти духи́, но́вые духи́) – auf Deutsch aber „das Parfüm“; im Satz Nominativ Plural"),
 ("krem", "крем", "die Creme", "m", "Она́ ма́жет лицо́ кре́мом.", "Sie cremt sich das Gesicht ein.",
  "кре́мом – womit? → Instrumental (-ом); ма́зать – (ein)schmieren: я ма́жу, ты ма́жешь; крем для рук – die Handcreme"),
 ("pomada", "пома́да", "der Lippenstift", "f", "У ма́мы кра́сная пома́да.", "Mama hat einen roten Lippenstift.",
  "у ма́мы – bei Mama, d. h. Mama hat (у + Genitiv, Endung -ы); пома́да heißt hier „Lippenstift“ (voll: губна́я пома́да), кра́сить гу́бы пома́дой – die Lippen schminken"),
 ("tush", "тушь", "die Wimperntusche", "f", "Тушь лежи́т ря́дом с пома́дой.", "Die Wimperntusche liegt neben dem Lippenstift.",
  "ря́дом с пома́дой – neben dem Lippenstift (ря́дом с + Instrumental, -а wird zu -ой); тушь ist weiblich (Endung -ь)"),
 ("kosmetichka", "косме́тичка", "die Kosmetiktasche", "f", "В косме́тичке пома́да и тушь.", "In der Kosmetiktasche sind Lippenstift und Wimperntusche.",
  "в косме́тичке – in der Kosmetiktasche (wo? → Präpositiv, Endung -е); косме́тика – die Kosmetik"),
 # Rund ums Bad
 ("tualetnaya_bumaga", "туале́тная бума́га", "das Toilettenpapier", "f", "Туале́тная бума́га ко́нчилась!", "Das Toilettenpapier ist alle!",
  "ко́нчиться – zu Ende gehen, alle sein (Vergangenheit, weiblich: ко́нчилась); бума́га – Papier, hier ein Stoffwort"),
 ("stiralnaya_mashina", "стира́льная маши́на", "die Waschmaschine", "f", "Стира́льная маши́на стира́ет бельё.", "Die Waschmaschine wäscht die Wäsche.",
  "бельё – die Wäsche (Akkusativ, gleich wie Nominativ); стира́ть – Wäsche waschen (мыть – Hände, Geschirr, Boden waschen)"),
 ("vesy", "весы́", "die Waage", "pl", "Я встаю́ на весы́.", "Ich stelle mich auf die Waage.",
  "на весы́ – auf die Waage (wohin? → Akkusativ; bei Dingen in der Mehrzahl gleich wie der Nominativ); весы́ gibt es nur in der Mehrzahl, auf Deutsch aber „die Waage“"),
]

BLOCK = [dict(id=i, ru=ru, de=de, genus=g, hotspot="hs-" + i, satz=satz, satz_de=satz_de, hinweis=h)
         for i, ru, de, g, satz, satz_de, h in W]
for w in BLOCK:                         # Russisch nur Mehrzahl, Deutsch Einzahl: für „Wo ist …?“
    if w["id"] in ("dukhi", "nozhnitsy", "vesy"):
        w["de_zahl"] = "sg"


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
