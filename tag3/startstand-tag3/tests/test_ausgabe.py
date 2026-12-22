"""Hält das aktuelle Verhalten von analyzer.py fest.

Die Tests starten das Programm wie auf der Kommandozeile und prüfen nur die
Ausgabe. Sie bleiben deshalb gültig, wenn sich der Code im Inneren ändert.
"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

PROJEKT = Path(__file__).resolve().parent.parent

ERWARTET = {
    "01_python_entwickler_leipzig.txt": """\
Stelle:   Python-Entwickler (m/w/d), Leipzig oder remote
Passung:  62 %
Erfüllt:  Docker, Git, Linux, Python, SQL
Fehlt:    CI/CD, FastAPI, PostgreSQL
""",
    "02_devops_muenchen.txt": """\
Stelle:   DevOps Engineer (m/w/d), München
Passung:  38 %
Erfüllt:  Docker, Linux, Python
Fehlt:    AWS, Bash, CI/CD, Kubernetes, Terraform
""",
    "03_data_analyst_hamburg.txt": """\
Stelle:   Data Analyst (m/w/d), Hamburg
Passung:  40 %
Erfüllt:  Python, SQL
Fehlt:    Power BI, Tableau, pandas
""",
    "04_fachinformatiker_koeln.txt": """\
Stelle:   Fachinformatiker Anwendungsentwicklung (m/w/d), Köln
Passung:  50 %
Erfüllt:  Git, SQL, Scrum
Fehlt:    Java, JavaScript, MySQL
""",
    "05_ki_entwickler_berlin.txt": """\
Stelle:   KI-Entwickler (m/w/d) mit Schwerpunkt LLM-Anwendungen, Berlin oder remote
Passung:  43 %
Erfüllt:  Docker, Git, Python
Fehlt:    AWS, Azure, CI/CD, TypeScript
""",
}


@pytest.mark.parametrize("datei", ERWARTET)
def test_ausgabe_mit_beispielprofil(datei):
    ergebnis = subprocess.run(
        [sys.executable, "analyzer.py", f"anzeigen/{datei}",
         "--profil", "profil_beispiel.md"],
        cwd=PROJEKT,
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        capture_output=True,
        encoding="utf-8",
    )
    assert ergebnis.returncode == 0, ergebnis.stderr
    assert ergebnis.stdout == ERWARTET[datei]
