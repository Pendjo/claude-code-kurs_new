# Issues für den Stellenanzeigen-Analyzer

Diese vier Issues legen Sie in Ihrem GitHub-Repo an (oder lassen Claude sie mit `gh issue create` anlegen).

## 1. Muss- und Kann-Anforderungen unterscheiden
Anzeigen schreiben oft „Wünschenswert:“ oder „Von Vorteil:“. Skills in solchen Zeilen sollen als Kann-Anforderung zählen. Die Passung in Prozent soll nur über die Muss-Anforderungen berechnet werden. Kann-Anforderungen werden getrennt ausgegeben.

## 2. Verständliche Meldung, wenn eine Datei fehlt
Wird eine Anzeige oder das Profil nicht gefunden, bricht das Programm mit einem langen Python-Fehler ab. Stattdessen soll eine kurze Meldung erscheinen, z. B. „Datei nicht gefunden: anzeigen/xyz.txt“.

## 3. Ausgabe als Tabelle
Die Ausgabe soll übersichtlicher werden: Skills in einer Tabelle mit den Spalten Skill, Muss/Kann, im Profil (ja/nein).

## 4. Mehrere Anzeigen auf einmal
`python analyzer.py anzeigen/*.txt` soll alle Anzeigen analysieren und am Ende eine Rangliste nach Passung ausgeben.
