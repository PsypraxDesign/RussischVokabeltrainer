# Stufe „Aufzug“ (static/bausteine/aufzug.js): Was liegt auf welcher Etage? Russische Zählung, 1 = Erdgeschoss. Die Verteilung ist erfunden.
# n, Name auf dem Schild, Zeichen, Farbe des Schildes, Satzanfang (… на пя́том этаже́.), Deutsch
E = [
 (2, "Библиоте́ка", "📚", "#7a3b32", "Библиоте́ка", "Die Bibliothek"),
 (3, "Столо́вая", "🍲", "#3d7a3a", "Столо́вая", "Die Mensa"),
 (4, "Филологи́ческий факульте́т", "✒️", "#5b3f8c", "Филологи́ческий факульте́т", "Die Philologische Fakultät"),
 (5, "Истори́ческий факульте́т", "🏺", "#8a5a2a", "Истори́ческий факульте́т", "Die Historische Fakultät"),
 (6, "Хими́ческий факульте́т", "⚗️", "#1f7a78", "Хими́ческий факульте́т", "Die Chemische Fakultät"),
 (7, "Физи́ческий факульте́т", "⚛️", "#2c5f9c", "Физи́ческий факульте́т", "Die Physikalische Fakultät"),
 (8, "Биологи́ческий факульте́т", "🌿", "#4a7a2c", "Биологи́ческий факульте́т", "Die Biologische Fakultät"),
 (9, "Математи́ческий факульте́т", "📐", "#30407a", "Математи́ческий факульте́т", "Die Mathematische Fakultät"),
 (10, "Географи́ческий факульте́т", "🌍", "#2f6f5a", "Географи́ческий факульте́т", "Die Geografische Fakultät"),
 (11, "Декана́т", "🗂️", "#6a4a5a", "Декана́т", "Das Dekanat"),
 (12, "Музе́й", "🏛️", "#8c6a1e", "Музе́й университе́та", "Das Universitätsmuseum"),
 (13, "Психологи́ческий факульте́т", "🧠", "#7a2f6a", "Психологи́ческий факульте́т", "Die Psychologische Fakultät"),
]
# Stockwerke mit eigenem Modul: dort hält der Aufzug und man kann aussteigen. (Spielwelt – wo die echte Fakultät sitzt, sagt die App nicht.)
MODULE = {13: "psikhfak"}
BLOCK = dict(
    haus="МГУ", stockwerke=13, verb="нахо́дится", verb_de="ist",
    ziele=[dict(n=n, schild=s.replace("\u0301", ""), schild_de=de, zeichen=z, farbe=f, ru=ru, de=de, **({"modul": MODULE[n]} if n in MODULE else {})) for n, s, z, f, ru, de in E],
    falle=dict(frage="Professor {name} arbeitet {ort}.", loesung="Он рабо́тает", loesung_de="Er arbeitet"),
)
