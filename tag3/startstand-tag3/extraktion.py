"""Findet Skills in einem Text (Stellenanzeige oder Profil)."""
import re

from skills import NICHT_NACH_PUNKT, SKILLS, SYNONYME


def _kommt_vor(begriff, text):
    """True, wenn begriff als ganzes Wort im Text steht (Groß-/Kleinschreibung egal)."""
    davor = r"(?<![\w.])" if begriff in NICHT_NACH_PUNKT else r"(?<![\w])"
    muster = davor + re.escape(begriff) + r"(?![\w])"
    return re.search(muster, text, re.IGNORECASE) is not None


def finde_skills(text):
    """Gibt die Menge der Skills zurück, die im Text vorkommen."""
    gefunden = {skill for skill in SKILLS if _kommt_vor(skill, text)}
    for synonym, skill in SYNONYME.items():
        if _kommt_vor(synonym, text):
            gefunden.add(skill)
    return gefunden
