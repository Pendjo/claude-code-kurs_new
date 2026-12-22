import re

from skills import ABKUERZUNGEN, SKILLS


def _kommt_vor(begriff, text):
    muster = r"(?<!\w)" + re.escape(begriff) + r"(?!\w)"
    return re.search(muster, text, re.IGNORECASE) is not None


def _abkuerzung_kommt_vor(abkuerzung, text):
    # Kein Punkt direkt davor: "Node.js" und "Vue.js" sind eigene Skills.
    muster = r"(?<![\w.])" + re.escape(abkuerzung) + r"(?!\w)"
    return re.search(muster, text, re.IGNORECASE) is not None


def finde_skills(text):
    """Liefert alle bekannten Skills im Text, auch wenn nur ihre Abkürzung vorkommt."""
    ueber_abkuerzung = {
        skill for abkuerzung, skill in ABKUERZUNGEN.items()
        if _abkuerzung_kommt_vor(abkuerzung, text)
    }
    return [skill for skill in SKILLS if skill in ueber_abkuerzung or _kommt_vor(skill, text)]
