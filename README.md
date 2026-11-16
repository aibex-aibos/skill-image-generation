# skill-image-generation

Paket von AIbex AIBOS mit dem Skill `image-generation`, Version 0.2.0.

Der Skill erstellt Bilder in Arbeitsteilung: **Claude Code** schreibt ein Prompt-Memo und prüft das Ergebnis, **Codex** (die Codex CLI von ChatGPT) erzeugt das Bild. Im Projekt entstehen zwei Dateien mit derselben Nummer:

- `@Prompt/NN <Thema> — <Bildidee>.md`: das Prompt-Memo mit Bildidee, Vorgaben, Prompt und Prüfliste;
- `@Image/NN <Thema>.png`: das Bild.

Vor jedem Erzeugen zeigt der Skill das Prompt-Memo und fragt nach. Danach prüft er das Bild gegen die Prüfliste, zeigt es im Chat und schlägt bei Befunden ein Folge-Prompt-Memo vor.

## Voraussetzungen

- ein Projekt in einem mit AIbex AIBOS aktivierten Vault (ein Ordner mit `@/`);
- für das automatische Erzeugen: die **ChatGPT-App** für macOS mit Codex (oder `codex` im `PATH`), angemeldet, mit eingeschalteter Bildgenerierung. Ohne Codex bietet der Skill die **Übergabe von Hand** an: Er zeigt den Prompt in einer Kopierbox, du erzeugst das Bild in ChatGPT und legst es in `@Image/` ab.

Ein API-Schlüssel ist nicht nötig; Codex nutzt die Anmeldung bei ChatGPT. Jedes Bild verbraucht Kontingent des ChatGPT-Plans.

## Holen

```bash
aibos --fetch skill-image-generation
```

Der Skill ist ab dem nächsten Chat verfügbar.

## Aufruf

```
Erstelle ein Bild nach folgender Idee: ein Leuchtturm aus Messing, der Wissen in die Nacht strahlt
```

Ebenso: „Mach ein Bild von …", „Erstelle ein Bild zu @Prompt/04" (vorhandenes Prompt-Memo), „… von Hand" oder „… ohne Codex" (Übergabe von Hand).

## Lizenz

Apache-2.0, siehe `LICENSE` und `NOTICE`.
