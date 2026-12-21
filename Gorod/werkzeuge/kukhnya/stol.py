# Stufe „Tisch decken“ (stol): Wera sagt, wohin ein Ding gehört („Положи́ ви́лку сле́ва от таре́лки.“); man tippt den Platz am Tisch an (ziel-t-<ort>).
# Baustein static/bausteine/auftrag.js. Das Ding in der Hand steht in `ding` = dict(wort=<Wort-id>) – die Tafel zeigt es als kleine Zeichnung,
# im 3D-Raum legt der Baustein es mit raum3d.aktion('tisch', {ziel, ding: <Wort-id>}) auf den Tisch.
# Regel: russisch gedeckt liegt die Gabel links, Messer und Löffel rechts; das Glas steht hinter dem Teller, etwas rechts.
# Die Stufe läuft als ABLAUF, nicht als Zufallsfolge: Was man hinlegt, bleibt liegen – jede Aufgabe muss zu dem passen, was schon
# auf dem Tisch ist (kein zweites Glas, nichts doppelt belegt, „neben dem Glas“ erst, wenn das Glas steht). Zwei Abläufe in FOLGEN
# (Mittagstisch, Teetisch), der Baustein nimmt sie abwechselnd. Zu Beginn stehen nur der Teller und die Untertasse da.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ZIELE = {
    "ziel-t-sleva":    dict(ru="сле́ва от таре́лки", de="links vom Teller"),
    "ziel-t-sprava":   dict(ru="спра́ва от таре́лки", de="rechts vom Teller"),
    "ziel-t-blyudtse": dict(ru="на блю́дце", de="auf der Untertasse, dem kleinen Teller"),
    "ziel-t-za":       dict(ru="за таре́лкой", de="hinter dem Teller"),
    "ziel-t-tarelka":  dict(ru="на таре́лке", de="auf dem Teller"),
    "ziel-t-seredina": dict(ru="в середи́не стола́", de="in der Tischmitte"),
    "ziel-t-ryadom":   dict(ru="ря́дом со стака́ном", de="neben dem Glas"),
    "ziel-t-stul":     dict(ru="на сту́ле", de="auf dem Stuhl, über der Lehne"),
}

AUFGABEN = []
FOLGEN = {"obed": [], "chay": []}       # Mittagstisch, Teetisch – je in dieser Reihenfolge


def A(folge, ding, ort, ru, de, hinweis, danach, falsch=None):
    a = dict(id=f"{folge}{len(FOLGEN[folge]) + 1:02d}_{ding}_{ort}", ru=ru, de=de, ziel="ziel-t-" + ort, ding=dict(wort=ding), hinweis=hinweis,
             danach=dict(ru=danach[0], de=danach[1]))
    if falsch:
        a["falsch"] = {"ziel-t-" + k: v for k, v in falsch.items()}
    AUFGABEN.append(a)
    FOLGEN[folge].append(a["id"])


# ------------------------------------------------------------------------------------------------ Mittagstisch (обе́д)
A("obed", "vilka", "sleva", "Положи́ ви́лку сле́ва от таре́лки.", "Leg die Gabel links vom Teller hin.",
  "сле́ва от + Genitiv heißt „links von …“. In Russland liegt die Gabel links, Messer und Löffel liegen rechts.",
  ("Пра́вильно! Ви́лка всегда́ сле́ва.", "Richtig! Die Gabel liegt immer links."),
  {"sprava": "спра́ва heißt rechts. Rechts liegen Messer und Löffel – die Gabel gehört nach links (сле́ва).",
   "za": "за heißt „hinter“. Dorthin kommt das Glas. Die Gabel liegt links: сле́ва.",
   "tarelka": "Auf dem Teller (на таре́лке) liegt kein Besteck. Die Gabel liegt links daneben: сле́ва."})
A("obed", "nozh", "sprava", "Положи́ нож спра́ва от таре́лки.", "Leg das Messer rechts vom Teller hin.",
  "спра́ва от + Genitiv heißt „rechts von …“. Das Messer liegt rechts, die Schneide zum Teller.",
  ("Хорошо́! Нож спра́ва, ви́лка сле́ва.", "Gut! Das Messer rechts, die Gabel links."),
  {"sleva": "сле́ва heißt links. Links liegt schon die Gabel. Das Messer liegt rechts: спра́ва.",
   "blyudtse": "на блю́дце heißt „auf den kleinen Teller“ – der ist für das Brot. Das Messer liegt rechts: спра́ва."})
A("obed", "lozhka", "sprava", "Положи́ ло́жку спра́ва от таре́лки.", "Leg den Löffel rechts vom Teller hin.",
  "спра́ва от таре́лки – rechts vom Teller. Der Suppenlöffel liegt rechts, neben dem Messer.",
  ("Отли́чно! Для су́па нужна́ ло́жка.", "Ausgezeichnet! Für die Suppe braucht man einen Löffel."),
  {"sleva": "Links liegt die Gabel (сле́ва). Der Löffel liegt rechts neben dem Messer: спра́ва.",
   "tarelka": "Auf dem Teller liegt kein Besteck. Der Löffel liegt rechts neben dem Teller: спра́ва.",
   "blyudtse": "Der kleine Teller (блю́дце) ist für das Brot. Der Suppenlöffel liegt rechts: спра́ва."})
A("obed", "stakan", "za", "Поста́вь стака́н за таре́лку.", "Stell das Glas hinter den Teller.",
  "Akkusativ, denn wohin?: за таре́лку (таре́лка → таре́лку). Steht es dann dort, sagt man за таре́лкой (Instrumental, denn wo?). Das Glas steht hinter dem Teller, zur Tischmitte hin.",
  ("Пра́вильно! Стака́н стои́т за таре́лкой.", "Richtig! Das Glas steht hinter dem Teller."),
  {"sprava": "Rechts vom Teller liegt das Besteck. Das Glas steht hinter dem Teller: за таре́лку.",
   "ryadom": "ря́дом со стака́ном heißt „neben dem Glas“ – aber das Glas steht noch gar nicht. Es kommt hinter den Teller: за таре́лку.",
   "seredina": "Die Tischmitte ist für das, was alle brauchen. Das eigene Glas steht hinter dem Teller: за таре́лку."})
A("obed", "butylka", "ryadom", "Поста́вь буты́лку ря́дом со стака́ном.", "Stell die Flasche neben das Glas.",
  "ря́дом с + Instrumental: ря́дом со стака́ном – neben dem Glas (со statt с vor ст-). So kann man sich gleich einschenken.",
  ("Хорошо́! Тепе́рь мо́жно пить.", "Gut! Jetzt kann man trinken."),
  {"seredina": "Auch in der Tischmitte könnte eine Flasche stehen. Gesagt war aber: neben dem Glas – ря́дом со стака́ном.",
   "za": "Hinter dem Teller (за таре́лкой) steht schon das Glas. Die Flasche kommt daneben: ря́дом со стака́ном."})
A("obed", "khleb", "blyudtse", "Положи́ хлеб на блю́дце.", "Leg das Brot auf den kleinen Teller.",
  "Akkusativ, denn wohin?: на блю́дце (sächlich: wie der Nominativ). Das Brot liegt nicht auf dem großen Teller, sondern links daneben auf einem kleinen.",
  ("Спаси́бо! Хлеб – всему́ голова́.", "Danke! Brot ist das Wichtigste."),
  {"tarelka": "на таре́лку hieße „auf den großen Teller“ – der bleibt frei für das Essen. Das Brot kommt auf den kleinen: на блю́дце.",
   "sleva": "Links vom Teller liegt die Gabel. Das Brot kommt auf den kleinen Teller dahinter: на блю́дце."})
A("obed", "salfetka", "tarelka", "Положи́ салфе́тку на таре́лку.", "Leg die Serviette auf den Teller.",
  "Akkusativ, denn wohin?: на таре́лку (таре́лка → таре́лку). Liegt sie dann dort, sagt man на таре́лке (Präpositiv, denn wo?).",
  ("Хорошо́! Таре́лка гото́ва.", "Gut! Der Teller ist fertig."),
  {"sleva": "Links liegt die Gabel. Die Serviette soll auf den Teller, nicht daneben: на таре́лку.",
   "blyudtse": "Auf dem kleinen Teller (на блю́дце) liegt das Brot. Gesagt war: auf den großen Teller – на таре́лку."})
A("obed", "miska", "seredina", "Поста́вь ми́ску посреди́ стола́.", "Stell die Schüssel mitten auf den Tisch.",
  "посреди́ + Genitiv: посреди́ стола́ – mitten auf dem Tisch. Was für alle ist (Salat, Beilagen), steht in der Mitte.",
  ("Спаси́бо! Сала́т для всех.", "Danke! Der Salat ist für alle."),
  {"tarelka": "Die Schüssel ist für alle gedacht, nicht für einen Teller: посреди́ стола́.",
   "stul": "Auf dem Stuhl (на сту́ле) sitzt man. Die Schüssel steht mitten auf dem Tisch."})
A("obed", "sol", "seredina", "Поста́вь соль посреди́ стола́.", "Stell das Salz mitten auf den Tisch.",
  "посреди́ + Genitiv: посреди́ стола́. Das Salz sollen alle erreichen können.",
  ("Хорошо́! Пусть бу́дет под руко́й.", "Gut! Es soll griffbereit sein."),
  {"sprava": "Rechts vom Teller liegt das Besteck. Das Salz ist für alle da: посреди́ стола́."})
A("obed", "fartuk", "stul", "Пове́сь фа́ртук на стул.", "Häng die Schürze über den Stuhl.",
  "Akkusativ, denn wohin?: на стул (männlich und leblos: wie der Nominativ). пове́сить на стул – über die Stuhllehne hängen. Wera legt die Schürze ab, bevor sie sich an den Tisch setzt.",
  ("Спаси́бо! Тепе́рь мо́жно сади́ться за стол.", "Danke! Jetzt können wir uns an den Tisch setzen."),
  {"seredina": "Auf den Tisch (в середи́не) legt man keine Schürze. Gesagt war: über den Stuhl – на стул."})

# ------------------------------------------------------------------------------------------------ Teetisch (чай)
A("chay", "samovar", "seredina", "Поста́вь самова́р посреди́ стола́.", "Stell den Samowar mitten auf den Tisch.",
  "посреди́ + Genitiv: посреди́ стола́ – mitten auf dem Tisch. Der Samowar ist das Herz des Teetisches.",
  ("Краси́во! Самова́р – душа́ стола́.", "Schön! Der Samowar ist die Seele des Tisches."),
  {"za": "за таре́лкой heißt „hinter dem Teller“. Der Samowar ist für alle da: посреди́ стола́.",
   "stul": "Auf dem Stuhl (на сту́ле) sitzt man. Der Samowar steht mitten auf dem Tisch."})
A("chay", "chashka", "blyudtse", "Поста́вь ча́шку на блю́дце.", "Stell die Tasse auf die Untertasse.",
  "Akkusativ, denn wohin?: на блю́дце (sächlich: wie der Nominativ). Die Tasse steht immer auf der Untertasse.",
  ("Хорошо́! Ча́шка стои́т на блю́дце.", "Gut! Die Tasse steht auf der Untertasse."),
  {"tarelka": "на таре́лку hieße „auf den großen Teller“. Die Tasse gehört auf die Untertasse, das kleine Tellerchen: на блю́дце.",
   "za": "за таре́лку heißt „hinter den Teller“. Gesagt war: auf die Untertasse – на блю́дце."})
A("chay", "lozhka", "blyudtse", "Положи́ ма́ленькую ло́жку на блю́дце.", "Leg den kleinen Löffel auf die Untertasse.",
  "Akkusativ, denn wohin?: на блю́дце. Der kleine Löffel für den Tee liegt auf der Untertasse neben der Tasse.",
  ("Хорошо́! Ло́жка для ча́я.", "Gut! Ein Löffel für den Tee."),
  {"sprava": "Rechts vom Teller liegt der große Löffel für die Suppe. Der kleine kommt auf die Untertasse: на блю́дце.",
   "tarelka": "на таре́лку hieße „auf den Teller“. Gesagt war: auf die Untertasse, das kleine Tellerchen – на блю́дце."})
A("chay", "varenye", "seredina", "Поста́вь варе́нье посреди́ стола́.", "Stell die Konfitüre mitten auf den Tisch.",
  "посреди́ + Genitiv: посреди́ стола́. Warenje gehört zum Tee – jeder nimmt sich davon.",
  ("Спаси́бо! Чай с варе́ньем – э́то вку́сно.", "Danke! Tee mit Warenje – das schmeckt."),
  {"blyudtse": "Auf der Untertasse (на блю́дце) steht die Tasse. Das Glas Warenje ist für alle: посреди́ стола́."})
A("chay", "myod", "seredina", "Поста́вь мёд посреди́ стола́.", "Stell den Honig mitten auf den Tisch.",
  "посреди́ + Genitiv: посреди́ стола́. Auch der Honig steht in der Mitte, neben dem Warenje.",
  ("Хорошо́! Мёд к ча́ю.", "Gut! Honig zum Tee."),
  {"tarelka": "Auf dem Teller (на таре́лке) hat das Honigglas nichts zu suchen. Es steht für alle in der Mitte: посреди́ стола́."})
A("chay", "yabloko", "tarelka", "Положи́ я́блоко на таре́лку.", "Leg den Apfel auf den Teller.",
  "Akkusativ, denn wohin?: на таре́лку (таре́лка → таре́лку). Der Apfel kommt auf den großen Teller.",
  ("Спаси́бо! Я́блоко для Са́ши.", "Danke! Der Apfel ist für Sascha."),
  {"seredina": "In der Tischmitte stehen Samowar, Warenje und Honig. Der Apfel liegt auf dem Teller: на таре́лку.",
   "blyudtse": "Auf der Untertasse (на блю́дце) steht die Tasse. Gesagt war: auf den Teller – на таре́лку."})
A("chay", "salfetka", "sleva", "Положи́ салфе́тку сле́ва от таре́лки.", "Leg die Serviette links vom Teller hin.",
  "сле́ва от + Genitiv: сле́ва от таре́лки – links vom Teller. Auf dem Teller liegt ja schon der Apfel.",
  ("Пра́вильно! Тепе́рь краси́во.", "Richtig! Jetzt sieht es schön aus."),
  {"tarelka": "Auf dem Teller liegt der Apfel. Die Serviette soll daneben liegen: сле́ва от таре́лки.",
   "sprava": "спра́ва heißt rechts. Verlangt war links: сле́ва."})
A("chay", "polotentse", "stul", "Пове́сь полоте́нце на стул.", "Häng das Geschirrtuch über den Stuhl.",
  "Akkusativ, denn wohin?: на стул. пове́сить – aufhängen: Das Geschirrtuch hängt über der Lehne, auf dem Tisch hat es nichts zu suchen.",
  ("Спаси́бо! Сади́тесь, чай гото́в.", "Danke! Setzt euch, der Tee ist fertig."),
  {"seredina": "Auf den Tisch legt man kein Geschirrtuch. Gesagt war: über den Stuhl – на стул."})

BLOCK = dict(
    titel="Tisch decken",
    text="Wera deckt mit dir den Tisch – einmal zum Mittagessen, einmal zum Tee. Hör zu, schau, was du in der Hand hast, und tippe den Platz am Tisch an.",
    runde=10,
    folgen=[FOLGEN["obed"], FOLGEN["chay"]],
    ziel_muster="^ziel-t-",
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
        if a["ding"]["wort"] not in ids:
            f.append(f"{w}: ding.wort {a['ding']['wort']} ist kein Wort")
        for k, v in (a.get("falsch") or {}).items():
            if k not in ziele:
                f.append(f"{w}: falsch-Ziel {k} unbekannt")
            if k == a["ziel"]:
                f.append(f"{w}: falsch-Ziel {k} ist das richtige")
    if len(block["aufgaben"]) < 16:
        f.append("weniger als 16 Aufgaben")
    for folge in block.get("folgen") or []:
        gelegt = []
        for aid in folge:
            a = next((x for x in block["aufgaben"] if x["id"] == aid), None)
            if not a:
                f.append(f"Folge: Aufgabe {aid} unbekannt")
                continue
            if a["ziel"] == "ziel-t-ryadom" and "stakan" not in gelegt:
                f.append(f"{aid}: „neben dem Glas“, aber das Glas steht noch nicht")
            if a["ding"]["wort"] in gelegt:
                f.append(f"{aid}: {a['ding']['wort']} liegt in diesem Ablauf schon")
            gelegt.append(a["ding"]["wort"])
    for z in ziele:
        if not any(a["ziel"] == z for a in block["aufgaben"]):
            f.append(f"Ziel {z} kommt in keiner Aufgabe vor")
    return f
