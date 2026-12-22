import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest

from extraktion import finde_skills
from matching import passung, vergleiche
from analyzer import analysiere
from skills import SKILLS

TESTMANAGEMENT_SKILLS = [
    "Testmanagement", "Testautomatisierung", "Fehlermanagement", "ISTQB", "Jira",
]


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


@pytest.mark.parametrize("text", ["JS", "js", "Kenntnisse in JS.", "JS-Frameworks", "JSON und JS", "Node.js und JS"])
def test_synonym_js(text):
    assert finde_skills(text) == {"JavaScript"}


@pytest.mark.parametrize("text", ["Node.js", "Vue.js", "NODE.JS"])
def test_js_frameworks_sind_nicht_automatisch_javascript(text):
    assert finde_skills(text) == set()


@pytest.mark.parametrize("text, skill", [("Docker.K8s", "Kubernetes"), ("SQL.Postgres", "PostgreSQL")])
def test_andere_synonyme_gelten_weiter_nach_einem_punkt(text, skill):
    assert skill in finde_skills(text)


@pytest.mark.parametrize("skill", TESTMANAGEMENT_SKILLS)
def test_testmanagement_skill_in_jeder_schreibweise(skill):
    for schreibweise in (skill, skill.lower(), skill.upper()):
        assert finde_skills(f"Erfahrung mit {schreibweise}.") == {skill}


@pytest.mark.parametrize("text", [
    "Testmanager", "Testautomat", "Automatisierung", "Fehlermanagementsystem", "Fehlerbehebung", "Jirafe",
])
def test_aehnliche_woerter_werden_nicht_erkannt(text):
    assert finde_skills(text) == set()


def test_skill_liste_enthaelt_keine_doppelten_eintraege():
    kleingeschrieben = [skill.lower() for skill in SKILLS]
    assert len(kleingeschrieben) == len(set(kleingeschrieben))


def test_mehrfachnennungen_zaehlen_in_der_passung_nur_einmal():
    ergebnis = analysiere("Jira, JIRA, Jira-Kenntnisse, JS und JavaScript", "- Jira")
    assert ergebnis["passung"] == 50
    assert ergebnis["erfuellt"] == ["Jira"]
    assert ergebnis["fehlt"] == ["JavaScript"]


def test_js_fehlt_im_profil():
    ergebnis = analysiere("Python und JS", "- Python")
    assert ergebnis["passung"] == 50
    assert ergebnis["fehlt"] == ["JavaScript"]
