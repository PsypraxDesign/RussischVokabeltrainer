# Stufe „Gäste zum Essen“ (obed): ein langes Gespräch in fünf Szenen, Baustein static/bausteine/schalter.js.
# Man hilft Wera als Gastgeber: 1 Gäste begrüßen und Plätze anbieten · 2 Natascha ist Vegetarierin (без мя́са) · 3 Sascha und die Nüsse (аллерги́я на + Akk.)
# · 4 Opa will Nachschlag (ещё, доба́вка) · 5 Trinkspruch (за + Akk.), Dank und Abschied.
# BLOCK = {"reise": {…}} – kukhnya_inhalt.py mischt die Schlüssel in inhalt.json; Format wie module/poezd → „sosedi“.
# Knotenfeld `gaeste` ([ids]) lässt Gäste am Tisch ein- und ausblenden (schalter.js), Figuren: khozyayka, ded, natasha, sasha, ich (= man selbst), erzaehler.


def o(text, de, weiter=None, hinweis=None, ende=False):
    d = dict(text=text, de=de)
    if hinweis:
        d["hinweis"] = hinweis
    elif ende:
        d["ende"] = True
    else:
        d["weiter"] = weiter
    return d


KNOTEN = {
    # ------------------------------------------------------------------ 1 · Gäste empfangen
    "klingel": dict(sprecher="erzaehler", text="Звоно́к! Пришли́ го́сти.", de="Es klingelt! Die Gäste sind da.", gaeste=["ded"], weiter="ded_privet"),
    "ded_privet": dict(sprecher="ded", text="Здра́вствуйте! Мы не опозда́ли?", de="Guten Tag! Sind wir nicht zu spät?", optionen=[
        o("Нет, вы во́время. Проходи́те, пожа́луйста!", "Nein, Sie sind pünktlich. Kommen Sie bitte herein!", "gaeste_da"),
        o("Да, вы опозда́ли.", "Ja, Sie sind zu spät.", hinweis="Das wäre unhöflich – und Wera hat sich auf den Besuch gefreut. Freundlich sagt man: Нет, вы во́время (Nein, Sie sind pünktlich)."),
        o("Нет, вы опозда́ли.", "Nein, Sie sind zu spät.", hinweis="Das widerspricht sich: Нет heißt „nein, ihr seid nicht zu spät“, опозда́ли sagt das Gegenteil. Richtig: Нет, вы во́время.")]),
    "gaeste_da": dict(sprecher="erzaehler", text="Ната́ша и Са́ша то́же пришли́. Все вме́сте на ку́хне.", de="Natascha und Sascha sind auch gekommen. Alle sind zusammen in der Küche.",
                      gaeste=["ded", "natasha", "sasha"], weiter="platz"),
    "platz": dict(sprecher="khozyayka", text="Помоги́ мне! Предложи́ гостя́м сесть.", de="Hilf mir! Biete den Gästen einen Platz an.", optionen=[
        o("Дед Ива́н, сади́тесь, пожа́луйста, на э́тот стул.", "Opa Iwan, setzen Sie sich bitte auf diesen Stuhl.", "ded_sel"),
        o("Дед Ива́н, сади́тесь, пожа́луйста, на э́том сту́ле.", "Opa Iwan, setzen Sie sich bitte auf diesem Stuhl.",
          hinweis="Wohin setzt man sich? Akkusativ, denn wohin?: на э́тот стул. На э́том сту́ле (Präpositiv) heißt „auf diesem Stuhl“ im Sinn von wo?."),
        o("Дед Ива́н, сади́сь, пожа́луйста, на э́тот стул.", "Opa Iwan, setz dich bitte auf diesen Stuhl.",
          hinweis="Dem älteren Herrn sagt man Вы: сади́тесь. Сади́сь ist die Du-Form, die man bei Freunden und Kindern benutzt.")]),
    "ded_sel": dict(sprecher="ded", text="Спаси́бо. А куда́ сади́ться Са́ше?", de="Danke. Und wohin soll sich Sascha setzen?", optionen=[
        o("Са́ша, сади́сь ря́дом со мной!", "Sascha, setz dich neben mich!", "n_intro"),
        o("Са́ша, сади́тесь ря́дом со мной!", "Sascha, setzen Sie sich neben mich!",
          hinweis="Sascha ist ein Kind – du duzt ihn: сади́сь. Сади́тесь ist die Höflichkeitsform (Sie) oder die Mehrzahl."),
        o("Са́ша, сади́сь ря́дом с я!", "Sascha, setz dich neben mich!",
          hinweis="Instrumental, denn ря́дом с + mit wem? (с кем?): я → мной (ря́дом со мной).")]),

    # ------------------------------------------------------------------ 2 · Natascha ohne Fleisch
    "n_intro": dict(sprecher="erzaehler", text="Ве́ра подаёт обе́д. Ната́ша не ест мя́со.", de="Wera trägt das Essen auf. Natascha isst kein Fleisch.", weiter="n_frage"),
    "n_frage": dict(sprecher="khozyayka", text="Ната́ша, ты не ешь мя́со, пра́вда?", de="Natascha, du isst kein Fleisch, stimmt's?", weiter="n_antwort"),
    "n_antwort": dict(sprecher="natasha", text="Да, я вегетариа́нка. Что у вас на обе́д?", de="Ja, ich bin Vegetarierin. Was gibt es bei euch zum Mittagessen?", optionen=[
        o("У нас {suppe} без мя́са. Э́то для тебя́!", "Wir haben {suppe_de} ohne Fleisch. Das ist für dich!", "n_pirozhki"),
        o("У нас {suppe} с мя́сом.", "Wir haben {suppe_de} mit Fleisch.",
          hinweis="Natascha isst kein Fleisch. Biete ihr etwas ohne Fleisch an: без мя́са."),
        o("У нас {suppe} без мя́со.", "Wir haben {suppe_de} ohne Fleisch.",
          hinweis="Genitiv, denn без verlangt den Genitiv: ohne wovon? (чего́?) – без мя́са, nicht без мя́со.")]),
    "n_pirozhki": dict(sprecher="natasha", text="Отли́чно! А в пирожка́х есть мя́со?", de="Prima! Und ist in den Piroggen Fleisch?", optionen=[
        o("Нет, в пирожка́х то́лько капу́ста и яйцо́.", "Nein, in den Piroggen sind nur Kohl und Ei.", "n_ende"),
        o("Да, в пирожка́х мя́со и капу́ста.", "Ja, in den Piroggen sind Fleisch und Kohl.",
          hinweis="Das würde Natascha nicht schmecken. Die Piroggen sind ohne Fleisch – sag es ihr: Нет, … то́лько капу́ста и яйцо́."),
        o("Нет, в пирожка́м то́лько капу́ста и яйцо́.", "Nein, in den Piroggen sind nur Kohl und Ei.",
          hinweis="Präpositiv Plural, denn wo?: в пирожка́х (Endung -ах). Пирожка́м wäre der Dativ.")]),
    "n_ende": dict(sprecher="natasha", text="Спаси́бо! Я о́чень ра́да.", de="Danke! Ich freue mich sehr.", weiter="sa_start"),

    # ------------------------------------------------------------------ 3 · Sascha und die Nüsse
    "sa_start": dict(sprecher="erzaehler", text="Са́ша берёт кусо́к то́рта. В нём оре́хи!", de="Sascha nimmt ein Stück Torte. Es sind Nüsse darin!", optionen=[
        o("Са́ша, нельзя́! У тебя́ аллерги́я на оре́хи.", "Sascha, das geht nicht! Du hast eine Nussallergie.", "sa_dank"),
        o("Са́ша, нельзя́! У тебя́ аллерги́я на оре́хах.", "Sascha, das geht nicht! Du hast eine Nussallergie.",
          hinweis="Akkusativ, denn аллерги́я на + was?: аллерги́я на оре́хи (Allergie gegen Nüsse). На оре́хах wäre „auf den Nüssen“ (wo?)."),
        o("Са́ша, пожа́луйста, возьми́ ещё оди́н кусо́к!", "Sascha, nimm bitte noch ein Stück!",
          hinweis="Genau das darf Sascha nicht: in der Torte sind Nüsse. Du musst ihn warnen: нельзя́!")]),
    "sa_dank": dict(sprecher="sasha", text="Ой! Я забы́л. Спаси́бо, что ты сказа́л.", de="Oh! Ich habe es vergessen. Danke, dass du es gesagt hast.", weiter="sa_ohne"),
    "sa_ohne": dict(sprecher="khozyayka", text="Молоде́ц! Предложи́ Са́ше друго́й торт – без оре́хов.", de="Gut gemacht! Biete Sascha eine andere Torte an – ohne Nüsse.", optionen=[
        o("Са́ша, хо́чешь торт без оре́хов?", "Sascha, möchtest du Torte ohne Nüsse?", "sa_ende"),
        o("Са́ша, хо́чешь торт без оре́хи?", "Sascha, möchtest du Torte ohne Nüsse?",
          hinweis="Genitiv Plural, denn без verlangt den Genitiv: ohne wovon? (чего́?) – без оре́хов (оре́х → оре́хов)."),
        o("Са́ша, хо́чешь торт с оре́хами?", "Sascha, möchtest du Torte mit Nüssen?",
          hinweis="Mit Nüssen – genau das darf Sascha nicht essen! Ohne Nüsse heißt без оре́хов.")]),
    "sa_ende": dict(sprecher="sasha", text="Да, хочу́! Я о́чень люблю́ торт.", de="Ja, gern! Ich mag Torte sehr.", weiter="d_intro"),

    # ------------------------------------------------------------------ 4 · Opa will Nachschlag
    "d_intro": dict(sprecher="erzaehler", text="Дед Ива́н съел весь суп.", de="Opa Iwan hat die ganze Suppe aufgegessen.", weiter="ded_start"),
    "ded_start": dict(sprecher="ded", text="Бо́же, как вку́сно! Мо́жно доба́вку?", de="Du liebe Güte, wie lecker! Darf ich Nachschlag haben?", optionen=[
        o("Коне́чно! Хоти́те ещё мя́са?", "Natürlich! Möchten Sie noch Fleisch?", "ded_da"),
        o("Коне́чно! Хоти́те ещё мя́сам?", "Natürlich! Möchten Sie noch Fleisch?",
          hinweis="Genitiv, denn eine Menge verlangt den Genitiv: noch wovon? (чего́?) – ещё мя́са. Мя́сам ist der Dativ Plural."),
        o("Нет, доба́вки нет.", "Nein, es gibt keinen Nachschlag.",
          hinweis="Es ist genug da, und Opa freut sich aufs Essen – sag Ja: Коне́чно!")]),
    "ded_da": dict(sprecher="ded", text="Да, пожа́луйста! Положи́те мне ещё кусо́чек.", de="Ja bitte! Legen Sie mir noch ein Stückchen auf.", optionen=[
        o("Пожа́луйста! Прия́тного аппети́та!", "Bitte sehr! Guten Appetit!", "t_intro"),
        o("Пожа́луйста! Споко́йной но́чи!", "Bitte sehr! Gute Nacht!",
          hinweis="Gute Nacht wünscht man am Abend vor dem Schlafen. Beim Essen: Прия́тного аппети́та!"),
        o("Пожа́луйста! До свида́ния!", "Bitte sehr! Auf Wiedersehen!",
          hinweis="До свида́ния sagt man zum Abschied. Beim Essen wünscht man Прия́тного аппети́та!")]),

    # ------------------------------------------------------------------ 5 · Trinkspruch, Dank, Abschied
    "t_intro": dict(sprecher="erzaehler", text="Обе́д зако́нчился. Все дово́льны.", de="Das Essen ist zu Ende. Alle sind zufrieden.", weiter="t_start"),
    "t_start": dict(sprecher="ded", text="Дава́йте вы́пьем за Ве́ру! Она́ так вку́сно гото́вит.", de="Lasst uns auf Wera trinken! Sie kocht so lecker.", optionen=[
        o("За Ве́ру! За здоро́вье!", "Auf Wera! Auf die Gesundheit!", "t_dank"),
        o("За Ве́ры! За здоро́вье!", "Auf Wera! Auf die Gesundheit!",
          hinweis="Akkusativ, denn за + wen?: за Ве́ру (Ве́ра → Ве́ру). Ве́ры ist der Genitiv."),
        o("На Ве́ру! За здоро́вье!", "Auf Wera! Auf die Gesundheit!",
          hinweis="Der Trinkspruch „auf jemanden“ heißt за + Akkusativ, nicht на: за Ве́ру.")]),
    "t_dank": dict(sprecher="natasha", text="Всё бы́ло о́чень вку́сно, Ве́ра! Спаси́бо!", de="Alles war sehr lecker, Wera! Danke!", optionen=[
        o("На здоро́вье!", "Gern geschehen! (wörtlich: „Auf die Gesundheit!“)", "t_ded_geht"),
        o("Спаси́бо!", "Danke!",
          hinweis="Das sagt der Gast. Auf den Dank antwortest du: На здоро́вье! (nach dem Essen) oder Пожа́луйста!"),
        o("Приве́т!", "Hallo!",
          hinweis="Приве́т ist eine Begrüßung. Auf einen Dank antwortet man: На здоро́вье!")]),
    "t_ded_geht": dict(sprecher="ded", text="Нам пора́ домо́й. До свида́ния!", de="Wir müssen jetzt nach Hause. Auf Wiedersehen!", optionen=[
        o("До свида́ния! Приходи́те ещё!", "Auf Wiedersehen! Kommen Sie wieder!", "schluss"),
        o("Здра́вствуйте! Приходи́те ещё!", "Guten Tag! Kommen Sie wieder!",
          hinweis="Здра́вствуйте ist die Begrüßung beim Kommen. Beim Gehen sagt man До свида́ния!"),
        o("До свида́ния! Приходи́ть ещё!", "Auf Wiedersehen! Wiederkommen!",
          hinweis="Eine Einladung braucht die Aufforderungsform: приходи́те (kommen Sie!). Приходи́ть ist nur die Grundform.")]),
    "schluss": dict(sprecher="erzaehler", text="Го́сти ушли́. На ку́хне ти́хо.", de="Die Gäste sind gegangen. In der Küche ist es still.", gaeste=[], weiter="v_dank"),
    "v_dank": dict(sprecher="khozyayka", text="Спаси́бо тебе́ за по́мощь! Без тебя́ я не успе́ла бы.", de="Danke dir für die Hilfe! Ohne dich hätte ich es nicht geschafft.", optionen=[
        o("Пожа́луйста, Ве́ра! Мне бы́ло ве́село.", "Gern, Wera! Es hat mir Spaß gemacht.", ende=True),
        o("Спаси́бо, Ве́ра!", "Danke, Wera!",
          hinweis="Wera bedankt sich bei dir. Du antwortest: Пожа́луйста!"),
        o("Мне бы́ло ску́чно.", "Mir war langweilig.",
          hinweis="Das wäre unhöflich – dir hat der Tag doch Spaß gemacht! Freundlich: Мне бы́ло ве́село.")]),
}

REISENDE = [
    dict(id="r_borshch", geschlecht="m", p=dict(suppe="борщ", suppe_de="Borschtsch"), felder={},
         zettel=dict(obed=["Дед Ива́н – isst gern viel Fleisch", "Ната́ша – Vegetarierin", "Са́ша (8) – Nussallergie", "Auf dem Herd: Borschtsch"])),
    dict(id="r_shchi", geschlecht="m", p=dict(suppe="щи", suppe_de="Schtschi"), felder={},
         zettel=dict(obed=["Дед Ива́н – isst gern viel Fleisch", "Ната́ша – Vegetarierin", "Са́ша (8) – Nussallergie", "Auf dem Herd: Schtschi"])),
]

FIGUREN = {
    "khozyayka": dict(name="Ве́ра", stimme="weiblich", blase=dict(x=0.484, y=0.47)),
    "ded": dict(name="Дед Ива́н", stimme="maennlich", blase=dict(x=0.806, y=0.62, seite="links")),
    "natasha": dict(name="Ната́ша", stimme="weiblich", blase=dict(x=0.884, y=0.63, seite="links")),
    "sasha": dict(name="Са́ша", stimme="weiblich", blase=dict(x=0.954, y=0.67, seite="links")),
    "erzaehler": dict(name="", stimme="erzaehler", blase=dict(x=0.47, y=0.2)),
}

BLOCK = {
    "reise": dict(
        neu_knopf="Neue Gäste empfangen",
        start_stufe="obed",
        figuren=FIGUREN,
        reisende=REISENDE,
        szenen=dict(obed=dict(
            titel="Gäste zum Essen", zettel_titel="Heute zu Gast",
            geschafft="Alle sind satt und zufrieden – всё бы́ло о́чень вку́сно!",
            start="klingel", knoten=KNOTEN)),
    )
}


def pruefe(block, ids):
    f = []
    reise = block["reise"]
    szene = reise["szenen"]["obed"]
    kn = szene["knoten"]
    gast_ids = {"ded", "natasha", "sasha"}
    if szene["start"] not in kn:
        f.append("start ist kein Knoten")
    erreicht = {szene["start"]}
    for kid, k in kn.items():
        if k["sprecher"] not in reise["figuren"]:
            f.append(f"{kid}: Sprecher {k['sprecher']} fehlt")
        if not (k.get("optionen") or k.get("weiter")):
            f.append(f"{kid}: Sackgasse")
        for g in k.get("gaeste", []):
            if g not in gast_ids:
                f.append(f"{kid}: unbekannter Gast {g}")
        ziele = [x.get("weiter") for x in k.get("optionen", []) if x.get("weiter")] + ([k["weiter"]] if k.get("weiter") else [])
        for z in ziele:
            erreicht.add(z)
            if z not in kn:
                f.append(f"{kid}: unbekannter Knoten {z}")
        if k.get("optionen"):
            richtig = [x for x in k["optionen"] if not x.get("hinweis")]
            falsch = [x for x in k["optionen"] if x.get("hinweis")]
            if len(richtig) != 1:
                f.append(f"{kid}: genau eine richtige Antwort nötig ({len(richtig)})")
            if len(falsch) < 2:
                f.append(f"{kid}: mindestens zwei falsche Antworten nötig")
            if len({x["text"] for x in k["optionen"]}) != len(k["optionen"]):
                f.append(f"{kid}: zwei gleiche Antworten")
            for x in k["optionen"]:
                if not x.get("de"):
                    f.append(f"{kid}: Antwort ohne de")
    for kid in kn:
        if kid not in erreicht:
            f.append(f"{kid}: wird nie erreicht")
    for r in reise["reisende"]:
        for kid, k in kn.items():
            import re
            for t in [k["text"], k["de"]] + [x["text"] + x["de"] for x in k.get("optionen", [])]:
                for key in re.findall(r"\{(\w+)\}", t):
                    if key not in r["p"]:
                        f.append(f"{kid}: Platzhalter {key} fehlt bei {r['id']}")
    return f
