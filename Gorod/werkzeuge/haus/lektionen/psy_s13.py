"""Spezialkurs S13: Мя́сищев und Карваса́рский – Psychotherapie in Russland (Beratungszimmer). Belege: psychologie/plan.md [20], [21]. Ohne Fallgeschichten und ohne Diagnosehinweise."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="psikholog", stud="klient")
BLICK = dict(portret="portret", kniga="knigi", stul="kreslo")

QUELLEN = [["Wikipedia ru: Мясищев", "https://ru.wikipedia.org/wiki/Мясищев,_Владимир_Николаевич"],
           ["Wikipedia ru: Карвасарский", "https://ru.wikipedia.org/wiki/Карвасарский,_Борис_Дмитриевич"]]

LEKTIONEN = [
    dict(id="psy_s13", ru="Отноше́ния и психотерапи́я", de="Beziehungen und Psychotherapie", zeichen="🪑",
         thema="Mjassischtschews Psychologie der Beziehungen und die Petersburger Schule", quellen=QUELLEN,
         szenen=[
             dict(ru="Влади́мир Никола́евич Мя́сищев разви́л психоло́гию отноше́ний.", de="Wladimir Nikolajewitsch Mjassischtschew entwickelte die Psychologie der Beziehungen.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="По его́ мне́нию, ли́чность – э́то систе́ма отноше́ний.", de="Seiner Ansicht nach ist die Persönlichkeit ein System von Beziehungen.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Отноше́ния к себе́, к други́м лю́дям и к ми́ру.", de="Beziehungen zu sich selbst, zu anderen Menschen und zur Welt.", wer=FIG["prof"]),
             dict(ru="На э́той осно́ве он предложи́л патогенети́ческую психотерапи́ю.", de="Auf dieser Grundlage schlug er die pathogenetische Psychotherapie vor.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Что зна́чит «патогенети́ческая»?", de="Was heißt „pathogenetisch“?", wer=FIG["stud"]),
             dict(ru="Она́ и́щет, отку́да возни́кли тру́дности.", de="Sie sucht, woher die Schwierigkeiten entstanden sind.", wer=FIG["prof"]),
             dict(ru="Бори́с Дми́триевич Карваса́рский продолжа́л э́ту ли́нию в Ленингра́де.", de="Boris Dmitrijewitsch Karwassarski führte diese Linie in Leningrad fort.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Его́ напра́вление называ́ется ли́чностно-ориенти́рованная психотерапи́я.", de="Seine Richtung heißt persönlichkeitsorientierte Psychotherapie.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Пацие́нт и терапе́вт вме́сте обсужда́ют отноше́ния челове́ка.", de="Patient und Therapeut besprechen gemeinsam die Beziehungen des Menschen.", wer=FIG["prof"], blick=BLICK["stul"]),
             dict(ru="Снача́ла ну́жно дове́рие.", de="Zuerst braucht es Vertrauen.", wer=FIG["prof"], blick=BLICK["stul"]),
         ],
         fragen=[
             ("Что тако́е ли́чность по Мя́сищеву?", "Was ist Persönlichkeit nach Mjassischtschew?", ("Систе́ма отноше́ний.", "Ein System von Beziehungen."),
              [("Темпера́мент.", "Das Temperament.", "Er spricht von Beziehungen."), ("Интелле́кт.", "Die Intelligenz.", "Er spricht von Beziehungen.")]),
             ("Что и́щет патогенети́ческая психотерапи́я?", "Was sucht die pathogenetische Psychotherapie?", ("Отку́да возни́кли тру́дности.", "Woher die Schwierigkeiten kommen."),
              [("Где стои́т кре́сло.", "Wo der Sessel steht.", "Es geht um die Entstehung der Probleme."), ("Ско́лько сто́ит сеа́нс.", "Was eine Sitzung kostet.", "Es geht um die Entstehung der Probleme.")]),
             ("Где рабо́тал Карваса́рский?", "Wo arbeitete Karwassarski?", ("В Ленингра́де.", "In Leningrad."),
              [("В Ле́йпциге.", "In Leipzig.", "Leipzig gehört zu Wundt."), ("В Ха́рькове.", "In Charkow.", "In Charkow war Leontjews Gruppe.")]),
         ], ordnen=[1, 2, 4, 7, 10]),
]


def _l(text, de, richtig, erkl, *falsch):
    return dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])


UEBUNGEN = [
    dict(id="psy_s13", titel="Zu wem? Die Präposition к", zeichen="🤝", art="luecke", runde=6,
         regel="<p><b>отноше́ние к</b> + Dativ. <b>обсужда́ть что</b> (Akkusativ). <b>по мне́нию кого́</b> (Genitiv) = nach Ansicht von …</p>",
         aufgaben=[
             _l("Отноше́ние к ….", "Die Beziehung zu sich selbst.", "себе́", "к + Dativ.",
                ("себя́", "sich (Akk./Gen.)", "Nach к steht der Dativ."), ("собо́й", "mit sich", "Das ist der Instrumental.")),
             _l("Отноше́ния к други́м ….", "Beziehungen zu anderen Menschen.", "лю́дям", "к + Dativ Mehrzahl: лю́ди → лю́дям.",
                ("лю́ди", "Menschen", "Nach к steht der Dativ."), ("людьми́", "mit Menschen", "Das ist der Instrumental.")),
             _l("Отноше́ния к ….", "Beziehungen zur Welt.", "ми́ру", "мир → Dativ ми́ру.",
                ("мир", "Welt", "Nach к steht der Dativ."), ("ми́ром", "mit der Welt", "Das ist der Instrumental.")),
             _l("По … Мя́сищева.", "Nach Ansicht Mjassischtschews.", "мне́нию", "по + Dativ: мне́ние → мне́нию.",
                ("мне́ние", "Meinung", "Nach по steht hier der Dativ."), ("мне́ния", "Meinungen", "Das ist Genitiv oder Mehrzahl.")),
             _l("Они́ вме́сте обсужда́ют ….", "Sie besprechen gemeinsam die Beziehungen.", "отноше́ния", "что? Akkusativ Mehrzahl.",
                ("отноше́ниях", "über die Beziehungen", "Ohne о braucht обсужда́ть den Akkusativ."), ("отноше́ниями", "mit den Beziehungen", "Das ist der Instrumental.")),
             _l("Снача́ла ну́жно ….", "Zuerst braucht es Vertrauen.", "дове́рие", "ну́жен, нужна́, ну́жно richtet sich nach dem Gebrauchten; дове́рие ist sächlich, also ну́жно.",
                ("дове́рию", "dem Vertrauen", "Das ist der Dativ."), ("дове́рия", "des Vertrauens", "Hier steht das Gebrauchte im Nominativ.")),
         ]),
]
