# AI Projekt

Dieses Dokument erweitert die globale `AI_Instructions.md` für dieses Projekt und geht ihr vor, ausser bei den harten Regeln. Ich pflege es. Die AI schlägt Änderungen vor.

## Profil

- Projekt: AI Development Workflow, Claude-Code-Plugin `ai` mit globaler Instruktion, Agents, Skills, Standards und Vorlagen
- Art: Plugin aus Markdown- und JSON-Dateien, dazu das Skript `dump_src.sh`, Konsistenztests für das Plugin und Verhaltenstests für `dump_src.sh` in Python
- Sprache und Build: Markdown, JSON, Bash (`dump_src.sh`), Python 3.12 (nur Tests), kein Build
- Produktionscode: `dump_src.sh`, Verhaltenstests in `tests/test_dump_src.py`
- Nutzer der öffentlichen API: alle Projekte, die das Plugin laden. Öffentlich sind die Namen der Agents und Skills (`ai:<name>`), `AI_Instructions.md`, die Vorlagen und `settings.permissions.json`
- Daten im Repository: keine
- Dokumentationsstandard: `doku-standard`
- Sprache: Deutsch für `README.md` und `docs/`. Englisch für `CHANGELOG.md`, Code, Kommentare und Dateinamen

## Prüfbefehle

Alle laufen vor jeder Abschlussmeldung in dieser Reihenfolge. Was es nicht gibt, steht als «fehlt».

- Build und Tests: `python -B -m unittest discover -s tests`
- Zeilenenden: `git ls-files --eol | Select-String -NotMatch 'i/lf\s+w/lf'` (PowerShell) oder `git ls-files --eol | grep -E '^i/(crlf|mixed)'` (Bash), erwartet: keine Ausgabe
- Plugin: `claude plugin validate .`, erwartet: «Validation passed». Die Warnung `ICON_MISSING` ist bewusst akzeptiert, das Icon braucht nur das Plugin-Verzeichnis von Anthropic. Die Prüfung läuft nur lokal, nicht in der CI
- Abdeckung: entfällt, siehe Qualitätsziele
- Linter und statische Analyse: entfällt, bewusst kein Linter
- API-Dokumentation: entfällt, die Dateien selbst sind die Dokumentation
- Kompatibilität der API: fehlt
- Schwachstellen in Abhängigkeiten: entfällt, keine Abhängigkeiten. Dependabot hält die GitHub Actions aktuell

## Qualitätsziele

- Zeilenabdeckung durch Unit-Tests: nicht anwendbar
- Zweigabdeckung: nicht anwendbar
- Stattdessen: Jede neue Regel, die sich maschinell prüfen lässt, bekommt einen Test
- Ausschlüsse von der Messung: keine

## Projektregeln

- Eine Änderung wirkt sofort in allen Projekten: Claude Code liest das Plugin direkt aus diesem Arbeitsverzeichnis, auch uncommittet, ab der nächsten Session oder nach `/reload-plugins`. Ein Branchwechsel wechselt den aktiven Workflow.
- Alle Dateien haben LF-Zeilenenden: Die CI bricht sonst ab.
- Die Version in `.claude-plugin/plugin.json` ist die neuste Version in `CHANGELOG.md`: Ein Test prüft das.
- `AI_Instructions.md` bleibt unter 200 Zeilen: Sie wird in jede Session und jeden Sub-Agent geladen.
- Jede Erwähnung `ai:<name>` in Markdown verweist auf einen bestehenden Agent oder Skill, relative Links zeigen auf bestehende Dateien: Ein Test prüft das für alle Markdown-Dateien, auch für diese.
- Agents laden nur Skills vor, die kein `disable-model-invocation` haben: Claude Code kann sie sonst nicht vorladen.
- Jede Regel in `settings.permissions.json` steht für `Bash(...)` und `PowerShell(...)`: Bash-Regeln gelten nicht für das PowerShell-Tool.
- Eine Regel mit mehr als einem `*` und Endung ` *)` hat zusätzlich die Form ohne Argumente: Das abschliessende ` *` deckt den Befehl ohne Argumente nur ab, wenn es der einzige Platzhalter ist.
- Kein Eszett in Markdown-Dateien: Schweizer Rechtschreibung, ein Test prüft das.
- Neue Agent- oder Skill-Namen und entfernte Namen sind Änderungen an der öffentlichen API: Projekte verweisen in `AI_PROJECT.md` und eigenen Agents darauf.

## Zusätzliche Prüfungen für Review und Audit

- Widersprechen sich `AI_Instructions.md`, Agents, Skills, Vorlagen und `docs/AI_Workflow.md` nach der Änderung?
- Stimmen Aufzählungen in `README.md` (Anzahl Agents, Abläufe, Standards, Befehlsliste) mit `agents/` und `skills/` überein?

## Zusätzliche Agents

- keine

## Verwandte Repositories

- `C:/devl/dias`, `C:/devl/swekt`: sollen den Workflow nutzen, tun es noch nicht, `/ai:init` steht dort aus. Beispiele für ihre Projektdateien liegen in `examples/`. Änderungen hier zuerst, Projekte danach anpassen.
