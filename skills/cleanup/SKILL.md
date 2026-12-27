---
name: cleanup
description: Findet veralteten Code, Tests und Dokumentation und entfernt sie nach Freigabe
argument-hint: "[Pfad oder Modul]"
disable-model-invocation: true
---
Umfang: $ARGUMENTS (ohne Angabe das ganze Projekt)

1. Lies `AI_PROJECT.md` und die Löschliste in `AI_TODO.md`. Der Ausgangsstand muss grün sein, offene Änderungen nennst Du zuerst.
2. Lass den Agent `ai:analyst` suchen. Lege ihm diese Fragen vor:
   - Code ohne Aufrufer, auch unter Berücksichtigung von Reflection, Serialisierung, Konfiguration und externen Nutzern
   - doppelte, wirkungslose oder zu entferntem Verhalten gehörende Tests
   - Dokumentation, Beispiele und Konfiguration, die nicht mehr zum Code passen
   - ungenutzte Abhängigkeiten
3. Prüfe jeden Eintrag selbst und ordne ihn ein: **anpassen**, **löschen**, **unklar**.
4. Lege mir die Liste vor: Pfad, Einordnung, Grund, Beleg, Risiko. **Danach hältst Du an.**
5. Nach meiner Freigabe setzt der `ai:developer` Code und Tests um, der `ai:doc-writer` die Dokumentation, in kleinen Schritten mit Tests nach jedem.
6. Führe alle Prüfbefehle aus und lass den Diff vom `ai:reviewer` prüfen.
7. Führe `AI_TODO.md` nach und berichte Abdeckung und Umfang vorher und nachher.
