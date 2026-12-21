"""Vergleicht Anforderungen einer Stelle mit einem Profil."""


def vergleiche(anforderungen, profil):
    """Teilt die Anforderungen in erfüllt und fehlt."""
    erfuellt = anforderungen & profil
    fehlt = anforderungen - profil
    return erfuellt, fehlt


def passung(erfuellt, anforderungen):
    """Passung in Prozent, gerundet. 0, wenn es keine Anforderungen gibt."""
    if not anforderungen:
        return 0
    return round(100 * len(erfuellt) / len(anforderungen))
