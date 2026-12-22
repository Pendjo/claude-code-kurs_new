import subprocess
import sys
from pathlib import Path

from analyzer import berechne_passung
from extraktion import finde_skills

ANALYZER = Path(__file__).resolve().parent.parent / "analyzer.py"


def test_js_fehlt_im_profil():
    gefordert = finde_skills("Wir suchen Python und JS")
    vorhanden = finde_skills("- Python")

    assert berechne_passung(gefordert, vorhanden) == (50, ["Python"], ["JavaScript"])


def test_js_im_profil_erfuellt_javascript():
    gefordert = finde_skills("Python und JavaScript")
    vorhanden = finde_skills("- Python\n- JS")

    assert berechne_passung(gefordert, vorhanden) == (100, ["JavaScript", "Python"], [])


def test_ohne_geforderte_skills_ist_die_passung_null():
    assert berechne_passung([], ["Python"]) == (0, [], [])


def test_programmaufruf_zeigt_javascript_als_fehlend(tmp_path):
    anzeige = tmp_path / "anzeige.txt"
    anzeige.write_text("Entwickler (m/w/d)\nPython und JS\n", encoding="utf-8")
    profil = tmp_path / "testprofil.md"
    profil.write_text("- Python\n", encoding="utf-8")

    ergebnis = subprocess.run(
        [sys.executable, str(ANALYZER), str(anzeige), "--profil", str(profil)],
        capture_output=True, encoding="utf-8", check=True,
        env={"PYTHONIOENCODING": "utf-8"},
    )

    assert ergebnis.stdout.splitlines() == [
        "Stelle:   Entwickler (m/w/d)",
        "Passung:  50 %",
        "Erfüllt:  Python",
        "Fehlt:    JavaScript",
    ]
