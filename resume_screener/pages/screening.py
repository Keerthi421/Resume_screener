"""Resume Screening page — upload, analyze, and view results."""

import streamlit as st
from utils.pdf_parser import extract_text_from_pdf, extract_candidate_name, extract_sections
from utils.skill_extractor import extract_skills, analyze_skills, categorize_skills, get_skill_coverage
from utils.embeddings import compute_similarity
from utils.scorer import calculate_ats_score
from utils.feedback import generate_feedback
from components.ui import metric_card, skill_badges, score_bar, feedback_section, page_header
from components.charts import gauge_chart, score_breakdown_radar, skill_coverage_pie


SAMPLE_JD = """Senior Python Developer

We are looking for an experienced Python Developer to join our engineering team.

Requirements:
- 5+ years of experience with Python
- Strong experience with Django or FastAPI
- Experience with Docker and Kubernetes
- Familiarity with AWS services (EC2, S3, Lambda)
- Experience with PostgreSQL and Redis
- Knowledge of CI/CD pipelines and Git
- Experience with machine learning frameworks (TensorFlow or PyTorch) is a plus
- Strong understanding of REST APIs and microservices architecture
- Experience with Agile/Scrum methodologies
- Excellent communication and teamwork skills

Nice to have:
- Experience with React or Angular frontend frameworks
- Knowledge of GraphQL
- Experience with Kafka or RabbitMQ
- Contributions to open source projects

Education:
- Bachelor's degree in Computer Science or related field
"""


def render():
    page_header("Resume Screening", "Upload resumes and job description for AI-powered analysis")

    # --- Input Section ---
    col_resume, col_jd = st.columns([1, 1], gap="large")

    with col_resume:
        st.markdown("#### 📄 Upload Resumes")
        uploaded_files = st.file_uploader(
            "Upload PDF resumes",
            type=["pdf"],
            accept_multiple_files=True,
            help="Upload one or more PDF resumes for analysis",
        )

    with col_jd:
        st.markdown("#### 📋 Job Description")
        jd_tab1, jd_tab2, jd_tab3 = st.tabs(["Paste JD", "Upload JD PDF", "Sample JD"])
        with jd_tab1:
            jd_text = st.text_area("Paste the job description here", height=200,
                                   value=st.session_state.jd_text)
        with jd_tab2:
            jd_file = st.file_uploader("Upload JD as PDF", type=["pdf"], key="jd_pdf")
            if jd_file:
                jd_text = extract_text_from_pdf(jd_file) or ""
                if jd_text:
                    st.success("JD extracted successfully!")
                else:
                    st.error("Could not extract text from the JD PDF.")
        with jd_tab3:
            if st.button("Load Sample JD", type="secondary"):
                jd_text = SAMPLE_JD
                st.session_state.jd_text = SAMPLE_JD
                st.rerun()
            st.code(SAMPLE_JD[:300] + "...", language=None)

    st.session_state.jd_text = jd_text

    # --- Process Button ---
    if uploaded_files and jd_text.strip():
        if st.button("🚀 Analyze Resumes", type="primary", use_container_width=True):
            _process_resumes(uploaded_files, jd_text)
    elif not uploaded_files:
        st.warning("Upload at least one resume PDF to proceed.")
    elif not jd_text.strip():
        st.warning("Provide a job description to proceed.")

    # --- Display Results ---
    if st.session_state.processed and st.session_state.candidates:
        st.divider()
        st.markdown("### Analysis Results")

        tabs = st.tabs([c["name"] for c in st.session_state.candidates])
        for tab, candidate in zip(tabs, st.session_state.candidates):
            with tab:
                _render_candidate_detail(candidate)


def _process_resumes(uploaded_files, jd_text: str):
    """Process all uploaded resumes against the JD."""
    candidates = []
    progress = st.progress(0, text="Analyzing resumes...")

    for i, file in enumerate(uploaded_files):
        progress.progress((i + 1) / len(uploaded_files),
                          text=f"Processing {file.name}...")

        text = extract_text_from_pdf(file)
        if not text:
            st.error(f"Could not extract text from {file.name}. Skipping.")
            continue

        name = extract_candidate_name(text)
        resume_skills = extract_skills(text)
        jd_skills = extract_skills(jd_text)
        analysis = analyze_skills(resume_skills, jd_skills)
        match_score = compute_similarity(text, jd_text)
        ats_score, breakdown = calculate_ats_score(text, jd_text)
        overall = round(match_score * 0.5 + ats_score * 0.5, 1)

        fb = generate_feedback(
            text, jd_text,
            analysis["matched"], analysis["missing"], analysis["additional"],
            ats_score, match_score, breakdown,
        )

        candidates.append({
            "name": name,
            "filename": file.name,
            "text": text,
            "resume_skills": resume_skills,
            "jd_skills": jd_skills,
            "matched_skills": analysis["matched"],
            "missing_skills": analysis["missing"],
            "additional_skills": analysis["additional"],
            "match_score": match_score,
            "ats_score": ats_score,
            "overall_score": overall,
            "breakdown": breakdown,
            "feedback": fb,
            "sections": extract_sections(text),
        })

    # Sort by overall score and assign rank
    candidates.sort(key=lambda c: c["overall_score"], reverse=True)
    for idx, c in enumerate(candidates):
        c["rank"] = idx + 1

    st.session_state.candidates = candidates
    st.session_state.processed = True
    progress.empty()
    st.success(f"Analyzed {len(candidates)} resume(s) successfully!")
    st.rerun()


def _render_candidate_detail(candidate: dict):
    """Render detailed analysis for a single candidate."""
    # Scores row
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Match Score", f"{candidate['match_score']}%", color="#4F46E5")
    with c2:
        metric_card("ATS Score", f"{candidate['ats_score']}/100", color="#3B82F6")
    with c3:
        coverage = get_skill_coverage(candidate["resume_skills"], candidate["jd_skills"])
        metric_card("Skill Coverage", f"{coverage}%", color="#10B981")
    with c4:
        metric_card("Overall Score", f"{candidate['overall_score']}%", color="#8B5CF6")

    st.markdown("<br>", unsafe_allow_html=True)

    # Charts row
    ch1, ch2 = st.columns(2)
    with ch1:
        fig = gauge_chart(candidate["match_score"], "Semantic Match")
        st.plotly_chart(fig, use_container_width=True)
    with ch2:
        fig = score_breakdown_radar(candidate["breakdown"])
        st.plotly_chart(fig, use_container_width=True)

    # Skills section
    st.markdown("#### Skill Analysis")
    sk1, sk2, sk3 = st.columns(3)
    with sk1:
        skill_badges(candidate["matched_skills"], "#10B981", "✅ Matched Skills")
    with sk2:
        skill_badges(candidate["missing_skills"], "#EF4444", "❌ Missing Skills")
    with sk3:
        skill_badges(candidate["additional_skills"], "#3B82F6", "➕ Additional Skills")

    # ATS Breakdown
    st.markdown("#### ATS Score Breakdown")
    for category, score in candidate["breakdown"].items():
        score_bar(category, score)

    # Feedback
    st.markdown("#### AI Feedback")
    feedback_section(candidate["feedback"])

    # Resume preview
    with st.expander("📄 Resume Text Preview"):
        st.text(candidate["text"][:3000])

    # Sections detected
    with st.expander("📋 Sections Detected"):
        for section, found in candidate["sections"].items():
            icon = "✅" if found else "❌"
            st.write(f"{icon} {section.title()}")
