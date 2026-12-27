---
name: init
description: Richtet ein Projekt für den AI-Workflow ein oder stellt ein älteres Setup darauf um
argument-hint: "[docs|local_storage]"
disable-model-invocation: true
---
Gewünschter Ort der AI-Dateien: $ARGUMENTS

Du änderst in diesem Ablauf nur Konfiguration und Dokumentation, keinen Quellcode und keine Tests. Vorlagen liegen in `${CLAUDE_SKILL_DIR}/templates/`.

1. **Bestand aufnehmen.** Lies `AGENTS.md`, `CLAUDE.md`, `README.md`, Build-Dateien, `.claude/`, `docs/AI_*` und `local_storage/AI_*`. Führe `git status` aus.
2. **Ort bestimmen.** Verwende den Ort bestehender AI-Dateien, sonst die Angabe oben, sonst frage mich.
3. **`AI_PROJECT.md` anlegen.** Fülle die Vorlage aus dem, was Du im Projekt belegen kannst. Führe jeden Prüfbefehl einmal aus und trage nur ein, was funktioniert. Unbekanntes bleibt `TODO(verify)`.
4. **`AI_TODO.md` anlegen oder umstellen.** Behalte Stand, Offenes, Projektregeln und History. Verschiebe Profil und dauerhafte Projektregeln nach `AI_PROJECT.md`.
5. **Älteres Setup erkennen.** Liste mir auf und lösche erst nach meiner Freigabe:
   - `AI_Instruktion.md` im Projekt (Name im alten Setup): ist durch die globale `AI_Instructions.md` ersetzt. Zeige zuerst, welche projektspezifischen Regeln darin stehen, und übernimm sie nach `AI_PROJECT.md`.
   - Agents und Skills in `.claude/` aus einem früheren Setup, zum Beispiel `developer`, `reviewer` oder `/implement`: Die globalen heissen `ai:developer`, `ai:reviewer` und `/ai:implement`. Beide wären gleichzeitig vorhanden.
   - ältere Workflow-Dokumente
6. **Qualitätswerkzeuge vergleichen.** Fehlen Abdeckung, Linter, API-Dokumentation oder CI, schlage die Ergänzung vor. Für Kotlin dient `kotlin_quality.gradle.kts` als Ausgangspunkt. Build-Dateien änderst Du erst nach meiner Freigabe.
7. **Ausgangswerte messen:** Tests, Zeilen- und Zweigabdeckung. Trage sie mit Datum in `AI_TODO.md` ein.
8. **Berichte:** angelegte Dateien, Ausgangswerte, Löschliste, fehlende Werkzeuge, offene Fragen.

`AGENTS.md` und `CLAUDE.md` änderst Du nur nach Rückfrage. Liegen die AI-Dateien in `local_storage/`, erwähnst Du sie in keiner committeten Datei.
