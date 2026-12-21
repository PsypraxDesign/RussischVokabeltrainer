# Stufe „Morgenroutine“ (utro): Man hört, was jemand am Morgen tut („Па́па бре́ется.“), und tippt im Bad an, was er dafür braucht.
# Baustein static/bausteine/auftrag.js (wie „Tisch decken“ in der Küche): drei feste Abläufe in FOLGEN, die sich abwechseln –
# mein Morgen (я), Papas Morgen (он), Mamas Morgen (она). So kommen die Verben auf -ся/-сь in drei Personen vor:
# я умыва́юсь / он бре́ется / она́ ду́шится. Manche Sätze nennen das Ding im Instrumental (womit? расчёской), andere nur die Tätigkeit.
# Ziele: ziel-u-<wort> auf denselben Flächen wie hs-<wort> (module/vannaya/raum3d.js, Ersatzbild werkzeuge/vannaya/svg.py).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from woerter import W
from umgebung import U

NAME = {w[0]: (w[1], w[2]) for w in W + U}       # Drumherum (ко́врик) darf als falsches Ziel vorkommen
Z = lambda i: "ziel-u-" + i

AUFGABEN = []
FOLGEN = {"ya": [], "papa": [], "mama": []}


def A(folge, wort, ru, de, hinweis, danach, falsch=None, dann=None):
    a = dict(id=f"{folge}{len(FOLGEN[folge]) + 1:02d}_{wort}", ru=ru, de=de, ziel=Z(wort), hinweis=hinweis,
             danach=dict(ru=danach[0], de=danach[1]))
    if falsch:
        a["falsch"] = {Z(k): v for k, v in falsch.items()}
    if dann:
        w2, ru2, de2, h2, f2 = dann
        a["dann"] = dict(ziel=Z(w2), ru=ru2, de=de2, hinweis=h2, **({"falsch": {Z(k): v for k, v in f2.items()}} if f2 else {}))
    AUFGABEN.append(a)
    FOLGEN[folge].append(a["id"])


# ------------------------------------------------------------------------------------------------ Mein Morgen (я)
A("ya", "unitaz", "Я просыпа́юсь и сра́зу иду́ в туале́т.", "Ich wache auf und gehe sofort auf die Toilette.",
  "просыпа́ться – aufwachen: я просыпа́юсь (nach einem Vokal steht -сь, nach einem Konsonanten -ся). В туале́т – wohin? → Akkusativ. Im Bad ist das die Toilette: унита́з.",
  ("До́брое у́тро!", "Guten Morgen!"))
A("ya", "mylo", "Пото́м я мо́ю ру́ки.", "Danach wasche ich mir die Hände.",
  "мыть ру́ки – die Hände waschen: я мо́ю, ты мо́ешь. Was braucht man dazu außer Wasser? Etwas, das schäumt: мы́ло.",
  ("Ру́ки чи́стые.", "Die Hände sind sauber."),
  {"rakovina": "Am Waschbecken (ра́ковина) bist du richtig – aber womit wäschst du die Hände? Mit Seife: с мы́лом.",
   "kran": "Das Wasser kommt aus dem Hahn (кран). Gesucht ist, womit man die Hände wäscht: мы́ло, die Seife."})
A("ya", "kran", "Я открыва́ю кран и умыва́юсь холо́дной водо́й.", "Ich drehe den Wasserhahn auf und wasche mir das Gesicht mit kaltem Wasser.",
  "Akkusativ, denn was öffne ich?: открыва́ть кран (männlich, gleich wie der Nominativ). умыва́ться – sich das Gesicht waschen: я умыва́юсь. холо́дной водо́й – womit? → Instrumental (вода́ wird zu водо́й, холо́дная zu холо́дной).",
  ("Брр, холо́дная вода́!", "Brr, kaltes Wasser!"),
  {"rakovina": "Das ist das Waschbecken (ра́ковина). Aufdrehen (откры́ть) kann man nur den Hahn: кран.",
   "dush": "Unter die Dusche gehst du gleich. Zum Gesichtwaschen drehst du den Hahn am Waschbecken auf: кран."})
A("ya", "zubnaya_shchyotka", "Тепе́рь я чи́щу зу́бы.", "Jetzt putze ich mir die Zähne.",
  "чи́стить зу́бы – Zähne putzen: я чи́щу (ст wird zu щ), ты чи́стишь. Womit? → Instrumental (-ой): зубно́й щёткой. Das Werkzeug zum Putzen ist die Zahnbürste.",
  ("Зу́бы бе́лые!", "Die Zähne sind weiß!"),
  {"zubnaya_pasta": "Die Zahnpasta (зубна́я па́ста) braucht man auch – aber чи́стить зу́бы macht man mit der Bürste, die Paste kommt gleich darauf. Gesucht ist zuerst die Zahnbürste: зубна́я щётка.",
   "raschyoska": "Das ist ein Kamm (расчёска) – für die Haare. Für die Zähne brauchst du die Zahnbürste: зубна́я щётка.",
   "shchyotka_dlya_volos": "Auch eine Bürste – aber für die Haare (щётка для воло́с). Gesucht ist die Zahnbürste: зубна́я щётка."},
  dann=("zubnaya_pasta", "А на щётку нужна́ зубна́я па́ста.", "Und auf die Bürste braucht man Zahnpasta.",
        "нужна́ – wird gebraucht (passt sich an па́ста an: weiblich → нужна́). на щётку – wohin? → Akkusativ (-а wird zu -у). Gesucht ist die Zahnpasta (die Tube): зубна́я па́ста.",
        {"krem": "Das ist eine Creme (крем) – für das Gesicht. Auf die Zahnbürste kommt Zahnpasta: зубна́я па́ста."}))
A("ya", "dush", "Пото́м я принима́ю душ.", "Danach dusche ich.",
  "принима́ть душ – duschen (wörtlich: eine Dusche nehmen): я принима́ю. Akkusativ, denn was nehme ich? – душ (männlich, gleich wie der Nominativ).",
  ("Тёплая вода́ – как хорошо́!", "Warmes Wasser – wie schön!"),
  {"vanna": "Das ist die Badewanne (ва́нна) – in ihr badet man: принима́ть ва́нну. Gesucht ist die Dusche: душ."})
A("ya", "shampun", "В ду́ше я мо́ю го́лову.", "In der Dusche wasche ich mir die Haare.",
  "мыть го́лову – die Haare waschen (wörtlich: den Kopf). Womit? → Instrumental: шампу́нем (-ь wird zu -ем). в ду́ше – wo? → Präpositiv.",
  ("Во́лосы чи́стые.", "Die Haare sind sauber."),
  {"dush": "In der Dusche (в ду́ше) stehst du schon. Gesucht ist, womit du die Haare wäschst: шампу́нь.",
   "gel_dlya_dusha": "Duschgel (гель для ду́ша) ist für den Körper. Für die Haare (мыть го́лову) nimmt man Shampoo: шампу́нь.",
   "mylo": "Mit Seife (мы́ло) wäscht man die Hände. Für die Haare nimmt man Shampoo: шампу́нь."})
A("ya", "polotentse", "Я выхожу́ из ду́ша и вытира́юсь.", "Ich komme aus der Dusche und trockne mich ab.",
  "вытира́ться – sich abtrocknen: я вытира́юсь. из ду́ша – woher? → Genitiv (из + Genitiv, Endung -а). Womit? → Instrumental: полоте́нцем (-е wird zu -ем).",
  ("Тепе́рь я сухо́й.", "Jetzt bin ich trocken."),
  {"khalat": "Den Bademantel (хала́т) ziehst du gleich an. Abtrocknen (вытира́ться) tut man sich mit dem Handtuch: полоте́нце.",
   "kovrik": "Auf der Matte stehst du. Abtrocknen tut man sich mit dem Handtuch: полоте́нце."})
A("ya", "vesy", "Пото́м я взве́шиваюсь.", "Danach wiege ich mich.",
  "взве́шиваться – sich wiegen: я взве́шиваюсь. Dazu stellt man sich auf die Waage: встать на весы́ (весы́ gibt es nur in der Mehrzahl).",
  ("Се́мьдесят килогра́ммов. Норма́льно!", "Siebzig Kilo. In Ordnung!"))
A("ya", "khalat", "Я надева́ю хала́т и иду́ за́втракать.", "Ich ziehe den Bademantel an und gehe frühstücken.",
  "Akkusativ, denn was ziehe ich an?: надева́ть хала́т (männlich, gleich wie der Nominativ). за́втракать – frühstücken.",
  ("Прия́тного аппети́та!", "Guten Appetit!"),
  {"polotentse": "Das ist ein Handtuch (полоте́нце). Anziehen (надева́ть) kann man den Bademantel: хала́т."})

# ------------------------------------------------------------------------------------------------ Papas Morgen (он)
A("papa", "tapochki", "Па́па встаёт и надева́ет та́почки.", "Papa steht auf und zieht die Hausschuhe an.",
  "встава́ть – aufstehen: он встаёт. Akkusativ, denn was zieht er an?: та́почки (Mehrzahl, bei Dingen gleich wie der Nominativ).",
  ("Па́па уже́ в та́почках.", "Papa hat schon die Hausschuhe an."),
  {"kovrik": "Das ist die Badematte (ко́врик). Anziehen kann man die Hausschuhe: та́почки."})
A("papa", "mochalka", "Он принима́ет душ и мо́ется моча́лкой.", "Er duscht und wäscht sich mit dem Waschlappen (Badeschwamm).",
  "мы́ться – sich waschen: он мо́ется. моча́лкой – womit? → Instrumental (-а wird zu -ой). Gesucht ist also die моча́лка.",
  ("Па́па чи́стый.", "Papa ist sauber."),
  {"polotentse": "Mit dem Handtuch (полоте́нце) trocknet man sich ab. Gewaschen (мо́ется) wird mit dem Waschlappen: моча́лка.",
   "mylo": "Das ist die Seife (мы́ло). Im Satz steht моча́лкой – mit dem Waschlappen."})
A("papa", "polotentse", "Пото́м па́па вытира́ется.", "Danach trocknet Papa sich ab.",
  "вытира́ться – sich abtrocknen: я вытира́юсь, он вытира́ется. Nach einem Konsonanten steht -ся. Womit? → Instrumental: полоте́нцем (-е wird zu -ем).",
  ("Полоте́нце мо́крое.", "Das Handtuch ist nass."),
  {"khalat": "Den Bademantel (хала́т) zieht man an. Abtrocknen tut man sich mit dem Handtuch: полоте́нце."})
A("papa", "pena_dlya_britya", "Па́па хо́чет побри́ться. Что ему́ ну́жно снача́ла?", "Papa will sich rasieren. Was braucht er zuerst?",
  "побри́ться – sich rasieren (einmal, bis es fertig ist); sonst бри́ться: он бре́ется. ему́ ну́жно – er braucht (ему́ = Dativ, wem?). снача́ла – zuerst. Vor dem Rasieren kommt Schaum aufs Gesicht: пе́на для бритья́.",
  ("Лицо́ в пе́не, как у Де́да Моро́за!", "Das Gesicht voller Schaum, wie beim Väterchen Frost!"),
  {"britva": "Den Rasierer (бри́тва) braucht er gleich – aber снача́ла heißt „zuerst“: erst der Rasierschaum, пе́на для бритья́.",
   "krem": "Das ist eine Creme (крем). Vor dem Rasieren kommt der Rasierschaum: пе́на для бритья́."},
  dann=("britva", "А тепе́рь он бре́ется.", "Und jetzt rasiert er sich.",
        "бри́ться: я бре́юсь, ты бре́ешься, он бре́ется. Womit? → Instrumental: бри́твой (-а wird zu -ой).",
        {"pena_dlya_britya": "Der Schaum ist schon im Gesicht. Jetzt rasiert er sich – womit? Mit dem Rasierer: бри́тва.",
   "nozhnitsy": "Mit der Schere (но́жницы) schneidet man. Zum Rasieren nimmt Papa den Rasierer: бри́тва."}))
A("papa", "odekolon", "По́сле бритья́ па́па ду́шится.", "Nach dem Rasieren parfümiert Papa sich.",
  "души́ться – sich parfümieren: он ду́шится. по́сле бритья́ – nach dem Rasieren (по́сле + Genitiv). Männer nehmen das Rasierwasser: одеколо́н.",
  ("Как па́па хорошо́ па́хнет!", "Wie gut Papa riecht!"),
  {"dukhi": "Das sind Mamas Parfüm-Flakons: духи́. Papa nimmt das Rasierwasser: одеколо́н.",
   "dezodorant": "Das Deo (дезодора́нт) kommt gleich. Nach dem Rasieren nimmt Papa das Rasierwasser: одеколо́н."})
A("papa", "raschyoska", "Па́па причёсывается расчёской.", "Papa kämmt sich mit dem Kamm.",
  "причёсываться – sich kämmen: он причёсывается. расчёской – womit? → Instrumental (-а wird zu -ой). Gesucht ist die расчёска.",
  ("Па́па краси́вый.", "Papa sieht gut aus."),
  {"shchyotka_dlya_volos": "Das ist eine Haarbürste (щётка для воло́с). Im Satz steht расчёской – mit dem Kamm.",
   "zubnaya_shchyotka": "Das ist die Zahnbürste. Im Satz steht расчёской – mit dem Kamm: расчёска."})
A("papa", "dezodorant", "Пото́м он по́льзуется дезодора́нтом.", "Danach benutzt er Deo.",
  "по́льзоваться – benutzen; danach steht der Instrumental (womit?): дезодора́нтом (Endung -ом).",
  ("Тепе́рь па́па гото́в.", "Jetzt ist Papa fertig."),
  {"odekolon": "Das ist das Rasierwasser (одеколо́н). Im Satz steht дезодора́нтом – das Deo."})
A("papa", "nozhnitsy", "Па́па стрижёт но́гти.", "Papa schneidet sich die Nägel.",
  "стричь – schneiden: он стрижёт. Akkusativ, denn was schneidet er?: но́гти (Mehrzahl von но́готь). Womit? → Instrumental: но́жницами (но́жницы gibt es nur in der Mehrzahl, Endung -ами).",
  ("Аккура́тно!", "Vorsichtig!"),
  {"britva": "Mit dem Rasierer (бри́тва) rasiert man sich. Nägel schneidet man mit der Schere: но́жницы."})

# ------------------------------------------------------------------------------------------------ Mamas Morgen (она)
A("mama", "stiralnaya_mashina", "Ма́ма стира́ет бельё.", "Mama wäscht die Wäsche.",
  "стира́ть – Wäsche waschen (мыть – Hände, Geschirr, Haare waschen): она стира́ет. Das macht im Bad die Waschmaschine: стира́льная маши́на.",
  ("Маши́на рабо́тает.", "Die Maschine läuft."),
  {"vanna": "In der Badewanne badet man. Wäsche waschen (стира́ть) macht die Waschmaschine: стира́льная маши́на."})
A("mama", "vanna", "Пото́м она́ принима́ет ва́нну.", "Danach badet sie.",
  "принима́ть ва́нну – baden (wörtlich: ein Bad nehmen). ва́нну – Akkusativ, denn was nimmt sie? (-а wird zu -у).",
  ("Ма́ма лежи́т в ва́нне и отдыха́ет.", "Mama liegt in der Wanne und ruht sich aus."),
  {"dush": "Das ist die Dusche (душ): принима́ть душ. Im Satz steht ва́нну – die Badewanne."})
A("mama", "fen", "По́сле ва́нны она́ су́шит во́лосы.", "Nach dem Bad trocknet sie sich die Haare.",
  "суши́ть – trocknen: она су́шит. по́сле ва́нны – nach dem Bad (по́сле + Genitiv, -а wird zu -ы). во́лосы – Akkusativ Mehrzahl, denn was trocknet sie? Dazu braucht man warme Luft: фен.",
  ("Во́лосы сухи́е.", "Die Haare sind trocken."),
  {"polotentse": "Mit dem Handtuch trocknet man sich ab. Die Haare trocknet (су́шит) man im Bad mit warmer Luft aus dem Föhn: фен.",
   "vanna": "Das ist die Badewanne (ва́нна) – das Bad ist schon vorbei (по́сле ва́нны). Die Haare trocknet sie mit dem Föhn: фен."})
A("mama", "shchyotka_dlya_volos", "Она́ расчёсывает во́лосы щёткой.", "Sie bürstet sich die Haare mit der Bürste.",
  "расчёсывать во́лосы – die Haare kämmen, bürsten. щёткой – womit? → Instrumental (-а wird zu -ой). Gemeint ist die Haarbürste: щётка для воло́с.",
  ("Дли́нные, краси́вые во́лосы.", "Lange, schöne Haare."),
  {"raschyoska": "Das ist der Kamm (расчёска). Im Satz steht щёткой – mit der Bürste: щётка для воло́с.",
   "zubnaya_shchyotka": "Auch eine щётка – aber für die Zähne. Für die Haare nimmt man die Haarbürste: щётка для воло́с."})
A("mama", "krem", "Пото́м она́ ма́жет лицо́ кре́мом.", "Danach cremt sie sich das Gesicht ein.",
  "ма́зать – (ein)schmieren: она ма́жет (з wird zu ж). Akkusativ, denn was cremt sie ein?: лицо́ (sächlich, gleich wie der Nominativ). кре́мом – womit? → Instrumental (-ом, крем ist männlich).",
  ("Ко́жа мя́гкая.", "Die Haut ist weich."),
  {"zubnaya_pasta": "Das ist die Zahnpasta. Im Satz steht кре́мом – mit Creme: крем."})
A("mama", "tush", "Ма́ма кра́сит ресни́цы.", "Mama tuscht sich die Wimpern.",
  "кра́сить – färben, schminken: она кра́сит. Akkusativ, denn was schminkt sie?: ресни́цы (Mehrzahl). Für die Wimpern gibt es die Wimperntusche: тушь.",
  ("Глаза́ больши́е и я́ркие.", "Die Augen sind groß und strahlend."),
  {"pomada": "Lippenstift (пома́да) ist für die Lippen (гу́бы). Für die Wimpern (ресни́цы) nimmt man Wimperntusche: тушь."})
A("mama", "pomada", "Тепе́рь она́ кра́сит гу́бы.", "Jetzt schminkt sie sich die Lippen.",
  "кра́сить гу́бы – die Lippen schminken. Akkusativ, denn was schminkt sie?: гу́бы (Mehrzahl). Dafür gibt es den Lippenstift: пома́да.",
  ("Кра́сные гу́бы!", "Rote Lippen!"),
  {"tush": "Wimperntusche (тушь) ist für die Wimpern. Für die Lippen (гу́бы) nimmt man den Lippenstift: пома́да."})
A("mama", "dukhi", "Ма́ма ду́шится духа́ми.", "Mama parfümiert sich mit Parfüm.",
  "души́ться – sich parfümieren: я душу́сь, она ду́шится. духа́ми – womit? → Instrumental Mehrzahl (Endung -ами); духи́ gibt es nur in der Mehrzahl. Frauen nehmen Parfüm.",
  ("Па́хнет ро́зами.", "Es riecht nach Rosen."),
  {"odekolon": "Das ist Papas Rasierwasser (одеколо́н). Mama nimmt Parfüm: духи́.",
   "dezodorant": "Das ist ein Deo (дезодора́нт). Sich parfümieren (души́ться) tut man mit Parfüm: духи́."})
A("mama", "kosmetichka", "Всё! Она́ кладёт косме́тику в косме́тичку.", "Fertig! Sie legt die Kosmetik in die Kosmetiktasche.",
  "класть – legen: она кладёт. в косме́тичку – wohin? → Akkusativ (-а wird zu -у). Die косме́тичка ist die kleine Tasche für die Kosmetik.",
  ("Ма́ма гото́ва. Мо́жно идти́!", "Mama ist fertig. Wir können gehen!"))

ZIELE = {Z(w[0]): dict(ru=w[1], de=w[2]) for w in W}       # jedes Wort ist Ziel: auch ein falscher Tipp zeigt seinen Namen
for a in AUFGABEN:
    for z in [a["ziel"], *(a.get("falsch") or {}), *([a["dann"]["ziel"], *(a["dann"].get("falsch") or {})] if a.get("dann") else [])]:
        w = z.replace("ziel-u-", "")
        ZIELE[z] = dict(ru=NAME[w][0], de=NAME[w][1])

BLOCK = dict(
    titel="Morgenroutine",
    text="Was macht man morgens im Bad? Hör zu und tippe an, was man dafür braucht – an meinem Morgen, bei Papa und bei Mama.",
    runde=10,
    folgen=[FOLGEN["ya"], FOLGEN["papa"], FOLGEN["mama"]],
    ziel_muster="^ziel-u-",
    ziele=ZIELE,
    aufgaben=AUFGABEN,
)


def pruefe(block, ids):
    f = []
    for a in block["aufgaben"]:
        teile = [a] + ([a["dann"]] if a.get("dann") else [])
        for t in teile:
            if t["ziel"] not in block["ziele"]:
                f.append(f"{a['id']}: Ziel {t['ziel']} unbekannt")
            for k in ("ru", "de", "hinweis"):
                if not t.get(k):
                    f.append(f"{a['id']}: '{k}' fehlt")
            for k in (t.get("falsch") or {}):
                if k == t["ziel"]:
                    f.append(f"{a['id']}: falsch-Ziel {k} ist das richtige")
    for z in block["ziele"]:
        if z.replace("ziel-u-", "") not in ids:
            f.append(f"Ziel {z} ist kein Wort")
    if len(block["aufgaben"]) < 16:
        f.append("weniger als 16 Aufgaben")
    return f
