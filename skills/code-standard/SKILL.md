---
name: code-standard
description: Regeln für Design, Code, Tests und sichere Entwicklung. Vor jeder Änderung an Code oder Tests und vor jedem Code-Review laden.
---
# Code-Standard

Die Regeln sind sprachneutral, Beispiele stehen in Kotlin. In anderen Sprachen verwendest Du das idiomatische Mittel für denselben Zweck. Projektregeln in `AI_PROJECT.md` gehen vor.

Neue Dateien und Module folgen diesen Regeln. In einer bestehenden Datei folgst Du deren Stil und meldest Abweichungen als Befund. Bestehenden Code baust Du nur im Auftrag um. Für Skripte, Build-Dateien und kleine Werkzeuge geht Einfachheit den Architekturregeln vor.

## 1. Design und Architektur

Vor einem Entscheid mit Tragweite liest Du `docs/architecture.md`.

1. **Einfachste Lösung, die den Auftrag erfüllt.** Keine Abstraktion, kein Pattern und kein Schalter auf Vorrat. Jede neue Abstraktion nennt das konkrete Problem, das sie löst.
2. **Bestehendes zuerst.** Zuerst suchst Du im Projekt, dann in der Standardbibliothek, dann in etablierten Bibliotheken. Eigenbau für einen bestehenden Standard nur mit dokumentiertem Grund.
3. **Eine Verantwortung pro Einheit.** Lässt sich der Zweck nicht in einem Satz ohne «und» sagen, ist die Einheit falsch geschnitten.
4. **Kleine Schnittstelle, verborgene Details.** Sichtbarkeit so eng wie möglich.
5. **Abhängigkeiten zeigen nach innen.** Fachlogik kennt weder Datenbank, Dateisystem, Netzwerk, Framework noch UI. Keine Zyklen zwischen Modulen.
6. **Seiteneffekte an den Rand.** Berechnung und Entscheidung sind reine Funktionen. I/O, Zeit und Zufall kommen als Parameter herein, zum Beispiel eine `Clock`.
7. **Unveränderlich als Normalfall.** Geteilter veränderlicher Zustand braucht einen benannten Grund.
8. **An der Grenze parsen, innen vertrauen.** Rohdaten werden beim Eintritt einmal geprüft und in Domänentypen umgewandelt.
9. **Ungültige Zustände nicht darstellbar machen.** Varianten sind eine geschlossene Typhierarchie oder ein Enum, nicht eine Kombination aus Flags, Strings und optionalen Feldern.
10. **Nebenläufigkeit nur bei Bedarf und so einfach wie möglich.** Zuerst sequenziell. Abbruch, Timeout und geteilter Zustand sind dokumentiert. Reicht ein einfaches Modell nicht, legst Du mir Varianten mit Pro und Kontra vor.

Entscheide mit Tragweite (Modulschnitt, öffentliche API, Persistenzformat, Abhängigkeit, Teststrategie) schlägst Du mit Alternativen vor. Den Entscheid hält der `ai:doc-writer` in `docs/architecture.md` unter `Decisions` fest: Datum, Entscheid, Kontext, verworfene Alternativen, Konsequenzen.

## 2. Code

### Semantik im Typ

Ein primitiver Typ reicht nicht, wenn der Wert fachliche Bedeutung, Einheit, Skala oder Referenzsystem trägt und eine Verwechslung möglich ist. Dann definierst Du einen Domänentyp, in Kotlin zum Beispiel eine `@JvmInline value class`.

- Zwei verschiedene Identitäten teilen nie denselben Typ: `CustomerId`, `AccountId`.
- Einheiten und Skalen sind Typen: `Seconds`, `JulianDayUT`.
- Der Typ prüft seinen Wertebereich beim Erzeugen.
- Der Wechsel zwischen Einheiten, Skalen oder Referenzsystemen ist ein eigener, benannter Schritt.
- Geldbeträge sind nie Gleitkomma und stehen immer zusammen mit der Währung.
- Lokale Zwischenwerte mit eindeutigem Kontext brauchen keinen eigenen Typ.

Berechnungen mit fachlicher Bedeutung haben einen Namen: `deltaTSeconds.secondsToDays()` statt `deltaTSeconds / 86400.0`.

### Fehlerbehandlung

- Fehler werden früh und laut sichtbar. Kein leerer `catch`, kein Ersatzwert, der einen Fehler verdeckt.
- Erwartbare fachliche Fehler sind Teil der Signatur, als Ergebnistyp oder dokumentierte Exception. Programmierfehler brechen ab.
- Zustandsändernde Operationen der öffentlichen API dokumentieren ihre Garantie: Basic, Strong oder Nothrow.
- Ressourcen werden auf jedem Pfad freigegeben, in Kotlin mit `use`.
- `null` hat genau eine dokumentierte Bedeutung.

### Logging

- Ein `ERROR` ist für den Betrieb geschrieben und ohne Blick in den Code verständlich: was fehlschlug, bei welchem Vorgang, die Ursache und was der Betrieb tun kann.
- Jeder Fehler wird einmal geloggt, dort, wo er behandelt wird, mit der ursprünglichen Exception.
- `ERROR` verlangt einen Eingriff, `WARN` ist auffällig, aber behandelt, `INFO` beschreibt den normalen Ablauf.

### Lesbarkeit

- Namen sagen die fachliche Absicht. Keine Abkürzungen ohne Definition.
- Kommentare erklären das Warum, Invarianten und Quellen, nicht das Was.
- Formatierung folgt den offiziellen Konventionen und der Projektkonfiguration.
- Keine neuen Warnungen. Eine Warnung unterdrückst Du nur mit Begründung im Code.
- Gleiches Wissen steht an einer Stelle. Ähnlicher Code mit verschiedenem fachlichem Grund bleibt getrennt.
- Optimiert wird nur nach Messung.
- Kein toter und kein auskommentierter Code, kein TODO ohne Eintrag in `AI_TODO.md`.

### Code-Dokumentation

- Die öffentliche API ist im Standardformat der Sprache dokumentiert (Kotlin: KDoc): Zweck, Parameter mit Einheit und Wertebereich, Rückgabe, Fehler, Seiteneffekte, Thread-Sicherheit, wo relevant.
- Sie beschreibt den Vertrag, nicht die Implementierung, und wiederholt nicht den Namen.
- Für nicht offensichtliche Verwendung gibt es ein kompilierbares Beispiel.

## 3. Tests

1. **Test zuerst.** Zuerst der Test für das verlangte Verhalten, dann die kleinste Umsetzung, dann bei grünen Tests aufräumen. Ausgenommen sind Spikes, Skripte und Build-Dateien. Den roten Lauf belegst Du mit Testname und Meldung.
2. **Ein Bugfix beginnt mit einem Test,** der den Fehler reproduziert.
3. **Tests prüfen Verhalten über die öffentliche Schnittstelle.** Ein Refactoring ohne Verhaltensänderung lässt sie unverändert grün.
4. **Bestehende Tests sind Spezifikation.** Hältst Du einen für falsch, meldest Du es.
5. **Erwartungswerte kommen aus einer unabhängigen Quelle:** Spezifikation, Norm, Referenzimplementierung, Handrechnung. Die Quelle steht beim Test.
6. **Grenzen und Fehlerfälle gehören dazu:** leer, null, Minimum, Maximum, knapp daneben, ungültiges Format.
7. **Mocks nur an Systemgrenzen.** Eigene Fachlogik wird echt ausgeführt. Temporäre Verzeichnisse und In-Memory-Ersatz brauchen keine Absprache.
8. **Integrationstests, die etwas ausserhalb des Builds brauchen,** nur nach Absprache. Ersetzt einer einen Mock, steht das als Kommentar am Test und der Entscheid in `docs/architecture.md`.
9. **Tests sind deterministisch:** unabhängig von Uhrzeit, Zufall, Reihenfolge, Netzwerk und Maschine. Zufallsdaten nur mit festem, ausgegebenem Seed.
10. **Ein Test, ein Grund zu scheitern.** Der Name beschreibt Situation und erwartetes Verhalten.

### Abdeckung

- Ziel ist das Projektziel, ohne Angabe über 90 % der Zeilen durch Unit-Tests. Die Zweigabdeckung weist Du immer mit aus.
- Der Beleg ist der Bericht des Werkzeugs (Kotlin: Kover), nie eine Schätzung.
- Liegt ein Projekt noch darunter: Neuer und geänderter Code erreicht das Ziel, der Gesamtwert sinkt nicht.
- Kein Test ohne Prüfung, die bei falschem Verhalten fehlschlägt. Lässt sich Code nur mit einem sinnlosen Test abdecken, bleibt er offen und wird genannt.
- Ausschlüsse von der Messung nur nach meiner Freigabe, mit Grund in `AI_PROJECT.md`.

## 4. Sichere Entwicklung

1. Im Code steht nur der Name eines Secrets und woher es zur Laufzeit kommt.
2. Welche Daten im Repository liegen dürfen, sagt `AI_PROJECT.md`. Fehlt die Angabe, verwendest Du nur synthetische Daten. Kunden- und Geschäftsdaten und nicht veröffentlichte Personendaten liegen nie im Repository.
3. Jede Eingabe von aussen wird an der Grenze nach Positivliste geprüft: Format, Länge, Wertebereich.
4. Daten und Befehle bleiben getrennt: SQL parametrisiert, keine Shell-Befehle, Pfade oder Abfragen aus zusammengesetzten Strings. Pfade werden gegen ein erlaubtes Basisverzeichnis geprüft.
5. XML ohne externe Entities und ohne DTD. Keine Deserialisierung beliebiger Typen aus fremden Daten.
6. Kryptografie nur aus der Standardbibliothek oder einer etablierten Bibliothek.
7. Neue Abhängigkeiten nur nach Absprache, mit Begründung, fixierter Version, Lizenz und Wartungsstand.
8. Code verlangt nur die Rechte, Dateizugriffe und Netzwerkziele, die er braucht.
