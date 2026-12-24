# Wörter der Metro: Zug, Wagen von innen, Station (jedes bekommt `hs-<id>` im Raum und im Ersatzbild).
# (id, Russisch, Deutsch, Genus, Beispielsatz, Satz auf Deutsch, Hinweis)
# Die ids hängen an den Klickflächen in module/metro/raum3d.js.
W = [
 ("poezd", "по́езд", "der Zug", "m", "По́езд прибыва́ет на ста́нцию.", "Der Zug fährt in die Station ein.",
  "wohin? → Akkusativ: на ста́нцию – in die Station (Endung -ию); Mehrzahl: поезда́ (Betonung am Ende)"),
 ("vagon", "ваго́н", "der Wagen", "m", "Мы сиди́м в пе́рвом ваго́не.", "Wir sitzen im ersten Wagen.",
  "wo? → Präpositiv: в ваго́не – im Wagen (Endung -е); wohin? → Akkusativ: войти́ в ваго́н – in den Wagen einsteigen"),
 ("dver", "дверь", "die Tür", "f", "Осторо́жно, две́ри закрыва́ются!", "Vorsicht, die Türen schließen!",
  "две́ри – Mehrzahl; закрыва́ться – sich schließen; дверь ist weiblich, obwohl es auf -ь endet: э́та дверь"),
 ("okno", "окно́", "das Fenster", "n", "Я смотрю́ в окно́.", "Ich schaue aus dem Fenster.",
  "wohin? → Akkusativ: смотре́ть в окно́ – aus dem Fenster schauen (wörtlich „in das Fenster“; sächlich, Form wie im Nominativ); Mehrzahl: о́кна"),
 ("sidenye", "сиде́нье", "der Sitz", "n", "Э́то сиде́нье свобо́дно?", "Ist dieser Sitz frei?",
  "свобо́дно – frei (Kurzform, sächlich wie сиде́нье); im Alltag fragt man auch: Здесь свобо́дно? – wer einen Platz anbietet, sagt: Сади́тесь, пожа́луйста! – Setzen Sie sich bitte!"),
 ("poruchen", "по́ручень", "die Haltestange", "m", "Держи́тесь за по́ручень!", "Halten Sie sich an der Haltestange fest!",
  "woran festhalten? → за + Akkusativ: держа́ться за по́ручень (männliche Sache: Form wie im Nominativ); Mehrzahl: по́ручни (das е fällt aus)"),
 ("skhema", "схе́ма ли́нии", "der Linienplan", "f", "На схе́ме ли́нии пять ста́нций.", "Auf dem Linienplan sind fünf Stationen.",
  "wo? → Präpositiv: на схе́ме – auf dem Plan (Endung -е); wessen? → Genitiv: ли́нии – der Linie (Endung -ии); nach пять → Genitiv Mehrzahl: ста́нций"),
 ("nazvanie", "назва́ние ста́нции", "der Stationsname", "n", "Я чита́ю назва́ние ста́нции.", "Ich lese den Stationsnamen.",
  "wessen? → Genitiv: ста́нции (Endung -ии), wörtlich „der Name der Station“; назва́ние – der Name von Dingen und Orten, bei Menschen: и́мя"),
 ("eskalator", "эскала́тор", "die Rolltreppe", "m", "На эскала́торе сто́йте спра́ва!", "Stehen Sie auf der Rolltreppe rechts!",
  "wo? → Präpositiv: на эскала́торе – auf der Rolltreppe (Endung -е); in Moskau gilt: сто́йте спра́ва, проходи́те сле́ва – rechts stehen, links gehen"),
 ("vykhod", "вы́ход", "der Ausgang", "m", "Где вы́ход в го́род?", "Wo geht es hinaus in die Stadt?",
  "wohin? → Akkusativ: вы́ход в го́род – Ausgang zur Straße (wörtlich „in die Stadt“); Gegenteil: вход – der Eingang"),
 ("tonnel", "тонне́ль", "der Tunnel", "m", "По́езд е́дет по тонне́лю.", "Der Zug fährt durch den Tunnel.",
  "wo entlang? → по + Dativ: по тонне́лю – durch den Tunnel (Endung -ю); тонне́ль ist männlich, man hört auch тунне́ль"),
 ("relsy", "ре́льсы", "die Schienen", "pl", "По́езд е́дет по ре́льсам.", "Der Zug fährt auf Schienen.",
  "wo entlang? → по + Dativ: по ре́льсам – auf den Schienen (Mehrzahl, Endung -ам); eine Schiene: рельс"),
 ("lampa", "ла́мпа", "die Lampe", "f", "Ла́мпы горя́т весь день.", "Die Lampen brennen den ganzen Tag.",
  "горе́ть – brennen, leuchten: ла́мпа гори́т, ла́мпы горя́т; wie lange? → Akkusativ: весь день – den ganzen Tag"),
 ("skameyka", "скаме́йка", "die Bank", "f", "Дава́й ся́дем на скаме́йку.", "Komm, wir setzen uns auf die Bank.",
  "wohin? → Akkusativ: сесть на скаме́йку – sich auf die Bank setzen (Endung -у); wo? → Präpositiv: сиде́ть на скаме́йке – auf der Bank sitzen"),
 ("passazhir", "пассажи́р", "der Fahrgast", "m", "Пассажи́ры ждут по́езд.", "Die Fahrgäste warten auf den Zug.",
  "auf wen oder was? → ждать mit Akkusativ, ohne Präposition: ждать по́езд – auf den Zug warten; eine Frau: пассажи́рка"),
 ("chasy", "часы́", "die Uhr", "pl", "Часы́ пока́зывают вре́мя.", "Die Uhr zeigt die Zeit an.",
  "часы́ gibt es nur in der Mehrzahl: часы́ пока́зывают; in der Moskauer Metro zeigt sie auch, wie lange der letzte Zug schon weg ist"),
]
BLOCK = [dict(id=i, ru=ru, de=de, genus=g, hotspot="hs-" + i, satz=satz, satz_de=satz_de, hinweis=h)
         for i, ru, de, g, satz, satz_de, h in W]
for w in BLOCK:                         # Russisch nur Mehrzahl, Deutsch Einzahl: für „Wo ist …?“
    if w["id"] == "chasy":
        w["de_zahl"] = "sg"
