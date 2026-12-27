---
name: implement
description: Setzt eine Aufgabe um, mit Tests, Messung der Abdeckung, Dokumentation und unabhängigem Review
argument-hint: "<Aufgabe oder Pfad zur Spezifikation>"
disable-model-invocation: true
---
Aufgabe: $ARGUMENTS

Du koordinierst, prüfst selbst und berichtest. Wartet ein Agent im Hintergrund, setzt Du erst nach seinem Ergebnis fort.

## Vorbereitung

1. Lies `AI_PROJECT.md`, `AI_TODO.md` und die Spezifikation. Bestimme die Repositories und bei mehreren die Reihenfolge.
2. Stufe die Aufgabe als klein oder normal ein. Normal ohne freigegebene Spezifikation: Halte an und schlage `/ai:spec` vor.
3. Führe in jedem Repository `git status` aus. Fremde offene Änderungen nennst Du, bevor Du weitermachst.
4. Führe die Prüfbefehle aus und halte die Ausgangswerte fest. Ist der Ausgangsstand rot, melde es und warte.
5. Trage die Aufgabe in `AI_TODO.md` als aktuelle Arbeit ein.

## Umsetzung pro Repository

6. **`ai:developer`:** Aufgabe, Akzeptanzkriterien, Repository, Pfade.
7. **Prüfen:** Führe Build und Tests selbst aus. Rot geht mit der Ausgabe zurück an `ai:developer`.
8. **`ai:test-engineer`** (nur normal, oder wenn das Abdeckungsziel verfehlt ist): Spezifikation, geänderte Dateien, Bericht zur Abdeckung. Die Begründungen des `ai:developer` gibst Du nicht weiter. Gefundene Fehler gehen an `ai:developer`.
9. **`ai:doc-writer`:** Aufgabe, Diff, geänderte Dateien. Bei kleinen Aufgaben ohne sichtbare Wirkung suchst Du die betroffenen Stellen selbst.
10. **Alle Prüfbefehle** aus `AI_PROJECT.md`: Build, Tests, Abdeckung, Linter, API-Dokumentation. Hängt ein anderes Repository davon ab, prüfst Du es gegen den lokalen Stand.

## Review

11. Lege die Diffs in `build/review/` ab, sonst in einem anderen ignorierten Verzeichnis. Neue Dateien nimmst Du mit `git add -N <Dateien>` auf, dann `git diff HEAD`.
12. **`ai:reviewer`:** Aufgabe, Akzeptanzkriterien, Pfade der Diffs, Ergebnisse der Prüfbefehle. Keine Begründungen der anderen Agents.
13. Prüfe jeden Befund am Code. Bestätigte gehen an den zuständigen Agent, danach wiederholst Du die Schritte 10 bis 12. Fragen stellst Du mir.

**Höchstens drei Runden** pro Repository, rote Prüfungen aus Schritt 7 und 10 zählen mit. Bringt eine Runde keinen Fortschritt, brichst Du früher ab und legst mir die Lage mit Varianten vor.

## Abschluss

14. Lege mir die Löschliste vor: Pfad, Grund, Beleg. Nach meiner Freigabe löschst Du und wiederholst Schritt 10. Ohne Antwort kommt sie in `AI_TODO.md`.
15. Ergänze in der Spezifikation die Testnamen pro Akzeptanzkriterium und setze den Status auf `Umgesetzt`.
16. Führe `AI_TODO.md` nach.
17. Prüfe die Definition of Done und berichte nach Abschnitt 10 der `AI_Instructions.md`.
