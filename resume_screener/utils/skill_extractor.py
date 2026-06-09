"""Skill extraction from resumes and job descriptions."""

import re
from typing import Set, Dict, List

# Comprehensive skills database organized by category
SKILLS_DATABASE = {
    "Programming Languages": [
        "python", "java", "javascript", "typescript", "c++", "c#", "c",
        "ruby", "go", "golang", "rust", "scala", "kotlin", "swift",
        "php", "r", "matlab", "perl", "shell", "bash", "powershell",
        "dart", "lua", "haskell", "elixir", "clojure", "groovy",
    ],
    "Web Frameworks": [
        "react", "reactjs", "react.js", "angular", "angularjs", "vue",
        "vuejs", "vue.js", "nextjs", "next.js", "nuxt", "svelte",
        "django", "flask", "fastapi", "express", "expressjs", "spring",
        "spring boot", "rails", "ruby on rails", "laravel", "asp.net",
        "gatsby", "remix", "nestjs",
    ],
    "Data Science & ML": [
        "machine learning", "deep learning", "natural language processing",
        "nlp", "computer vision", "tensorflow", "pytorch", "keras",
        "scikit-learn", "sklearn", "pandas", "numpy", "scipy", "matplotlib",
        "seaborn", "plotly", "hugging face", "transformers", "opencv",
        "spacy", "nltk", "xgboost", "lightgbm", "catboost",
        "reinforcement learning", "generative ai", "llm", "gpt",
        "bert", "neural networks", "random forest", "svm",
        "data mining", "feature engineering", "model deployment",
    ],
    "Databases": [
        "sql", "mysql", "postgresql", "postgres", "mongodb", "redis",
        "elasticsearch", "cassandra", "dynamodb", "sqlite", "oracle",
        "sql server", "mariadb", "neo4j", "couchdb", "firebase",
        "supabase", "cockroachdb", "influxdb", "timescaledb",
    ],
    "Cloud & DevOps": [
        "aws", "amazon web services", "azure", "gcp", "google cloud",
        "docker", "kubernetes", "k8s", "terraform", "ansible", "jenkins",
        "ci/cd", "github actions", "gitlab ci", "circleci", "travis ci",
        "nginx", "apache", "linux", "unix", "serverless", "lambda",
        "ec2", "s3", "ecs", "eks", "cloudformation", "heroku",
        "vercel", "netlify", "digitalocean",
    ],
    "Tools & Platforms": [
        "git", "github", "gitlab", "bitbucket", "jira", "confluence",
        "slack", "trello", "figma", "postman", "swagger", "graphql",
        "rest api", "restful", "microservices", "kafka", "rabbitmq",
        "celery", "airflow", "spark", "hadoop", "databricks",
        "snowflake", "tableau", "power bi", "looker", "grafana",
    ],
    "Soft Skills": [
        "leadership", "communication", "teamwork", "problem solving",
        "critical thinking", "project management", "agile", "scrum",
        "kanban", "mentoring", "collaboration", "time management",
        "presentation", "stakeholder management",
    ],
}

# Flatten for quick lookup
ALL_SKILLS = set()
SKILL_TO_CATEGORY = {}
for category, skills in SKILLS_DATABASE.items():
    for skill in skills:
        ALL_SKILLS.add(skill.lower())
        SKILL_TO_CATEGORY[skill.lower()] = category


def extract_skills(text: str) -> Set[str]:
    """Extract skills from text using the skills database.

    Uses word-boundary matching to avoid false positives.
    """
    text_lower = text.lower()
    found_skills = set()

    for skill in ALL_SKILLS:
        # Escape special regex characters in skill names
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.add(skill)

    # Handle common abbreviations and variations
    abbreviation_map = {
        "js": "javascript",
        "ts": "typescript",
        "k8s": "kubernetes",
        "ml": "machine learning",
        "dl": "deep learning",
        "cv": "computer vision",
        "ai": "generative ai",
    }
    for abbr, full in abbreviation_map.items():
        pattern = r'\b' + re.escape(abbr) + r'\b'
        if re.search(pattern, text_lower) and full in ALL_SKILLS:
            found_skills.add(full)

    return found_skills


def analyze_skills(resume_skills: Set[str], jd_skills: Set[str]) -> Dict[str, Set[str]]:
    """Compare resume skills against JD requirements."""
    return {
        "matched": resume_skills & jd_skills,
        "missing": jd_skills - resume_skills,
        "additional": resume_skills - jd_skills,
    }


def categorize_skills(skills: Set[str]) -> Dict[str, List[str]]:
    """Group skills by category."""
    categorized = {}
    for skill in skills:
        category = SKILL_TO_CATEGORY.get(skill.lower(), "Other")
        categorized.setdefault(category, []).append(skill.title())
    return categorized


def get_skill_coverage(resume_skills: Set[str], jd_skills: Set[str]) -> float:
    """Calculate skill coverage percentage."""
    if not jd_skills:
        return 100.0
    matched = len(resume_skills & jd_skills)
    return round((matched / len(jd_skills)) * 100, 1)
