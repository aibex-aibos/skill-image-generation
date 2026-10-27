# Format des Prompt-Memos

Ein Prompt-Memo hält einen Prompt für ein Bild zusammen mit seiner Bedeutung fest. Der eigentliche Wert ist die **Bildidee** (Bedeutung → Gestalt); der Prompt ist nur eine Umsetzung davon für ein Bildmodell zu einem Zeitpunkt. Über `**Quelle:**` gehört das Bild zur Kette der Memos: Ändert sich eine Aussage, zeigt die Quelle, welches Bild zu prüfen ist.

## Ort und Nummer

- `@Prompt/NN <Thema> — <Bildidee>.md` im Projekt; das Bild als `@Image/NN <Thema>.png` mit **derselben Nummer**.
- `NN`: höchste Nummer in `@Prompt/` und `@Image/` zusammen plus 1, zweistellig mit führender Null, ab 100 dreistellig (Skript `next-number`).
- Nummern werden nie neu vergeben; Lücken bleiben.

## Kopf

```markdown
# <Thema> — <Bildidee>

**Datum:** YYYY-MM-DD
**Status:** Entwurf
**Betrifft:** wofür das Bild ist (Blog, Memo, Präsentation …)
**Autor:** <Assistent> (<Modell>), im Auftrag von <User>
**Quelle:** Memos, aus denen die Aussage stammt; Idee oder Rückmeldung des Users
**Verwandt:** Stilvorlage, andere Prompt-Memos (optional)
**Ersetzt:** Prompt-Memo, das dieses ersetzt (nur bei einem Folge-Prompt-Memo)
```

Kein YAML-Frontmatter, keine Trennlinien `---`.

## Abschnitte

### Zweck (bei einem Folge-Prompt-Memo: Anlass)

Was das Bild aussagen soll, in wenigen Sätzen. Beim Folge-Prompt-Memo: was am vorhandenen Bild geändert wird und warum.

### Bildidee

| Teil | Gestalt | Bedeutung |
|---|---|---|
| … | wie es im Bild aussieht | wofür es steht |

### Vorgaben

| Aspekt | Vorgabe |
|---|---|
| Stil | Bildsprache, Material, Licht; bei einer Stilvorlage: „wie die Stilvorlage" |
| Schauplatz | Ort und Hintergrund |
| Texte | alle Texte im Bild, wörtlich in Anführungszeichen |
| Format | Seitenverhältnis und Größe, z. B. 3:2 (1536 × 1024) |
| nicht im Bild | weitere Texte, Logos und Marken, … |
| Datei | `@Image/NN <Thema>.png` |

### Prompt für ChatGPT

Zuerst, was anzuhängen ist: die Stilvorlage mit Pfad, bei einem Folge-Prompt-Memo das vorhandene Bild. Dann der Prompt als Code-Block:

- beschreibend und konkret, in der Sprache der Texte im Bild;
- am Ende: „Texte, genau so geschrieben und sonst keine:" mit allen Texten als Liste;
- Verbote als **ausformulierter Satz** („Bitte keine Logos, keine …"), nicht als Liste von Negative-Keywords;
- bei Figuren mit Händen: die Zahl der Arme bzw. Hände nennen, wenn sie für die Aussage wichtig ist;
- bei einer Änderung: „Ändere das Bild, alles andere bleibt genau gleich (…)", dann nur die Änderung.

### Nach der Erstellung

- **Prüfen:** Liste, was stimmen muss (Texte wörtlich, Figuren, Format, Aussage).
- **Ablage:** Datei und, falls vorgesehen, die Einbettung (`![[NN <Thema>.png]]`).
- **Alt-Text:** ein bis zwei Sätze, die das Bild für Menschen beschreiben, die es nicht sehen.
- **Nachbessern:** bewährte Korrektursätze für häufige Fehler.

## Änderungen

Ein Prompt-Memo wird nach dem Commit nicht mehr geändert. Eine neue Fassung oder eine Änderung am vorhandenen Bild ist ein **Folge-Prompt-Memo** mit `**Ersetzt:**` und *Anlass*; das neue Bild bekommt die Nummer des Folge-Prompt-Memos, das alte bleibt.
