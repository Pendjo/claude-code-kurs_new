from datetime import date
from kassenbuch.buchung import Buchung
from kassenbuch.auswertung import saldo, ausgaben_nach_kategorie, monat

B = [
    Buchung(date(2026, 12, 1), 100.0, "Gehalt"),
    Buchung(date(2026, 12, 2), -30.0, "Essen"),
    Buchung(date(2026, 11, 30), -20.0, "Essen"),
]

def test_saldo():
    assert saldo(B) == 50.0

def test_ausgaben_nach_kategorie():
    assert ausgaben_nach_kategorie(B) == {"Essen": 50.0}

def test_monat():
    assert len(monat(B, 2026, 12)) == 2
