# AI Projekt

Dieses Dokument erweitert die globale `AI_Instructions.md` für dieses Projekt und geht ihr vor, ausser bei den harten Regeln. Ich pflege es. Die AI schlägt Änderungen vor.

## Profil

- Projekt: swekt, Library für astronomische Berechnungen auf Basis der NASA-Dateien, ohne Swiss Ephemeris
- Art: Library
- Sprache und Build: Kotlin, Gradle
- Nutzer der öffentlichen API: DiaS, `TODO(verify): weitere`
- Daten im Repository: Referenzdaten und Chartdaten (Ort, Datum, Zeit) aus der Astro.com Chart Database, mit Quellenangabe
- Dokumentationsstandard: `doku-standard`

## Prüfbefehle

- Build und Tests: `./gradlew check`
- Abdeckung: `TODO(verify): Kover eingerichtet?`
- Linter und statische Analyse: `TODO(verify)`
- API-Dokumentation: `TODO(verify): Dokka eingerichtet?`
- Kompatibilität der API: `TODO(verify)`
- Schwachstellen in Abhängigkeiten: `TODO(verify)`

## Qualitätsziele

- Zeilenabdeckung durch Unit-Tests: über 90 %
- Zweigabdeckung: nur ausweisen
- Ausschlüsse von der Messung: keine

## Projektregeln

- swekt hängt nie von DiaS oder JavaFX ab: Die Library muss ohne Oberfläche nutzbar bleiben.
- Zeitskalen, Winkel und Bezugssysteme sind eigene Typen: Eine Verwechslung ergibt plausibel aussehende, aber falsche Positionen.
- Winkel werden über den Übergang von 360 zu 0 Grad hinweg verglichen, nie durch einfache Differenz.
- Toleranzen und Referenzwerte ändern sich nur auf meinen ausdrücklichen Auftrag.

## Zusätzliche Prüfungen für Review und Audit

- Jede Formel und Konstante nennt ihre Quelle.
- Referenztests nennen Quelle, Zeitskala und begründete Toleranz pro Himmelskörper.

## Zusätzliche Agents

- keine

## Verwandte Repositories

- `../<DiaS-Verzeichnis>` (`TODO(verify): Name`): nutzt swekt. Nach einer Änderung der öffentlichen API wird DiaS mitgeprüft.
