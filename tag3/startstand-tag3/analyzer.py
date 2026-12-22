"""Stellenanzeigen-Analyzer: Wie gut passt ein Profil zu einer Stelle?

Aufruf: python analyzer.py anzeigen/01_python_entwickler_leipzig.txt --profil profil.md
"""
import sys

from extraktion import finde_skills
from matching import passung, vergleiche


def lies(pfad):
    with open(pfad, encoding="utf-8") as datei:
        return datei.read()


def analysiere(anzeige_text, profil_text):
    anforderungen = finde_skills(anzeige_text)
    profil = finde_skills(profil_text)
    erfuellt, fehlt = vergleiche(anforderungen, profil)
    return {
        "stelle": anzeige_text.splitlines()[0],
        "passung": passung(erfuellt, anforderungen),
        "erfuellt": sorted(erfuellt),
        "fehlt": sorted(fehlt),
    }


def formatiere(ergebnis):
    """Baut aus dem Ergebnis den Text für die Ausgabe."""
    return "\n".join([
        "Stelle:   " + ergebnis["stelle"],
        "Passung:  " + str(ergebnis["passung"]) + " %",
        "Erfüllt:  " + (", ".join(ergebnis["erfuellt"]) or "-"),
        "Fehlt:    " + (", ".join(ergebnis["fehlt"]) or "-"),
    ])


def lies_argumente(argv):
    """Gibt die Pfade von Anzeige und Profil zurück."""
    anzeige = argv[1]
    profil = "profil.md"
    if len(argv) > 3 and argv[2] == "--profil":
        profil = argv[3]
    return anzeige, profil


def main(argv):
    anzeige, profil = lies_argumente(argv)
    ergebnis = analysiere(lies(anzeige), lies(profil))
    print(formatiere(ergebnis))


if __name__ == "__main__":
    main(sys.argv)
