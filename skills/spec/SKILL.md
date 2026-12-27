---
name: spec
description: Erarbeitet eine Spezifikation mit prüfbaren Akzeptanzkriterien und legt sie zur Freigabe vor
argument-hint: "<Anforderung>"
disable-model-invocation: true
---
Anforderung: $ARGUMENTS

Du schreibst in diesem Ablauf keinen Code.

1. Lies `AI_PROJECT.md` und `AI_TODO.md`. Bestimme die betroffenen Repositories.
2. Ist die Anforderung mehrdeutig, frage mich zuerst: gesammelt, nummeriert, mit Vorschlag.
3. Delegiere an den Agent `ai:analyst` mit Anforderung, Antworten und Repositories.
4. Prüfe das Ergebnis stichprobenweise am Code. Stelle mir seine offenen Fragen.
5. Schreibe `<ai_dir>/spec_<topic>.md` nach `${CLAUDE_SKILL_DIR}/templates/spec.md`, Status `Entwurf`. Bei mehreren Repositories liegt sie im führenden. Enthält sie ein Diagramm, lädst Du zuerst den Skill `ai:doku-standard`.
6. Lege mir vor: Akzeptanzkriterien, Lösung, Alternativen, Risiken. Frage nach der Freigabe.
7. Nach meiner Freigabe setzt Du den Status auf `Freigegeben` mit Datum, trägst die Aufgabe in `AI_TODO.md` ein und nennst den nächsten Schritt: `/ai:implement <Pfad>`.
