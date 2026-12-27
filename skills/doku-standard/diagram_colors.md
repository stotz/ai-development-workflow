## Diagram colors (Mermaid)

Use this color scheme for every Mermaid diagram, in every project, so that diagrams of
different documents and repositories look alike. It is a proposal with rules to extend
it, not a closed list: a diagram that needs more colors gets them by the rules below.
A project may define its own roles; the construction of a color stays the same.

### Why it is built this way

The diagrams are read on GitHub and in Confluence with a light or a dark browser
theme, and in IntelliJ IDEA with a light or a dark background. A node is readable on
all of them only if it brings its own fill, its own border and its own text color:
then nothing of the node depends on the theme. Lines, arrow heads, edge labels and
titles are left to the theme, because a fixed color for them is unreadable on one of
the two backgrounds.

### The construction of a color

Every color is a triple of one hue: a light fill, a strong border, a very dark text.

| Part | Rule | Reason |
|------|------|--------|
| `fill` | very light tint of the hue (Tailwind shade 100) | stands out on white and on dark backgrounds |
| `stroke` | saturated mid tone of the same hue (shade 600) | visible on white, on dark and against the fill |
| `color` (text) | very dark tone of the same hue (shade 900) | contrast of at least 7:1 on the fill |

### Base palette

| Name | fill | stroke | color | Typical role in a structure diagram | Typical role in a flow |
|------|------|--------|-------|--------------------------------------|------------------------|
| blue | `#dbeafe` | `#2563eb` | `#1e3a8a` | client, user, browser | start, entry |
| green | `#dcfce7` | `#16a34a` | `#14532d` | the application the document is about | step, normal case, success |
| teal | `#ccfbf1` | `#0d9488` | `#134e4a` | infrastructure: proxy, web server, monitoring | automatic step, tool |
| orange | `#ffedd5` | `#ea580c` | `#7c2d12` | backend, neighbouring system | way back, exception, manual intervention |
| violet | `#ede9fe` | `#7c3aed` | `#4c1d95` | external service, identity provider | external step |
| yellow | `#fef9c3` | `#ca8a04` | `#713f12` | data: database, file, queue | decision, question |
| red | `#fee2e2` | `#dc2626` | `#7f1d1d` | - | error, stop, refused |
| slate | `#f1f5f9` | `#475569` | `#0f172a` | out of scope, neutral, legacy | end, note, inactive |

Extensions, same construction, when a diagram needs more distinctions:

| Name | fill | stroke | color |
|------|------|--------|-------|
| indigo | `#e0e7ff` | `#4f46e5` | `#312e81` |
| cyan | `#cffafe` | `#0891b2` | `#164e63` |
| lime | `#ecfccb` | `#65a30d` | `#365314` |
| pink | `#fce7f3` | `#db2777` | `#831843` |
| amber | `#fef3c7` | `#d97706` | `#78350f` |

Still more: take any hue and build the triple by the construction above. Do not use a
lighter stroke, a mid-tone fill or white or black text.

### Rules

- Every colored node gets all three values through a `classDef`; never a fill alone.
- Name a class by its role in the diagram (`client`, `step`, `decision`), not by its
  color. Within one document a role keeps its color in every diagram.
- If the repository already has diagrams, take the roles and colors they use before
  assigning new ones.
- At most six or seven colors in one diagram. Color carries a second meaning only:
  the label of a node says what it is, so the diagram is still understood without
  color (color blindness, print).
- Red is for errors and refusals only; green in a flow for the normal way.
- Do not set colors for lines, arrows, edge labels (`linkStyle`, `stroke` on links),
  the diagram background or the text of subgraph titles. Do not fill subgraphs; if a
  subgraph needs to stand out, give it a border only:
  `style name fill:none,stroke:#64748b,stroke-dasharray:4 3`.
- No `%%{init: ...}%%` theme block: it switches the theme for one diagram and breaks
  the other background.
- Sequence diagrams and state diagrams: leave the participants and states to the
  theme, unless the renderer in use supports classes for them; use `rect` blocks
  sparingly and only with an `rgba` color of low opacity, for example
  `rect rgba(37, 99, 235, 0.12)`, which works on both backgrounds.

### Blocks to copy

Structure (components, deployment):

```
    classDef client fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef app fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef infra fill:#ccfbf1,stroke:#0d9488,color:#134e4a
    classDef backend fill:#ffedd5,stroke:#ea580c,color:#7c2d12
    classDef external fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    classDef data fill:#fef9c3,stroke:#ca8a04,color:#713f12
    classDef neutral fill:#f1f5f9,stroke:#475569,color:#0f172a
```

Flow (procedures, decisions):

```
    classDef start fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef step fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef decision fill:#fef9c3,stroke:#ca8a04,color:#713f12
    classDef fallback fill:#ffedd5,stroke:#ea580c,color:#7c2d12
    classDef error fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    classDef done fill:#f1f5f9,stroke:#475569,color:#0f172a
```

Only the classes a diagram uses are written into it.
