---
name: image-generation
version: 0.2.1
description: >
  Erstellt ein Bild in Arbeitsteilung: schreibt ein Prompt-Memo in @Prompt/, lässt das Bild
  nach einem Ja von Codex (ChatGPT) erzeugen und in @Image/ mit derselben Nummer ablegen,
  prüft es gegen die Prüfliste und zeigt es im Chat. Verwenden bei „Erstelle ein Bild nach
  folgender Idee: …", „Mach ein Bild von …", „Erstelle ein Bild zu @Prompt/NN", auch mit
  „von Hand" oder „ohne Codex". Andere Skills (z. B. schautafel) rufen ihn mit einem
  fertigen Prompt-Memo auf.
---

# Bild erstellen

Claude Code schreibt das **Prompt-Memo** und prüft das Ergebnis; **Codex** (die Codex CLI von ChatGPT) erzeugt das Bild. Prompt-Memo und Bild tragen dieselbe Nummer `NN`:

- `@Prompt/NN <Thema> — <Bildidee>.md`
- `@Image/NN <Thema>.png`

## Begriffe

- **Projekt:** der Arbeitsordner der Session, wenn er einen Unterordner `@/` hat; `<P>` ist sein absoluter Pfad.
- **Skript:** `python3 <Skill-Ordner>/scripts/image_generation.py`; `<Skill-Ordner>` ist der Ordner dieses Skills („Base directory for this skill"). Immer über `python3` aufrufen.
- **Format:** `<Skill-Ordner>/prompt-memo.md` beschreibt, wie ein Prompt-Memo aussieht. Lies es, bevor du ein Prompt-Memo schreibst.
- **Folge-Prompt-Memo:** ein neues Prompt-Memo, das ein vorhandenes Bild ändert oder neu erzeugt, mit `**Ersetzt:**` und Abschnitt *Anlass*.

## 1. Eingabe bestimmen

| Eingabe | Erkennen | weiter |
|---|---|---|
| freie Idee | „Erstelle ein Bild nach folgender Idee: …", „Mach ein Bild von …" | Schritt 2 |
| vorhandenes Prompt-Memo | Pfad oder Nummer eines Prompt-Memos in `@Prompt/`, auch beim Aufruf durch einen anderen Skill | Schritt 3 |
| Übergabe von Hand | „von Hand" oder „ohne Codex" in der Anfrage | merken; gilt in Schritt 4 |

- Fehlt `<P>/@/`: nichts anlegen. Melde: „Bilder entstehen in einem AIBOS-Projekt (Ordner mit `@/`), weil Prompt-Memo und Bild in `@Prompt/` und `@Image/` liegen. Soll ich diesen Ordner mit `/aibos-init` initialisieren?" Ende.
- Frage **nicht** nach Bildart oder Stil. Nennt der User Vorgaben (Stil, Stilvorlage, Format, Texte), übernimm sie ins Prompt-Memo.
- Hat ein genanntes Prompt-Memo schon ein Bild (Datei mit derselben Nummer in `@Image/`): kein zweites Bild unter anderer Nummer. Schlage ein Folge-Prompt-Memo mit Anlass „erneut erzeugen" vor; bei Ja weiter mit Schritt 2 für das Folge-Prompt-Memo.

## 2. Prompt-Memo schreiben

```bash
python3 <Skill-Ordner>/scripts/image_generation.py next-number "<P>"
```

Ausgabe: `NN`. Schreibe `<P>/@Prompt/NN <Thema> — <Bildidee>.md` nach dem **Format** (`prompt-memo.md`); `@Prompt/` anlegen, falls es fehlt. Gibt es im Projekt oder in einem verwandten Projekt eine Stilvorlage oder feste Figuren für Begriffe, verwende sie und nenne sie unter `**Verwandt:**`.

## 3. Zeigen und fragen

Zeige kurz Titel, Bildidee (die Tabelle) und die Texte im Bild, dazu den Pfad des Prompt-Memos als Link. Frage dann: **„Bild erzeugen?"** Das ist zugleich die Rückfrage vor dem Senden an OpenAI.

- Ja: weiter mit Schritt 4.
- Nein oder Änderungswünsche: Prompt-Memo anpassen (solange es nicht committet ist) und erneut fragen; ohne Ja wird kein Bild erzeugt. Das Prompt-Memo bleibt und wird in Schritt 7 allein committet.

## 4. Weg wählen

Ist Übergabe von Hand verlangt: Schritt 4b. Sonst:

```bash
python3 <Skill-Ordner>/scripts/image_generation.py codex-path
```

Exit 0: Ausgabe ist der Pfad von Codex, weiter mit 4a. Exit 1: Codex fehlt oder die Bildgenerierung ist ausgeschaltet; nenne die Meldung in einer Zeile und weiter mit 4b. **Keine Installationsanweisung.**

### 4a. Erzeugen mit Codex

Ziel ist `@Image/NN <Thema>.png` (Nummer des Prompt-Memos). Starte im **Hintergrund** (Bash-Werkzeug mit `run_in_background`) und sag dem User, dass es einige Minuten dauert:

```bash
python3 <Skill-Ordner>/scripts/image_generation.py run "<P>" "@Prompt/NN <…>.md" "@Image/NN <Thema>.png" [--style "<absoluter Pfad der Stilvorlage>"]
```

`--style` nur, wenn das Prompt-Memo eine Stilvorlage zum Anhängen nennt. Das Skript übergibt den Auftrag über stdin an `codex exec` und überschreibt nichts.

Nach dem Lauf:

- Exit 0: Ausgabe ist der Pfad des Bildes; weiter mit Schritt 5.
- Exit ≠ 0: Meldung des Skripts weitergeben; Übergabe von Hand anbieten (4b).
- `git -C "<P>" status --short` ansehen: Änderungen außer `@Prompt/` und `@Image/` melden und **nicht** ohne Rückfrage rückgängig machen.

### 4b. Übergabe von Hand

1. Den Prompt aus dem Code-Block des Abschnitts *Prompt für ChatGPT* im Chat in einer **Kopierbox** (Code-Block) zeigen.
2. Die Stilvorlage mit vollem Pfad nennen, falls das Prompt-Memo eine angibt.
3. Den Zielnamen nennen: `@Image/NN <Thema>.png`.
4. Warten, bis der User Bescheid gibt; dann Schritt 5.

## 5. Prüfen und zeigen

1. Das Bild mit dem Read-Werkzeug lesen.
2. Jeden Punkt der Liste **Prüfen** des Prompt-Memos bewerten: ☑ erfüllt, ◐ teilweise, ☐ nicht erfüllt; Texte wörtlich vergleichen, Format prüfen.
3. Das Bild im Chat zeigen (`![<Titel>](<absoluter Pfad>)`), darunter die Prüftabelle und einen kurzen Kommentar.

## 6. Befunde

Bei ◐ oder ☐: Befunde nennen und ein **Folge-Prompt-Memo** vorschlagen, das das vorhandene Bild ändert (das Bild als Anhang, Prompt „Ändere das Bild …, alles andere bleibt gleich"). Erzeugt wird erst nach Ja; dann weiter mit Schritt 2 für das Folge-Prompt-Memo. **Keine automatischen Wiederholungen.**

## 7. Commit

Ist `<P>` ein Git-Repo und sagt der User nichts anderes, **nur die eigenen Pfade** committen:

```bash
git -C "<P>" add -- "@Prompt/NN <…>.md" "@Image/NN <Thema>.png"
git -C "<P>" commit -m "Prompt NN: <Titel>" -- "@Prompt/NN <…>.md" "@Image/NN <Thema>.png"
```

Ein Prompt-Memo ohne Bild (kein Ja, oder Übergabe von Hand noch offen) wird allein committet. Melde die Pfade als Markdown-Link.

## Grenzen

- Das Prompt-Memo wird ohne vorherige Rückfrage geschrieben und wie ein Memo committet; der Aufruf ist der Auftrag. Das Ja in Schritt 3 gilt dem Erzeugen des Bildes.
- Ein Ja vor jedem Erzeugen; das Senden an OpenAI verbraucht Kontingent des ChatGPT-Plans.
- Keine Schleifen ohne Zustimmung; jede neue Fassung ist ein Folge-Prompt-Memo.
- Nichts überschreiben, weder Prompt-Memos noch Bilder; committete Prompt-Memos nicht mehr ändern.
- Kein API-Schlüssel; `~/.codex/auth.json` nie lesen.
- Codex nicht installieren und keine Installation anbieten; fehlt es, gilt die Übergabe von Hand.
- Nur in `@Prompt/` und `@Image/` schreiben.
