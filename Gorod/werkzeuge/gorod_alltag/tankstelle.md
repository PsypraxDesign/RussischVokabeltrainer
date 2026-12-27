# Mit dem Auto zur Tankstelle (Wunsch des Nutzers vom 26.12.2026, „später“)
Start in der Garage des Wohnhauses (`garazh`), Ziel neues Modul `zapravka` (`in_stadt: false`), Rückfahrt bis in die Garage.
**Anschluss:** Geschichte `motor` in `werkzeuge/haus/garazh.py` (kein Benzin, nur ein Schluck aus dem Kanister) → „Jetzt müssen wir aber wirklich tanken“.

## 1. Die Fahrt (Stufe `poezdka`, neuer Baustein nach dem Muster von `static/bausteine/metro.js`)
- Knopf „Пое́хали!“ am Auto in der Garage. Man sitzt am Steuer (Innenraum: руль, реме́нь, зе́ркало, прибо́ры, навига́тор); das Auto steht, die Straße zieht vorbei (wie Station und Tunnel in der Metro).
- Abfahrt als Reihenfolge: сесть за руль → пристегну́ться → завести́ мото́р → вы́ехать из гаража́.
- Navi spricht Anweisungen, an jeder Kreuzung wählt man nach Gehör: напра́во / нале́во / пря́мо, разверни́тесь, че́рез две́сти ме́тров. Falsch abgebogen: „Маршру́т перестро́ен“, es geht trotzdem zum Ziel (niemand soll suchen müssen).
- Ampel und Schilder antippbar (кра́сный/жёлтый/зелёный, стоп, пешехо́дный перехо́д, 60).
- Grammatik: Bewegungsverben mit Präfix (вы́ехать, пое́хать, дое́хать до + Gen., заезжа́ть/зае́хать на запра́вку, прие́хать), куда́? на запра́вку (Akk.) – где? на запра́вке (Präp.).

## 2. Die Tankstelle (`zapravka`, 3D-Raum aus Blender)
- Zapfsäulen mit Dach, Preistafel, Luft/Wasser, Scheibenwischeimer, Waschanlage (von außen), Shop mit Kasse, Kaffeeautomat, Snacks; das blaue Auto aus der Garage steht an der Säule (Modellteil wiederverwenden).
- Geschichten: „По́лный бак!“; „Welche Säule?“ (Ordnungszahlen: тре́тья коло́нка); „Kaffee für unterwegs“.
- Übungen: an der Kasse („Тре́тья коло́нка, два́дцать ли́тров, пожа́луйста“; ли́тр/ли́тра/ли́тров), Zapfen in der richtigen Reihenfolge, Warnlampen verstehen, Reifen/Öl prüfen.
- Vor dem Bau belegen: übliche Sorten (АИ-92, АИ-95, ДТ) und Ablauf (häufig erst zahlen, dann tanken; Tankwart). Marke und Preise erfunden, Preise als Übungswerte kennzeichnen.

## 3. Später leicht erweiterbar
Mit demselben Fahr-Baustein: Datsche; Geländewagen der „Geheimen Mission“ Murmansk (`werkzeuge/murmansk/plan.md`) – Baustein deshalb mit austauschbarer Landschaft und Strecke bauen.

## Quellen (nachgesehen 27.12.2026)
- Kraftstoffsorten АИ-80, АИ-92, АИ-95, АИ-98 nach ГОСТ 32513-2013, Diesel «ДТ»: https://www.tbank.ru/gorod/blog/beginner-refuel/
- Ablauf: an die Säule fahren, Motor aus, Säulennummer an der Kasse nennen und (meist vorab) bezahlen, Zapfpistole einsetzen, danach zurückhängen; an manchen Tankstellen tankt ein «запра́вщик»: https://www.autonews.ru/news/6a72e90b9a794749a283db19
- Preise (61,50 / 66,90 / 74,30 ₽) und Aufschriften sind erfundene Übungswerte, keine Marke.
