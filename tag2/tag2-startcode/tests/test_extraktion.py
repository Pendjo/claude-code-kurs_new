import pytest

from extraktion import finde_skills


@pytest.mark.parametrize("text", ["JS", "js", "Kenntnisse in JS.", "JS/HTML", "JS-Frameworks"])
def test_js_wird_als_javascript_erkannt(text):
    assert finde_skills(text) == ["JavaScript"]


def test_javascript_und_js_zaehlen_nur_einmal():
    assert finde_skills("JavaScript (JS)") == ["JavaScript"]


def test_json_ist_kein_javascript():
    assert finde_skills("Datenaustausch mit JSON") == []


def test_js_wird_neben_json_erkannt():
    assert finde_skills("JSON und JS") == ["JavaScript"]


@pytest.mark.parametrize("text", ["Node.js", "Vue.js", "Node.JS"])
def test_js_frameworks_sind_nicht_automatisch_javascript(text):
    assert finde_skills(text) == []
