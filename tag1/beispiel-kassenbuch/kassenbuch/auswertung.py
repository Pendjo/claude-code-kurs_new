from collections import defaultdict
from .buchung import Buchung


def saldo(buchungen: list[Buchung]) -> float:
    return round(sum(b.betrag for b in buchungen), 2)


def ausgaben_nach_kategorie(buchungen: list[Buchung]) -> dict[str, float]:
    summen: dict[str, float] = defaultdict(float)
    for b in buchungen:
        if b.betrag < 0:
            summen[b.kategorie] += -b.betrag
    return {k: round(v, 2) for k, v in sorted(summen.items())}


def monat(buchungen: list[Buchung], jahr: int, monat: int) -> list[Buchung]:
    return [b for b in buchungen if b.datum.year == jahr and b.datum.month == monat]
