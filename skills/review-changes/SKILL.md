---
name: review-changes
description: Unabhängiges Review der offenen Änderungen, ohne Code zu ändern
argument-hint: "[Schwerpunkt]"
disable-model-invocation: true
---
Schwerpunkt: $ARGUMENTS

1. Lies `AI_PROJECT.md`. Lege pro Repository mit offenen Änderungen den Diff gegen `HEAD` in einem ignorierten Verzeichnis ab, einschliesslich neuer Dateien (`git add -N <Dateien>`).
2. Führe die Prüfbefehle aus.
3. Delegiere an den Agent `ai:reviewer`: Diffs, Ergebnisse, Schwerpunkt und das Ziel der Änderung, soweit bekannt.
4. Prüfe jeden Befund am Code und streiche, was nicht standhält.
5. Berichte nach Stufe geordnet. Behebe nichts.
