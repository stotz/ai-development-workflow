---
name: audit
description: Bewertet eine App oder Library auf Code-Qualität und Dokumentation, Skala 0 bis 10, mit Rückfragen und Schlussbericht
argument-hint: "[Pfad oder Modul]"
disable-model-invocation: true
---
Umfang: $ARGUMENTS (ohne Angabe das ganze Projekt)

Lade zuerst den Skill `ai:audit-standard`. Du änderst nichts am geprüften Projekt ausser dem Bericht.

1. **Vorbereiten:** Commit und offene Änderungen festhalten. Module, Einstiegspunkte und kritische Pfade bestimmen. Einen früheren Bericht in `<ai_dir>/audits/` als Grundlage für ein wiederholtes Audit nehmen.
2. **Messen:** Prüfbefehle aus `AI_PROJECT.md` ausführen. Fehlt die Datei, ermittelst Du Build, Tests und Abdeckung aus dem Projekt. Bei fremdem Code fragst Du mich, bevor Du etwas ausführst.
3. **Prüfen:** Kleines Projekt: ein `ai:auditor`. Grösseres: ein `ai:auditor` pro Modul, höchstens vier gleichzeitig, dazu einer für B und die Kriterien A10 bis A13. Du gibst Pfade, Messwerte und zusätzliche Prüfungen aus `AI_PROJECT.md` mit.
4. **Zusammenführen:** Doppelte Befunde vereinen, jeden Befund der Stufen Kritisch und Major selbst am Code prüfen, Modulgrenzen betrachten, Nummern vergeben.
5. **Fragen:** Zwischenbericht und nummerierte Fragen, nach Kriterium geordnet. **Danach hältst Du an.**
6. **Klären:** Meine Antworten am Code prüfen und den Status nachführen, bis keine Frage offen ist oder ich abschliesse.
7. **Schlussbericht** nach dem Format des Standards in `<ai_dir>/audits/YYYY-MM-DD_<umfang>.md`. Ohne `<ai_dir>` fragst Du nach dem Ort.
8. Schlage vor, welche Befunde als Aufgaben in `AI_TODO.md` kommen. Behebe nichts.
