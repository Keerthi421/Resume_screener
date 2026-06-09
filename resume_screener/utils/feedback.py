"""AI-powered resume feedback generation."""

from typing import Dict, Set, List


def generate_feedback(
    resume_text: str,
    jd_text: str,
    matched_skills: Set[str],
    missing_skills: Set[str],
    additional_skills: Set[str],
    ats_score: float,
    match_score: float,
    score_breakdown: Dict[str, float],
) -> Dict[str, List[str]]:
    """Generate recruiter-style feedback based on analysis results.

    Returns dict with keys: strengths, weaknesses, recommendations.
    """
    strengths = []
    weaknesses = []
    recommendations = []

    # --- Strengths ---
    if len(matched_skills) >= 5:
        strengths.append(f"Strong skill alignment with {len(matched_skills)} matching skills.")
    elif len(matched_skills) >= 3:
        strengths.append(f"Good foundation with {len(matched_skills)} relevant skills.")

    if additional_skills:
        top_extra = sorted(additional_skills)[:5]
        strengths.append(
            f"Brings additional value with skills like {', '.join(s.title() for s in top_extra)}."
        )

    if score_breakdown.get("Experience Relevance", 0) >= 70:
        strengths.append("Demonstrates strong relevant experience with action-oriented language.")

    if score_breakdown.get("Education Match", 0) >= 70:
        strengths.append("Education background aligns well with the role requirements.")

    if score_breakdown.get("Resume Completeness", 0) >= 80:
        strengths.append("Well-structured resume with all key sections present.")

    if match_score >= 75:
        strengths.append(f"High semantic relevance ({match_score}%) to the job description.")

    if ats_score >= 70:
        strengths.append("Resume is well-optimized for ATS systems.")

    if not strengths:
        strengths.append("Resume demonstrates some relevant background for this position.")

    # --- Weaknesses ---
    if len(missing_skills) >= 5:
        weaknesses.append(
            f"Significant skill gap: missing {len(missing_skills)} required skills."
        )
    elif len(missing_skills) >= 2:
        weaknesses.append(
            f"Missing {len(missing_skills)} skills mentioned in the job description."
        )

    if score_breakdown.get("Experience Relevance", 0) < 50:
        weaknesses.append("Limited evidence of directly relevant experience.")

    if score_breakdown.get("Education Match", 0) < 40:
        weaknesses.append("Education section could be strengthened or is missing details.")

    if score_breakdown.get("Formatting Quality", 0) < 50:
        weaknesses.append("Resume formatting could be improved (missing contact info or links).")

    if score_breakdown.get("Resume Completeness", 0) < 60:
        weaknesses.append("Resume is missing one or more standard sections (projects, skills, etc.).")

    if match_score < 50:
        weaknesses.append("Overall content relevance to the job description is low.")

    if not weaknesses:
        weaknesses.append("Minor areas for improvement identified — see recommendations.")

    # --- Recommendations ---
    if missing_skills:
        top_missing = sorted(missing_skills)[:5]
        recommendations.append(
            f"Add experience or projects showcasing: {', '.join(s.title() for s in top_missing)}."
        )

    if score_breakdown.get("Experience Relevance", 0) < 60:
        recommendations.append(
            "Use stronger action verbs (developed, implemented, optimized) and quantify achievements."
        )

    if score_breakdown.get("Resume Completeness", 0) < 80:
        recommendations.append("Ensure resume includes Education, Skills, Projects, and Experience sections.")

    if score_breakdown.get("Formatting Quality", 0) < 70:
        recommendations.append("Add LinkedIn/GitHub profile links and ensure contact information is visible.")

    if match_score < 60:
        recommendations.append(
            "Tailor the resume summary and skills section to mirror the job description language."
        )

    if ats_score < 60:
        recommendations.append(
            "Incorporate more keywords from the job description naturally into experience descriptions."
        )

    recommendations.append("Consider adding measurable outcomes (e.g., 'reduced latency by 40%').")

    return {
        "strengths": strengths,
        "weaknesses": weaknesses,
        "recommendations": recommendations,
    }
