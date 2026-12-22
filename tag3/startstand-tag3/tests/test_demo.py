# 1 Zwei Funktionen aus matching.py holen
from matching import vergleiche, passung


# 2 Ein Test ist eine Funktion, Name beginnt mit test_
def test_passung_gerundet():
    # Anzeige will Python, Git, SQL. Profil hat Python, Git.
    erfuellt, fehlt = vergleiche({"Python", "Git", "SQL"}, {"Python", "Git"})
    # 3 Stelle sicher: 2 von 3 sind gerundet 67 Prozent
    assert passung(erfuellt, {"Python", "Git", "SQL"}) == 67


# 4 Randfall: Anzeige ganz ohne Skills ergibt 0
def test_keine_anforderungen():
    assert passung(set(), set()) == 0
