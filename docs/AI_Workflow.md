# AI Development Workflow

[README.md](../README.md)

## Grundidee

Regeln, die immer gelten, stehen einmal global. Jedes Projekt ergänzt nur, was dort anders ist. Prüfungen, die ein Werkzeug messen kann, entscheidet das Werkzeug und nicht die Einschätzung der AI.

## Aufbau: global und projektspezifisch

```mermaid
flowchart LR
    subgraph home["~/.claude: nur Verweise"]
        claude["CLAUDE.md<br/>eine Importzeile"]
        settings["settings.json<br/>Plugin ai"]
    end
    subgraph global["Repo ai-development-workflow"]
        instr["AI_Instructions.md<br/>harte Regeln, Rollen,<br/>Definition of Done"]
        std["Standards<br/>code, doku, audit"]
        agents["6 Agents"]
        skills["7 Abläufe"]
    end
    subgraph projekt["Projekt: nur Abweichungen"]
        proj["AI_PROJECT.md<br/>Prüfbefehle, Ziele, Regeln"]
        todo["AI_TODO.md<br/>Stand und Offenes"]
        own[".claude/agents<br/>eigene Agents"]
    end
    claude -->|"Import"| instr
    settings -->|"Verweis"| skills
    std -->|"vorgeladen"| agents
    skills -->|"beauftragen"| agents
    instr -->|"liest, falls vorhanden"| proj
    instr -->|"liest, falls vorhanden"| todo
    own -->|"ergänzt"| agents

    classDef data fill:#fef9c3,stroke:#ca8a04,color:#713f12
    classDef agent fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef tool fill:#ccfbf1,stroke:#0d9488,color:#134e4a
    class claude,settings,instr,std,proj,todo data
    class agents,own agent
    class skills tool
    style home fill:none,stroke:#64748b,stroke-dasharray:4 3
    style global fill:none,stroke:#64748b,stroke-dasharray:4 3
    style projekt fill:none,stroke:#64748b,stroke-dasharray:4 3
```

- **Eine Quelle:** Alle Regeln, Agents und Abläufe liegen in diesem Repository. In `~/.claude` stehen nur zwei Verweise darauf. Eine Änderung im Repository gilt ab der nächsten Session oder nach `/reload-plugins`.
- **Import:** `~/.claude/CLAUDE.md` bindet `AI_Instructions.md` über den absoluten Pfad ein. Damit gilt sie in jeder Session und in den eigenen Agents.
- **Plugin:** Agents und Abläufe tragen den Namensraum `ai`, zum Beispiel `ai:developer` und `/ai:implement`. Sie kollidieren nicht mit eigenen Agents und Skills eines Projekts.
- **Standards nach Bedarf:** `code-standard`, `doku-standard` und `audit-standard` sind Skills. Jeder Agent lädt nur die, die er braucht. So bleibt der immer geladene Teil kurz.
- **Projektspezifisch:** `AI_PROJECT.md` erweitert die globalen Regeln. Fehlt sie, bleibt der Workflow still.
- **Eigene Agents:** liegen in `.claude/agents/` des Projekts und werden in `AI_PROJECT.md` unter «Zusätzliche Agents» genannt. Dort steht auch, wenn einer einen globalen ersetzt.

## Zusammenspiel der Dateien

### Abläufe, Agents und Standards

Ein Ablauf beauftragt Agents (durchgezogen). Jeder Agent startet mit seinen Standards im Kontext (gestrichelt). Der Namensraum `ai:` ist in Diagrammen und Tabellen weggelassen.

```mermaid
flowchart LR
    subgraph ablauf["Abläufe: skills/"]
        s1["/ai:spec"]
        s3["/ai:implement"]
        s4["/ai:review-changes"]
        s5["/ai:audit"]
    end
    subgraph rollen["Agents: agents/"]
        analyst["analyst"]
        dev["developer"]
        test["test-engineer"]
        rev["reviewer"]
        doc["doc-writer"]
        aud["auditor"]
    end
    subgraph standards["Standards: skills/"]
        code["code-standard"]
        doku["doku-standard"]
        audit["audit-standard"]
        colors["diagram_colors.md"]
    end
    s1 --> analyst
    s3 --> dev & test & rev & doc
    s4 --> rev
    s5 --> aud
    analyst -.-> code
    dev -.-> code
    test -.-> code
    rev -.-> code & doku
    doc -.-> doku
    aud -.-> audit
    doku -.->|"bei Diagrammen"| colors
    classDef tool fill:#ccfbf1,stroke:#0d9488,color:#134e4a
    classDef agent fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef data fill:#fef9c3,stroke:#ca8a04,color:#713f12
    class s1,s3,s4,s5 tool
    class analyst,dev,test,doc,rev,aud agent
    class code,doku,audit,colors data
    style ablauf fill:none,stroke:#64748b,stroke-dasharray:4 3
    style rollen fill:none,stroke:#64748b,stroke-dasharray:4 3
    style standards fill:none,stroke:#64748b,stroke-dasharray:4 3
```

`/ai:cleanup` beauftragt `analyst`, `developer`, `doc-writer` und `reviewer` und fehlt im Bild, damit es lesbar bleibt. `/ai:init` und `/ai:checkpoint` arbeiten ohne Agent in der Hauptsession. `AI_Instructions.md` gilt für alle und ist darum nicht eingezeichnet.

### Weg der Dateien durch eine Aufgabe

```mermaid
flowchart TD
    urs(["Urs"]) -->|"pflegt"| proj["AI_PROJECT.md<br/>Prüfbefehle, Ziele, Regeln"]
    proj -.->|"lesen alle"| analyst
    analyst["analyst"] -->|"Entwurf"| main1["Hauptsession"]
    main1 -->|"schreibt"| spec["spec_topic.md<br/>AK-1, AK-2"]
    urs -->|"gibt frei"| spec
    spec --> dev["developer"]
    dev -->|"schreibt"| code["Code, KDoc, Tests"]
    code --> test["test-engineer"]
    spec --> test
    cov["Bericht zur Abdeckung"] --> test
    test -->|"ergänzt"| more["weitere Tests"]
    code --> doc["doc-writer"]
    doc -->|"schreibt"| docs["Dokumentation,<br/>CHANGELOG.md"]
    code --> diff
    more --> diff["Diff und<br/>Prüfergebnisse"]
    docs --> diff
    diff --> rev["reviewer"]
    spec --> rev
    rev -->|"Befunde"| main2["Hauptsession"]
    main2 -->|"schreibt"| todo["AI_TODO.md<br/>Stand, Löschliste"]
    todo -.->|"nächste Session"| next(["Urs"])
    classDef human fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef agent fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef data fill:#fef9c3,stroke:#ca8a04,color:#713f12
    class urs,next human
    class analyst,main1,dev,test,doc,rev,main2 agent
    class proj,spec,code,cov,more,docs,diff,todo data
```

### Wer liest und schreibt was

| Datei | Hauptsession | `analyst` | `developer` | `test-engineer` | `doc-writer` | `reviewer` | `auditor` |
|---|---|---|---|---|---|---|---|
| `AI_Instructions.md` | L | L | L | L | L | L | L |
| `code-standard` | B | L | L | L | - | L | - |
| `doku-standard` | B | - | - | - | L | L | - |
| `audit-standard` | B | - | - | - | - | - | L |
| `AI_PROJECT.md` | L | L | L | L | L | L | L |
| `AI_TODO.md` | S | L | L | L | L | L | L |
| `spec_<topic>.md` | S | Entwurf | L | L | L | L | - |
| Produktionscode, KDoc | L | L | S | L | L | L | L |
| Tests | L | L | S | S | L | L | L |
| `docs/`, `README.md`, `CHANGELOG.md` | L | L | L | - | S | L | L |
| `audits/` | S | - | - | - | - | - | Entwurf |

L liest, S schreibt und liest, B lädt bei Bedarf. `AI_PROJECT.md` pflegt Urs.

### Vorlagen

- `/ai:init` erzeugt `AI_PROJECT.md` und `AI_TODO.md` und nutzt `kotlin_quality.gradle.kts` als Vorschlag für den Build.
- `/ai:spec` erzeugt `spec_<topic>.md` aus `templates/spec.md`.

## Ablauf einer Aufgabe

```mermaid
flowchart TD
    req(["Anforderung"]) --> size{"Klein?"}
    size -->|"nein"| spec["/ai:spec<br/>analyst entwirft, Kriterien AK-1, AK-2"]
    spec --> free{"Freigabe<br/>durch Urs?"}
    free -->|"nein"| spec
    free -->|"ja"| dev
    size -->|"ja"| dev["/ai:implement<br/>developer: Test zuerst, Code, KDoc"]
    dev --> test["test-engineer:<br/>Lücken gegen Spezifikation"]
    test --> doc["doc-writer:<br/>Dokumentation, CHANGELOG"]
    doc --> gate{"Prüfbefehle grün?<br/>Tests, über 90 %,<br/>Linter, API-Doku"}
    gate -->|"ja"| rev["reviewer:<br/>unabhängig, nur lesend"]
    rev --> find{"Bestätigte<br/>Befunde?"}
    gate -->|"nein"| round{"Runden übrig?<br/>Max. 3"}
    find -->|"ja"| round
    round -->|"ja"| dev
    round -->|"nein"| stop["Lage und Varianten<br/>an Urs"]
    find -->|"nein"| old{"Überflüssiges<br/>gefunden?"}
    old -->|"ja"| ask["Löschliste an Urs,<br/>nach Freigabe löschen<br/>und erneut prüfen"]
    old -->|"nein"| report
    ask --> report["AI_TODO.md und Bericht<br/>mit Definition of Done"]
    report --> commit(["Urs prüft und committet"])

    classDef human fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef agent fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef decision fill:#fef9c3,stroke:#ca8a04,color:#713f12
    classDef fallback fill:#ffedd5,stroke:#ea580c,color:#7c2d12
    classDef done fill:#f1f5f9,stroke:#475569,color:#0f172a
    class req human
    class spec,dev,test,doc,rev,report agent
    class size,free,gate,find,round,old decision
    class stop,ask fallback
    class commit done
```

Kleine Aufgaben überspringen `test-engineer`, solange das Abdeckungsziel erreicht ist.

## Rollen

| Agent | Aufgabe | Schreibt | Lädt |
|---|---|---|---|
| `analyst` | Bestand untersuchen, Spezifikation entwerfen | nichts | `code-standard` |
| `developer` | Umsetzen, Test zuerst | Code, Tests, KDoc | `code-standard` |
| `test-engineer` | Lücken gegen die Spezifikation schliessen | nur Tests | `code-standard` |
| `doc-writer` | Dokumentation nachführen | Markdown, `CHANGELOG.md` | `doku-standard` |
| `reviewer` | Diff prüfen | nichts | `code-standard`, `doku-standard` |
| `auditor` | App oder Library bewerten | nichts | `audit-standard` |
| Hauptsession | Koordinieren, messen, mit Urs sprechen | Spezifikation, `AI_TODO.md` | nach Bedarf |

`analyst`, `reviewer` und `auditor` haben technisch keine Schreibwerkzeuge. Bei `test-engineer` und `doc-writer` ist die Beschränkung eine Anweisung, der `reviewer` prüft den Umfang.

## Abläufe

| Befehl | Zweck |
|---|---|
| `/ai:init` | Projekt einrichten oder altes Setup umstellen |
| `/ai:spec` | Spezifikation mit prüfbaren Kriterien, endet mit Freigabe |
| `/ai:implement` | Umsetzung bis zum geprüften Stand |
| `/ai:review-changes` | Review offener Änderungen |
| `/ai:audit` | Bewertung einer App oder Library, 0 bis 10, mit Rückfragen |
| `/ai:cleanup` | Veraltetes finden und nach Freigabe entfernen |
| `/ai:checkpoint` | Stand sichern |

## Wer stellt Qualität sicher?

```mermaid
flowchart TB
    subgraph pruefung["Werkzeug: messbar, nicht verhandelbar"]
        t1["Compiler, Tests"]
        t2["Kover über 90 %"]
        t3["Linter"]
        t4["Dokka ohne Warnung"]
    end
    subgraph urteil["AI: Urteil mit Beleg"]
        a1["test-engineer:<br/>prüfen die Tests das Richtige?"]
        a2["reviewer:<br/>stimmt die Änderung?"]
        a3["auditor:<br/>wie gut ist das Ganze?"]
    end
    subgraph entscheid["Urs: Entscheid"]
        h1["Spezifikation"]
        h2["Löschungen"]
        h3["Commit"]
    end
    pruefung --> urteil --> entscheid

    classDef tool fill:#ccfbf1,stroke:#0d9488,color:#134e4a
    classDef agent fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef human fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    class t1,t2,t3,t4 tool
    class a1,a2,a3 agent
    class h1,h2,h3 human
    style pruefung fill:none,stroke:#64748b,stroke-dasharray:4 3
    style urteil fill:none,stroke:#64748b,stroke-dasharray:4 3
    style entscheid fill:none,stroke:#64748b,stroke-dasharray:4 3
```

Abdeckung zeigt nur, welcher Code gelaufen ist, nicht ob die Prüfung stimmt. Darum vergleicht der `test-engineer` die Tests mit der Spezifikation, bevor er auf die Zahl schaut.

## Ausbaustufen

Enthalten: Spezifikation mit Freigabe, Rollentrennung, Messung statt Behauptung, unabhängiges Review, Umgang mit Veraltetem, Übergabe zwischen Sessions.

Noch offen im Workflow selbst:

1. **Abweichung von der Spezifikation:** fester Weg, wenn sich bei der Umsetzung zeigt, dass die Spezifikation nicht stimmt.
2. **Rote Phase:** Die Hauptsession prüft unabhängig, dass die neuen Tests ohne die Umsetzung fehlschlagen.
3. **Fachmodell:** Glossar, Kontextgrenzen und Invarianten als eigenes Dokument, das Spezifikation und Review verwenden.
4. **Technische Sperren:** Hooks für Regeln, die heute nur Anweisungen sind.

Noch einzurichten im Projekt:

1. **Werkzeuge im Build:** Abdeckung, API-Dokumentation und Linter. Ohne sie prüft der Workflow nur Tests.
2. **CI:** dieselben Prüfbefehle bei jedem Push, unabhängig von der lokalen Maschine.
3. **Schutz der API bei Libraries:** ein Werkzeug vergleicht die öffentliche Schnittstelle mit dem letzten Release.
4. **Abhängigkeiten:** regelmässiger Scan auf Schwachstellen und veraltete Versionen.
5. **Releases:** fester Ablauf für Version, Changelog, Tag und Veröffentlichung.
6. **Erfolgskontrolle:** nach zehn Aufgaben prüfen, wie viele Runden nötig waren und welche Fehler erst später auffielen. Daraus Regeln ändern oder streichen.

[README.md](../README.md)
