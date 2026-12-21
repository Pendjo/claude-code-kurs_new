#!/usr/bin/env python3
"""Stellen-Analyzer: vergleicht eine Stellenanzeige mit einem Skill-Profil.

Aufruf:
    python analyzer.py <anzeige.txt> --profil profil.md
"""

import argparse
import re
import sys
from pathlib import Path

# Stichwortliste: Anzeigename -> Suchbegriffe (Regex, ohne Beachtung von Groß/Klein).
# Wortgrenzen werden automatisch ergänzt, damit z. B. "Java" nicht in "JavaScript"
# und "Git" nicht in "GitHub" gefunden wird.
SKILLS = {
    "Python": [r"python"],
    "Java": [r"java"],
    "JavaScript": [r"javascript", r"js"],
    "TypeScript": [r"typescript"],
    "Bash": [r"bash", r"shell"],
    "SQL": [r"sql", r"mysql", r"postgresql", r"postgres"],
    "FastAPI": [r"fastapi"],
    "REST-APIs": [r"rest(-apis?)?"],
    "pandas": [r"pandas"],
    "Git": [r"git"],
    "GitHub Actions": [r"github actions"],
    "Linux": [r"linux"],
    "Docker": [r"docker"],
    "Kubernetes": [r"kubernetes", r"k8s"],
    "CI/CD": [r"ci/cd"],
    "Terraform": [r"terraform"],
    "AWS": [r"aws"],
    "Azure": [r"azure"],
    "Power BI": [r"power ?bi"],
    "Tableau": [r"tableau"],
    "Scrum": [r"scrum"],
    "LLM": [r"llms?(-apis?)?", r"large language models?"],
    "MCP": [r"mcp"],
    "Claude Code": [r"claude code"],
    "Tests": [r"automatisierte tests", r"unit-?tests?", r"pytest"],
}

_PATTERNS = {
    name: re.compile(
        r"(?<![\w])(?:" + "|".join(terms) + r")(?![\w])", re.IGNORECASE
    )
    for name, terms in SKILLS.items()
}


def find_skills(text: str) -> list[str]:
    """Liefert alle Skills der Stichwortliste, die im Text vorkommen."""
    return [name for name, pattern in _PATTERNS.items() if pattern.search(text)]


def read_job(path: Path) -> tuple[str, str]:
    """Liest die Anzeige; erste nicht-leere Zeile ist der Stellentitel."""
    text = path.read_text(encoding="utf-8")
    title = next((line.strip() for line in text.splitlines() if line.strip()), "(ohne Titel)")
    return title, text


def read_profile_skills(path: Path) -> set[str]:
    """Liest die Aufzählungspunkte unter '## Skills' und normalisiert sie."""
    lines = path.read_text(encoding="utf-8").splitlines()
    in_skills = False
    found_section = False
    items = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("#"):
            in_skills = stripped.lstrip("#").strip().lower() == "skills"
            found_section = found_section or in_skills
            continue
        if in_skills and stripped.startswith(("-", "*")):
            items.append(stripped[1:].strip())

    if not found_section:
        print(f"Warnung: Kein Abschnitt '## Skills' in {path} gefunden.", file=sys.stderr)

    # Über dieselbe Stichwortliste normalisieren (Synonyme), sonst Originalname behalten.
    skills = set()
    for item in items:
        matches = find_skills(item)
        skills.update(matches if matches else [item])
    return skills


def main() -> int:
    parser = argparse.ArgumentParser(description="Vergleicht eine Stellenanzeige mit einem Skill-Profil.")
    parser.add_argument("anzeige", type=Path, help="Stellenanzeige als Textdatei")
    parser.add_argument("--profil", type=Path, default=Path("profil.md"), help="Profildatei (Standard: profil.md)")
    args = parser.parse_args()

    for path in (args.anzeige, args.profil):
        if not path.is_file():
            print(f"Fehler: Datei nicht gefunden: {path}", file=sys.stderr)
            return 1

    title, text = read_job(args.anzeige)
    required = find_skills(text)
    profile = read_profile_skills(args.profil)

    fulfilled = [s for s in required if s in profile]
    missing = [s for s in required if s not in profile]

    print(f"Stelle:          {title}")
    if required:
        score = round(len(fulfilled) / len(required) * 100)
        print(f"Passung:         {score} % ({len(fulfilled)} von {len(required)} Skills)")
    else:
        print("Passung:         keine bekannten Skills in der Anzeige gefunden")
    print(f"Erfüllte Skills: {', '.join(fulfilled) or '-'}")
    print(f"Fehlende Skills: {', '.join(missing) or '-'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
