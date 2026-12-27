# AI Projekt

Dieses Dokument erweitert die globale `AI_Instructions.md` für dieses Projekt und geht ihr vor, ausser bei den harten Regeln. Ich pflege es. Die AI schlägt Änderungen vor.

## Profil

- Projekt: DiaS, grafisches Astrologieprogramm
- Art: Applikation mit JavaFX
- Sprache und Build: Kotlin, Gradle
- Nutzer der öffentlichen API: keine
- Daten im Repository: Chartdaten (Ort, Datum, Zeit) aus der Astro.com Chart Database, mit Quellenangabe
- Dokumentationsstandard: `doku-standard`

## Prüfbefehle

- Build und Tests: `./gradlew check`
- Abdeckung: `TODO(verify): Kover eingerichtet?`
- Linter und statische Analyse: `TODO(verify)`
- API-Dokumentation: `TODO(verify): Dokka eingerichtet?`
- Kompatibilität der API: entfällt
- Schwachstellen in Abhängigkeiten: `TODO(verify)`

## Qualitätsziele

- Zeilenabdeckung durch Unit-Tests: über 90 %
- Zweigabdeckung: nur ausweisen
- Ausschlüsse von der Messung: keine. Ein Ausschluss reiner JavaFX-Klassen braucht meine Freigabe

## Projektregeln

- Berechnung gehört in swekt, Darstellung in DiaS: So bleibt die Library unabhängig nutzbar.
- Layout wird getrennt vom Zeichnen berechnet: Positionen und Bounding Boxes sind ohne JavaFX testbar.
- Der Markierungsstrich eines Planeten sitzt exakt auf seiner Länge, nur das Label darf ausweichen.

## Zusätzliche Prüfungen für Review und Audit

- Layout-Änderungen sind auf Kollisionen, Ringgrenzen und Reihenfolge nach ekliptikaler Länge geprüft, auch über 0 Grad Widder.
- Keine lange Berechnung im JavaFX-Thread.

## Zusätzliche Agents

- `chart-reviewer` (geplant, sobald `renderCharts` PNG und JSON erzeugt): beurteilt Lesbarkeit und Balance der Chart View

## Verwandte Repositories

- `../swekt`: Library für alle Berechnungen, wird von hier aus mitentwickelt. Bei gemeinsamen Änderungen zuerst swekt vollständig, dann DiaS gegen den lokalen Stand von swekt. swekt hat eigene `AI_PROJECT.md`, `AI_TODO.md` und `CHANGELOG.md`.
