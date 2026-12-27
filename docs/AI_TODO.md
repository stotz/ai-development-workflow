# AI TODO

Übergabe von AI zu AI. Eine neue Session kann damit ohne Informationsverlust weiterarbeiten. Nur die Hauptsession pflegt diese Datei.

- Jede Information steht an genau einer Stelle. Dauerhafte Regeln stehen in `AI_PROJECT.md`, Architekturentscheide in `docs/AI_Workflow.md`.
- «Aktueller Stand» und «Aktuelle Arbeit» werden ersetzt, nicht ergänzt.
- Erledigtes wandert als eine Zeile in die History. Details stehen in Git.

## Aktueller Stand

Version 0.1.0 ist veröffentlicht, unter «Unreleased» stehen die Korrekturen an den Berechtigungsregeln für PowerShell und Git-Optionen. `claude plugin validate .` besteht. Einziger Produktionscode ist `dump_src.sh`, seine Verhaltenstests stehen in `tests/test_dump_src.py`. Unter «Unreleased» steht zusätzlich der Fix für Pfade mit Nicht-ASCII-Zeichen in `dump_src.sh`. Die Gradle-Vorlage `skills/init/templates/kotlin_quality.gradle.kts` ist laut CHANGELOG noch nie gelaufen. `claude plugin validate .` gibt neben `ICON_MISSING` einen Hinweis aus, dass im README eine Installationszeile fehlt; das ändert das Ergebnis nicht.

Messwerte vom 2026-12-27: Tests 23, alle OK, 0 übersprungen (`python -B -m unittest discover -s tests`, unter Windows auch mit PATH ohne `<Git>\usr\bin`), Zeilen- und Zweigabdeckung nicht anwendbar (Entscheid in `AI_PROJECT.md`)

## Aktuelle Arbeit

- Auftrag: keiner offen
- Stand: Fix für Umlaute in `dump_src.sh` umgesetzt, drei Review-Runden, keine offenen Befunde Kritisch oder Major, uncommittet
- Nächster Schritt: Commit durch mich, danach CI-Lauf unter Linux beobachten (Tests dort nie ausgeführt)

## Offen

- [ ] `dump_src.sh` verarbeitet Pfade mit Backslash oder Zeilenumbruch nicht durchgehend: `git ls-files -z` liest sie roh ein, Sortierung, Dateiliste und `tar --files-from` trennen aber mit Zeilenumbruch, und tar löst Escapes auf. Erwartet: Im Archivlauf meldet tar fehlende Namen und endet mit Status 2, das unvollständige Archiv bleibt liegen; `--dry-run` listet falsch getrennte Namen ohne Fehler. Bei `\\` im Pfad kann tar einen anderen, existierenden Pfad treffen. Verhalten nicht ausgeführt. Ansatz: durchgehend NUL (`sort -z`, `tar --null --verbatim-files-from`).
- [ ] `tests/test_dump_src.py`: Der Name `test_isolated_env_keeps_lowercase_git_names_on_posix` ist seit dem Entfernen von `windows=` nicht mehr an POSIX gebunden. Umbenennen, keine Fehlerwirkung.
- [ ] `tests/test_dump_src.py`, Hinweise aus dem Review ohne Fehlerwirkung: `test_unavailable_fails_on_ci_with_same_reason` prüft nur, dass «bzip2» im Text steht, nicht die Gleichheit mit dem Skip-Grund; kein Test prüft direkt, dass `prepare_environment` `unavailable(...)` auslöst; `with_tool_dir` setzt `PATH` in `env` voraus (im Docstring dokumentiert).
- [ ] `/ai:init` in `C:/devl/dias` und `C:/devl/swekt` ausführen
- [ ] Gradle-Vorlage `kotlin_quality.gradle.kts` in einem Kotlin-Projekt ausprobieren

Fragen an mich:

- keine

## Löschliste

Überflüssiges, das auf meine Freigabe wartet.

- keine

## Erkenntnisse

- Die Tests prüfen alle Markdown-Dateien im Repository, auch `docs/AI_*.md`: kein Eszett, jede Erwähnung `ai:<name>` muss existieren, relative Links müssen auflösen.
- `dump_src.sh` liest `git ls-files -z` statt `core.quotePath=false`, weil git mit `quotePath=false` Pfade mit `"`, `\` oder Tab weiterhin quotiert. Dafür braucht `mapfile -d ''` bash 4.4 oder neuer; unter bash 4.0 bis 4.3 (z. B. CentOS 7) bricht das Skript ab. Für Git for Windows und aktuelle Linux-Systeme ohne Folgen, bewusst akzeptiert.
- Unter Windows startet `tests/test_dump_src.py` die bash von Git for Windows und stellt deren `usr\bin` nur für die eigenen Subprozesse in den PATH, sonst greifen bsdtar und `sort.exe` aus System32. Fehlt ein Werkzeug, überspringt der Test lokal, ist `CI` nicht leer, schlägt er fehl.

## History

Neuste Einträge oben.

- 2026-12-27: `dump_src.sh` liest `git ls-files -z`, Pfade mit Umlauten fehlen nicht mehr im Archiv; Verhaltenstests in `tests/test_dump_src.py`
- 2026-12-27: Entscheide zu Sprache, Abdeckung, Linter, CI und Plugin-Icon in `docs/AI_PROJECT.md` eingetragen
- 2026-12-27: `/ai:init docs`, `docs/AI_PROJECT.md` und `docs/AI_TODO.md` angelegt, Ausgangswerte gemessen
