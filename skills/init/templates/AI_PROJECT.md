# AI Projekt

Dieses Dokument erweitert die globale `AI_Instructions.md` für dieses Projekt und geht ihr vor, ausser bei den harten Regeln. Ich pflege es. Die AI schlägt Änderungen vor.

## Profil

- Projekt: `<Name und Zweck in einem Satz>`
- Art: `<Library | Applikation | Skripte>`
- Sprache und Build: `<Kotlin, Gradle>`
- Nutzer der öffentlichen API: `<keine | Projekte>`
- Daten im Repository: `<nur synthetisch | veröffentlichte Referenzdaten aus Quelle>`
- Dokumentationsstandard: `<doku-standard | eigener, mit Verweis>`

## Prüfbefehle

Alle laufen vor jeder Abschlussmeldung in dieser Reihenfolge. Was es nicht gibt, steht als «fehlt».

- Build und Tests: `<./gradlew check>`
- Abdeckung: `<./gradlew koverLog koverXmlReport>`, Bericht: `<build/reports/kover/report.xml>`
- Linter und statische Analyse: `<Befehl>`
- API-Dokumentation: `<./gradlew dokkaGenerate>`
- Kompatibilität der API: `<Befehl | fehlt>`
- Schwachstellen in Abhängigkeiten: `<Befehl | fehlt>`

## Qualitätsziele

- Zeilenabdeckung durch Unit-Tests: `über 90 %`
- Zweigabdeckung: `<Ziel | nur ausweisen>`
- Ausschlüsse von der Messung: `<keine | Klasse und Grund>`

## Projektregeln

Domänentypen, Fachbegriffe, Referenzsysteme und häufige Missverständnisse. Jeder Eintrag nennt die Regel und den Grund.

- `<Regel>`: `<Grund>`

## Zusätzliche Prüfungen für Review und Audit

- `<Prüfung>`

## Zusätzliche Agents

- `<Name>`: `<wann er eingesetzt wird, und welchen globalen Agent er ersetzt>`

## Verwandte Repositories

- `<Pfad>`: `<Beziehung und Reihenfolge bei gemeinsamen Änderungen>`
