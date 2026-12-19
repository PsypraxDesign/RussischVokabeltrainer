# Stufe „Zutaten holen“ (produkty): Wera sagt, was sie braucht, man tippt die Zutat an (ziel-z-<id>).
# Baustein static/bausteine/auftrag.js. Steigerung (Feld `schwer`, die Runde steigt an):
#   1 ein Ding mit Namen · 2 Mengen (килогра́мм + Genitiv) und „aus dem Kühlschrank“ · 3 Beschreibung statt Namen · 4 zwei Dinge nacheinander (`dann`).
# Falsch angetippte Zutaten bekommen einen eigenen Text (`falsch`), sonst gilt der `hinweis`.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from woerter import BY_ID, IDS_ZUTATEN

Z = lambda i: "ziel-z-" + i
ZIELE = {Z(i): dict(ru=BY_ID[i]["ru"], de=BY_ID[i]["de"]) for i in IDS_ZUTATEN}
ZIELE.update({
    Z("kartofel"): dict(ru="карто́фель", de="die Kartoffeln"),
    Z("goroshek"): dict(ru="зелёный горо́шек", de="die grünen Erbsen"),
})

AUFGABEN = []


# Rätsel (schwer 3): der Hinweis beschreibt nur, er nennt die Lösung nicht – er erscheint auch nach jedem falschen Tipp
HINT3 = {
    "svyokla": "Ein Wurzelgemüse, dunkelrot, es färbt den Borschtsch. Tomaten sind auch rot, wachsen aber über der Erde.",
    "luk": "Beim Schneiden brennen die Augen und man muss weinen (пла́кать). Welches runde Gemüse macht das?",
    "morkov": "Orange und knackig – Hasen knabbern es gern. Es wächst unter der Erde.",
    "moloko": "Ein weißes Getränk für den Frühstückstisch. Kwass ist es nicht – der ist dunkel.",
    "sakhar": "Weißes Pulver, das den Tee süß macht (сла́дкий = süß).",
    "sol": "Weißes Pulver, das die Suppe würzt (солёный = salzig).",
    "muka": "Das weiße Pulver, aus dem man Teig, Brot und Piroggen macht.",
    "limon": "Gelbe Frucht, die man in den Tee gibt: ки́слый heißt sauer.",
    "myod": "Süß und zähflüssig. Die Bienen (пчёлы) machen es.",
    "perets": "Schwarzes Pulver, das scharf macht (о́стрый = scharf).",
    "ukrop": "Ein grünes, feines Kraut, das nach Sommer duftet; es gehört in Borschtsch und Salat.",
    "lavr": "Ein trockenes Blatt, das in der Suppe mitkocht und nicht mitgegessen wird.",
    "solyony_ogurets": "Grün, aus dem Glas, nicht frisch: солёный heißt salzig, eingelegt.",
    "ogurets": "Frisch (nicht eingelegt), grün, kommt in den Salat.",
    "goroshek": "Kleine, runde, grüne Kügelchen – eine Zutat im Oliviersalat.",
    "kvas": "Ein dunkles, kaltes Getränk, das aus Brot gemacht wird.",
    "kapusta": "Rund, grün, mit vielen Blättern – die Hauptzutat der Schtschi (Kohlsuppe).",
    "yaytso": "Was legt die Henne? (Russisch: die Henne „trägt“ es – ку́рица несёт.)",
}


def A(zutat, schwer, ru, de, hinweis, danach=None, falsch=None, dann=None):
    """zutat = Wort-id des Ziels; falsch = {Wort-id: Erklärung}; danach = (ru, de) – Weras Antwort nach dem Treffer."""
    if schwer == 3:
        hinweis = HINT3[zutat]
    a = dict(id=f"p{len(AUFGABEN) + 1:02d}_{zutat}", ru=ru, de=de, ziel=Z(zutat), schwer=schwer, hinweis=hinweis)
    if falsch:
        a["falsch"] = {Z(k): v for k, v in falsch.items()}
    if danach:
        a["danach"] = dict(ru=danach[0], de=danach[1])
    if dann:
        z2, ru2, de2, h2 = dann[:4]
        a["dann"] = dict(ziel=Z(z2), ru=ru2, de=de2, hinweis=h2, falsch={Z(k): v for k, v in (dann[4] if len(dann) > 4 else {}).items()})
    AUFGABEN.append(a)


# ---------------------------------------------------------------- 1 · ein Ding, mit Namen
A("moloko", 1, "Принеси́, пожа́луйста, молоко́.", "Bring bitte die Milch.",
  "Gesucht ist die Milch – молоко́ (sächlich, auf -о).",
  ("Спаси́бо! Молоко́ нам ну́жно для блино́в.", "Danke! Die Milch brauchen wir für die Bliny."),
  {"smetana": "Schmand ist dick und sauer. Die Milch (молоко́) ist flüssig.",
   "tvorog": "Quark ist fest und körnig. Die Milch heißt молоко́."})
A("yaytso", 1, "Дай мне, пожа́луйста, яйцо́.", "Gib mir bitte ein Ei.",
  "Gesucht ist das Ei – яйцо́ (Mehrzahl: я́йца).",
  ("Спаси́бо тебе́!", "Danke dir!"))
A("khleb", 1, "Переда́й, пожа́луйста, хлеб.", "Reich mir bitte das Brot herüber.",
  "Gesucht ist das Brot – хлеб (männlich).",
  ("Спаси́бо! Хлеб – всему́ голова́.", "Danke! Brot ist das Wichtigste. (Sprichwort: „Das Brot ist der Kopf von allem.“)"),
  {"kolbasa": "Wurst ist eine Beilage zum Brot. Das Brot selbst heißt хлеб."})
A("luk", 1, "Возьми́, пожа́луйста, лук.", "Nimm bitte die Zwiebel.",
  "Gesucht ist die Zwiebel – лук (männlich, nur Singular).",
  ("Хорошо́. Тепе́рь я бу́ду пла́кать!", "Gut. Jetzt werde ich weinen müssen!"),
  {"chesnok": "Knoblauch riecht stark und hat Zehen. Die runde Zwiebel heißt лук."})
A("chesnok", 1, "Мне ну́жен чесно́к.", "Ich brauche Knoblauch.",
  "Gesucht ist der Knoblauch – чесно́к. Ну́жен steht bei männlichen Wörtern (мне ну́жен …).",
  ("Спаси́бо! Чесно́к о́чень поле́зный.", "Danke! Knoblauch ist sehr gesund."),
  {"luk": "Die Zwiebel (лук) ist rund und hat Schalen. Der Knoblauch (чесно́к) hat Zehen."})
A("limon", 1, "Мне ну́жен лимо́н для ча́я.", "Ich brauche eine Zitrone für den Tee.",
  "Gesucht ist die Zitrone – лимо́н (männlich: ну́жен). Sie ist gelb.",
  ("Спаси́бо! Чай с лимо́ном – э́то о́чень вку́сно.", "Danke! Tee mit Zitrone schmeckt sehr gut."),
  {"yabloko": "Ein Apfel ist süßer und rot oder grün. Gelb und sauer ist der лимо́н."})
A("ukrop", 1, "Принеси́ укро́п, пожа́луйста.", "Bring bitte den Dill.",
  "Gesucht ist der Dill – укро́п, das grüne, feine Kraut.",
  ("Спаси́бо! Без укро́па суп невку́сный.", "Danke! Ohne Dill schmeckt die Suppe nicht."))
A("grechka", 1, "Мне нужна́ гре́чка для ка́ши.", "Ich brauche Buchweizen für den Brei.",
  "Gesucht ist der Buchweizen – гре́чка (weiblich: нужна́).",
  ("Спаси́бо! Гре́чневая ка́ша – э́то о́чень вку́сно.", "Danke! Buchweizenbrei schmeckt sehr gut."),
  {"muka": "Mehl ist fein und weiß. Buchweizen besteht aus braunen Körnern: гре́чка."})
A("kapusta", 1, "Мне нужна́ капу́ста для щей.", "Ich brauche Kohl für die Schtschi.",
  "Gesucht ist der Kohl – капу́ста (weiblich: нужна́). Щи (nur Mehrzahl) sind die Kohlsuppe.",
  ("Спаси́бо! Щи без капу́сты – не щи.", "Danke! Schtschi ohne Kohl sind keine Schtschi."))
A("sol", 1, "Переда́й соль, пожа́луйста.", "Reich bitte das Salz herüber.",
  "Gesucht ist das Salz – соль (weiblich, obwohl auf -ь).",
  ("Спаси́бо! Тепе́рь суп бу́дет вкусне́е.", "Danke! Jetzt wird die Suppe besser schmecken."),
  {"sakhar": "Zucker sieht aus wie Salz, ist aber süß. Das Salz heißt соль.",
   "perets": "Pfeffer ist dunkel und scharf. Das weiße Salz heißt соль."})
A("griby", 1, "Мне нужны́ грибы́ для су́па.", "Ich brauche Pilze für die Suppe.",
  "Gesucht sind die Pilze – грибы́ (Mehrzahl: нужны́, nicht нужна́).",
  ("Спаси́бо! Грибы́ – из на́шего ле́са.", "Danke! Die Pilze sind aus unserem Wald."))
A("yabloko", 1, "Дай мне я́блоко.", "Gib mir einen Apfel.",
  "Gesucht ist der Apfel – я́блоко (sächlich).",
  ("Пожа́луйста! Я́блоки о́чень поле́зные.", "Bitte sehr! Äpfel sind sehr gesund."),
  {"limon": "Die Zitrone ist gelb und sehr sauer. Der Apfel (я́блоко) ist rund und süßer."})
A("pomidor", 1, "Принеси́ помидо́ры для сала́та.", "Bring Tomaten für den Salat.",
  "Gesucht sind die Tomaten – помидо́ры (Mehrzahl von помидо́р, männlich).",
  ("Спаси́бо! Помидо́ры све́жие и со́чные.", "Danke! Die Tomaten sind frisch und saftig."),
  {"ogurets": "Die Gurke (огуре́ц) ist grün, die Tomate (помидо́р) rot."})

# ---------------------------------------------------------------- 2 · Mengen und „aus dem Kühlschrank“
A("kartofel", 2, "Принеси́ килогра́мм карто́феля.", "Bring ein Kilo Kartoffeln.",
  "Nach килогра́мм steht der Genitiv (wovon? – чего́?): килогра́мм карто́феля. Gesucht: die Kartoffeln.",
  ("Спаси́бо! Килогра́мм – э́то мно́го.", "Danke! Ein Kilo – das ist viel."))
A("maslo", 2, "Мне нужна́ па́чка ма́сла.", "Ich brauche ein Päckchen Butter.",
  "Nach па́чка steht der Genitiv (wovon? – чего́?): па́чка ма́сла. Ein festes Päckchen gibt es bei der Butter (ма́сло).",
  ("Спаси́бо! Ма́сло для ка́ши.", "Danke! Die Butter ist für den Brei."),
  {"rast_maslo": "Das Pflanzenöl ist flüssig und steht in der Flasche. Ein Päckchen (па́чка) gibt es nur bei Butter."})
A("rast_maslo", 2, "Принеси́ буты́лку расти́тельного ма́сла.", "Bring eine Flasche Pflanzenöl.",
  "Nach буты́лка steht der Genitiv (wovon? – чего́?): буты́лка расти́тельного ма́сла. Gesucht: das flüssige Öl.",
  ("Спаси́бо! Тепе́рь мо́жно жа́рить.", "Danke! Jetzt kann man braten."),
  {"maslo": "Butter ist fest und kommt im Päckchen. Gemeint ist das flüssige Öl: расти́тельное ма́сло."})
A("muka", 2, "Нам нужны́ два килогра́мма муки́.", "Wir brauchen zwei Kilo Mehl.",
  "Nach 2, 3, 4 steht килогра́мма; das Mehl steht im Genitiv (wovon? – чего́?): муки́ (von мука́).",
  ("Спаси́бо! Бу́дем печь пироги́.", "Danke! Wir werden Piroggen backen."),
  {"sakhar": "Zucker sieht ähnlich aus, ist aber süß. Das Mehl (мука́) ist weich und fein."})
A("smetana", 2, "Мне нужна́ ло́жка смета́ны для борща́.", "Ich brauche einen Löffel Schmand für den Borschtsch.",
  "Nach ло́жка steht der Genitiv (wovon? – чего́?): ло́жка смета́ны. Gesucht: der Schmand.",
  ("Спаси́бо! Борщ со смета́ной – лу́чше всего́.", "Danke! Borschtsch mit Schmand ist das Beste."),
  {"tvorog": "Quark ist körnig und trocken. Der Schmand (смета́на) ist cremig.",
   "moloko": "Milch ist flüssig. Der Schmand (смета́на) ist dick und sauer."})
A("myaso", 2, "Мне ну́жно полкило́ мя́са.", "Ich brauche ein halbes Kilo Fleisch.",
  "Nach полкило́ steht der Genitiv (wovon? – чего́?): полкило́ мя́са. Gesucht: das Fleisch am Stück (nicht das Hack).",
  ("Спаси́бо! Дед лю́бит мя́со.", "Danke! Opa mag Fleisch."),
  {"farsh": "Das Hackfleisch (фарш) ist schon zerkleinert. Gemeint ist das Fleisch am Stück: мя́со.",
   "kolbasa": "Die Wurst (колбаса́) ist verarbeitet. Gemeint ist das rohe Fleisch: мя́со."})
A("farsh", 2, "Принеси́ полкило́ фа́рша для котле́т.", "Bring ein halbes Kilo Hackfleisch für die Frikadellen.",
  "Nach полкило́ steht der Genitiv (wovon? – чего́?): полкило́ фа́рша. Для котле́т: Frikadellen macht man aus Hack.",
  ("Спаси́бо! Сде́лаем котле́ты.", "Danke! Wir machen Frikadellen."),
  {"myaso": "Das Fleisch am Stück (мя́со) ist nicht zerkleinert. Für Frikadellen braucht man фарш."})
A("solyony_ogurets", 2, "Принеси́ ба́нку солёных огурцо́в.", "Bring ein Glas Salzgurken.",
  "Nach ба́нка steht der Genitiv Plural (wovon? – чего́?): ба́нка солёных огурцо́в. Gesucht: die Gurken im Glas.",
  ("Спаси́бо! Солёные огурцы́ – к карто́шке.", "Danke! Salzgurken passen zu Kartoffeln."),
  {"ogurets": "Die frische Gurke (огуре́ц) ist nicht eingelegt. Im Glas sind die солёные огурцы́."})
A("sakhar", 2, "Мне нужна́ ло́жка са́хара.", "Ich brauche einen Löffel Zucker.",
  "Nach ло́жка steht der Genitiv (wovon? – чего́?): ло́жка са́хара. Gesucht: der Zucker – er ist süß.",
  ("Спаси́бо! Сла́дкого ча́я хо́чется.", "Danke! Ich habe Lust auf süßen Tee."),
  {"sol": "Salz ist weiß wie Zucker, aber salzig. Süß ist nur der са́хар."})
A("myod", 2, "Дай мне ло́жку мёда, пожа́луйста.", "Gib mir bitte einen Löffel Honig.",
  "Nach ло́жка steht der Genitiv (wovon? – чего́?): ло́жка мёда. Gesucht: der Honig – мёд.",
  ("Пожа́луйста! Мёд – э́то и вку́сно, и поле́зно.", "Bitte sehr! Honig ist lecker und gesund."),
  {"varenye": "Konfitüre (варе́нье) wird aus Früchten gekocht. Der Honig (мёд) kommt von den Bienen."})
A("varenye", 2, "Принеси́ ба́нку варе́нья.", "Bring ein Glas Konfitüre.",
  "Nach ба́нка steht der Genitiv (wovon? – чего́?): ба́нка варе́нья. Gesucht: die süße Konfitüre.",
  ("Спаси́бо! Блины́ с варе́ньем – моя́ любо́вь.", "Danke! Bliny mit Konfitüre sind meine Liebe."),
  {"myod": "Honig (мёд) kommt von den Bienen. Konfitüre (варе́нье) wird aus Früchten gekocht."})
A("drozhzhi", 2, "Нам ну́жен паке́тик дрожже́й.", "Wir brauchen ein Tütchen Hefe.",
  "Nach паке́тик steht der Genitiv Plural (wovon? – чего́?): паке́тик дрожже́й (дро́жжи gibt es nur in der Mehrzahl).",
  ("Спаси́бо! Те́сто бу́дет пы́шным.", "Danke! Der Teig wird schön locker."),
  {"muka": "Mehl (мука́) ist die Hauptzutat des Teigs. Gesucht ist die Hefe, die ihn aufgehen lässt."})
A("pomidor", 2, "Принеси́ три помидо́ра.", "Bring drei Tomaten.",
  "Nach 2, 3, 4 steht der Genitiv Singular (wovon? – чего́?): три помидо́ра. Gesucht: die Tomaten.",
  ("Спаси́бо! Три помидо́ра – как раз.", "Danke! Drei Tomaten – genau richtig."),
  {"ogurets": "Die Gurke ist grün. Die Tomate (помидо́р) ist rot."})
A("yabloko", 2, "Принеси́ килогра́мм я́блок для пирожко́в.", "Bring ein Kilo Äpfel für die Piroggen.",
  "Nach килогра́мм steht der Genitiv Plural (wovon? – чего́?): килогра́мм я́блок (я́блоко → я́блок). Gesucht: die Äpfel.",
  ("Спаси́бо! Пирожки́ с я́блоками – мои́ люби́мые.", "Danke! Piroggen mit Äpfeln sind meine liebsten."),
  {"limon": "Die Zitrone ist sauer und gelb. Äpfel (я́блоки) sind süßer."})
A("griby", 2, "Принеси́ полкило́ грибо́в.", "Bring ein halbes Kilo Pilze.",
  "Nach полкило́ steht der Genitiv Plural (wovon? – чего́?): полкило́ грибо́в (грибы́ → грибо́в).",
  ("Спаси́бо! Бу́дут грибы́ со смета́ной.", "Danke! Es gibt Pilze mit Schmand."))
A("yagody", 2, "Мне ну́жен стака́н я́год для компо́та.", "Ich brauche ein Glas Beeren für das Kompott.",
  "Nach стака́н steht der Genitiv Plural (wovon? – чего́?): стака́н я́год (я́годы → я́год). Gesucht: die frischen Beeren.",
  ("Спаси́бо! Компо́т бу́дет о́чень вку́сный.", "Danke! Das Kompott wird sehr lecker."),
  {"varenye": "Konfitüre (варе́нье) ist schon eingekocht. Für das Kompott braucht man frische я́годы."})
A("tomat_pasta", 2, "Принеси́ ло́жку тома́тной па́сты.", "Bring einen Löffel Tomatenmark.",
  "Nach ло́жка steht der Genitiv (wovon? – чего́?): ло́жка тома́тной па́сты. Gesucht: das dicke Tomatenmark.",
  ("Спаси́бо! Борщ бу́дет кра́сным.", "Danke! Der Borschtsch wird schön rot."),
  {"pomidor": "Die frische Tomate (помидо́р) ist nicht eingedickt. Gesucht ist die Paste: тома́тная па́ста."})
A("perets", 2, "Мне нужна́ щепо́тка пе́рца.", "Ich brauche eine Prise Pfeffer.",
  "Nach щепо́тка steht der Genitiv (wovon? – чего́?): щепо́тка пе́рца. Gesucht: der schwarze, scharfe Pfeffer.",
  ("Спаси́бо! Но то́лько щепо́тку.", "Danke! Aber nur eine Prise."),
  {"sol": "Salz ist weiß und salzig. Der Pfeffer (пе́рец) ist dunkel und scharf."})
A("smetana", 2, "Доста́нь из холоди́льника смета́ну.", "Hol den Schmand aus dem Kühlschrank.",
  "из холоди́льника – aus dem Kühlschrank (из + Genitiv). Gesucht: der Schmand – смета́на.",
  ("Спаси́бо! Смета́на уже́ холо́дная.", "Danke! Der Schmand ist schon kalt."),
  {"tvorog": "Quark ist körnig. Der Schmand (смета́на) ist cremig.",
   "mayonez": "Mayonnaise ist ebenfalls cremig, aber hellgelb und fettig. Der Schmand ist смета́на."})
A("tvorog", 2, "Доста́нь из холоди́льника полкило́ творога́.", "Hol ein halbes Kilo Quark aus dem Kühlschrank.",
  "из холоди́льника – aus dem Kühlschrank; полкило́ + Genitiv: полкило́ творога́.",
  ("Спаси́бо! Из творога́ бу́дут сы́рники.", "Danke! Aus dem Quark gibt es Syrniki."),
  {"smetana": "Der Schmand (смета́на) ist cremig. Der Quark (творо́г) ist körnig und fest."})
A("moloko", 2, "Доста́нь из холоди́льника литр молока́.", "Hol einen Liter Milch aus dem Kühlschrank.",
  "из холоди́льника – aus dem Kühlschrank; литр + Genitiv: литр молока́ (von молоко́).",
  ("Спаси́бо! Молоко́ – для ка́ши.", "Danke! Die Milch ist für den Brei."))
A("kolbasa", 2, "Доста́нь из холоди́льника колбасу́.", "Hol die Wurst aus dem Kühlschrank.",
  "из холоди́льника – aus dem Kühlschrank. Gesucht: die Wurst – колбаса́ (Akkusativ: колбасу́).",
  ("Спаси́бо! Бутербро́ды с колбасо́й – бы́стро и вку́сно.", "Danke! Wurstbrote – schnell und lecker."),
  {"myaso": "Rohes Fleisch (мя́со) ist keine Wurst. Gesucht ist die колбаса́."})
A("mayonez", 2, "Доста́нь из холоди́льника майоне́з.", "Hol die Mayonnaise aus dem Kühlschrank.",
  "из холоди́льника – aus dem Kühlschrank. Gesucht: die Mayonnaise – майоне́з.",
  ("Спаси́бо! Майоне́з – для оливье́.", "Danke! Die Mayonnaise ist für den Oliviersalat."),
  {"smetana": "Schmand (смета́на) ist weiß und sauer. Mayonnaise (майоне́з) ist hellgelb und fettig."})
A("yaytso", 2, "Доста́нь из холоди́льника шесть яи́ц.", "Hol sechs Eier aus dem Kühlschrank.",
  "из холоди́льника – aus dem Kühlschrank; шесть + Genitiv Plural: шесть яи́ц (яйцо́ → яи́ц).",
  ("Спаси́бо! Шесть яи́ц – э́то мно́го.", "Danke! Sechs Eier – das ist viel."))

# ---------------------------------------------------------------- 3 · eine Beschreibung statt des Namens
A("svyokla", 3, "Принеси́ тёмно-кра́сный о́вощ. Он расте́т под землёй.", "Bring das dunkelrote Gemüse. Es wächst unter der Erde.",
  "Gesucht ist die Rote Bete – свёкла. Sie färbt den Borschtsch rot und wächst unter der Erde.",
  ("Да, э́то свёкла! Без неё нет борща́.", "Ja, das ist die Rote Bete! Ohne sie gibt es keinen Borschtsch."),
  {"pomidor": "Tomaten sind auch rot, wachsen aber über der Erde. Gesucht ist etwas, das unter der Erde wächst.",
   "morkov": "Die Möhre wächst auch unter der Erde, ist aber orange. Gesucht ist dunkelrot."})
A("luk", 3, "Дай мне о́вощ, от кото́рого мы пла́чем.", "Gib mir das Gemüse, bei dem wir weinen.",
  "Gesucht ist die Zwiebel – лук. Beim Schneiden brennen die Augen.",
  ("Да, лук! Дава́й я ре́жу, а ты не плачь.", "Ja, die Zwiebel! Komm, ich schneide sie, und du weinst nicht."),
  {"chesnok": "Knoblauch riecht stark, aber man weint nicht davon. Gesucht ist das runde Gemüse, bei dem die Augen brennen."})
A("morkov", 3, "Принеси́ ора́нжевый о́вощ. Его́ лю́бят за́йцы.", "Bring das orange Gemüse. Hasen mögen es.",
  "Gesucht ist die Möhre – морко́вь (weiblich, auf -ь). Sie ist orange.",
  ("Да, морко́вь! Её лю́бят и за́йцы, и де́ти.", "Ja, die Möhre! Sie mögen Hasen und Kinder."),
  {"svyokla": "Die Rote Bete ist dunkelrot, nicht orange. Gesucht ist das orange Gemüse."})
A("moloko", 3, "Принеси́ бе́лый напи́ток. Его́ пьют де́ти на за́втрак.", "Bring das weiße Getränk. Kinder trinken es zum Frühstück.",
  "Gesucht ist die Milch – молоко́. Sie ist ein weißes Getränk.",
  ("Да, молоко́! Са́ша лю́бит молоко́.", "Ja, die Milch! Sascha mag Milch."),
  {"kvas": "Kwass ist dunkel und wird aus Brot gemacht. Gesucht ist das weiße Getränk."})
A("sakhar", 3, "Принеси́ бе́лый порошо́к. Он сла́дкий.", "Bring das weiße Pulver. Es ist süß.",
  "Gesucht ist der Zucker – са́хар. сла́дкий heißt süß.",
  ("Да, са́хар! Он ну́жен для ча́я.", "Ja, der Zucker! Er wird für den Tee gebraucht."),
  {"sol": "Salz ist auch ein weißes Pulver, aber salzig, nicht süß.",
   "muka": "Mehl ist ein weißes Pulver, schmeckt aber weder süß noch salzig."})
A("sol", 3, "Принеси́ бе́лый порошо́к. Он солёный.", "Bring das weiße Pulver. Es ist salzig.",
  "Gesucht ist das Salz – соль. солёный heißt salzig.",
  ("Да, соль! Но то́лько немно́го.", "Ja, das Salz! Aber nur ein bisschen."),
  {"sakhar": "Zucker ist auch weiß, aber сла́дкий (süß), nicht солёный (salzig).",
   "muka": "Mehl ist auch weiß, schmeckt aber nach nichts Besonderem."})
A("muka", 3, "Принеси́ бе́лый порошо́к, из кото́рого де́лают хлеб.", "Bring das weiße Pulver, aus dem man Brot macht.",
  "Gesucht ist das Mehl – мука́. Aus ihm backt man Brot und Piroggen.",
  ("Да, мука́! Из неё и хлеб, и пироги́.", "Ja, das Mehl! Daraus wird Brot und werden Piroggen."),
  {"sakhar": "Zucker ist süß und nur eine Nebensache im Teig. Gesucht ist das Pulver, aus dem der Teig hauptsächlich besteht.",
   "sol": "Salz kommt nur in kleinen Mengen ins Brot. Gesucht ist die Hauptzutat."})
A("limon", 3, "Принеси́ жёлтый фрукт. Он о́чень ки́слый.", "Bring die gelbe Frucht. Sie ist sehr sauer.",
  "Gesucht ist die Zitrone – лимо́н. ки́слый heißt sauer.",
  ("Да, лимо́н! Ки́слый, но поле́зный.", "Ja, die Zitrone! Sauer, aber gesund."),
  {"yabloko": "Ein Apfel ist süßer und meist rot oder grün. Gesucht ist gelb und sehr sauer."})
A("myod", 3, "Принеси́ что́-то сла́дкое для ча́я. Его́ де́лают пчёлы.", "Bring etwas Süßes für den Tee. Bienen machen es.",
  "Gesucht ist der Honig – мёд. Ihn machen die пчёлы (Bienen).",
  ("Да, мёд! Пчёлы – молодцы́.", "Ja, der Honig! Die Bienen sind fleißig."),
  {"sakhar": "Zucker wird aus Rüben oder Rohr gemacht, nicht von Bienen.",
   "varenye": "Konfitüre wird aus Früchten eingekocht. Gesucht ist das, was Bienen machen."})
A("perets", 3, "Принеси́ чёрный порошо́к. Он о́стрый.", "Bring das schwarze Pulver. Es ist scharf.",
  "Gesucht ist der Pfeffer – пе́рец. о́стрый heißt scharf.",
  ("Да, пе́рец! Он о́стрый – осторо́жно!", "Ja, der Pfeffer! Er ist scharf – Vorsicht!"),
  {"sol": "Salz ist weiß und salzig. Gesucht ist schwarz und scharf."})
A("ukrop", 3, "Принеси́ зелёную траву́. Её кладу́т в борщ и в сала́т.", "Bring das grüne Kraut. Man tut es in den Borschtsch und in den Salat.",
  "Gesucht ist der Dill – укро́п. Er riecht sehr frisch.",
  ("Да, укро́п! Он так хорошо́ па́хнет.", "Ja, der Dill! Er riecht so gut."),
  {"lavr": "Das Lorbeerblatt ist trocken und wird mitgekocht. Gesucht ist ein frisches, feines Kraut."})
A("lavr", 3, "Принеси́ сухо́й зелёный лист. Его́ кладу́т в суп.", "Bring das trockene grüne Blatt. Man tut es in die Suppe.",
  "Gesucht ist das Lorbeerblatt – лавро́вый лист. Es wird mitgekocht und danach herausgenommen.",
  ("Да, лавро́вый лист! Всего́ оди́н.", "Ja, das Lorbeerblatt! Nur eins."),
  {"ukrop": "Dill ist ein frisches, feines Kraut und kein Blatt. Gesucht ist ein trockenes Blatt."})
A("solyony_ogurets", 3, "Принеси́ зелёный о́вощ из ба́нки. Он солёный.", "Bring das grüne Gemüse aus dem Glas. Es ist salzig.",
  "Gesucht ist die Salzgurke – солёный огуре́ц. Sie liegt im Glas.",
  ("Да, солёный огуре́ц! Хруст – на всю ку́хню.", "Ja, die Salzgurke! Das Knacken hört man in der ganzen Küche."),
  {"ogurets": "Die frische Gurke ist nicht salzig und nicht im Glas. Gesucht ist die eingelegte."})
A("ogurets", 3, "Принеси́ све́жий зелёный о́вощ для сала́та.", "Bring das frische grüne Gemüse für den Salat.",
  "Gesucht ist die frische Gurke – огуре́ц. Sie ist nicht eingelegt.",
  ("Да, огуре́ц! Све́жий и хрустя́щий.", "Ja, die Gurke! Frisch und knackig."),
  {"solyony_ogurets": "Die Salzgurke ist eingelegt und liegt im Glas. Gesucht ist die frische."})
A("goroshek", 3, "Принеси́ ма́ленькие зелёные ша́рики для оливье́.", "Bring die kleinen grünen Kügelchen für den Oliviersalat.",
  "Gesucht sind die grünen Erbsen – зелёный горо́шек. Sie gehören in den Oliviersalat.",
  ("Да, горо́шек! В оливье́ он обяза́тельно ну́жен.", "Ja, die Erbsen! Im Olivier sind sie ein Muss."),
  {"ogurets": "Die Gurke ist lang und nicht kugelrund. Gesucht sind kleine runde Kügelchen."})
A("kvas", 3, "Принеси́ тёмный холо́дный напи́ток из хле́ба.", "Bring das dunkle, kalte Getränk aus Brot.",
  "Gesucht ist der Kwass – квас. Er wird aus Brot gemacht und ist leicht prickelnd.",
  ("Да, квас! Для окро́шки.", "Ja, der Kwass! Für die Okroschka."),
  {"moloko": "Milch ist weiß. Gesucht ist dunkel und wird aus Brot gemacht."})
A("kapusta", 3, "Принеси́ кру́глый зелёный о́вощ. У него́ мно́го ли́стьев.", "Bring das runde grüne Gemüse. Es hat viele Blätter.",
  "Gesucht ist der Kohl – капу́ста. Er hat viele Blätter.",
  ("Да, капу́ста! Для щей и для пирожко́в.", "Ja, der Kohl! Für die Schtschi und für die Piroggen."),
  {"ukrop": "Dill hat feine Fäden, keine großen Blätter. Gesucht ist rund und grün mit vielen Blättern."})
A("yaytso", 3, "Принеси́ то, что несёт ку́рица.", "Bring das, was die Henne legt.",
  "Gesucht ist das Ei – яйцо́. Die Henne „trägt“ es: ку́рица несёт яйцо́.",
  ("Да, яйцо́! Ку́рица – молоде́ц.", "Ja, das Ei! Die Henne ist fleißig."))

# ---------------------------------------------------------------- 4 · zwei Dinge nacheinander
A("muka", 4, "Для блино́в принеси́ снача́ла муку́, а пото́м молоко́.", "Für die Bliny bring zuerst das Mehl und dann die Milch.",
  "Zuerst (снача́ла) das Mehl – мука́, dann (пото́м) die Milch – молоко́.",
  ("Отли́чно! Блины́ бу́дут гото́вы че́рез час.", "Ausgezeichnet! Die Bliny sind in einer Stunde fertig."),
  {"sakhar": "Zucker ist nicht das Mehl. Zuerst kommt die мука́."},
  dann=("moloko", "Хорошо́! Тепе́рь принеси́ молоко́.", "Gut! Jetzt bring die Milch.", "Jetzt gesucht: die Milch – молоко́.",
        {"smetana": "Schmand ist nicht flüssig genug für den Teig. Gesucht ist die Milch (молоко́)."}))
A("svyokla", 4, "Для борща́ принеси́ снача́ла свёклу, а пото́м смета́ну.", "Für den Borschtsch bring zuerst die Rote Bete und dann den Schmand.",
  "Zuerst die Rote Bete – свёкла (Akkusativ: свёклу), dann den Schmand – смета́на.",
  ("Отли́чно! Борщ получа́ется кра́сный.", "Ausgezeichnet! Der Borschtsch wird schön rot."),
  {"morkov": "Möhre kommt auch in den Borschtsch, aber zuerst die свёкла."},
  dann=("smetana", "Хорошо́! Тепе́рь смета́ну.", "Gut! Jetzt den Schmand.", "Jetzt gesucht: der Schmand – смета́на.",
        {"tvorog": "Quark ist körnig. Der Schmand (смета́на) ist cremig."}))
A("goroshek", 4, "Для оливье́ принеси́ снача́ла горо́шек, а пото́м майоне́з.", "Für den Olivier bring zuerst die Erbsen und dann die Mayonnaise.",
  "Zuerst die grünen Erbsen – горо́шек, dann die Mayonnaise – майоне́з.",
  ("Отли́чно! Сала́т бу́дет гото́в.", "Ausgezeichnet! Der Salat wird fertig."),
  {"ogurets": "Die Gurke gehört auch in den Olivier, aber zuerst kommen die Erbsen (горо́шек)."},
  dann=("mayonez", "Хорошо́! Тепе́рь майоне́з.", "Gut! Jetzt die Mayonnaise.", "Jetzt gesucht: die Mayonnaise – майоне́з.",
        {"smetana": "Schmand ist weiß und sauer. Mayonnaise (майоне́з) ist hellgelb."}))
A("tvorog", 4, "Для сы́рников принеси́ снача́ла творо́г, а пото́м са́хар.", "Für die Syrniki bring zuerst den Quark und dann den Zucker.",
  "Zuerst der Quark – творо́г, dann der Zucker – са́хар.",
  ("Отли́чно! Сы́рники лу́чше всего́.", "Ausgezeichnet! Syrniki sind das Beste."),
  {"smetana": "Schmand ist cremig und gehört dazu, aber zuerst kommt der творо́г."},
  dann=("sakhar", "Хорошо́! Тепе́рь са́хар.", "Gut! Jetzt den Zucker.", "Jetzt gesucht: der Zucker – са́хар.",
        {"sol": "Salz ist nicht süß. Gesucht ist der са́хар."}))
A("farsh", 4, "Для котле́т принеси́ снача́ла фарш, а пото́м лук.", "Für die Frikadellen bring zuerst das Hack und dann die Zwiebel.",
  "Zuerst das Hackfleisch – фарш, dann die Zwiebel – лук.",
  ("Отли́чно! Котле́ты бу́дут со́чные.", "Ausgezeichnet! Die Frikadellen werden saftig."),
  {"myaso": "Das Fleisch am Stück (мя́со) ist noch nicht zerkleinert. Zuerst das фарш."},
  dann=("luk", "Хорошо́! Тепе́рь лук.", "Gut! Jetzt die Zwiebel.", "Jetzt gesucht: die Zwiebel – лук.",
        {"chesnok": "Knoblauch ist keine Zwiebel. Gesucht ist лук."}))
A("limon", 4, "К ча́ю принеси́ снача́ла лимо́н, а пото́м мёд.", "Zum Tee bring zuerst die Zitrone und dann den Honig.",
  "Zuerst die Zitrone – лимо́н, dann der Honig – мёд.",
  ("Отли́чно! Чай с лимо́ном и мёдом – лека́рство.", "Ausgezeichnet! Tee mit Zitrone und Honig ist wie Medizin."),
  {"yabloko": "Ein Apfel kommt nicht in den Tee. Zuerst die Zitrone (лимо́н)."},
  dann=("myod", "Хорошо́! Тепе́рь мёд.", "Gut! Jetzt den Honig.", "Jetzt gesucht: der Honig – мёд.",
        {"sakhar": "Zucker kommt nicht von Bienen. Gesucht ist der мёд.", "varenye": "Konfitüre ist aus Früchten. Gesucht ist der мёд."}))
A("kvas", 4, "Для окро́шки принеси́ снача́ла квас, а пото́м укро́п.", "Für die Okroschka bring zuerst den Kwass und dann den Dill.",
  "Zuerst der Kwass – квас, dann der Dill – укро́п.",
  ("Отли́чно! Окро́шка – ле́тний суп.", "Ausgezeichnet! Okroschka ist die Sommersuppe."),
  {"moloko": "Milch ist nicht der Kwass. Für die Okroschka braucht man квас."},
  dann=("ukrop", "Хорошо́! Тепе́рь укро́п.", "Gut! Jetzt den Dill.", "Jetzt gesucht: der Dill – укро́п.",
        {"lavr": "Das Lorbeerblatt wird mitgekocht, die Okroschka ist kalt. Gesucht ist der укро́п."}))
A("kapusta", 4, "Для щей принеси́ снача́ла капу́сту, а пото́м морко́вь.", "Für die Schtschi bring zuerst den Kohl und dann die Möhre.",
  "Zuerst der Kohl – капу́ста (Akkusativ: капу́сту), dann die Möhre – морко́вь.",
  ("Отли́чно! Щи бу́дут о́чень вку́сные.", "Ausgezeichnet! Die Schtschi werden sehr lecker."),
  {"svyokla": "Rote Bete gehört in den Borschtsch. Für die Schtschi zuerst die капу́ста."},
  dann=("morkov", "Хорошо́! Тепе́рь морко́вь.", "Gut! Jetzt die Möhre.", "Jetzt gesucht: die Möhre – морко́вь.",
        {"svyokla": "Die Rote Bete ist dunkelrot. Die Möhre (морко́вь) ist orange."}))
A("grechka", 4, "Для ка́ши принеси́ снача́ла гре́чку, а пото́м ма́сло.", "Für den Brei bring zuerst den Buchweizen und dann die Butter.",
  "Zuerst der Buchweizen – гре́чка (Akkusativ: гре́чку), dann die Butter – ма́сло.",
  ("Отли́чно! Ка́ша с ма́слом – э́то вку́сно.", "Ausgezeichnet! Brei mit Butter schmeckt gut."),
  {"muka": "Mehl ist fein und weiß. Der Brei wird aus den braunen Körnern gekocht: гре́чка."},
  dann=("maslo", "Хорошо́! Тепе́рь ма́сло.", "Gut! Jetzt die Butter.", "Jetzt gesucht: die Butter – ма́сло (das feste Päckchen).",
        {"rast_maslo": "Das Pflanzenöl ist flüssig. Für den Brei nimmt man die Butter (ма́сло)."}))

BLOCK = dict(
    titel="Zutaten holen",
    text="Wera kocht und braucht etwas. Hör gut zu und tippe die Zutat an.",
    runde=8,
    ziel_muster="^ziel-z-",
    ziele=ZIELE,
    aufgaben=AUFGABEN,
)


def pruefe(block, ids):
    f = []
    ziele = block["ziele"]
    for a in block["aufgaben"]:
        w = a["id"]
        if a["ziel"] not in ziele:
            f.append(f"{w}: Ziel {a['ziel']} unbekannt")
        for k in ("ru", "de", "hinweis"):
            if not a.get(k):
                f.append(f"{w}: '{k}' fehlt")
        teile = [(a, a["ziel"])]
        if a.get("dann"):
            teile.append((a["dann"], a["dann"]["ziel"]))
        for t, z in teile:
            if z not in ziele:
                f.append(f"{w}: Ziel {z} unbekannt")
            for k, v in (t.get("falsch") or {}).items():
                if k not in ziele:
                    f.append(f"{w}: falsch-Ziel {k} unbekannt")
                if k == z:
                    f.append(f"{w}: falsch-Ziel {k} ist das richtige")
                if not v:
                    f.append(f"{w}: falsch {k} ohne Text")
    if len(block["aufgaben"]) < 24:
        f.append("weniger als 24 Aufgaben")
    for zid in block["ziele"]:
        if zid.replace("ziel-z-", "") not in ids:
            f.append(f"Ziel {zid} ohne Wort")
    gezeigt = {a["ziel"] for a in block["aufgaben"]} | {a["dann"]["ziel"] for a in block["aufgaben"] if a.get("dann")}
    for zid in block["ziele"]:
        if zid not in gezeigt:
            f.append(f"Zutat {zid} kommt in keiner Aufgabe vor")
    return f
