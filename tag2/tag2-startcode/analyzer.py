import sys

from extraktion import finde_skills


def berechne_passung(gefordert, vorhanden):
    """Liefert Passung in Prozent, erfüllte und fehlende Skills (sortiert)."""
    erfuellt = sorted(skill for skill in gefordert if skill in vorhanden)
    fehlend = sorted(skill for skill in gefordert if skill not in vorhanden)
    prozent = round(100 * len(erfuellt) / len(gefordert)) if gefordert else 0
    return prozent, erfuellt, fehlend


def lies_datei(pfad):
    with open(pfad, encoding="utf-8") as datei:
        return datei.read()


def main():
    anzeige_pfad = sys.argv[1]
    profil_pfad = "profil.md"
    if len(sys.argv) > 3 and sys.argv[2] == "--profil":
        profil_pfad = sys.argv[3]

    try:
        anzeige = lies_datei(anzeige_pfad)
        profil = lies_datei(profil_pfad)
    except FileNotFoundError as fehler:
        sys.exit(f"Datei nicht gefunden: {fehler.filename}")

    prozent, erfuellt, fehlend = berechne_passung(finde_skills(anzeige), finde_skills(profil))

    print("Stelle:   " + anzeige.splitlines()[0])
    print(f"Passung:  {prozent} %")
    print("Erfüllt:  " + (", ".join(erfuellt) or "-"))
    print("Fehlt:    " + (", ".join(fehlend) or "-"))


if __name__ == "__main__":
    main()
