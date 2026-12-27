---
name: doku-standard
description: Regeln für Projektdokumentation, CHANGELOG und Diagramme. Vor jeder Änderung an Markdown-Dokumentation laden.
---
# Dokumentations-Standard

Hat das Projekt einen eigenen Standard in `AGENTS.md` oder `AI_PROJECT.md`, geht er vor.

## Welche Dokumente

- `README.md`: Zweck, Voraussetzungen, Build, Test, Start, Konfiguration, Beispiel, Abschnitt `## Documents` mit Links
- `CHANGELOG.md`: wesentliche Änderungen für Nutzer
- `docs/architecture.md`: Kontext, Bausteine, Laufzeitsicht, Schnittstellen, Datenflüsse, `Decisions`
- `docs/runbook.md`: Normalbetrieb (Installation, Start, Stopp, Konfiguration, Überwachung, Sicherung). Bei einer Library: Build, Release, Veröffentlichung
- `docs/playbook.md`: Störungen (Symptom, Diagnose, Massnahme). Bei einer Library: typische Fehler der Nutzer
- API-Dokumentation: aus dem Code erzeugt, in Kotlin mit Dokka. Generiertes wird nicht committet

Ein neues Dokument entsteht nur für ein eigenständiges Thema. Sonst erweiterst Du ein bestehendes.

## Inhalt

- Fakten, Entscheide, Begründungen, Konsequenzen, konkrete Beispiele und Befehle. Keine wertenden Begriffe, keine Floskeln, keine Zusammenfassung am Schluss.
- Dokumentierte Befehle wurden ausgeführt. Was Du nicht ausführen konntest, meldest Du. Zahlen zur Leistung sind gemessen.
- Abkürzungen werden beim ersten Auftreten erklärt. Emojis sparsam.
- Dokumente in `docs/` sind im `README.md` verlinkt und verlinken oben und unten zurück. Dateien in `local_storage/` werden nicht verlinkt.
- Diagramme sind Mermaid im Markdown, keine Bilddateien. Vor dem ersten Diagramm einer Aufgabe liest Du `diagram_colors.md` im Verzeichnis dieses Skills (`${CLAUDE_SKILL_DIR}/diagram_colors.md`) und hältst Dich an Farben und Regeln.

## Aktuell halten

Bei jeder Änderung am Code suchst Du alle Stellen, die Namen, Verhalten, Konfiguration oder Befehle davon beschreiben: Markdown, Code-Dokumentation, Beispiele, Diagramme. Du passt sie an. Was überflüssig ist, kommt auf die Löschliste. Kannst Du eine Stelle nicht beurteilen, meldest Du sie.

## CHANGELOG.md

- Format: [Keep a Changelog 2.0.0](https://keepachangelog.com/en/2.0.0/), Versionen nach Semantic Versioning.
- Zuoberst `[Unreleased]`, danach die neuste Version zuerst, Datum als `YYYY-MM-DD`.
- Nur die Gruppen Added, Changed, Deprecated, Removed, Fixed, Security. Leere Gruppen fallen weg.
- Inkompatible Änderungen beginnen mit `**Breaking:**` und nennen, was bricht.
- Zurückgezogene Versionen erhalten `[YANKED]`. Vergleichslinks nur für vorhandene Tags.
- Keine internen Arbeitsschritte, keine erfundenen früheren Versionen.
