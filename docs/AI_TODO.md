# AI TODO

Übergabe von AI zu AI. Eine neue Session kann damit ohne Informationsverlust weiterarbeiten. Nur die Hauptsession pflegt diese Datei.

- Jede Information steht an genau einer Stelle. Dauerhafte Regeln stehen in `AI_PROJECT.md`, Architekturentscheide in `docs/AI_Workflow.md`.
- «Aktueller Stand» und «Aktuelle Arbeit» werden ersetzt, nicht ergänzt.
- Erledigtes wandert als eine Zeile in die History. Details stehen in Git.

## Aktueller Stand

Version 0.1.0 ist veröffentlicht, unter «Unreleased» stehen die Korrekturen an den Berechtigungsregeln für PowerShell und Git-Optionen. `claude plugin validate .` besteht. Einziger Produktionscode ist `dump_src.sh`, er hat keine Tests. Die Gradle-Vorlage `skills/init/templates/kotlin_quality.gradle.kts` ist laut CHANGELOG noch nie gelaufen.

Messwerte vom 2026-12-27: Tests 10, alle OK (`python -B -m unittest discover -s tests`), Zeilen- und Zweigabdeckung nicht anwendbar (Entscheid in `AI_PROJECT.md`)

## Aktuelle Arbeit

- Auftrag: keiner offen
- Stand: `/ai:init docs` abgeschlossen, Entscheide in `docs/AI_PROJECT.md` eingetragen
- Nächster Schritt: einen Punkt unter «Offen» wählen

## Offen

- [ ] `dump_src.sh` lässt Dateien mit Umlauten im Namen ohne Meldung aus. Ursache: `git ls-files` gibt solche Pfade quotiert und oktal maskiert aus, danach überspringt `[[ ! -f "$f" ]] && continue` sie still. Ansatz: `git -c core.quotePath=false ls-files`. Zuerst ein Test, der den Fehler zeigt.
- [ ] `/ai:init` in `C:/devl/dias` und `C:/devl/swekt` ausführen
- [ ] Gradle-Vorlage `kotlin_quality.gradle.kts` in einem Kotlin-Projekt ausprobieren

Fragen an mich:

- keine

## Löschliste

Überflüssiges, das auf meine Freigabe wartet.

- keine

## Erkenntnisse

- Die Tests prüfen alle Markdown-Dateien im Repository, auch `docs/AI_*.md`: kein Eszett, jede Erwähnung `ai:<name>` muss existieren, relative Links müssen auflösen.

## History

Neuste Einträge oben.

- 2026-12-27: Entscheide zu Sprache, Abdeckung, Linter, CI und Plugin-Icon in `docs/AI_PROJECT.md` eingetragen
- 2026-12-27: `/ai:init docs`, `docs/AI_PROJECT.md` und `docs/AI_TODO.md` angelegt, Ausgangswerte gemessen
