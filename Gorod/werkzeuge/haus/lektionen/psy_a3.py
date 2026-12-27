"""Kurs A3 «Науче́ние» (Lernen) – Labor. Belege: werkzeuge/psychologie/plan.md, Entwurf entwurf_a3_lernen.md."""
# Platzhalter (siehe psy_a2.py): handy = Telefon · hund = Hundemodell mit Napf · metronom = Metronom · tropfen = Speichelbecher · lampe = Signale (Lampe, Summer, Quadrat) · glocke = Klingel
BLICK = dict(handy="telefon", hund="sobaka", metronom="metronom", tropfen="probirka", lampe="lampochka", glocke="zvonok")
WER = dict(prof="professor", assistent="laborant", studentin="studentka")

P2 = ["Pawlow, Conditioned Reflexes, Vorlesung 2", "https://psychclassics.yorku.ca/Pavlov/lecture2.htm"]
P3 = ["ebd., Vorlesung 3", "https://psychclassics.yorku.ca/Pavlov/lecture3.htm"]
TODES = ["Johns Hopkins Magazine zu D. Todes' Pawlow-Biografie", "https://hub.jhu.edu/magazine/2014/winter/daniel-todes-biography-of-pavlov/"]
def _l(text, de, richtig, erkl, *falsch, blick=None):
    d = dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])
    if blick:
        d["blick"] = blick
    return d


LEKTIONEN = [
    dict(id="psy_a3", ru="Науче́ние", de="Das Lernen", zeichen="🐕", thema="Pawlows bedingter Reflex", quellen=[P2, P3, TODES],
         hinweis="Die berühmte Glocke war nur eines von vielen Signalen und in Pawlows Arbeit eine Randfigur; meist waren es Metronom, Summer oder Licht.",
         szenen=[
             dict(ru="Вы слы́шите звоно́к телефо́на и сра́зу смо́трите на экра́н. Почему́?", de="Sie hören das Telefon klingeln und schauen sofort auf den Bildschirm. Warum?", wer=WER["prof"], blick=BLICK["handy"]),
             dict(ru="Мы у́чимся свя́зывать сигна́л с собы́тием.", de="Wir lernen, ein Signal mit einem Ereignis zu verbinden.", wer=WER["prof"]),
             dict(ru="Соба́ка ви́дит еду́, и у неё течёт слюна́.", de="Der Hund sieht Futter, und bei ihm fließt Speichel.", wer=WER["assistent"], blick=BLICK["hund"]),
             dict(ru="Э́то безусло́вный, врождённый рефле́кс. Соба́ка ему́ не учи́лась.", de="Das ist ein unbedingter, angeborener Reflex. Der Hund hat ihn nicht gelernt.", wer=WER["prof"]),
             dict(ru="Тепе́рь стучи́т метроно́м, а пото́м даю́т еду́.", de="Nun tickt das Metronom, und dann gibt es Futter.", wer=WER["assistent"], blick=BLICK["metronom"]),
             dict(ru="Э́то повторя́ют мно́го раз.", de="Das wiederholt man viele Male.", wer=WER["assistent"]),
             dict(ru="Пото́м стучи́т то́лько метроно́м, а слюна́ всё равно́ течёт.", de="Dann tickt nur das Metronom, und der Speichel fließt trotzdem.", wer=WER["studentin"], blick=BLICK["metronom"]),
             dict(ru="В о́пыте на ле́кции слюна́ появи́лась че́рез не́сколько секу́нд.", de="Beim Versuch in der Vorlesung erschien der Speichel nach wenigen Sekunden.", wer=WER["prof"], blick=BLICK["tropfen"]),
             dict(ru="Э́то усло́вный рефле́кс.", de="Das ist ein bedingter Reflex.", wer=WER["prof"]),
             dict(ru="Сигна́лом мо́жет быть свет, жужжа́ние и́ли чёрный квадра́т.", de="Signal kann ein Licht, ein Summen oder ein schwarzes Quadrat sein.", wer=WER["assistent"], blick=BLICK["lampe"]),
             dict(ru="А звоно́к? Иногда́ сигна́лом был и звоно́к, но ре́дко.", de="Und die Glocke? Manchmal war auch eine Klingel das Signal, aber selten.", wer=WER["prof"], blick=BLICK["glocke"]),
             dict(ru="Како́й сигна́л в ва́шей жи́зни о чём-то «объявля́ет»?", de="Welches Signal „kündigt“ in Ihrem Leben etwas an?", wer=WER["prof"]),
         ],
         fragen=[
             ("Како́й рефле́кс соба́ка не учи́ла?", "Welchen Reflex hat der Hund nicht gelernt?", ("Безусло́вный.", "Den unbedingten."), [("Усло́вный.", "Den bedingten.", "Der bedingte entsteht erst durch Lernen."), ("Никако́й.", "Keinen.", "Der Speichelfluss beim Futter ist angeboren.")]),
             ("Что де́лают снача́ла?", "Was tut man zuerst?", ("Включа́ют метроно́м, пото́м даю́т еду́.", "Man schaltet das Metronom ein, dann gibt man Futter."), [("Даю́т еду́, пото́м включа́ют метроно́м.", "Man gibt Futter, dann schaltet man das Metronom ein.", "Das Signal muss dem Futter vorausgehen, sonst kündigt es nichts an."), ("То́лько включа́ют метроно́м.", "Man schaltet nur das Metronom ein.", "Ohne Futter kann die Verbindung nicht entstehen.")]),
             ("Что происхо́дит по́сле мно́гих повторе́ний?", "Was geschieht nach vielen Wiederholungen?", ("Слюна́ течёт от одного́ метроно́ма.", "Der Speichel fließt allein beim Metronom."), [("Соба́ка засыпа́ет.", "Der Hund schläft ein.", "Davon ist in diesem Versuch nicht die Rede."), ("Слюна́ бо́льше не течёт.", "Es fließt kein Speichel mehr.", "Das Gegenteil: Das Signal löst ihn nun selbst aus.")]),
             ("Что пра́вда о звонке́?", "Was stimmt über die Glocke?", ("Иногда́ он был сигна́лом, но ре́дко.", "Manchmal war sie das Signal, aber selten."), [("Был то́лько звоно́к.", "Es gab nur die Glocke.", "Es gab viele Signale, vor allem das Metronom."), ("Звонка́ никогда́ не́ было.", "Es gab nie eine Glocke.", "So streng stimmt es auch nicht.")]),
         ], ordnen=[3, 5, 6, 7, 9]),
]

REGEL = ("<p><b>по́сле + Genitiv</b> (nach): по́сле сигна́ла, по́сле еды́. <b>когда́ …</b> leitet einen Zeitsatz ein.</p>"
         "<p><b>у него́ течёт слюна́</b> – „bei ihm fließt Speichel“: у + Genitiv.</p>")

UEBUNGEN = [
    dict(id="a3_reihe", titel="Reiz – Futter – Speichel", zeichen="🐕", art="bauen", runde=5, regel=REGEL, aufgaben=[
        dict(ru="Снача́ла стучи́т метроно́м.", de="Zuerst tickt das Metronom.", dazu=["стучу́"], auch=["Метроно́м стучи́т снача́ла.", "Снача́ла метроно́м стучи́т."], erkl="метроно́м ist „er“, also стучи́т."),
        dict(ru="По́сле сигна́ла даю́т еду́.", de="Nach dem Signal gibt es Futter.", dazu=["сигна́л"], auch=["Еду́ даю́т по́сле сигна́ла."], erkl="по́сле verlangt den Genitiv: сигна́л → сигна́ла."),
        dict(ru="Пото́м у соба́ки течёт слюна́.", de="Dann fließt beim Hund der Speichel.", dazu=["соба́ка"], auch=["У соба́ки пото́м течёт слюна́."], erkl="у + Genitiv: соба́ка → соба́ки."),
        dict(ru="Когда́ стучи́т метроно́м, течёт слюна́.", de="Wenn das Metronom tickt, fließt Speichel.", dazu=["по́сле"], erkl="Nach когда́ folgt ein Satz, nach по́сле ein Hauptwort im Genitiv."),
        dict(ru="Соба́ка ждёт еду́ по́сле сигна́ла.", de="Der Hund wartet nach dem Signal auf das Futter.", dazu=["еда́"], auch=["По́сле сигна́ла соба́ка ждёт еду́."], erkl="ждать + Akkusativ: еда́ → еду́."),
    ]),
]
