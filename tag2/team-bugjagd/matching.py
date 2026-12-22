"""Vergleicht geforderte Skills mit dem Profil."""


def passung(gefordert: list[str], vorhanden: list[str]) -> int:
    """Passung in Prozent, gerundet. Ohne Anforderungen 100."""
    if not gefordert:
        return 100
    profil = {s.casefold() for s in vorhanden}
    erfuellt = [s for s in gefordert if s.casefold() in profil]
    return round(100 * len(erfuellt) / len(gefordert))


def fehlende(gefordert: list[str], vorhanden: list[str]) -> list[str]:
    """Skills aus der Anzeige, die im Profil fehlen, alphabetisch."""
    profil = {s.casefold() for s in vorhanden}
    return sorted(s for s in gefordert if s.casefold() not in profil)


def normalisiere(skills: list[str]) -> list[str]:
    """Entfernt Leerzeichen am Rand und Duplikate (erste Schreibweise bleibt)."""
    ergebnis = []
    gesehen = set()
    for s in skills:
        s = s.strip()
        if s.casefold() not in gesehen:
            gesehen.add(s.casefold())
            ergebnis.append(s)
    return ergebnis
