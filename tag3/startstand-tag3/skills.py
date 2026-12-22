"""Stichwortliste der Skills, die der Analyzer erkennt."""

SKILLS = [
    "Python", "Java", "JavaScript", "TypeScript", "SQL", "Git", "Linux", "Bash",
    "Docker", "Kubernetes", "Terraform", "CI/CD", "AWS", "Azure", "pandas",
    "Power BI", "Tableau", "Scrum", "FastAPI", "PostgreSQL", "MySQL",
    "Testmanagement", "Testautomatisierung", "Fehlermanagement", "ISTQB", "Jira",
]

# Abkürzungen und andere Schreibweisen, die auf einen Skill zeigen
SYNONYME = {
    "K8s": "Kubernetes",
    "JS": "JavaScript",
    "Postgres": "PostgreSQL",
}

# Zählen nicht direkt nach einem Punkt: Node.js und Vue.js sind nicht JavaScript
NICHT_NACH_PUNKT = {"JS"}
