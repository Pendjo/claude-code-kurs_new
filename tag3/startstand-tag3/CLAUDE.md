# Stellenanzeigen-Analyzer

Kleines Python-Werkzeug: vergleicht eine Stellenanzeige mit einem Profil und berechnet die Passung.

## Befehle
- Programm: `python analyzer.py anzeigen/<datei>.txt --profil profil.md`
- Tests: `python -m pytest`

## Aufbau
- `skills.py`: Stichwortliste und Synonyme
- `extraktion.py`: findet Skills in einem Text
- `matching.py`: Vergleich und Passung
- `analyzer.py`: Kommandozeile und Ausgabe

## Regeln
- Nach jeder Code-Änderung laufen die Tests mit `python -m pytest`.
- `profil.md` enthält persönliche Daten und wird nie committet.
- Skills werden nur als ganze Wörter gesucht (Java ist nicht JavaScript).
