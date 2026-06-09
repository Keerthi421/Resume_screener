"""ATS scoring engine with multi-category breakdown."""

import re
from typing import Dict, Tuple
from utils.skill_extractor import extract_skills, get_skill_coverage
from utils.pdf_parser import extract_sections


def calculate_keyword_score(resume_text: str, jd_text: str) -> float:
    """Score based on keyword/skill match (40% weight).

    Measures how many JD-required skills appear in the resume.
    """
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)
    coverage = get_skill_coverage(resume_skills, jd_skills)
    return round(coverage, 1)


def calculate_experience_score(resume_text: str, jd_text: str) -> float:
    """Score based on experience relevance (25% weight).

    Checks for experience-related keywords and years of experience.
    """
    score = 0.0
    text_lower = resume_text.lower()
    jd_lower = jd_text.lower()

    # Check for years of experience
    exp_pattern = r'(\d+)\+?\s*(?:years?|yrs?)\s*(?:of)?\s*(?:experience|exp)'
    resume_years = re.findall(exp_pattern, text_lower)
    jd_years = re.findall(exp_pattern, jd_lower)

    if resume_years:
        score += 30  # Has stated experience
        if jd_years:
            resume_max = max(int(y) for y in resume_years)
            jd_min = min(int(y) for y in jd_years)
            if resume_max >= jd_min:
                score += 30  # Meets minimum requirement

    # Check for experience-related keywords
    exp_keywords = [
        'developed', 'implemented', 'designed', 'built', 'managed',
        'led', 'created', 'optimized', 'maintained', 'deployed',
        'architected', 'collaborated', 'delivered', 'automated',
        'integrated', 'analyzed', 'improved', 'reduced', 'increased',
    ]
    matched_keywords = sum(1 for kw in exp_keywords if kw in text_lower)
    keyword_ratio = min(matched_keywords / max(len(exp_keywords) * 0.4, 1), 1.0)
    score += keyword_ratio * 40

    return min(round(score, 1), 100.0)


def calculate_education_score(resume_text: str) -> float:
    """Score based on education section (15% weight)."""
    text_lower = resume_text.lower()
    score = 0.0

    # Check for degree levels
    degrees = {
        r'\b(ph\.?d|doctorate)\b': 30,
        r'\b(master|m\.?s\.?|m\.?tech|mba|m\.?a\.?)\b': 25,
        r'\b(bachelor|b\.?s\.?|b\.?tech|b\.?e\.?|b\.?a\.?)\b': 20,
        r'\b(associate|diploma)\b': 15,
    }
    for pattern, pts in degrees.items():
        if re.search(pattern, text_lower):
            score = max(score, pts)

    # Check for university/college mention
    if re.search(r'\b(university|college|institute|school)\b', text_lower):
        score += 20

    # Check for graduation year
    if re.search(r'\b(20\d{2}|19\d{2})\b', text_lower):
        score += 10

    # Check for relevant fields
    fields = ['computer science', 'engineering', 'information technology',
              'data science', 'mathematics', 'statistics', 'physics']
    if any(f in text_lower for f in fields):
        score += 20

    return min(round(score, 1), 100.0)


def calculate_completeness_score(resume_text: str) -> float:
    """Score based on resume completeness (10% weight).

    Checks for presence of key sections.
    """
    sections = extract_sections(resume_text)
    required = ['education', 'experience', 'skills', 'projects']
    found = sum(1 for s in required if sections.get(s, False))
    # Bonus for summary and certifications
    bonus = sum(1 for s in ['summary', 'certifications'] if sections.get(s, False))
    score = (found / len(required)) * 80 + (bonus / 2) * 20
    return round(min(score, 100.0), 1)


def calculate_formatting_score(resume_text: str) -> float:
    """Score based on formatting quality (10% weight)."""
    score = 50.0  # Base score

    # Check text length (too short or too long is bad)
    word_count = len(resume_text.split())
    if 200 <= word_count <= 1200:
        score += 20
    elif word_count < 100:
        score -= 20

    # Check for contact info patterns
    if re.search(r'[\w.]+@[\w.]+\.\w+', resume_text):
        score += 10
    if re.search(r'[\+]?[\d\s\-\(\)]{10,}', resume_text):
        score += 10
    if re.search(r'(linkedin|github)', resume_text.lower()):
        score += 10

    return min(round(score, 1), 100.0)


def calculate_ats_score(resume_text: str, jd_text: str) -> Tuple[float, Dict[str, float]]:
    """Calculate the overall ATS score with category breakdown.

    Weights:
        Keyword Match: 40%
        Experience Relevance: 25%
        Education Match: 15%
        Resume Completeness: 10%
        Formatting Quality: 10%

    Returns:
        (overall_score, breakdown_dict)
    """
    breakdown = {
        "Keyword Match": calculate_keyword_score(resume_text, jd_text),
        "Experience Relevance": calculate_experience_score(resume_text, jd_text),
        "Education Match": calculate_education_score(resume_text),
        "Resume Completeness": calculate_completeness_score(resume_text),
        "Formatting Quality": calculate_formatting_score(resume_text),
    }

    weights = {
        "Keyword Match": 0.40,
        "Experience Relevance": 0.25,
        "Education Match": 0.15,
        "Resume Completeness": 0.10,
        "Formatting Quality": 0.10,
    }

    overall = sum(breakdown[k] * weights[k] for k in breakdown)
    return round(overall, 1), breakdown
