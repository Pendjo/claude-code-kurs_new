from matching import passung, fehlende, normalisiere


def test_passung_alles_erfuellt():
    assert passung(["Python", "Git"], ["Python", "Git", "SQL"]) == 100


def test_fehlende():
    assert fehlende(["SQL", "Docker"], ["SQL"]) == ["Docker"]


# Fehler 1: Groß-/Kleinschreibung
def test_passung_ignoriert_gross_klein():
    assert passung(["python", "GIT"], ["Python", "Git"]) == 100


def test_fehlende_ignoriert_gross_klein():
    assert fehlende(["python", "Docker"], ["Python"]) == ["Docker"]


def test_normalisiere_duplikate_ignorieren_gross_klein():
    assert normalisiere(["Python", " python "]) == ["Python"]


# Fehler 2: Rundung
def test_passung_rundet_auf():
    assert passung(["Python", "Git", "SQL"], ["Python", "Git"]) == 67


def test_passung_rundet_ab():
    assert passung(["Python", "Git", "SQL"], ["Python"]) == 33


# Fehler 3: leere Eingaben
def test_passung_ohne_anforderungen():
    assert passung([], ["Python"]) == 100


def test_passung_leeres_profil():
    assert passung(["Python"], []) == 0
