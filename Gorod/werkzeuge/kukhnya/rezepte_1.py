"""Rezepte 1–6 der Küche: Borschtsch, Schtschi, Okroschka, Pelmeni, Bliny, Syrniki.

Dazu die Bauhelfer und die Prüfung für beide Rezeptdateien (rezepte_2.py lädt sie von hier).

Format eines Gerichts (siehe vertrag/kueche.md): id, ru, de, satz, satz_de, minuten, personen, schwer (1–3),
zutaten [id, menge, menge_de], weitere (Wasser u. a.: ru, de, menge, menge_de, bild), geraete [id],
schritte [ru, de, info?, aktion {tat, was, in, min?}, frage],
adjektive [ru, de], text, text_de, vegetarisch {ru, de}, naehr {kcal, eiweiss, kohlenhydrate, fett, bezug, portion_g, fakt_ru, fakt_de}, herkunft.

Fragen (frage): art = zutat | geraet | verb | zeit | reihenfolge | fall
  zutat/geraet: richtig {id}, falsch [{id, hinweis?}] – Bilder zur Wahl oder im Raum antippen (raum: true)
  übrige:       richtig {ru, de}, falsch [{ru, de, hinweis}] – `text` darf eine Lücke ____ enthalten
"""
import re

TATEN = ("zeig waschen schaelen schneiden reiben giessen geben ruehren kochen braten backen abschmecken kneten schlagen "
         "salzen ziehen_lassen kuehlen formen servieren").split()
ORTE = "kastryulya skovoroda miska doska durshlag dukhovka kholodilnik tarelka stol chainik".split()
ARTEN = "zutat geraet verb zeit reihenfolge fall".split()
# Dinge, die es nur als Bild gibt (Vertrag: „Zusätzlich nur als Bild/Modell“) – dürfen in `was` stehen
ZUSATZ = set("voda testo ryba kuritsa syr orekhi ris makarony banan apelsin shokolad tort konfety chay kofe sok morozhenoe salat sup sousiski chipsy limonad yogurt fasol".split())
GERICHTE = "borshch shchi okroshka pelmeni bliny syrniki olivye vinegret kotlety kasha pirozhki kompot".split()


# ---------------------------------------------------------------- Bauhelfer
def D(art, text, de, richtig, *falsch, raum=False):
    """Frage mit Bildern/Raum: richtig = id, falsch = id oder (id, hinweis)."""
    f = dict(art=art, text=text, de=de, richtig=dict(id=richtig),
             falsch=[dict(id=x) if isinstance(x, str) else dict(id=x[0], hinweis=x[1]) for x in falsch])
    if raum:
        f["raum"] = True
    return f


def W(art, text, de, richtig, *falsch):
    """Frage mit russischen Antworten: richtig = (ru, de), falsch = (ru, de, hinweis)."""
    return dict(art=art, text=text, de=de, richtig=dict(ru=richtig[0], de=richtig[1]),
                falsch=[dict(ru=x[0], de=x[1], hinweis=x[2]) for x in falsch])


def S(ru, de, tat, was, ort, frage, info=None, min=None):
    a = {"tat": tat, "was": list(was), "in": ort}
    if min:
        a["min"] = min
    s = {"ru": ru, "de": de, "aktion": a, "frage": frage}
    if info:
        s["info"] = info
    return s


def Z(id, menge, menge_de):
    return dict(id=id, menge=menge, menge_de=menge_de)


def N(kcal, e, kh, f, portion_g, fakt_ru, fakt_de):
    return dict(kcal=kcal, eiweiss=e, kohlenhydrate=kh, fett=f, bezug="100 g", portion_g=portion_g, fakt_ru=fakt_ru, fakt_de=fakt_de)


# ---------------------------------------------------------------- Prüfung
VOKALE = set("аеёиоуыэюяАЕЁИОУЫЭЮЯ")
WORT = re.compile(r"[А-Яа-яЁё\u0301]+")


def _betonung(text, wo, fehler):
    for teil in re.split(r"[^А-Яа-яЁё\u0301-]+", text or ""):
        for w in teil.split("-"):
            if sum(c in VOKALE for c in w) >= 2 and "\u0301" not in w and "ё" not in w.lower():
                fehler.append(f"{wo}: „{w}“ ohne Betonung")


def pruefe_gerichte(block, ids, erwartet):
    fehler = []
    sicht = {g.get("id") for g in block}
    if sicht != set(erwartet):
        fehler.append(f"erwartet {sorted(erwartet)}, gefunden {sorted(sicht)}")
    for g in block:
        gid = g.get("id", "?")
        for k in ("id", "ru", "de", "satz", "satz_de", "text", "text_de", "herkunft"):
            if not g.get(k):
                fehler.append(f"{gid}: '{k}' fehlt")
        for k in ("minuten", "personen"):
            if not isinstance(g.get(k), int) or g[k] <= 0:
                fehler.append(f"{gid}: '{k}' muss eine positive Zahl sein")
        if g.get("schwer") not in (1, 2, 3):
            fehler.append(f"{gid}: schwer muss 1–3 sein")
        zid = []
        for z in g.get("zutaten", []):
            zid.append(z.get("id"))
            if z.get("id") not in ids:
                fehler.append(f"{gid}: Zutat '{z.get('id')}' ist kein Wort")
            if not z.get("menge") or not z.get("menge_de"):
                fehler.append(f"{gid}: Zutat {z.get('id')} braucht menge und menge_de")
            _betonung(z.get("menge", ""), f"{gid} Menge {z.get('id')}", fehler)
        for w in g.get("weitere", []):
            for k in ("ru", "de", "menge", "menge_de", "bild"):
                if not w.get(k):
                    fehler.append(f"{gid}: weitere.{k} fehlt")
            _betonung(w.get("ru", ""), f"{gid} weitere", fehler)
        ger = g.get("geraete", [])
        for x in ger:
            if x not in ids:
                fehler.append(f"{gid}: Gerät '{x}' ist kein Wort")
        if not g.get("zutaten") or not ger:
            fehler.append(f"{gid}: zutaten/geraete fehlen")
        for k in ("ru", "satz", "text"):
            _betonung(g.get(k, ""), f"{gid}.{k}", fehler)
        for a in g.get("adjektive", []):
            _betonung(a.get("ru", ""), f"{gid} adjektive", fehler)
            if not a.get("de"):
                fehler.append(f"{gid}: Adjektiv ohne de")
        if len(g.get("adjektive", [])) < 4:
            fehler.append(f"{gid}: mindestens 4 Adjektive")
        v = g.get("vegetarisch") or {}
        if not v.get("ru") or not v.get("de"):
            fehler.append(f"{gid}: vegetarisch braucht ru und de")
        _betonung(v.get("ru", ""), f"{gid} vegetarisch", fehler)
        n = g.get("naehr") or {}
        for k in ("kcal", "eiweiss", "kohlenhydrate", "fett", "portion_g"):
            if not isinstance(n.get(k), (int, float)):
                fehler.append(f"{gid}: naehr.{k} fehlt")
        for k in ("fakt_ru", "fakt_de", "bezug"):
            if not n.get(k):
                fehler.append(f"{gid}: naehr.{k} fehlt")
        _betonung(n.get("fakt_ru", ""), f"{gid} fakt_ru", fehler)
        sch = g.get("schritte", [])
        if not 7 <= len(sch) <= 9:
            fehler.append(f"{gid}: {len(sch)} Schritte (7–9 verlangt)")
        benutzt = set()
        for i, s in enumerate(sch, 1):
            wo = f"{gid} Schritt {i}"
            if not s.get("ru") or not s.get("de"):
                fehler.append(f"{wo}: ru/de fehlt")
            _betonung(s.get("ru", ""), wo, fehler)
            _betonung(s.get("info", ""), wo + " info", fehler)
            a = s.get("aktion") or {}
            if a.get("tat") not in TATEN:
                fehler.append(f"{wo}: tat '{a.get('tat')}' unbekannt")
            if a.get("in") not in ORTE:
                fehler.append(f"{wo}: in '{a.get('in')}' unbekannt")
            elif a["in"] not in ger:
                fehler.append(f"{wo}: '{a['in']}' fehlt in geraete")
            for w in a.get("was", []):
                benutzt.add(w)
                if w not in zid and w not in ZUSATZ:
                    fehler.append(f"{wo}: was '{w}' steht nicht in zutaten")
            f = s.get("frage")
            if not f:
                fehler.append(f"{wo}: frage fehlt")
                continue
            if f.get("art") not in ARTEN:
                fehler.append(f"{wo}: Fragenart '{f.get('art')}' unbekannt")
            if not f.get("text") or not f.get("de"):
                fehler.append(f"{wo}: frage.text/de fehlt")
            _betonung(f.get("text", ""), wo + " frage", fehler)
            r = f.get("richtig") or {}
            fa = f.get("falsch") or []
            if len(fa) < 2:
                fehler.append(f"{wo}: mindestens zwei falsche Antworten")
            bild = f.get("art") in ("zutat", "geraet")
            alle = [r] + fa
            for o in alle:
                if bild:
                    if o.get("id") not in ids:
                        fehler.append(f"{wo}: Antwort-id '{o.get('id')}' ist kein Wort")
                else:
                    if not o.get("ru") or not o.get("de"):
                        fehler.append(f"{wo}: Antwort braucht ru und de")
                    _betonung(o.get("ru", ""), wo + " antwort", fehler)
            if not bild:
                for o in fa:
                    if not o.get("hinweis"):
                        fehler.append(f"{wo}: falsche Antwort '{o.get('ru')}' ohne hinweis")
                    _betonung(o.get("hinweis", ""), wo + " hinweis", fehler)
                if f.get("art") == "fall" and "____" not in f.get("text", ""):
                    fehler.append(f"{wo}: Fall-Frage braucht eine Lücke ____")
                if f.get("art") == "verb" and "____" not in f.get("text", "") and f.get("art") == "verb":
                    fehler.append(f"{wo}: Verb-Frage braucht eine Lücke ____")
            else:
                for o in fa:
                    _betonung(o.get("hinweis", ""), wo + " hinweis", fehler)
                ar = f.get("art")
                if ar == "geraet" and r.get("id") not in ger:
                    fehler.append(f"{wo}: Gerät '{r.get('id')}' fehlt in geraete")
                if ar == "zutat" and r.get("id") not in zid:
                    fehler.append(f"{wo}: Zutat '{r.get('id')}' fehlt in zutaten")
            keys = [(o.get("id") or o.get("ru")) for o in alle]
            if len(set(keys)) != len(keys):
                fehler.append(f"{wo}: doppelte Antwort")
        for z in zid:
            if z not in benutzt:
                fehler.append(f"{gid}: Zutat '{z}' kommt in keinem Schritt vor")
    return fehler


def pruefe(block, ids):
    return pruefe_gerichte(block, ids, ["borshch", "shchi", "okroshka", "pelmeni", "bliny", "syrniki"])


# ================================================================ 1. Borschtsch
BORSHCH = dict(
    id="borshch", ru="борщ", de="Borschtsch (Rote-Bete-Suppe)",
    satz="Мы гото́вим борщ.", satz_de="Wir kochen Borschtsch.",
    minuten=120, personen=6, schwer=2,
    zutaten=[Z("myaso", "500 г", "500 g Rindfleisch (mit Knochen)"), Z("svyokla", "2 шт.", "2 Stück"), Z("kapusta", "300 г", "300 g"),
             Z("kartofel", "3 шт.", "3 Stück"), Z("morkov", "1 шт.", "1 Stück"), Z("luk", "1 шт.", "1 Stück"),
             Z("tomat_pasta", "2 ст. л.", "2 Esslöffel"), Z("rast_maslo", "2 ст. л.", "2 Esslöffel"),
             Z("lavr", "2 листа́", "2 Blätter"), Z("sol", "по вку́су", "nach Geschmack"), Z("perets", "по вку́су", "nach Geschmack"),
             Z("smetana", "4 ст. л.", "4 Esslöffel (zum Servieren)"), Z("ukrop", "пучо́к", "ein Bund")],
    weitere=[dict(ru="вода́", de="Wasser", menge="2,5 л", menge_de="2,5 Liter", bild="voda")],
    geraete=["kastryulya", "skovoroda", "nozh", "doska", "tyorka", "lozhka", "polovnik", "tarelka"],
    schritte=[
        S("Я кладу́ мя́со в кастрю́лю и налива́ю во́ду.", "Ich lege das Fleisch in den Topf und gieße Wasser dazu.", "geben", ["myaso"], "kastryulya",
          D("zutat", "Возьми́ мя́со.", "Nimm das Fleisch.", "myaso", ("kapusta", "Das ist der Kohl (капу́ста). Das Fleisch heißt мя́со."), "svyokla", raum=True),
          info="класть → я кладу́ (ich lege gerade) · положи́ть → положи́ (leg hin, einmal, fertig). Beim Befehl nimmt man meist die vollendete Form."),
        S("Вари́ мя́со полтора́ часа́.", "Koche das Fleisch anderthalb Stunden.", "kochen", ["myaso"], "kastryulya",
          W("zeit", "Мя́со ва́рится полтора́ часа́.", "Das Fleisch kocht … lang. Wie viele Minuten sind das?", ("90 мину́т", "90 Minuten"),
            ("45 мину́т", "45 Minuten", "Das sind 45 Minuten. полтора́ часа́ heißt aber eineinhalb Stunden: 60 + 30 = 90 Minuten."),
            ("30 мину́т", "30 Minuten", "30 Minuten sind полчаса́, also eine halbe Stunde. полтора́ часа́ ist eine ganze und eine halbe: 90 Minuten.")),
          info="вари́ть (unvollendet) = kochen als Vorgang, der dauert: вари́ть полтора́ часа́. свари́ть (vollendet) = gar kochen, fertig: свари́ть за час.", min=90),
        S("Я чи́щу лук, свёклу и морко́вь.", "Ich schäle die Zwiebel, die Rote Bete und die Möhre.", "schaelen", ["luk", "svyokla", "morkov"], "doska",
          W("verb", "Я ____ лук, свёклу и морко́вь.", "Ich schäle die Zwiebel, die Rote Bete und die Möhre.", ("чи́щу", "ich schäle"),
            ("ре́жу", "ich schneide", "ре́зать heißt schneiden (mit dem Messer). Schälen heißt чи́стить: я чи́щу."),
            ("варю́", "ich koche", "вари́ть heißt kochen im Wasser. Das Gemüse wird hier erst geschält, nicht gekocht.")),
          info="чи́стить → очи́стить: schälen, putzen (auch чи́стить зу́бы = Zähne putzen). Befehl: очи́сти."),
        S("Натри́ свёклу и морко́вь на тёрке.", "Reibe die Rote Bete und die Möhre auf der Reibe.", "reiben", ["svyokla", "morkov"], "doska",
          D("geraet", "Мне нужна́ тёрка.", "Ich brauche die Reibe.", "tyorka", ("nozh", "Das Messer schneidet, es reibt nicht. Die Reibe heißt тёрка."), ("lozhka", "Mit dem Löffel rührt man oder isst Suppe – zum Reiben nimmt man die тёрка.")),
          info="тере́ть → натере́ть: reiben. я тру, ты трёшь; Befehl: натри́. Ort: на тёрке (Präpositiv, „auf der Reibe“)."),
        S("Я ре́жу капу́сту, карто́фель и лук.", "Ich schneide den Kohl, die Kartoffeln und die Zwiebel.", "schneiden", ["kapusta", "kartofel", "luk"], "doska",
          W("fall", "Я ре́жу ____, карто́фель и лук. [капу́ста]", "Ich schneide den Kohl, die Kartoffeln und die Zwiebel.", ("капу́сту", "den Kohl"),
            ("капу́ста", "der Kohl", "Das ist die Grundform (Nominativ). Nach ре́зать steht der Akkusativ, denn was schneide ich? Endung -а wird zu -у: капу́сту."),
            ("капу́сты", "des Kohls", "Genitiv (wessen? – „des Kohls“) passt hier nicht. Gefragt ist: was schneide ich? Akkusativ, Endung -а wird zu -у: капу́сту.")),
          info="ре́зать → поре́зать / наре́зать: schneiden. я ре́жу, ты ре́жешь; Befehl: поре́жь."),
        S("Пожа́рь лук, морко́вь и свёклу с тома́тной па́стой де́сять мину́т.", "Brate Zwiebel, Möhre und Rote Bete mit Tomatenmark zehn Minuten an.", "braten",
          ["luk", "morkov", "svyokla", "tomat_pasta", "rast_maslo"], "skovoroda",
          W("reihenfolge", "О́вощи гото́вы. Что тепе́рь?", "Das Gemüse ist vorbereitet. Was kommt jetzt?", ("Пожа́рь о́вощи.", "Brate das Gemüse an."),
            ("Пода́й борщ.", "Serviere den Borschtsch.", "Das kommt ganz am Schluss. Zuerst muss das Gemüse in die Pfanne."),
            ("Поста́вь мя́со вари́ться.", "Setze das Fleisch zum Kochen auf.", "Das Fleisch kocht schon seit anderthalb Stunden – das haben wir am Anfang gemacht.")),
          info="жа́рить → пожа́рить: braten. Mit etwas: с + Instrumental – с тома́тной па́стой (mit Tomatenmark).", min=10),
        S("Положи́ в бульо́н карто́фель и капу́сту.", "Gib die Kartoffeln und den Kohl in die Brühe.", "geben", ["kartofel", "kapusta"], "kastryulya",
          W("verb", "____ карто́фель в бульо́н!", "Gib die Kartoffeln in die Brühe!", ("Положи́", "leg hinein"),
            ("Помо́й", "wasch", "мыть heißt waschen. Die Kartoffeln sind schon sauber – jetzt kommen sie in den Topf: положи́ть."),
            ("Поре́жь", "schneide", "Die Kartoffeln sind schon geschnitten. Jetzt legt man sie in den Topf: положи́.")),
          info="Befehl vom vollendeten Verb: положи́ть → положи́ (leg hin!). Das Gegenstück ist ста́вить → поста́вь (stell hin!).", min=15),
        S("Доба́вь жа́реные о́вощи, соль, пе́рец и лавро́вый лист.", "Gib das angebratene Gemüse, Salz, Pfeffer und ein Lorbeerblatt dazu.", "geben",
          ["luk", "morkov", "svyokla", "sol", "perets", "lavr"], "kastryulya",
          D("zutat", "Возьми́ лавро́вый лист.", "Nimm das Lorbeerblatt.", "lavr", ("ukrop", "Dill (укро́п) hat feine Fäden. Das Lorbeerblatt (лавро́вый лист) ist ein großes, trockenes Blatt."), "perets"),
          info="добавля́ть → доба́вить: dazugeben. Befehl: доба́вь. Dann noch zehn Minuten kochen lassen – danach ist der Borschtsch fertig.", min=10),
        S("Пода́й борщ со смета́ной и укро́пом.", "Serviere den Borschtsch mit Schmand und Dill.", "servieren", ["smetana", "ukrop"], "tarelka",
          W("fall", "Пода́й борщ со ____. [смета́на]", "Serviere den Borschtsch mit Schmand.", ("смета́ной", "mit Schmand"),
            ("смета́ну", "den Schmand", "Nach с („mit“) steht der Instrumental, denn mit was? Endung -а wird zu -ой: смета́ной."),
            ("смета́ны", "des Schmands", "Genitiv (wessen? – „des Schmands“) passt hier nicht. Nach со („mit“) steht der Instrumental, denn mit was? смета́ной.")),
          info="с / со + Instrumental = mit: со смета́ной, с укро́пом. подава́ть → пода́ть: servieren. Befehl: пода́й."),
    ],
    adjektive=[dict(ru="кра́сный", de="rot"), dict(ru="горя́чий", de="heiß"), dict(ru="густо́й", de="dick, sämig"), dict(ru="вку́сный", de="lecker"), dict(ru="кислова́тый", de="säuerlich")],
    text="Борщ — э́то кра́сный суп. Он горя́чий, густо́й и о́чень вку́сный. Его́ едя́т со смета́ной и чёрным хле́бом.",
    text_de="Borschtsch ist eine rote Suppe. Er ist heiß, dick und sehr lecker. Man isst ihn mit Schmand und Schwarzbrot.",
    vegetarisch=dict(ru="Борщ без мя́са.", de="Vegetarisch: Statt der Fleischbrühe Gemüsebrühe oder Pilzbrühe nehmen und etwas kräftiger würzen."),
    naehr=N(50, 2.5, 5, 2.5, 300, "В борще́ мно́го овоще́й и витами́нов.", "Im Borschtsch stecken viel Gemüse und viele Vitamine."),
    herkunft="Borschtsch gilt als ukrainisches Nationalgericht – die UNESCO hat die ukrainische Borschtsch-Kultur 2022 ins Verzeichnis des dringend schützenswerten Kulturerbes aufgenommen. Gekocht wird er auch in Russland, Polen, Litauen und Belarus, überall mit eigenen Varianten. Der Name kommt vom Bärenklau (борщеви́к), aus dem man früher eine saure Suppe kochte; die Rote Bete kam erst später dazu. Man isst ihn mit einem Klecks Schmand und frischem Dill, dazu Schwarzbrot, gern mit Knoblauch. Am zweiten Tag schmeckt er vielen noch besser.",
)

# ================================================================ 2. Schtschi
SHCHI = dict(
    id="shchi", ru="щи", de="Schtschi (Kohlsuppe)",
    satz="Я люблю́ щи с хле́бом.", satz_de="Ich mag Schtschi mit Brot.",
    minuten=90, personen=4, schwer=1,
    zutaten=[Z("myaso", "400 г", "400 g Rind- oder Schweinefleisch"), Z("kapusta", "400 г", "400 g Weißkohl"), Z("kartofel", "2 шт.", "2 Stück"),
             Z("morkov", "1 шт.", "1 Stück"), Z("luk", "1 шт.", "1 Stück"), Z("rast_maslo", "1 ст. л.", "1 Esslöffel"), Z("lavr", "1 лист", "1 Blatt"),
             Z("sol", "по вку́су", "nach Geschmack"), Z("perets", "по вку́су", "nach Geschmack"), Z("smetana", "4 ст. л.", "4 Esslöffel (zum Servieren)"),
             Z("ukrop", "пучо́к", "ein Bund")],
    weitere=[dict(ru="вода́", de="Wasser", menge="2 л", menge_de="2 Liter", bild="voda")],
    geraete=["kastryulya", "skovoroda", "nozh", "doska", "lozhka", "polovnik", "tarelka"],
    schritte=[
        S("Я кладу́ мя́со в кастрю́лю с холо́дной водо́й.", "Ich lege das Fleisch in den Topf mit kaltem Wasser.", "geben", ["myaso"], "kastryulya",
          D("geraet", "Мне нужна́ кастрю́ля.", "Ich brauche den Topf.", "kastryulya", ("skovoroda", "Die Pfanne (сковорода́) ist flach – für zwei Liter Suppe braucht man den Topf."), ("tarelka", "Der Teller (таре́лка) ist zum Essen. Gekocht wird im Topf: кастрю́ля.")),
          info="с + Instrumental = mit: с холо́дной водо́й (mit kaltem Wasser). Fleisch kommt in kaltes Wasser – so wird die Brühe kräftig."),
        S("Вари́ мя́со час.", "Koche das Fleisch eine Stunde.", "kochen", ["myaso"], "kastryulya",
          W("zeit", "Мя́со ва́рится час.", "Das Fleisch kocht … lang. Wie viele Minuten sind das?", ("60 мину́т", "60 Minuten"),
            ("30 мину́т", "30 Minuten", "Eine halbe Stunde heißt полчаса́ = 30 Minuten. час ist eine ganze Stunde: 60 Minuten."),
            ("10 мину́т", "10 Minuten", "10 Minuten wären де́сять мину́т. час ist eine ganze Stunde: 60 Minuten.")),
          info="вари́ть → свари́ть. Bei einer Zeitdauer steht das unvollendete Verb: вари́ть час (eine Stunde lang kochen).", min=60),
        S("Я чи́щу лук и морко́вь.", "Ich schäle die Zwiebel und die Möhre.", "schaelen", ["luk", "morkov"], "doska",
          D("zutat", "Возьми́ морко́вь.", "Nimm die Möhre.", "morkov", ("kartofel", "Das ist die Kartoffel (карто́фель). Die orange Möhre heißt морко́вь."), ("svyokla", "Das ist die Rote Bete (свёкла) – im Schtschi gibt es keine."), raum=True)),
        S("Поре́жь капу́сту и карто́фель.", "Schneide den Kohl und die Kartoffeln.", "schneiden", ["kapusta", "kartofel"], "doska",
          W("fall", "Поре́жь ____ и карто́фель. [капу́ста]", "Schneide den Kohl und die Kartoffeln.", ("капу́сту", "den Kohl"),
            ("капу́ста", "der Kohl", "Grundform (Nominativ). Nach поре́зать steht der Akkusativ, denn was schneide ich? Endung -а wird zu -у: капу́сту."),
            ("капу́сте", "dem Kohl", "Dativ (wem? – „dem Kohl“) passt hier nicht. Gefragt ist: was schneide ich? Akkusativ, Endung -а wird zu -у: капу́сту.")),
          info="поре́зать: vollendet („durchschneiden, in Stücke“). Das unvollendete Verb ist ре́зать: я ре́жу."),
        S("Я жа́рю лук и морко́вь на сковороде́.", "Ich brate die Zwiebel und die Möhre in der Pfanne an.", "braten", ["luk", "morkov", "rast_maslo"], "skovoroda",
          W("verb", "Я ____ лук и морко́вь на сковороде́.", "Ich brate die Zwiebel und die Möhre in der Pfanne an.", ("жа́рю", "ich brate"),
            ("варю́", "ich koche", "вари́ть heißt kochen im Wasser. In der Pfanne mit Öl brät man: жа́рить."),
            ("мо́ю", "ich wasche", "мыть heißt waschen. Das Gemüse ist schon sauber – jetzt wird es angebraten: жа́рить.")),
          info="на сковороде́ = in/auf der Pfanne (wo? → Präpositiv: сковорода́ → на сковороде́).", min=5),
        S("Положи́ в бульо́н снача́ла карто́фель, пото́м капу́сту.", "Gib zuerst die Kartoffeln, dann den Kohl in die Brühe.", "geben", ["kartofel", "kapusta"], "kastryulya",
          W("reihenfolge", "Бульо́н гото́в. Что тепе́рь?", "Die Brühe ist fertig. Was kommt jetzt?", ("Положи́ в бульо́н о́вощи.", "Gib das Gemüse in die Brühe."),
            ("Пода́й щи.", "Serviere die Schtschi.", "Das kommt ganz am Ende. Zuerst muss das Gemüse in den Topf."),
            ("Поста́вь мя́со в кастрю́лю.", "Setze das Fleisch auf.", "Das Fleisch kocht schon eine Stunde – das ist der erste Schritt, er ist erledigt.")),
          info="снача́ла – пото́м – зате́м: zuerst – dann – danach. So erzählt man eine Reihenfolge.", min=15),
        S("Я добавля́ю жа́реный лук, лавро́вый лист, соль и пе́рец.", "Ich gebe die angebratene Zwiebel, das Lorbeerblatt, Salz und Pfeffer dazu.", "salzen", ["luk", "lavr", "sol", "perets"], "kastryulya",
          D("zutat", "Возьми́ соль.", "Nimm das Salz.", "sol", ("sakhar", "Zucker (са́хар) ist süß. Salz (соль) macht die Suppe herzhaft."), ("muka", "Das ist Mehl (мука́).")),
          info="добавля́ть → доба́вить: dazugeben. я добавля́ю · доба́вь.", min=10),
        S("Пода́й щи со смета́ной и зе́ленью.", "Serviere die Schtschi mit Schmand und Kräutern.", "servieren", ["smetana", "ukrop"], "tarelka",
          W("fall", "Пода́й щи со ____. [смета́на]", "Serviere die Schtschi mit Schmand.", ("смета́ной", "mit Schmand"),
            ("смета́на", "der Schmand", "Das ist die Grundform. Nach со („mit“) steht der Instrumental, denn mit was? Endung -а wird zu -ой: смета́ной."),
            ("смета́ны", "des Schmands", "Nach со („mit“) steht der Instrumental, nicht der Genitiv: смета́ной.")),
          info="зе́лень (die Kräuter, das Grünzeug) – nur Einzahl."),
    ],
    adjektive=[dict(ru="све́жий", de="frisch"), dict(ru="горя́чий", de="heiß"), dict(ru="лёгкий", de="leicht"), dict(ru="просто́й", de="einfach"), dict(ru="поле́зный", de="gesund")],
    text="Щи — э́то суп из капу́сты. Они́ горя́чие и лёгкие. Щи едя́т со смета́ной и бе́лым хле́бом. В Росси́и говоря́т: «Щи да ка́ша — пи́ща на́ша».",
    text_de="Schtschi ist eine Suppe aus Kohl. Sie ist heiß und leicht. Man isst sie mit Schmand und Weißbrot. In Russland sagt man: „Schtschi und Brei – das ist unsere Kost.“",
    vegetarisch=dict(ru="Щи без мя́са — по́стные щи.", de="Vegetarisch: „по́стные щи“ (Fastenschtschi) kocht man mit Gemüsebrühe, gern mit getrockneten Pilzen."),
    naehr=N(35, 2, 3, 1.7, 300, "Капу́ста бога́та витами́ном C.", "Kohl enthält viel Vitamin C."),
    herkunft="Schtschi gehört zu den ältesten russischen Suppen – man kochte sie schon im Mittelalter. Früher war Kohl das Gemüse der einfachen Leute, weil er das ganze Jahr lagerte oder sauer eingelegt wurde; darum gibt es auch saure Schtschi aus Sauerkraut. Das alte Sprichwort „Щи да ка́ша — пи́ща на́ша“ zeigt, wie alltäglich sie waren.",
)

# ================================================================ 3. Okroschka
OKROSHKA = dict(
    id="okroshka", ru="окро́шка", de="Okroschka (kalte Kwass-Suppe)",
    satz="Ле́том мы еди́м окро́шку.", satz_de="Im Sommer essen wir Okroschka.",
    minuten=60, personen=4, schwer=1,
    zutaten=[Z("kvas", "1 л", "1 Liter Kwass"), Z("kolbasa", "200 г", "200 g gekochte Wurst"), Z("kartofel", "3 шт.", "3 Stück"),
             Z("ogurets", "3 шт.", "3 Stück"), Z("yaytso", "3 шт.", "3 Stück"), Z("luk", "пучо́к", "ein Bund Frühlingszwiebeln"),
             Z("ukrop", "пучо́к", "ein Bund"), Z("smetana", "4 ст. л.", "4 Esslöffel"), Z("sol", "по вку́су", "nach Geschmack")],
    weitere=[],
    geraete=["kastryulya", "kholodilnik", "nozh", "doska", "miska", "polovnik", "tarelka"],
    schritte=[
        S("Я варю́ карто́фель и я́йца.", "Ich koche die Kartoffeln und die Eier.", "kochen", ["kartofel", "yaytso"], "kastryulya",
          W("verb", "Я ____ карто́фель и я́йца.", "Ich koche die Kartoffeln und die Eier.", ("варю́", "ich koche"),
            ("жа́рю", "ich brate", "жа́рить heißt braten (in der Pfanne, mit Fett). Eier und Kartoffeln für Okroschka kocht man im Wasser: вари́ть."),
            ("ре́жу", "ich schneide", "ре́зать heißt schneiden. Das kommt später – erst muss alles gar sein.")),
          info="вари́ть → свари́ть. я варю́, ты ва́ришь – nur in der „ich“-Form liegt die Betonung hinten.", min=20),
        S("Положи́ карто́фель и я́йца в холоди́льник на полчаса́.", "Stelle die Kartoffeln und die Eier für eine halbe Stunde in den Kühlschrank.", "kuehlen", ["kartofel", "yaytso"], "kholodilnik",
          W("zeit", "Положи́ в холоди́льник на полчаса́.", "Stelle es für … in den Kühlschrank. Wie viele Minuten sind das?", ("30 мину́т", "30 Minuten"),
            ("15 мину́т", "15 Minuten", "Eine Viertelstunde wären 15 Minuten. полчаса́ ist eine halbe Stunde: 30 Minuten."),
            ("60 мину́т", "60 Minuten", "60 Minuten sind ein ganzer час. полчаса́ ist nur die Hälfte: 30 Minuten.")),
          info="Окро́шка — холо́дный суп: Alles muss kalt sein. на полчаса́ = für eine halbe Stunde.", min=30),
        S("Я чи́щу карто́фель и я́йца.", "Ich schäle die Kartoffeln und die Eier.", "schaelen", ["kartofel", "yaytso"], "doska",
          W("reihenfolge", "Всё холо́дное. Что тепе́рь?", "Alles ist kalt. Was kommt jetzt?", ("Очи́сти карто́фель и я́йца.", "Schäle die Kartoffeln und die Eier."),
            ("Нале́й квас.", "Gieße den Kwass ein.", "Der Kwass kommt erst zum Schluss, wenn alles geschnitten ist."),
            ("Пода́й на стол.", "Bring es auf den Tisch.", "Das ist der letzte Schritt. Erst müssen die Zutaten geschält und geschnitten werden.")),
          info="чи́стить → очи́стить: schälen. я чи́щу, ты чи́стишь. Befehl: очи́сти."),
        S("Наре́жь колбасу́, огурцы́, карто́фель и я́йца ку́биками.", "Schneide Wurst, Gurken, Kartoffeln und Eier in Würfel.", "schneiden",
          ["kolbasa", "ogurets", "kartofel", "yaytso"], "doska",
          D("geraet", "Возьми́ нож.", "Nimm das Messer.", "nozh", ("lozhka", "Der Löffel (ло́жка) schneidet nicht."), ("vilka", "Mit der Gabel (ви́лка) kann man nicht schneiden – das Messer heißt нож.")),
          info="ку́биками = in Würfeln (Instrumental Plural: womit/wie?). наре́зать: vollendet – ganz in Stücke schneiden. Für Vegetarier: Wurst weglassen, dafür ein Ei mehr."),
        S("Я ре́жу зелёный лук и укро́п.", "Ich schneide die Frühlingszwiebeln und den Dill.", "schneiden", ["luk", "ukrop"], "doska",
          D("zutat", "Возьми́ укро́п.", "Nimm den Dill.", "ukrop", ("kapusta", "Der Kohl (капу́ста) ist ein großer runder Kopf. Dill heißt укро́п: feine grüne Fäden."), ("morkov", "Die Möhre (морко́вь) ist orange. Dill (укро́п) ist grün und zart."), raum=True)),
        S("Положи́ в ми́ску смета́ну и посоли́.", "Gib Schmand in die Schüssel und salze.", "salzen", ["smetana", "sol"], "miska",
          W("fall", "Положи́ в ми́ску ____. [смета́на]", "Gib Schmand in die Schüssel.", ("смета́ну", "den Schmand"),
            ("смета́на", "der Schmand", "Grundform. Nach положи́ть steht der Akkusativ, denn was lege ich? Endung -а wird zu -у: смета́ну."),
            ("смета́ны", "des Schmands", "Genitiv (wessen? – „des Schmands“) passt hier nicht. Gefragt ist: was lege ich? Akkusativ, Endung -а wird zu -у: смета́ну.")),
          info="соли́ть → посоли́ть: salzen. я солю́, ты со́лишь. Befehl: посоли́."),
        S("Я налива́ю холо́дный квас в ми́ску.", "Ich gieße kalten Kwass in die Schüssel.", "giessen", ["kvas"], "miska",
          W("verb", "Я ____ холо́дный квас в ми́ску.", "Ich gieße kalten Kwass in die Schüssel.", ("налива́ю", "ich gieße ein"),
            ("жа́рю", "ich brate", "Kwass ist ein Getränk – man gießt es ein: налива́ть. Braten (жа́рить) passt zu Fleisch und Gemüse."),
            ("ре́жу", "ich schneide", "Flüssigkeit kann man nicht schneiden – man gießt sie ein: налива́ть.")),
          info="лить → нали́ть: gießen. я лью / налива́ю · Befehl: нале́й. Kwass ist ein Getränk aus Brot."),
        S("Я про́бую окро́шку: мо́жет быть, не хвата́ет со́ли.", "Ich probiere die Okroschka: Vielleicht fehlt noch Salz.", "abschmecken", ["sol"], "miska",
          D("zutat", "Не хвата́ет со́ли. Возьми́ соль.", "Es fehlt Salz. Nimm das Salz.", "sol", ("sakhar", "Zucker (са́хар) macht süß. Hier fehlt aber Salz: соль."), ("limon", "Die Zitrone (лимо́н) ist sauer. Hier fehlt Salz: соль.")),
          info="не хвата́ет + Genitiv = es fehlt: не хвата́ет со́ли (Salz fehlt). мо́жет быть = vielleicht."),
    ],
    adjektive=[dict(ru="холо́дный", de="kalt"), dict(ru="све́жий", de="frisch"), dict(ru="кислова́тый", de="säuerlich"), dict(ru="лёгкий", de="leicht"), dict(ru="ле́тний", de="sommerlich")],
    text="Окро́шка — э́то холо́дный суп. Она́ све́жая, лёгкая и немно́го кислова́тая. Её едя́т ле́том, когда́ жа́рко.",
    text_de="Okroschka ist eine kalte Suppe. Sie ist frisch, leicht und ein bisschen säuerlich. Man isst sie im Sommer, wenn es heiß ist.",
    vegetarisch=dict(ru="Окро́шка без колбасы́.", de="Vegetarisch: die Wurst weglassen und dafür ein Ei und eine Gurke mehr nehmen."),
    naehr=N(55, 2.8, 5, 2.5, 350, "Квас — напи́ток из хле́ба.", "Kwass ist ein Getränk aus Brot."),
    herkunft="Okroschka kommt aus der russischen Küche und wird im Sommer kalt gegessen. Der Name kommt vom Verb кроши́ть (krümeln, zerkleinern), denn alles wird in kleine Würfel geschnitten. Traditionell gießt man Kwass auf – ein leicht säuerliches Getränk aus Brot. Die Suppe wird erst am Tisch angerichtet, damit das Gemüse knackig bleibt.",
)

# ================================================================ 4. Pelmeni
PELMENI = dict(
    id="pelmeni", ru="пельме́ни", de="Pelmeni (Teigtaschen mit Fleisch)",
    satz="Мы ле́пим пельме́ни вме́сте.", satz_de="Wir formen die Pelmeni zusammen.",
    minuten=90, personen=4, schwer=3,
    zutaten=[Z("muka", "300 г", "300 g Mehl"), Z("yaytso", "1 шт.", "1 Stück"), Z("sol", "щепо́тка", "1 Prise"),
             Z("farsh", "400 г", "400 g Hackfleisch (Rind und Schwein)"), Z("luk", "1 шт.", "1 Stück"), Z("perets", "по вку́су", "nach Geschmack"),
             Z("smetana", "4 ст. л.", "4 Esslöffel (zum Servieren)"), Z("maslo", "20 г", "20 g Butter (zum Servieren)")],
    weitere=[dict(ru="вода́", de="Wasser", menge="120 мл", menge_de="120 ml (für den Teig) und Kochwasser", bild="voda")],
    geraete=["miska", "doska", "skalka", "stakan", "nozh", "kastryulya", "tarelka"],
    schritte=[
        S("Я насыпа́ю муку́ в ми́ску и добавля́ю яйцо́ и соль.", "Ich schütte das Mehl in die Schüssel und gebe ein Ei und Salz dazu.", "geben", ["muka", "yaytso", "sol"], "miska",
          W("fall", "Я насыпа́ю ____ в ми́ску. [мука́]", "Ich schütte das Mehl in die Schüssel.", ("муку́", "das Mehl"),
            ("мука́", "das Mehl", "Grundform (Nominativ). Nach насыпа́ть steht der Akkusativ, denn was schütte ich? Endung -а wird zu -у: муку́."),
            ("муки́", "des Mehls", "Genitiv (wessen? – „des Mehls“) passt hier nicht. Gefragt ist: was schütte ich? Akkusativ, Endung -а wird zu -у: муку́.")),
          info="сы́пать → насы́пать: schütten, streuen. насыпа́ть = nach und nach schütten. Befehl: насы́пь."),
        S("Замеси́ те́сто.", "Knete den Teig.", "kneten", ["muka"], "miska",
          W("verb", "____ те́сто!", "Knete den Teig!", ("Замеси́", "knete"),
            ("Раскати́", "rolle aus", "раскати́ть = ausrollen. Das macht man erst, wenn der Teig geknetet ist und geruht hat: замеси́ть."),
            ("Свари́", "koche", "свари́ть = gar kochen. Den Teig knetet man erst: замеси́ть.")),
          info="меси́ть → замеси́ть: kneten. я мешу́, ты ме́сишь. Befehl: замеси́."),
        S("Я оставля́ю те́сто на полчаса́.", "Ich lasse den Teig eine halbe Stunde ruhen.", "ziehen_lassen", ["muka"], "miska",
          W("zeit", "Те́сто отдыха́ет полчаса́.", "Der Teig ruht … lang. Wie viele Minuten sind das?", ("30 мину́т", "30 Minuten"),
            ("13 мину́т", "13 Minuten", "13 heißt трина́дцать. полчаса́ ist eine halbe Stunde: 30 Minuten (три́дцать)."),
            ("3 мину́ты", "3 Minuten", "3 Minuten wären три мину́ты. полчаса́ ist eine halbe Stunde: 30 Minuten.")),
          info="оставля́ть → оста́вить: lassen, übrig lassen. Befehl: оста́вь. Der Teig muss ruhen – so lässt er sich besser ausrollen.", min=30),
        S("Смеша́й фарш с лу́ком, со́лью и пе́рцем.", "Mische das Hackfleisch mit Zwiebel, Salz und Pfeffer.", "ruehren", ["farsh", "luk", "sol", "perets"], "miska",
          D("zutat", "Возьми́ фарш.", "Nimm das Hackfleisch.", "farsh", ("myaso", "Мя́со ist ein ganzes Stück Fleisch. Gehacktes Fleisch heißt фарш."), ("kolbasa", "Колбаса́ ist Wurst – gehacktes Fleisch zum Füllen heißt фарш."), raum=True),
          info="смеша́ть (vollendet): vermischen. Befehl: смеша́й. с + Instrumental: с лу́ком (mit Zwiebel), со́лью, пе́рцем."),
        S("Я раска́тываю те́сто ска́лкой.", "Ich rolle den Teig mit dem Nudelholz aus.", "kneten", ["muka"], "doska",
          D("geraet", "Мне нужна́ ска́лка.", "Ich brauche das Nudelholz.", "skalka", ("venchik", "Der Schneebesen (ве́нчик) schlägt Eier. Zum Ausrollen nimmt man das Nudelholz: ска́лка."), ("lozhka", "Mit dem Löffel (ло́жка) kann man keinen Teig ausrollen – dafür nimmt man die ска́лка.")),
          info="раска́тывать → раската́ть: ausrollen. Womit? ска́лкой (Instrumental, Endung -ой)."),
        S("Вы́режь кружки́ стака́ном.", "Schneide mit dem Glas Kreise aus.", "schneiden", ["muka"], "doska",
          W("fall", "Вы́режь кружки́ ____. [стака́н]", "Schneide mit dem Glas Kreise aus.", ("стака́ном", "mit dem Glas"),
            ("стака́н", "das Glas", "Grundform. Womit schneidest du? Das ist der Instrumental, Endung -ом: стака́ном."),
            ("стака́на", "des Glases", "Genitiv (wessen? – „des Glases“) passt hier nicht. Gefragt ist: womit schneidest du die Kreise? Instrumental, Endung -ом: стака́ном.")),
          info="вы́резать: ausschneiden. Befehl: вы́режь (Betonung auf вы́-). Das Werkzeug steht im Instrumental: ножо́м, стака́ном."),
        S("Я кладу́ фарш на ка́ждый кружо́к и леплю́ пельме́ни.", "Ich lege Hackfleisch auf jeden Kreis und forme die Pelmeni.", "formen", ["farsh"], "doska",
          W("verb", "Я ____ пельме́ни.", "Ich forme die Pelmeni.", ("леплю́", "ich forme (klebe)"),
            ("ем", "ich esse", "есть heißt essen. Gegessen wird erst am Schluss. Zum Formen sagt man лепи́ть: я леплю́."),
            ("мо́ю", "ich wasche", "мыть = waschen. Pelmeni formt man mit der Hand: лепи́ть, я леплю́.")),
          info="лепи́ть → слепи́ть: formen, kleben. я леплю́, ты ле́пишь. Befehl: слепи́. Auf jeden Kreis ein Teelöffel Hack, dann den Rand zusammendrücken."),
        S("Вари́ пельме́ни в кипя́щей воде́ де́сять мину́т.", "Koche die Pelmeni zehn Minuten in kochendem Wasser.", "kochen", ["farsh", "muka"], "kastryulya",
          W("zeit", "Пельме́ни ва́рятся де́сять мину́т.", "Die Pelmeni kochen … Minuten. Wie viele?", ("10 мину́т", "10 Minuten"),
            ("100 мину́т", "100 Minuten", "100 heißt сто. де́сять ist 10: zehn Minuten."),
            ("2 мину́ты", "2 Minuten", "2 Minuten wären две мину́ты. де́сять ist 10: zehn Minuten.")),
          info="Pelmeni sind fertig, wenn sie oben schwimmen (всплыва́ют). Nach dem Aufschwimmen noch etwa 3–5 Minuten ziehen lassen – insgesamt etwa zehn Minuten.", min=10),
        S("Пода́й пельме́ни со смета́ной и ма́слом.", "Serviere die Pelmeni mit Schmand und Butter.", "servieren", ["smetana", "maslo"], "tarelka",
          W("reihenfolge", "Пельме́ни гото́вы. Что тепе́рь?", "Die Pelmeni sind fertig. Was kommt jetzt?", ("Пода́й на стол.", "Bring sie auf den Tisch."),
            ("Замеси́ те́сто.", "Knete den Teig.", "Der Teig ist ganz am Anfang. Die Pelmeni sind schon fertig."),
            ("Нале́й во́ду в кастрю́лю.", "Gieße Wasser in den Topf.", "Das Wasser ist schon im Topf – die Pelmeni haben schon darin gekocht.")),
          info="Mit Schmand und Butter, auch mit Essig oder Senf. подава́ть → пода́ть: servieren, reichen."),
    ],
    adjektive=[dict(ru="горя́чий", de="heiß"), dict(ru="сы́тный", de="sättigend"), dict(ru="ма́ленький", de="klein"), dict(ru="мя́гкий", de="weich"), dict(ru="со́чный", de="saftig")],
    text="Пельме́ни — э́то мя́со в те́сте. Они́ ма́ленькие, горя́чие, сы́тные и со́чные. Их едя́т со смета́ной и ма́слом.",
    text_de="Pelmeni sind kleine gefüllte Teigtaschen mit Fleisch. Sie sind heiß, sättigend und saftig. Man isst sie mit Schmand und Butter.",
    vegetarisch=dict(ru="Пельме́ни с гриба́ми.", de="Vegetarisch: statt Fleisch mit gebratenen Pilzen und Zwiebeln oder mit Kartoffeln füllen."),
    naehr=N(250, 12, 24, 12, 250, "Пельме́ни — сы́тное блю́до.", "Pelmeni sind ein sättigendes Gericht."),
    herkunft="Pelmeni sind besonders aus dem Ural und aus Sibirien bekannt; ihre genaue Herkunft ist unter Fachleuten umstritten. Der Name kommt aus der Sprache der Komi und Udmurten und bedeutet etwa „Brotohr“ (пель = Ohr, нянь = Brot). In Sibirien machte man sie im Winter zu Hunderten und fror sie draußen ein – ein Vorrat für Monate. Heute gehören sie zu den beliebtesten Gerichten in ganz Russland, oft zusammen gemacht, mit der ganzen Familie.",
)

# ================================================================ 5. Bliny
BLINY = dict(
    id="bliny", ru="блины́", de="Bliny (russische Pfannkuchen)",
    satz="На Ма́сленицу мы печём блины́.", satz_de="Zur Butterwoche backen wir Bliny.",
    minuten=40, personen=4, schwer=2,
    zutaten=[Z("moloko", "500 мл", "500 ml Milch"), Z("yaytso", "2 шт.", "2 Stück"), Z("muka", "200 г", "200 g Mehl"),
             Z("sakhar", "1 ст. л.", "1 Esslöffel"), Z("sol", "щепо́тка", "1 Prise"), Z("rast_maslo", "2 ст. л.", "2 Esslöffel"),
             Z("varenye", "по вку́су", "nach Geschmack (zum Servieren)"), Z("myod", "по вку́су", "nach Geschmack (zum Servieren)"),
             Z("smetana", "по вку́су", "nach Geschmack (zum Servieren)")],
    weitere=[],
    geraete=["miska", "venchik", "lozhka", "skovoroda", "polovnik", "lopatka", "tarelka"],
    schritte=[
        S("Я разбива́ю я́йца в ми́ску.", "Ich schlage die Eier in die Schüssel.", "geben", ["yaytso"], "miska",
          D("zutat", "Возьми́ я́йца.", "Nimm die Eier.", "yaytso", ("moloko", "Das ist die Milch (молоко́). Eier heißen я́йца."), ("muka", "Das ist das Mehl (мука́). Eier heißen я́йца.")),
          info="разбива́ть → разби́ть: aufschlagen, zerschlagen. я разбива́ю, Befehl: разбе́й. яйцо́ (Einzahl) → я́йца (Mehrzahl: die Betonung wandert nach vorn; яйца́ wäre „des Eis“)."),
        S("Взбей я́йца ве́нчиком с са́харом и со́лью.", "Schlage die Eier mit dem Schneebesen mit Zucker und Salz schaumig.", "schlagen", ["yaytso", "sakhar", "sol"], "miska",
          D("geraet", "Возьми́ ве́нчик.", "Nimm den Schneebesen.", "venchik", ("nozh", "Das Messer (нож) schneidet. Zum Schlagen nimmt man den ве́нчик."), ("polovnik", "Die Kelle (поло́вник) schöpft Suppe. Zum Schlagen nimmt man den ве́нчик."), raum=True),
          info="взбива́ть → взбить: schaumig schlagen. Befehl: взбей. Womit? ве́нчиком (Instrumental)."),
        S("Нале́й молоко́ и доба́вь муку́.", "Gieße die Milch dazu und gib das Mehl hinein.", "giessen", ["moloko", "muka"], "miska",
          W("reihenfolge", "Я́йца взби́ты. Что тепе́рь?", "Die Eier sind geschlagen. Was kommt jetzt?", ("Нале́й молоко́ и доба́вь муку́.", "Gieße die Milch dazu und gib das Mehl hinein."),
            ("Испеки́ блины́.", "Backe die Bliny.", "Das geht erst, wenn der Teig fertig ist: Milch und Mehl fehlen noch."),
            ("Пода́й блины́ со смета́ной.", "Serviere die Bliny mit Schmand.", "Das ist der letzte Schritt. Die Bliny sind noch nicht gebacken.")),
          info="налива́ть → нали́ть: eingießen. Befehl: нале́й. добавля́ть → доба́вить: Befehl доба́вь."),
        S("Я до́лго меша́ю те́сто ло́жкой.", "Ich rühre den Teig lange mit dem Löffel.", "ruehren", ["muka", "moloko"], "miska",
          W("verb", "Я ____ те́сто ло́жкой.", "Ich rühre den Teig mit dem Löffel.", ("меша́ю", "ich rühre"),
            ("ре́жу", "ich schneide", "ре́зать heißt schneiden. Teig rührt man mit dem Löffel: меша́ть."),
            ("жа́рю", "ich brate", "жа́рить = braten. Den Teig muss man erst rühren: меша́ть – die Bliny brät man erst später.")),
          info="меша́ть → помеша́ть / перемеша́ть: rühren, mischen. Befehl: меша́й / помеша́й."),
        S("Доба́вь расти́тельное ма́сло.", "Gib Pflanzenöl dazu.", "geben", ["rast_maslo"], "miska",
          D("zutat", "Возьми́ расти́тельное ма́сло.", "Nimm das Pflanzenöl.", "rast_maslo", ("smetana", "Das ist der Schmand (смета́на) – kein Öl."), ("moloko", "Das ist die Milch (молоко́) – sie ist schon im Teig.")),
          info="ма́сло ohne Zusatz = Butter. расти́тельное ма́сло = Pflanzenöl (wörtlich: „pflanzliches Öl“)."),
        S("Я лью те́сто на горя́чую сковороду́.", "Ich gieße den Teig in die heiße Pfanne.", "giessen", ["moloko", "muka"], "skovoroda",
          D("geraet", "Возьми́ поло́вник.", "Nimm die Kelle.", "polovnik", ("lopatka", "Der Pfannenwender (лопа́тка) braucht man zum Umdrehen, nicht zum Schöpfen."), ("venchik", "Der Schneebesen (ве́нчик) schlägt und mischt. Zum Gießen nimmt man den поло́вник.")),
          info="лить → нали́ть: gießen. я лью, ты льёшь. Das ё ist betont! Befehl: лей / нале́й."),
        S("Пожа́рь блин две мину́ты, пото́м переверни́ лопа́ткой.", "Brate den Pfannkuchen zwei Minuten, dann wende ihn mit dem Pfannenwender.", "braten", ["moloko", "muka"], "skovoroda",
          W("zeit", "Жарь блин две мину́ты.", "Brate den Pfannkuchen … Minuten. Wie viele?", ("2 мину́ты", "2 Minuten"),
            ("12 мину́т", "12 Minuten", "12 heißt двена́дцать. две мину́ты sind nur 2 Minuten."),
            ("20 мину́т", "20 Minuten", "20 heißt два́дцать. две мину́ты sind nur 2 Minuten.")),
          info="переверну́ть (vollendet): umdrehen, wenden. я переверну́, Befehl: переверни́. Womit? лопа́ткой (Instrumental).", min=2),
        S("Я подаю́ блины́ с варе́ньем, мёдом и́ли смета́ной.", "Ich serviere die Bliny mit Konfitüre, Honig oder Schmand.", "servieren", ["varenye", "myod", "smetana"], "tarelka",
          W("fall", "Я подаю́ блины́ с ____. [варе́нье]", "Ich serviere die Bliny mit Konfitüre.", ("варе́ньем", "mit Konfitüre"),
            ("варе́нье", "die Konfitüre", "Grundform. Nach с („mit“) steht der Instrumental, denn mit was? Endung -е → -ем: варе́ньем."),
            ("варе́нья", "der Konfitüre", "Nach с („mit“) steht der Instrumental, nicht der Genitiv: варе́ньем.")),
          info="подава́ть → пода́ть: servieren, reichen. я подаю́, ты подаёшь. Das ё ist betont."),
    ],
    adjektive=[dict(ru="то́нкий", de="dünn"), dict(ru="горя́чий", de="heiß"), dict(ru="сла́дкий", de="süß"), dict(ru="мя́гкий", de="weich"), dict(ru="кру́глый", de="rund")],
    text="Блины́ жа́рят из жи́дкого те́ста на сковороде́. Они́ то́нкие, кру́глые, горя́чие и мя́гкие. С варе́ньем они́ сла́дкие. Их едя́т на Ма́сленицу.",
    text_de="Bliny brät man aus flüssigem Teig in der Pfanne. Sie sind dünn, rund, heiß und weich. Mit Konfitüre sind sie süß. Man isst sie zur Butterwoche.",
    vegetarisch=dict(ru="Блины́ — вегетариа́нское блю́до.", de="Bliny sind vegetarisch. Mit Pflanzenmilch und ohne Ei werden sie sogar vegan."),
    naehr=N(200, 6, 26, 8, 150, "Блины́ — си́мвол Ма́сленицы.", "Bliny sind das Symbol der Butterwoche."),
    herkunft="Bliny sind das Festgericht der Maslenitsa (Butterwoche), die vor der Fastenzeit gefeiert wird. Der runde, goldene Pfannkuchen gilt als Zeichen der Sonne, die nach dem Winter zurückkehrt. Man isst sie mit Schmand, Konfitüre, Honig, Kaviar oder gesalzenem Fisch. Die Redewendung „Пе́рвый блин ко́мом“ heißt: Der erste Versuch misslingt meistens.",
)

# ================================================================ 6. Syrniki
SYRNIKI = dict(
    id="syrniki", ru="сы́рники", de="Syrniki (Quarkpfannkuchen)",
    satz="На за́втрак я ем сы́рники.", satz_de="Zum Frühstück esse ich Syrniki.",
    minuten=30, personen=3, schwer=1,
    zutaten=[Z("tvorog", "500 г", "500 g Quark"), Z("yaytso", "1 шт.", "1 Stück"), Z("sakhar", "2 ст. л.", "2 Esslöffel"),
             Z("sol", "щепо́тка", "1 Prise"), Z("muka", "4 ст. л.", "4 Esslöffel (plus etwas zum Wenden)"),
             Z("rast_maslo", "3 ст. л.", "3 Esslöffel (zum Braten)"), Z("smetana", "по вку́су", "nach Geschmack (zum Servieren)"),
             Z("varenye", "по вку́су", "nach Geschmack (zum Servieren)")],
    weitere=[],
    geraete=["miska", "vilka", "lozhka", "skovoroda", "lopatka", "doska", "tarelka"],
    schritte=[
        S("Я кладу́ творо́г в ми́ску.", "Ich gebe den Quark in die Schüssel.", "geben", ["tvorog"], "miska",
          D("zutat", "Возьми́ творо́г.", "Nimm den Quark.", "tvorog", ("smetana", "Das ist der Schmand (смета́на) – er ist flüssiger. Quark heißt творо́г."), ("moloko", "Das ist die Milch (молоко́). Quark heißt творо́г."), raum=True),
          info="творо́г = Quark. Er ist das Herz der Syrniki."),
        S("Разомни́ творо́г ви́лкой.", "Zerdrücke den Quark mit der Gabel.", "kneten", ["tvorog"], "miska",
          D("geraet", "Мне нужна́ ви́лка.", "Ich brauche die Gabel.", "vilka", ("venchik", "Der Schneebesen (ве́нчик) schlägt Eier. Zum Zerdrücken nimmt man die Gabel: ви́лка."), ("skalka", "Das Nudelholz (ска́лка) rollt Teig aus. Quark zerdrückt man mit der Gabel: ви́лка.")),
          info="размина́ть → размя́ть: zerdrücken. Befehl: разомни́. Womit? ви́лкой (Instrumental, -ой)."),
        S("Я добавля́ю яйцо́, са́хар и щепо́тку со́ли.", "Ich gebe ein Ei, Zucker und eine Prise Salz dazu.", "geben", ["yaytso", "sakhar", "sol"], "miska",
          W("fall", "Я добавля́ю щепо́тку ____. [соль]", "Ich gebe eine Prise Salz dazu.", ("со́ли", "von Salz"),
            ("соль", "das Salz", "Das ist die Grundform. Nach щепо́тка („eine Prise“) steht der Genitiv, denn eine Prise wovon? (чего́?) Endung -ь wird zu -и: со́ли."),
            ("со́лью", "mit Salz", "Instrumental antwortet auf womit? Nach einem Mengenwort steht der Genitiv: щепо́тка со́ли.")),
          info="Nach Mengen steht der Genitiv: щепо́тка со́ли (eine Prise Salz), стака́н молока́ (ein Glas Milch)."),
        S("Доба́вь муку́ и перемеша́й.", "Gib das Mehl dazu und mische alles.", "ruehren", ["muka"], "miska",
          W("verb", "____ те́сто!", "Mische den Teig!", ("Перемеша́й", "mische durch"),
            ("Пожа́рь", "brate", "жа́рить = braten. Der Teig ist noch nicht geformt – erst mischen: перемеша́ть."),
            ("Пода́й", "serviere", "пода́ть = auf den Tisch bringen. Das kommt ganz am Ende.")),
          info="меша́ть → перемеша́ть: gründlich mischen. Befehl: перемеша́й."),
        S("Я леплю́ из те́ста небольши́е сы́рники.", "Ich forme aus dem Teig kleine Syrniki.", "formen", ["tvorog", "muka"], "doska",
          W("fall", "Я леплю́ сы́рники из ____. [те́сто]", "Ich forme Syrniki aus dem Teig.", ("те́ста", "aus dem Teig"),
            ("те́сто", "der Teig", "Grundform. Nach из („aus“) steht der Genitiv, denn woraus? Endung -о wird zu -а: те́ста."),
            ("те́стом", "mit dem Teig", "Der Instrumental antwortet auf womit? Nach из („aus“) steht der Genitiv: из те́ста.")),
          info="из + Genitiv = aus: из те́ста (aus Teig), из творога́ (aus Quark)."),
        S("Посы́пь ка́ждый сы́рник муко́й.", "Bestreue jeden Quarkpfannkuchen mit Mehl.", "formen", ["muka"], "doska",
          D("zutat", "Возьми́ муку́.", "Nimm das Mehl.", "muka", ("sakhar", "Das ist der Zucker (са́хар) – er ist süßer, aber ohne Mehl halten die Syrniki nicht zusammen."), ("sol", "Das ist Salz (соль). Zum Bestreuen nimmt man Mehl: мука́.")),
          info="посыпа́ть → посы́пать: bestreuen. Womit? муко́й (Instrumental). Befehl: посы́пь."),
        S("Я жа́рю сы́рники на сковороде́ с двух сторо́н.", "Ich brate die Syrniki in der Pfanne von beiden Seiten.", "braten", ["tvorog", "muka", "rast_maslo"], "skovoroda",
          W("verb", "Я ____ сы́рники на сковороде́.", "Ich brate die Syrniki in der Pfanne.", ("жа́рю", "ich brate"),
            ("ре́жу", "ich schneide", "ре́зать = schneiden. In der Pfanne brät man: жа́рить."),
            ("мо́ю", "ich wasche", "мыть = waschen. In der Pfanne brät man: жа́рить.")),
          info="с двух сторо́н = von beiden Seiten. Etwa 3 Minuten je Seite, bis sie goldbraun sind.", min=6),
        S("Пода́й сы́рники со смета́ной и варе́ньем.", "Serviere die Syrniki mit Schmand und Konfitüre.", "servieren", ["smetana", "varenye"], "tarelka",
          W("reihenfolge", "Сы́рники гото́вы. Что тепе́рь?", "Die Syrniki sind fertig. Was kommt jetzt?", ("Пода́й на стол.", "Bring sie auf den Tisch."),
            ("Разомни́ творо́г.", "Zerdrücke den Quark.", "Das ist der zweite Schritt, ganz am Anfang. Die Syrniki sind schon fertig."),
            ("Доба́вь муку́.", "Gib Mehl dazu.", "Das Mehl ist schon im Teig. Jetzt werden die fertigen Syrniki serviert.")),
          info="со смета́ной = mit Schmand; с варе́ньем = mit Konfitüre (с + Instrumental)."),
    ],
    adjektive=[dict(ru="не́жный", de="zart"), dict(ru="золоти́стый", de="goldbraun"), dict(ru="сла́дкий", de="süß"), dict(ru="тёплый", de="warm"), dict(ru="кру́глый", de="rund")],
    text="Сы́рники — э́то ма́ленькие жа́реные лепёшки из творога́. Они́ не́жные, золоти́стые и немно́го сла́дкие. Их едя́т на за́втрак.",
    text_de="Syrniki sind kleine gebratene Küchlein aus Quark. Sie sind zart, goldbraun und ein bisschen süß. Man isst sie zum Frühstück.",
    vegetarisch=dict(ru="Сы́рники — вегетариа́нское блю́до.", de="Syrniki sind von Natur aus vegetarisch."),
    naehr=N(220, 15, 19, 9, 120, "В твороге́ мно́го белка́.", "Im Quark steckt viel Eiweiß."),
    herkunft="Syrniki sind ein Frühstücksklassiker in Russland, der Ukraine und Belarus. Das Wort kommt von сыр – früher nannte man Quark so. Wichtig ist trockener Quark: Wenn er zu feucht ist, zerfallen die Küchlein in der Pfanne. Die Kinder lieben sie mit Schmand, Konfitüre oder Honig.",
)

BLOCK = [BORSHCH, SHCHI, OKROSHKA, PELMENI, BLINY, SYRNIKI]
