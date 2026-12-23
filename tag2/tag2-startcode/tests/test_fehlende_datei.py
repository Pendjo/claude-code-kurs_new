"""Fehlt eine Datei, erscheint eine kurze Meldung statt eines Python-Fehlers."""
import os
import subprocess
import sys
from pathlib import Path

import pytest

ANALYZER = Path(__file__).resolve().parent.parent / "analyzer.py"


def starte(ordner, *argumente):
    return subprocess.run(
        [sys.executable, str(ANALYZER), *argumente],
        cwd=ordner,
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        capture_output=True,
        encoding="utf-8",
    )


@pytest.fixture
def ordner(tmp_path):
    (tmp_path / "anzeige.txt").write_text("Entwickler (m/w/d)\nPython\n", encoding="utf-8")
    (tmp_path / "testprofil.md").write_text("- Python\n", encoding="utf-8")
    return tmp_path


@pytest.mark.parametrize("argumente, fehlende_datei", [
    (["anzeigen/xyz.txt", "--profil", "testprofil.md"], "anzeigen/xyz.txt"),
    (["anzeige.txt", "--profil", "fehlt.md"], "fehlt.md"),
    (["anzeige.txt"], "profil.md"),
    (["anzeigen/xyz.txt", "--profil", "fehlt.md"], "anzeigen/xyz.txt"),
], ids=["anzeige", "profil", "standardprofil", "beide"])
def test_fehlende_datei_wird_kurz_gemeldet(ordner, argumente, fehlende_datei):
    ergebnis = starte(ordner, *argumente)

    assert ergebnis.stderr == f"Datei nicht gefunden: {fehlende_datei}\n"
    assert ergebnis.stdout == ""
    assert ergebnis.returncode == 1


def test_vorhandene_dateien_werden_weiter_ausgewertet(ordner):
    ergebnis = starte(ordner, "anzeige.txt", "--profil", "testprofil.md")

    assert ergebnis.returncode == 0, ergebnis.stderr
    assert "Passung:  100 %" in ergebnis.stdout
