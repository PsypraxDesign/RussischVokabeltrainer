"""Spezialkurs S7: Серге́й Рубинште́йн – Einheit von Bewusstsein und Tätigkeit (Seminarraum). Belege: psychologie/plan.md [10] und Nachträge (БРЭ). Das Jahr des Staatspreises ist in den Quellen uneinheitlich und bleibt weg."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(portret="plakat", kniga="kniga", doska="doska")

QUELLEN = [["БРЭ: Рубинштейн", "https://bigenc.ru/c/rubinshtein-sergei-leonidovich-c64ee8"],
           ["Wikipedia ru: Рубинштейн", "https://ru.wikipedia.org/wiki/Рубинштейн,_Сергей_Леонидович"]]

LEKTIONEN = [
    dict(id="psy_s7", ru="Рубинште́йн: созна́ние и де́ятельность", de="Rubinstein: Bewusstsein und Tätigkeit", zeichen="📘",
         thema="Ein großes Lehrbuch – und ein Sturz in der Kampagne gegen „Kosmopoliten“", quellen=QUELLEN,
         szenen=[
             dict(ru="Серге́й Леони́дович Рубинште́йн роди́лся в 1889 году́.", de="Sergei Leonidowitsch Rubinstein wurde 1889 geboren.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Он был психо́логом и фило́софом.", de="Er war Psychologe und Philosoph.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Его́ гла́вный при́нцип – еди́нство созна́ния и де́ятельности.", de="Sein Hauptprinzip ist die Einheit von Bewusstsein und Tätigkeit.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="Что э́то зна́чит?", de="Was bedeutet das?", wer=FIG["stud"]),
             dict(ru="Созна́ние проявля́ется в де́ятельности и формиру́ется в ней.", de="Das Bewusstsein zeigt sich in der Tätigkeit und bildet sich in ihr.", wer=FIG["prof"], blick=BLICK["doska"]),
             dict(ru="В 1940 году́ вы́шла его́ кни́га «Осно́вы о́бщей психоло́гии».", de="1940 erschien sein Buch „Grundlagen der allgemeinen Psychologie“.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="За э́ту кни́гу он получи́л Ста́линскую пре́мию.", de="Für dieses Buch erhielt er den Stalinpreis.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Но в конце́ сороковы́х годо́в начала́сь кампа́ния про́тив «космополи́тов».", de="Aber Ende der vierziger Jahre begann die Kampagne gegen „Kosmopoliten“.", wer=FIG["prof"]),
             dict(ru="В э́той кампа́нии бы́ло мно́го антисемити́зма.", de="In dieser Kampagne steckte viel Antisemitismus.", wer=FIG["prof"]),
             dict(ru="Рубинште́йна сня́ли с ва́жных до́лжностей.", de="Rubinstein wurde wichtiger Ämter enthoben.", wer=FIG["prof"], blick=BLICK["portret"]),
         ],
         fragen=[
             ("Како́й при́нцип у Рубинште́йна?", "Welches Prinzip hat Rubinstein?", ("Еди́нство созна́ния и де́ятельности.", "Einheit von Bewusstsein und Tätigkeit."),
              [("Психоло́гия без созна́ния.", "Psychologie ohne Bewusstsein.", "Das Bewusstsein steht gerade im Mittelpunkt."), ("Созна́ние без де́йствия.", "Bewusstsein ohne Handeln.", "Bei ihm gehören beide zusammen.")]),
             ("За что он получи́л пре́мию?", "Wofür erhielt er den Preis?", ("За кни́гу.", "Für das Buch."),
              [("За карти́ну.", "Für ein Gemälde.", "Er war Wissenschaftler."), ("За о́пыты с соба́ками.", "Für Hundeversuche.", "Die Hundeversuche gehören zu Pawlow.")]),
             ("Что случи́лось в конце́ сороковы́х годо́в?", "Was geschah Ende der vierziger Jahre?", ("Его́ сня́ли с до́лжностей.", "Man enthob ihn seiner Ämter."),
              [("Он стал дека́ном.", "Er wurde Dekan.", "Er verlor Ämter."), ("Он уе́хал в Пари́ж.", "Er zog nach Paris.", "Davon ist nicht die Rede.")]),
         ], ordnen=[1, 3, 6, 8, 10]),
]


def _l(text, de, richtig, erkl, *falsch):
    return dict(text=text, de=de, richtig=dict(text=richtig, erkl=erkl), falsch=[dict(text=a, de=b, hinweis=c) for a, b, c in falsch])


UEBUNGEN = [
    dict(id="psy_s7", titel="Man tat es: сня́ли", zeichen="🗂️", art="luecke", runde=6,
         regel="<p>Ohne Subjekt in der 3. Person Mehrzahl = „man“: Его́ <b>сня́ли</b> (man enthob ihn). Die Person steht im Akkusativ.</p>",
         aufgaben=[
             _l("Рубинште́йна … с до́лжности.", "Rubinstein wurde seines Amtes enthoben.", "сня́ли", "Unbestimmtes „man“: 3. Person Mehrzahl.",
                ("снял", "er nahm ab", "Dann wäre Rubinstein selbst der Handelnde."), ("сня́тый", "abgenommen", "Ein Partizip allein bildet keinen Satz.")),
             _l("… сня́ли с до́лжности.", "Man enthob ihn des Amtes.", "Его́", "Wen? Akkusativ.",
                ("Он", "er", "он wäre Subjekt; hier ist „man“ das Subjekt."), ("Ему́", "ihm", "снять кого́: Akkusativ.")),
             _l("Он получи́л пре́мию за ….", "Er erhielt den Preis für das Buch.", "кни́гу", "за + Akkusativ: wofür?",
                ("кни́ге", "dem Buch", "за verlangt hier den Akkusativ."), ("кни́гой", "mit dem Buch", "за кни́гой hieße „nach dem Buch / hinter dem Buch“.")),
             _l("Кампа́ния про́тив «….»", "Die Kampagne gegen „Kosmopoliten“.", "космополи́тов", "про́тив + Genitiv.",
                ("космополи́ты", "Kosmopoliten", "Nach про́тив steht der Genitiv."), ("космополи́там", "den Kosmopoliten", "Das ist der Dativ.")),
             _l("Созна́ние формиру́ется в ….", "Das Bewusstsein bildet sich in der Tätigkeit.", "де́ятельности", "в + Präpositiv; weibliche Wörter auf -ь: -и.",
                ("де́ятельность", "die Tätigkeit", "Wo? Präpositiv."), ("де́ятельностью", "durch die Tätigkeit", "в + Instrumental gibt es nicht.")),
             _l("В конце́ … годо́в.", "Ende der vierziger Jahre.", "сороковы́х", "Genitiv Mehrzahl: сороковы́х годо́в.",
                ("сороковы́е", "die vierziger", "Nach в конце́ steht der Genitiv."), ("со́рок", "vierzig", "со́рок ist die Grundzahl; für ein Jahrzehnt steht die Ordnungszahl.")),
         ]),
]
