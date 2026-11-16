"""Hilfsskript des Skills image-generation (skill-image-generation 0.1.0).

Aufruf: python3 image_generation.py <befehl> <argumente>

Befehle:
  next-number <projekt>                              naechste Nummer fuer @Prompt/ und @Image/
  codex-path                                         Codex finden, Bildgenerierung pruefen
  run <projekt> <prompt-memo> <ziel> [--style <datei>]
                                                     Bild mit codex exec erzeugen lassen

<prompt-memo> und <ziel> sind relativ zum Projekt, z. B. "@Prompt/01 Thema.md" und
"@Image/01 Thema.png". Ausgaben auf stdout sind eine Zeile; Meldungen gehen auf stderr.
Exit 0 erfolgreich, 1 Fehler (bei codex-path: Codex fehlt oder Bildgenerierung aus).
Nur Standardbibliothek, Python ab 3.9.
"""

import re
import shutil
import subprocess
import sys
from pathlib import Path

EXIT_FEHLER = 1

CODEX_APP = "/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex"
NUMMER_MUSTER = re.compile(r"^(\d+)(?=[ .]|$)")
ORDNER = ("@Prompt", "@Image")

AUFTRAG = (
    "Lies die Datei '{prompt_memo}'. Erzeuge mit imagegen genau ein Bild nach dem Prompt "
    "im Code-Block des Abschnitts 'Prompt für ChatGPT'.{stil} Speichere das Bild als PNG "
    "unter '{ziel}'. Überschreibe keine vorhandene Datei, ändere sonst keine Dateien und "
    "committe nichts. Antworte am Ende nur mit dem Pfad der gespeicherten Datei."
)
AUFTRAG_STIL = " Das angehängte Bild ist die dort genannte Stilvorlage."


class Fehler(Exception):
    """Fehler mit Meldung fuer den User und Exit-Code."""

    def __init__(self, meldung, code=EXIT_FEHLER):
        super().__init__(meldung)
        self.code = code


def projekt_pruefen(projekt):
    """Projektordner mit @/ als Path, sonst Fehler."""
    pfad = Path(projekt).expanduser().resolve()
    if not (pfad / "@").is_dir():
        raise Fehler(f"{pfad} ist kein AIBOS-Projekt (kein Ordner @/).")
    return pfad


def naechste_nummer(projekt):
    """Hoechste Nummer in @Prompt/ und @Image/ plus 1."""
    hoechste = 0
    for name in ORDNER:
        ordner = projekt / name
        if not ordner.is_dir():
            continue
        for eintrag in ordner.iterdir():
            treffer = NUMMER_MUSTER.match(eintrag.name)
            if treffer:
                hoechste = max(hoechste, int(treffer.group(1)))
    nummer = hoechste + 1
    return f"{nummer:02d}" if nummer < 100 else str(nummer)


def codex_finden():
    """Pfad von Codex mit eingeschalteter Bildgenerierung, sonst Fehler."""
    pfad = shutil.which("codex")
    if pfad is None and Path(CODEX_APP).is_file():
        pfad = CODEX_APP
    if pfad is None:
        raise Fehler("Codex nicht gefunden (weder im PATH noch in der ChatGPT-App).")
    try:
        ergebnis = subprocess.run(
            [pfad, "features", "list"], capture_output=True, text=True, timeout=60
        )
    except (OSError, subprocess.TimeoutExpired) as fehler:
        raise Fehler(f"Codex unter {pfad} laesst sich nicht aufrufen: {fehler}")
    for zeile in ergebnis.stdout.splitlines():
        felder = zeile.split()
        if felder and felder[0] == "image_generation":
            if felder[-1] == "true":
                return pfad
            raise Fehler(f"Bildgenerierung ist in Codex ({pfad}) ausgeschaltet.")
    raise Fehler(f"Codex ({pfad}) kennt die Funktion image_generation nicht.")


def befehl_next_number(projekt):
    print(naechste_nummer(projekt_pruefen(projekt)))


def befehl_codex_path():
    print(codex_finden())


def befehl_run(projekt, prompt_memo, ziel, stil=None):
    pfad = projekt_pruefen(projekt)
    if not (pfad / prompt_memo).is_file():
        raise Fehler(f"Prompt-Memo {prompt_memo} nicht gefunden.")
    zieldatei = pfad / ziel
    if zieldatei.exists():
        raise Fehler(f"{ziel} gibt es schon; es wird nichts ueberschrieben.")
    if stil is not None and not Path(stil).expanduser().is_file():
        raise Fehler(f"Stilvorlage {stil} nicht gefunden.")
    codex = codex_finden()
    zieldatei.parent.mkdir(parents=True, exist_ok=True)
    auftrag = AUFTRAG.format(
        prompt_memo=prompt_memo, ziel=ziel, stil=AUFTRAG_STIL if stil else ""
    )
    aufruf = [codex, "exec", "-C", str(pfad), "-s", "workspace-write"]
    if stil is not None:
        aufruf += ["-i", str(Path(stil).expanduser())]
    # Der Auftrag geht ueber stdin: hinter -i wuerde er als weitere Datei gelesen.
    aufruf.append("-")
    ergebnis = subprocess.run(aufruf, input=auftrag, capture_output=True, text=True)
    sys.stderr.write(ergebnis.stdout[-4000:])
    sys.stderr.write(ergebnis.stderr[-2000:])
    if not zieldatei.is_file():
        raise Fehler(f"Codex hat kein Bild unter {ziel} abgelegt (Exit {ergebnis.returncode}).")
    print(zieldatei)


def main(argv):
    if len(argv) < 2:
        print(__doc__, file=sys.stderr)
        return EXIT_FEHLER
    befehl, argumente = argv[1], argv[2:]
    try:
        if befehl == "next-number" and len(argumente) == 1:
            befehl_next_number(*argumente)
        elif befehl == "codex-path" and not argumente:
            befehl_codex_path()
        elif befehl == "run" and len(argumente) == 3:
            befehl_run(*argumente)
        elif befehl == "run" and len(argumente) == 5 and argumente[3] == "--style":
            befehl_run(*argumente[:3], stil=argumente[4])
        else:
            print(__doc__, file=sys.stderr)
            return EXIT_FEHLER
    except Fehler as fehler:
        print(str(fehler), file=sys.stderr)
        return fehler.code
    except (OSError, ValueError) as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return EXIT_FEHLER
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
