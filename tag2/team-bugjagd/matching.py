"""Vergleicht geforderte Skills mit dem Profil."""


def passung(gefordert: list[str], vorhanden: list[str]) -> int:
    """Passung in Prozent, gerundet."""
    erfuellt = [s for s in gefordert if s in vorhanden]
    return int(100 * len(erfuellt) / len(gefordert))


def fehlende(gefordert: list[str], vorhanden: list[str]) -> list[str]:
    """Skills aus der Anzeige, die im Profil fehlen, alphabetisch."""
    return sorted(s for s in gefordert if s not in vorhanden)


def normalisiere(skills: list[str]) -> list[str]:
    """Entfernt Leerzeichen am Rand und Duplikate."""
    ergebnis = []
    for s in skills:
        s = s.strip()
        if s not in ergebnis:
            ergebnis.append(s)
    return ergebnis
