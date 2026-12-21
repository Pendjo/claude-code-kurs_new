from dataclasses import dataclass
from datetime import date


@dataclass
class Buchung:
    datum: date
    betrag: float  # positiv = Einnahme, negativ = Ausgabe
    kategorie: str
    text: str = ""
