# Befehle zum Kopieren

Öffnen Sie diese Datei im Browser auf Ihrem Remote-PC (github.com/maxitoryeli/claude-code-kurs, Datei BEFEHLE.md). Markieren Sie einen Block, kopieren Sie ihn und fügen Sie ihn im Terminal Ihres Codespace ein. So müssen Sie nichts abtippen.

## Tag 1: Ins Kassenbuch wechseln (erst in Claude /exit eingeben)

```bash
cd /workspaces/claude-code-kurs/tag1/beispiel-kassenbuch
claude
```

## Tag 1: Profil schützen (im Ordner stellen-analyzer)

```bash
echo profil.md > .gitignore
echo privat/ >> .gitignore
cat .gitignore
```

## Tag 1: Auftrag für den Analyzer (in Claude einfügen, nicht ins Terminal)

```text
Schreibe ein Python-Skript analyzer.py. Es liest eine Stellenanzeige als Textdatei und eine Profildatei profil.md, findet Skills über eine Stichwortliste, berechnet die Passung in Prozent und gibt Stelle, Passung, erfüllte und fehlende Skills aus. Aufruf: python analyzer.py <anzeige.txt> --profil profil.md. Mach zuerst einen kurzen Plan.
```

## Jeden Morgen: die Morgenroutine (ab Tag 2)

Vorher auf GitHub offene Pull Requests vom Vortag mergen (Pull requests, Merge pull request).

Ersetzen Sie N durch die Nummer des Kurstags. Fertige Blöcke für jeden Tag stehen weiter unten.

```bash
cd /workspaces/claude-code-kurs
git switch main && git pull
# Material des Tages holen (Block des Tages unten)
```

## Tag 2

```bash
cd /workspaces/claude-code-kurs
git switch main && git pull
curl -L https://github.com/maxitoryeli/claude-code-kurs/archive/main.tar.gz | tar xz --strip-components=1 claude-code-kurs-main/tag2
git add tag2
git commit -m "Material Tag 2" && git push
```

## Tag 2: Beispieltest (Datei tests/test_demo.py in tag3/startstand-tag3)

```python
# tests/test_demo.py
# 1  Zwei Funktionen aus matching.py holen
from matching import vergleiche, passung

# 2  Ein Test ist eine Funktion, Name beginnt mit test_
def test_passung_gerundet():
    # Anzeige will Python, Git, SQL. Profil hat Python, Git.
    erfuellt, fehlt = vergleiche({"Python", "Git", "SQL"}, {"Python", "Git"})
    # 3  Stelle sicher: 2 von 3 sind gerundet 67 Prozent
    assert passung(erfuellt, {"Python", "Git", "SQL"}) == 67

# 4  Randfall: Anzeige ganz ohne Skills ergibt 0
def test_keine_anforderungen():
    assert passung(set(), set()) == 0
```

## Tag 2: Vorher- und Nachher-Stand beim Umbau (im Ordner tag2/tag2-startcode)

Vor dem Umbau (die erste Zeile legt das Profil an, falls es noch fehlt):

```bash
cp -n profil_beispiel.md profil.md
for a in anzeigen/*.txt; do python analyzer.py $a --profil profil.md; done > vorher.txt
```

Nach dem Umbau:

```bash
for a in anzeigen/*.txt; do python analyzer.py $a --profil profil.md; done > nachher.txt
diff vorher.txt nachher.txt
```

## Tag 3

```bash
cd /workspaces/claude-code-kurs
git switch main && git pull
curl -L https://github.com/maxitoryeli/claude-code-kurs/archive/main.tar.gz | tar xz --strip-components=1 claude-code-kurs-main/tag3
git add tag3
git commit -m "Material Tag 3" && git push
```

## Tag 4

```bash
cd /workspaces/claude-code-kurs
git switch main && git pull
curl -L https://github.com/maxitoryeli/claude-code-kurs/archive/main.tar.gz | tar xz --strip-components=1 claude-code-kurs-main/tag4
cp -r tag4/startstand-tag4 analyzer
cp analyzer/profil_beispiel.md analyzer/profil.md
git add tag4 analyzer
git commit -m "Material Tag 4" && git push
```

## Tag 5

```bash
cd /workspaces/claude-code-kurs
git switch main && git pull
curl -L https://github.com/maxitoryeli/claude-code-kurs/archive/main.tar.gz | tar xz --strip-components=1 claude-code-kurs-main/tag5
git add tag5
git commit -m "Material Tag 5" && git push
```

## Tag 6

```bash
cd /workspaces/claude-code-kurs
git switch main && git pull
curl -L https://github.com/maxitoryeli/claude-code-kurs/archive/main.tar.gz | tar xz --strip-components=1 claude-code-kurs-main/tag6
git add tag6
git commit -m "Material Tag 6" && git push
```

## Tag 7

```bash
cd /workspaces/claude-code-kurs
git switch main && git pull
curl -L https://github.com/maxitoryeli/claude-code-kurs/archive/main.tar.gz | tar xz --strip-components=1 claude-code-kurs-main/tag7
cp -r tag7/abschluss-vorlage abschluss
git add tag7 abschluss
git commit -m "Material Tag 7" && git push
```

## Tag 8

```bash
cd /workspaces/claude-code-kurs
git switch main && git pull
curl -L https://github.com/maxitoryeli/claude-code-kurs/archive/main.tar.gz | tar xz --strip-components=1 claude-code-kurs-main/tag8
git add tag8
git commit -m "Material Tag 8" && git push
```

## Am Ende jedes Tages

Erst auf GitHub offene Pull Requests mergen (Pull requests, Merge pull request). Dann:

```bash
cd /workspaces/claude-code-kurs
git switch main && git pull
git add notizen
git commit -m "Notizen" && git push
```

Dann links unten auf **Codespaces** klicken, **Stop Current Codespace**, und in cloud.alfanetz abmelden.

Hinweis: Meldet git *nothing to commit*, ist schon alles gespeichert. Das ist in Ordnung.
