import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from extraktion import finde_skills
from matching import passung, vergleiche
from analyzer import analysiere


def test_findet_python():
    assert "Python" in finde_skills("Erfahrung mit Python")


def test_java_nicht_in_javascript():
    assert finde_skills("Wir nutzen JavaScript") == {"JavaScript"}


def test_gross_kleinschreibung_egal():
    assert "Python" in finde_skills("python und git")


def test_vergleiche():
    erfuellt, fehlt = vergleiche({"A", "B", "C"}, {"A", "B"})
    assert erfuellt == {"A", "B"} and fehlt == {"C"}


def test_passung_rundet():
    assert passung({"A", "B"}, {"A", "B", "C"}) == 67


def test_passung_ohne_anforderungen():
    assert passung(set(), set()) == 0


def test_analyse_leipzig():
    with open("anzeigen/01_python_entwickler_leipzig.txt", encoding="utf-8") as f:
        anzeige = f.read()
    with open("profil_beispiel.md", encoding="utf-8") as f:
        profil = f.read()
    assert analysiere(anzeige, profil)["passung"] == 62


def test_synonym_k8s():
    assert "Kubernetes" in finde_skills("Betrieb von K8s-Clustern")


def test_synonym_js_nicht_in_json():
    assert "JavaScript" not in finde_skills("Daten im JSON-Format")


def test_synonym_postgres():
    assert "PostgreSQL" in finde_skills("Datenbank: Postgres")
