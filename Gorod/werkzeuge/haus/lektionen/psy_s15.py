"""Spezialkurs S15: Гео́ргий Челпа́нов und sein Institut (Galerie). Belege: psychologie/plan.md [15] und Nachträge (psyjournals.ru)."""

# Platzhalter – der Raumbau trägt hier seine Figuren- und Wort-IDs ein
FIG = dict(prof="professor", stud="studentka")
BLICK = dict(portret="p_chelpanov", kniga="kniga", vremya="lenta")

QUELLEN = [["Wikipedia ru: Челпанов", "https://ru.wikipedia.org/wiki/Челпанов,_Георгий_Иванович"],
           ["psyjournals.ru: Psychologisches Institut", "https://psyjournals.ru:443/journals/bppe/archive/2012_n4/bppe_2012_n4_pirao.pdf"]]

LEKTIONEN = [
    dict(id="psy_s15", ru="Челпа́нов и институ́т", de="Tschelpanow und das Institut", zeichen="🏛️",
         thema="Der Gründer des Moskauer Psychologischen Instituts und seine Absetzung", quellen=QUELLEN,
         szenen=[
             dict(ru="Гео́ргий Ива́нович Челпа́нов был фило́софом и психо́логом.", de="Georgi Iwanowitsch Tschelpanow war Philosoph und Psychologe.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Он хоте́л, что́бы психоло́гия ста́ла эксперимента́льной нау́кой.", de="Er wollte, dass die Psychologie eine experimentelle Wissenschaft wird.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="В Москве́ он со́здал Психологи́ческий институ́т при университе́те.", de="In Moskau gründete er das Psychologische Institut an der Universität.", wer=FIG["prof"], blick=BLICK["portret"]),
             dict(ru="Купе́ц Серге́й Щу́кин дал де́ньги на э́тот институ́т.", de="Der Kaufmann Sergei Schtschukin gab Geld für dieses Institut.", wer=FIG["prof"], blick=BLICK["kniga"]),
             dict(ru="Заня́тия начали́сь в 1912 году́.", de="Der Unterricht begann 1912.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="Торже́ственное откры́тие бы́ло в 1914 году́.", de="Die feierliche Eröffnung war 1914.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="Институ́т рабо́тает до сих по́р.", de="Das Institut arbeitet bis heute.", wer=FIG["prof"]),
             dict(ru="Зна́чит, Челпа́нов руководи́л им всю жизнь?", de="Dann leitete Tschelpanow es sein Leben lang?", wer=FIG["stud"]),
             dict(ru="Нет. В 1923 году́ его́ сня́ли и уво́лили из университе́та.", de="Nein. 1923 wurde er abgesetzt und aus der Universität entlassen.", wer=FIG["prof"], blick=BLICK["vremya"]),
             dict(ru="По́сле э́того институ́том руководи́ли други́е.", de="Danach leiteten andere das Institut.", wer=FIG["prof"]),
         ],
         fragen=[
             ("Что со́здал Челпа́нов?", "Was gründete Tschelpanow?", ("Психологи́ческий институ́т.", "Das Psychologische Institut."),
              [("Теа́тр.", "Ein Theater.", "Er war Psychologe."), ("Медици́нскую акаде́мию.", "Eine medizinische Akademie.", "Es ging um Psychologie.")]),
             ("Кто дал де́ньги?", "Wer gab das Geld?", ("Щу́кин.", "Schtschukin."),
              [("Вундт.", "Wundt.", "Wundt lebte in Leipzig."), ("Фре́йд.", "Freud.", "Freud war kein Geldgeber dieses Instituts.")]),
             ("Что случи́лось в 1923 году́?", "Was geschah 1923?", ("Челпа́нова уво́лили.", "Tschelpanow wurde entlassen."),
              [("Институ́т то́лько откры́ли.", "Das Institut wurde erst eröffnet.", "Eröffnet wurde schon 1914."), ("Институ́т сгоре́л.", "Das Institut brannte ab.", "Davon ist nicht die Rede.")]),
         ], ordnen=[1, 3, 5, 6, 9]),
]


UEBUNGEN = [
    dict(id="psy_s15", titel="Wann war das?", zeichen="📅", art="paare", runde=4,
         regel="<p>Jahreszahl: <b>в … году́</b>. <b>до сих по́р</b> = bis heute, <b>по́сле э́того</b> = danach.</p>",
         aufgaben=[
             dict(titel="Jahr und Ereignis", paare=[["1912 год", "Unterrichtsbeginn"], ["1914 год", "feierliche Eröffnung"], ["1923 год", "Tschelpanow wird entlassen"], ["до сих по́р", "bis heute"]]),
             dict(titel="Wendungen", paare=[["по́сле э́того", "danach"], ["снача́ла", "zuerst"], ["пото́м", "dann"], ["всю жизнь", "das ganze Leben"]]),
         ]),
]
