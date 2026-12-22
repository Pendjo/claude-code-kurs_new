# Stellenanzeigen-Analyzer

Kleines Python-Werkzeug: vergleicht eine Stellenanzeige mit einem Profil und berechnet die Passung.

## Befehle
- Programm: `python analyzer.py anzeigen/<datei>.txt --profil profil.md`
- Tests: `python -m pytest`

## Regeln
- Nach jeder Code-Änderung laufen die Tests mit `python -m pytest`.
- `profil.md` enthält persönliche Daten und wird nie committet.
