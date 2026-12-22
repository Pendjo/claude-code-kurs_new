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
  - `lies_argumente`: Pfade von Anzeige und Profil aus dem Aufruf
  - `analysiere`: verbindet Extraktion und Matching zu einem Ergebnis
  - `formatiere`: baut den Ausgabetext
  - `main`: verbindet nur die Schritte
- `tests/test_analyzer.py`: Tests der einzelnen Funktionen
- `tests/test_ausgabe.py`: startet das Programm für alle fünf Anzeigen und prüft die komplette Ausgabe
- `tests/test_demo.py`: Übungsbeispiel zu `matching.py`

## Regeln
- Nach jeder Code-Änderung laufen die Tests mit `python -m pytest`.
- `profil.md` enthält persönliche Daten und wird nie committet.
- Skills werden nur als ganze Wörter gesucht (Java ist nicht JavaScript).
