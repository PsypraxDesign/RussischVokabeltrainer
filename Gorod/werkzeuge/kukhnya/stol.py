# Stufe „Tisch decken“ (stol): Wera sagt, wohin ein Ding gehört („Положи́ ви́лку сле́ва от таре́лки.“); man tippt den Platz am Tisch an (ziel-t-<ort>).
# Baustein static/bausteine/auftrag.js. Das Ding in der Hand steht in `ding` = dict(wort=<Wort-id>) – die Tafel zeigt es als kleine Zeichnung,
# im 3D-Raum legt der Baustein es mit raum3d.aktion('tisch', {ziel, ding: <Wort-id>}) auf den Tisch.
# Regel: russisch gedeckt liegt die Gabel links, Messer und Löffel rechts; das Glas steht hinter dem Teller.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ZIELE = {
    "ziel-t-sleva":    dict(ru="сле́ва от таре́лки", de="links vom Teller"),
    "ziel-t-sprava":   dict(ru="спра́ва от таре́лки", de="rechts vom Teller"),
    "ziel-t-pered":    dict(ru="пе́ред таре́лкой", de="vor dem Teller (zum Esser hin)"),
    "ziel-t-za":       dict(ru="за таре́лкой", de="hinter dem Teller"),
    "ziel-t-tarelka":  dict(ru="на таре́лке", de="auf dem Teller"),
    "ziel-t-seredina": dict(ru="в середи́не стола́", de="in der Tischmitte"),
    "ziel-t-ryadom":   dict(ru="ря́дом со стака́ном", de="neben dem Glas"),
    "ziel-t-pod":      dict(ru="под столо́м", de="unter dem Tisch"),
    "ziel-t-stul":     dict(ru="на сту́ле", de="auf dem Stuhl"),
    "ziel-t-salfetka": dict(ru="на салфе́тке", de="auf der Serviette"),
}

AUFGABEN = []


def A(ding, ort, ru, de, hinweis, danach, falsch=None):
    a = dict(id=f"t{len(AUFGABEN) + 1:02d}_{ding}_{ort}", ru=ru, de=de, ziel="ziel-t-" + ort, ding=dict(wort=ding), hinweis=hinweis,
             danach=dict(ru=danach[0], de=danach[1]))
    if falsch:
        a["falsch"] = {"ziel-t-" + k: v for k, v in falsch.items()}
    AUFGABEN.append(a)


A("vilka", "sleva", "Положи́ ви́лку сле́ва от таре́лки.", "Leg die Gabel links vom Teller hin.",
  "сле́ва от + Genitiv heißt „links von …“. In Russland liegt die Gabel links, Messer und Löffel liegen rechts.",
  ("Пра́вильно! Ви́лка всегда́ сле́ва.", "Richtig! Die Gabel liegt immer links."),
  {"sprava": "спра́ва heißt rechts. Rechts liegen Messer und Löffel – die Gabel gehört nach links (сле́ва).",
   "pered": "пе́ред heißt „vor“ (zum Esser hin). Die Gabel liegt aber links vom Teller: сле́ва.",
   "za": "за heißt „hinter“. Dort steht das Glas. Die Gabel liegt links: сле́ва."})
A("nozh", "sprava", "Положи́ нож спра́ва от таре́лки.", "Leg das Messer rechts vom Teller hin.",
  "спра́ва от + Genitiv heißt „rechts von …“. Das Messer liegt rechts, die Schneide zum Teller.",
  ("Хорошо́! Нож спра́ва, ви́лка сле́ва.", "Gut! Das Messer rechts, die Gabel links."),
  {"sleva": "сле́ва heißt links. Links liegt die Gabel. Das Messer liegt rechts: спра́ва.",
   "pered": "пе́ред heißt „vor dem Teller“. Das Messer liegt aber an der rechten Seite: спра́ва."})
A("lozhka", "sprava", "Положи́ ло́жку спра́ва от таре́лки.", "Leg den Löffel rechts vom Teller hin.",
  "спра́ва от таре́лки – rechts vom Teller. Der Suppenlöffel liegt rechts, neben dem Messer.",
  ("Отли́чно! Для су́па нужна́ ло́жка.", "Ausgezeichnet! Für die Suppe braucht man einen Löffel."),
  {"sleva": "Links liegt die Gabel (сле́ва). Der Löffel liegt rechts: спра́ва.",
   "tarelka": "Auf dem Teller liegt kein Besteck. Der Löffel liegt rechts neben dem Teller: спра́ва."})
A("khleb", "sleva", "Положи́ хлеб сле́ва от таре́лки.", "Leg das Brot links vom Teller hin.",
  "сле́ва от таре́лки – links vom Teller. Brot und Brotteller liegen links, bei der Gabel.",
  ("Спаси́бо! Хлеб – всему́ голова́.", "Danke! Brot ist das Wichtigste."),
  {"sprava": "Rechts liegen Messer und Löffel. Das Brot kommt nach links: сле́ва.",
   "tarelka": "Das Brot liegt neben dem Teller, nicht auf dem Teller. Hier: сле́ва от таре́лки."})
A("salfetka", "sleva", "Положи́ салфе́тку сле́ва от таре́лки.", "Leg die Serviette links vom Teller hin.",
  "сле́ва от таре́лки – links vom Teller. Dort liegt auch die Gabel.",
  ("Пра́вильно! Тепе́рь краси́во.", "Richtig! Jetzt sieht es schön aus."),
  {"tarelka": "Hier soll die Serviette neben dem Teller liegen, nicht auf ihm: сле́ва.",
   "sprava": "спра́ва heißt rechts. Verlangt war links: сле́ва."})
A("salfetka", "tarelka", "Положи́ салфе́тку на таре́лку.", "Leg die Serviette auf den Teller.",
  "Akkusativ, denn wohin?: на таре́лку (таре́лка → таре́лку). Liegt sie dann dort, sagt man на таре́лке (Präpositiv, denn wo?).",
  ("Хорошо́! Таре́лка гото́ва.", "Gut! Der Teller ist fertig."),
  {"sleva": "Die Serviette soll auf den Teller, nicht daneben: на таре́лку.",
   "pered": "пе́ред таре́лкой heißt „vor dem Teller“. Gesagt war: auf den Teller (на таре́лку)."})
A("yabloko", "tarelka", "Положи́ я́блоко на таре́лку.", "Leg den Apfel auf den Teller.",
  "Akkusativ, denn wohin?: на таре́лку. Der Apfel kommt auf den Teller selbst.",
  ("Спаси́бо! Я́блоко для Са́ши.", "Danke! Der Apfel ist für Sascha."),
  {"seredina": "Mitte des Tisches (в середи́не стола́) ist zu weit weg. Der Apfel liegt auf dem Teller: на таре́лку.",
   "pered": "пе́ред таре́лкой – vor dem Teller. Gesagt war: auf den Teller."})
A("khleb", "tarelka", "Положи́ хлеб на таре́лку.", "Leg das Brot auf den Teller.",
  "Akkusativ, denn wohin?: на таре́лку. Das Brot liegt hier ausnahmsweise auf dem Teller.",
  ("Хорошо́! Тепе́рь мо́жно есть.", "Gut! Jetzt kann man essen."),
  {"sleva": "Links vom Teller wäre das Brot, aber hier soll es auf den Teller: на таре́лку."})
A("stakan", "za", "Поста́вь стака́н за таре́лку.", "Stell das Glas hinter den Teller.",
  "Akkusativ, denn wohin?: за таре́лку (таре́лка → таре́лку). Steht es dann dort, sagt man за таре́лкой (Instrumental, denn wo?). Das Glas steht etwas rechts.",
  ("Пра́вильно! Стака́н стои́т за таре́лкой.", "Richtig! Das Glas steht hinter dem Teller."),
  {"pered": "пе́ред heißt „vor“ (zum Esser hin). Das Glas kommt aber dahinter: за таре́лку.",
   "ryadom": "ря́дом со стака́ном heißt „neben dem Glas“ – dort steht noch nichts. Das Glas selbst kommt hinter den Teller: за таре́лку."})
A("chashka", "za", "Поста́вь ча́шку за таре́лку.", "Stell die Tasse hinter den Teller.",
  "Akkusativ, denn wohin?: за таре́лку. Die Tasse kommt hinter den Teller, wie das Glas.",
  ("Хорошо́! Ча́шка стои́т как на́до.", "Gut! Die Tasse steht, wie es sein soll."),
  {"pered": "Vor dem Teller (пе́ред) liegt die Serviette. Die Tasse kommt dahinter: за таре́лку."})
A("chashka", "ryadom", "Поста́вь ча́шку ря́дом со стака́ном.", "Stell die Tasse neben das Glas.",
  "ря́дом с + Instrumental: ря́дом со стака́ном – neben dem Glas. Wer Tee und Wasser trinkt, hat beides rechts hinten.",
  ("Спаси́бо! И чай, и вода́ – всё есть.", "Danke! Tee und Wasser – alles ist da."),
  {"za": "за таре́лку heißt „hinter den Teller“. Gesagt war: neben dem Glas, also noch weiter rechts: ря́дом со стака́ном.",
   "sprava": "Rechts vom Teller liegt das Besteck. Die Tasse steht neben dem Glas: ря́дом со стака́ном."})
A("butylka", "ryadom", "Поста́вь буты́лку ря́дом со стака́ном.", "Stell die Flasche neben das Glas.",
  "ря́дом с + Instrumental: ря́дом со стака́ном – neben dem Glas. So kann man sich gleich einschenken.",
  ("Хорошо́! Тепе́рь все мо́гут пить.", "Gut! Jetzt können alle trinken."),
  {"seredina": "Die Mitte des Tisches ist für Teekanne und Schüsseln. Die Flasche steht neben dem Glas: ря́дом со стака́ном."})
A("salfetka", "pered", "Положи́ салфе́тку пе́ред таре́лкой.", "Leg die Serviette vor den Teller.",
  "пе́ред verlangt immer den Instrumental, auch auf die Frage куда́?: пе́ред таре́лкой – vor den Teller, also zum Esser hin.",
  ("Пра́вильно! Салфе́тка лежи́т пе́ред таре́лкой.", "Richtig! Die Serviette liegt vor dem Teller."),
  {"za": "за heißt „hinter“. Dort steht das Glas. Die Serviette liegt davor: пе́ред таре́лкой.",
   "tarelka": "Auf dem Teller lag sie vorhin. Jetzt soll sie davor liegen: пе́ред таре́лкой."})
A("lozhka", "pered", "Положи́ ма́ленькую ло́жку пе́ред таре́лкой.", "Leg den kleinen Löffel vor den Teller.",
  "пе́ред verlangt immer den Instrumental, auch auf die Frage куда́?: пе́ред таре́лкой – vor den Teller. Der kleine Löffel (für Tee oder Nachtisch) liegt oft dort.",
  ("Хорошо́! Для десе́рта.", "Gut! Für den Nachtisch."),
  {"sprava": "Rechts liegt der große Löffel für die Suppe. Der kleine liegt vor dem Teller: пе́ред таре́лкой."})
A("chainik", "seredina", "Поста́вь ча́йник посреди́ стола́.", "Stell die Teekanne mitten auf den Tisch.",
  "посреди́ + Genitiv: посреди́ стола́ – mitten auf dem Tisch. Dort steht, was alle brauchen.",
  ("Спаси́бо! Тепе́рь все дотя́нутся.", "Danke! Jetzt kommt jeder heran."),
  {"za": "Hinter dem Teller steht das Glas. Die Teekanne ist für alle da: посреди́ стола́.",
   "ryadom": "Neben dem Glas stehen persönliche Sachen. Die Kanne gehört in die Mitte (в середи́не)."})
A("samovar", "seredina", "Поста́вь самова́р посреди́ стола́.", "Stell den Samowar mitten auf den Tisch.",
  "посреди́ + Genitiv: посреди́ стола́ – mitten auf dem Tisch. Der Samowar ist das Herz des Tisches.",
  ("Краси́во! Самова́р – душа́ стола́.", "Schön! Der Samowar ist die Seele des Tisches."),
  {"pod": "Unter dem Tisch (под столо́м) hat nur Ры́жик etwas verloren. Der Samowar steht mitten auf dem Tisch."})
A("miska", "seredina", "Поста́вь ми́ску посреди́ стола́.", "Stell die Schüssel mitten auf den Tisch.",
  "посреди́ + Genitiv: посреди́ стола́. Was für alle ist (Salat, Beilagen), steht in der Mitte.",
  ("Спаси́бо! Сала́т для всех.", "Danke! Der Salat ist für alle."),
  {"tarelka": "Die Schüssel ist für alle gedacht, nicht für einen Teller: посреди́ стола́.",
   "stul": "Auf dem Stuhl (на сту́ле) sitzt man. Die Schüssel steht mitten auf dem Tisch."})
A("sol", "seredina", "Поста́вь соль посреди́ стола́.", "Stell das Salz mitten auf den Tisch.",
  "посреди́ + Genitiv: посреди́ стола́. Salz und Pfeffer sollen alle erreichen können.",
  ("Хорошо́! Пусть бу́дет под руко́й.", "Gut! Es soll griffbereit sein."))
A("vilka", "salfetka", "Положи́ ви́лку на салфе́тку.", "Leg die Gabel auf die Serviette.",
  "Akkusativ, denn wohin?: на салфе́тку (салфе́тка → салфе́тку). Gemeint ist das Platzdeckchen oder die ausgebreitete Serviette.",
  ("Пра́вильно! Ви́лка на салфе́тке.", "Richtig! Die Gabel liegt auf der Serviette."),
  {"sleva": "Links vom Teller liegt die Gabel normalerweise. Hier soll sie aber auf die Serviette: на салфе́тку.",
   "tarelka": "Auf den Teller (на таре́лку) gehört kein Besteck. Gesagt war: на салфе́тку."})
A("korzina", "pod", "Поста́вь корзи́ну под стол.", "Stell den Korb unter den Tisch.",
  "Akkusativ, denn wohin?: под стол (стол bleibt gleich, männlich und leblos). Der Korb stört sonst auf dem Tisch.",
  ("Хорошо́! Тепе́рь на столе́ бо́льше ме́ста.", "Gut! Jetzt ist mehr Platz auf dem Tisch."),
  {"seredina": "Auf den Tisch (в середи́не) gehört der Korb nicht. Gesagt war: под стол."})
A("fartuk", "stul", "Положи́ фа́ртук на стул.", "Leg die Schürze auf den Stuhl.",
  "Akkusativ, denn wohin?: на стул (männlich und leblos: wie der Nominativ). Wera legt die Schürze ab.",
  ("Спаси́бо! Тепе́рь я могу́ сесть.", "Danke! Jetzt kann ich mich setzen."),
  {"pod": "Unter den Tisch (под стол) gehört die Schürze nicht. Gesagt war: auf den Stuhl: на стул.",
   "seredina": "Auf den Tisch (в середи́не) legt man keine Schürze. Gesagt war: на стул."})
A("polotentse", "stul", "Положи́ полоте́нце на стул.", "Leg das Geschirrtuch auf den Stuhl.",
  "Akkusativ, denn wohin?: на стул. Auf dem Tisch hat das Geschirrtuch nichts zu suchen.",
  ("Хорошо́! Спаси́бо.", "Gut! Danke."),
  {"salfetka": "Die Serviette (салфе́тка) ist für den Mund, das Geschirrtuch (полоте́нце) für die Küche. Gesagt war: на стул."})

BLOCK = dict(
    titel="Tisch decken",
    text="Wera bittet dich, den Tisch zu decken. Hör zu, schau, was du in der Hand hast, und tippe den Platz am Tisch an.",
    runde=8,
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
    for z in ziele:
        if not any(a["ziel"] == z for a in block["aufgaben"]):
            f.append(f"Ziel {z} kommt in keiner Aufgabe vor")
    return f
