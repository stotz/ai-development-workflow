# AI Development Workflow

Generischer Entwicklungs-Workflow für Claude Code: globale Regeln, sechs Agents, sieben Abläufe und drei Standards. Projekte erweitern ihn mit einer eigenen `AI_PROJECT.md`.

Claude Code liest alles direkt aus diesem Repository. Ins Home-Verzeichnis kommen nur Verweise, keine Kopien.

## Documents

- [docs/AI_Workflow.md](docs/AI_Workflow.md): Aufbau, Ablauf, Rollen, Ausbaustufen, mit Diagrammen
- [CHANGELOG.md](CHANGELOG.md): Version und Änderungen

## Einrichten

Die Pfade gelten für einen Klon unter `C:/devl/ai-development-workflow`. Unter WSL lautet er `/mnt/c/devl/ai-development-workflow`, und `~/.claude` ist dort ein eigenes Verzeichnis.

**1. Plugin eintragen,** in `~/.claude/settings.json` zusätzlich zum bestehenden Inhalt:

```json
{
  "extraKnownMarketplaces": {
    "ai-development-workflow": {
      "source": { "source": "directory", "path": "C:/devl/ai-development-workflow" }
    }
  },
  "enabledPlugins": {
    "ai@ai-development-workflow": true
  }
}
```

**2. Instruktion einbinden,** als eigene Zeile in `~/.claude/CLAUDE.md`:

```text
@C:/devl/ai-development-workflow/AI_Instructions.md
```

Der Pfad ist absolut und mit Schrägstrichen geschrieben. Umgebungsvariablen wie `$DEVL_ROOT` sind in der Dokumentation von Claude Code für Importe nicht vorgesehen.

**3. Berechtigungen übernehmen (empfohlen):** Die Regeln aus [settings.permissions.json](settings.permissions.json) in `~/.claude/settings.json` ergänzen. Sie sperren Commit und Push, verlangen für verwerfende Git-Befehle eine Rückfrage und schützen `ai_protected_storage`. Jede Git-Regel steht doppelt, als `Bash(...)` und als `PowerShell(...)`, denn Bash-Regeln gelten nicht für das PowerShell-Tool. Befehle, die den Namen `ai_protected_storage` enthalten, sind ganz gesperrt. Das verhindert Versehen, ist aber keine vollständige Sicherheitsgrenze.

**4. Aufräumen:** Steht das Farbschema «Diagram colors (Mermaid)» noch in `~/.claude/CLAUDE.md`, dort löschen. Es liegt jetzt in `skills/doku-standard/diagram_colors.md`.

**5. Prüfen:** neue Session starten. `/memory` zeigt `AI_Instructions.md`, `/plugin` zeigt `ai`.

## Verwenden

```text
/ai:init docs            Projekt einrichten, AI-Dateien werden committet
/ai:init local_storage   Projekt einrichten, AI-Dateien bleiben lokal
/ai:spec                 Spezifikation erarbeiten
/ai:implement            Aufgabe umsetzen
/ai:review-changes       offene Änderungen prüfen
/ai:audit                App oder Library bewerten
/ai:cleanup              Veraltetes finden und entfernen
/ai:checkpoint           Stand sichern
```

Beispiele für Projektdateien: [DiaS](examples/dias/AI_PROJECT.md) und [swekt](examples/swekt/AI_PROJECT.md).

## Ändern

- **Nur ein Projekt:** dessen `AI_PROJECT.md` oder ein eigener Agent in `.claude/agents/`
- **Alle Projekte:** Datei in diesem Repository. Sie gilt ab der nächsten Session oder nach `/reload-plugins`, auch wenn sie noch nicht committet ist. Ein Branchwechsel wechselt den aktiven Workflow.

```text
AI_Instructions.md     immer geladen
agents/                Rollen
skills/                Abläufe, Standards und Vorlagen
.claude-plugin/        Beschreibung des Plugins
```

Vor einem Commit:

```bash
python -m unittest discover -s tests
claude plugin validate .
```

Die CI auf GitHub führt die Tests aus und prüft, dass alle Dateien LF-Zeilenenden haben.

## Lizenz

[MIT](LICENSE)
