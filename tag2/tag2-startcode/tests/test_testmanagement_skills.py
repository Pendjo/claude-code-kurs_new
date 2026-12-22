import pytest

from analyzer import berechne_passung
from extraktion import finde_skills
from skills import SKILLS

NEUE_SKILLS = ["Testmanagement", "Testautomatisierung", "Fehlermanagement", "ISTQB", "Jira"]


@pytest.mark.parametrize("skill", NEUE_SKILLS)
def test_skill_wird_unabhaengig_von_der_schreibweise_erkannt(skill):
    for schreibweise in (skill, skill.lower(), skill.upper()):
        assert finde_skills(f"Erfahrung mit {schreibweise}.") == [skill]


@pytest.mark.parametrize("skill", NEUE_SKILLS)
def test_mehrfachnennung_zaehlt_nur_einmal(skill):
    assert finde_skills(f"{skill}, {skill.upper()} und {skill}-Kenntnisse") == [skill]


@pytest.mark.parametrize("text, skill", [
    ("ISTQB-Zertifizierung", "ISTQB"),
    ("JIRA/Confluence", "Jira"),
    ("Testmanagement-Tools", "Testmanagement"),
])
def test_skill_wird_in_zusammensetzung_mit_trennzeichen_erkannt(text, skill):
    assert finde_skills(text) == [skill]


@pytest.mark.parametrize("text", [
    "Testmanager",
    "Management von Tests",
    "Testautomat",
    "Automatisierung",
    "Fehlermanagementsystem",
    "Fehlerbehebung",
    "Jirafe",
])
def test_aehnliche_woerter_werden_nicht_erkannt(text):
    assert finde_skills(text) == []


def test_skill_liste_enthaelt_keine_doppelten_eintraege():
    kleingeschrieben = [skill.lower() for skill in SKILLS]
    assert len(kleingeschrieben) == len(set(kleingeschrieben))


def test_passung_fuer_testmanager_anzeige():
    gefordert = finde_skills("Testmanagement, Testautomatisierung, ISTQB und Jira")
    vorhanden = finde_skills("- Testmanagement\n- Jira")

    assert berechne_passung(gefordert, vorhanden) == (
        50, ["Jira", "Testmanagement"], ["ISTQB", "Testautomatisierung"],
    )
