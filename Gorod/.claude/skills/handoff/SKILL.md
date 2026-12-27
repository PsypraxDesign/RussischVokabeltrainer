---
name: handoff
description: Übergibt eine Arbeitssitzung an der Gorod-App sauber – überschreibt die sichtbare Übergabedatei HANDOFF.md im Projektordner (stand.md verweist nur darauf), sichert Learnings (Fehlannahmen, Entscheidungen mit Grund, Gescheitertes) als Memory-Notizen und meldet, was noch ungeprüft oder uncommittet ist. Verwenden bei /handoff, bei „Schluss für heute“ / „Stand notieren“ oder wenn der Kontext zu etwa 70–80 % gefüllt ist, statt auf die Auto-Kompaktierung zu warten.
---

# Handoff für Gorod

Ziel: Die nächste Sitzung (oder nach `/clear` diese) startet ohne Verlust. Die Zusammenfassung
liegt **auf der Festplatte**, nicht im Kontextfenster – sichtbar als **`HANDOFF.md` im Projektordner**
(`C:\Users\klaus\Desktop\Russisch\Gorod\HANDOFF.md`), neben `CLAUDE.md`. Festgehalten wird nur, was sich **nicht**
aus Code, `git log`, `CLAUDE.md` oder `MODULE.md` ableiten lässt.

Memory-Ordner: `C:\Users\klaus\.claude\projects\C--Users-klaus-Desktop-Russisch-Gorod\memory\`

## Ablauf

1. **Ist-Zustand erheben (nur lesen):**
   - `git status --short` und `git log --oneline -3` im Projektordner → was ist uncommittet, was ist gepusht?
   - `stand.md` und `MEMORY.md` lesen.
   - Aus der Sitzung zusammentragen: was wurde erledigt, was **geprüft** (Prüfläufe), was **nicht**.
2. **`HANDOFF.md` überschreiben** (nicht anhängen; Datei neu anlegen, wenn sie fehlt), höchstens ~30 Zeilen, Gerüst:
   - `# Übergabe Gorod` + `**Stand TT.MM.JJJJ (Uhrzeit)**` + ein Satz: Git-Stand (Commit-Hash, ob gepusht, ob Änderungen offen).
   - **Erledigt** – kurz, nur das Wesentliche.
   - **Ungeprüft / nicht gelaufen** – ausdrücklich: z. B. `raum_pruefen.js <modul>`,
     `node werkzeuge/grammatik_pruefen.js`, Sprachlehrer-Agent, `woerterbuch.py` / `saetze.py`
     (Inhalt `offen.txt` noch leer?), Test im Browser.
   - **Nächster Schritt** – konkret, mit Ordner/Datei, falls etwas außerhalb von Git liegt
     (z. B. `Gorod_Haus_Baustelle`).
   - **Entscheidungen & Learnings** – die Punkte aus Schritt 3, jeweils mit Grund.
   - **Stolpersteine** – bestehende, noch gültige übernehmen; erledigte streichen; neue ergänzen.
   Datum absolut, nie „gestern“.
   **`stand.md` bleibt als Zeiger:** überschreiben mit Frontmatter (`name: stand`, `type: project`)
   und nur 3–4 Zeilen: Datum, ein Satz Stand, **„Übergabe im Projekt: `HANDOFF.md` lesen“**
   (Der globale Hook zeigt beim Start nur `stand.md` – so findet die neue Sitzung die Datei.)
3. **Learnings ableiten.** Nur Punkte, die in dieser Sitzung **neu** und **nicht ableitbar** waren:
   - Fehlannahme, die sich als falsch erwies (und was stattdessen stimmt),
   - Entscheidung des Nutzers **mit Begründung** (z. B. „Wera hält nach jedem Satz an“),
   - Gescheitertes samt Ursache,
   - eine Stelle, an der man künftig anders vorgehen sollte.
   Höchstens 0–3 Punkte. **Keine** Aufgabenliste, keine Arbeitsschritte, kein Verlauf.
4. **Dauerhafte Learnings zusätzlich ins Memory:** erst in `MEMORY.md` und den vorhandenen Notizen prüfen, ob es das Thema gibt →
   dann **aktualisieren**, sonst neue Datei (`name:` = Dateiname, Typ `feedback` oder `project`,
   mit **Why:** und **How to apply:**) und eine Zeile in `MEMORY.md`. Zeitbezogenes mit absolutem Datum.
5. **Konsistenz prüfen:** Steht der Stand im Kopf von `CLAUDE.md` (Zeile „Stand …“) und stimmt er noch?
   Die `CLAUDE.md` verweist nicht auf `HANDOFF.md` – das genügt über `stand.md`.
   Wenn nicht: nur diese Zeile nachziehen, nichts sonst an der `CLAUDE.md` ändern (sie bleibt kurz).
6. **Abschlussmeldung** an den Nutzer (Deutsch, wenige Zeilen):
   - Pfad von `HANDOFF.md` und eine Zeile Inhalt,
   - welche Learnings gesichert wurden (oder „keine neuen“),
   - **Warnung**, wenn Änderungen uncommittet oder Prüfläufe offen sind,
   - Empfehlung: `/clear` und neu starten; **ein bereits offenes App-Fenster zeigt nach Serverneustart die alte Seite** (F5).

## Regeln

- **Nichts committen oder pushen.** Das macht der Nutzer ausdrücklich selbst anstoßen; der Handoff meldet nur den Stand.
- **Keine Patientendaten** – Gorod ist eine Lern-App, aber die Regel gilt überall.
- `HANDOFF.md` enthält nur Lern-App-Inhalt und liegt im Git-Projekt: Wer committet, nimmt sie mit.
- Nichts löschen, was nicht von dir stammt; `.bak`-Dateien und `daten/spielstand.json` nicht anfassen.
- `kern.css` hat gemischte Zeilenenden – bei jedem Schreiben dort erhalten (hier ohnehin nicht nötig).
- Behauptungen über „fertig/geprüft“ nur, wenn der Prüflauf in dieser Sitzung tatsächlich lief;
  sonst unter **Ungeprüft** aufführen.
- Wenig Text: Der Handoff ist eine Übergabe, kein Protokoll.
