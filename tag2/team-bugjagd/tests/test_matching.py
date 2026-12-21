from matching import passung, fehlende


def test_passung_alles_erfuellt():
    assert passung(["Python", "Git"], ["Python", "Git", "SQL"]) == 100


def test_fehlende():
    assert fehlende(["SQL", "Docker"], ["SQL"]) == ["Docker"]
