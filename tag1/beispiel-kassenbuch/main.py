import sys
from kassenbuch.csv_import import lade_csv
from kassenbuch.auswertung import saldo, ausgaben_nach_kategorie

if __name__ == "__main__":
    pfad = sys.argv[1] if len(sys.argv) > 1 else "beispiel.csv"
    b = lade_csv(pfad)
    print(f"Saldo: {saldo(b):.2f} EUR")
    for kat, summe in ausgaben_nach_kategorie(b).items():
        print(f"  {kat:<12} {summe:>8.2f} EUR")
