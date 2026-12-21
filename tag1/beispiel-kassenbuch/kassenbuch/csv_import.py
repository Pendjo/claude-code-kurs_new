import csv
from datetime import datetime
from .buchung import Buchung


def lade_csv(pfad: str) -> list[Buchung]:
    """Liest eine CSV mit Spalten datum;betrag;kategorie;text (deutsches Format)."""
    buchungen = []
    with open(pfad, encoding="utf-8") as f:
        for zeile in csv.DictReader(f, delimiter=";"):
            buchungen.append(Buchung(
                datum=datetime.strptime(zeile["datum"], "%d.%m.%Y").date(),
                betrag=float(zeile["betrag"].replace(",", ".")),
                kategorie=zeile["kategorie"],
                text=zeile.get("text", ""),
            ))
    return buchungen
